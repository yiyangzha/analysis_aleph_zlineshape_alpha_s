from __future__ import annotations

import json
import logging
import math
import multiprocessing
import os
import time
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import awkward as ak
import hist
import numpy as np
import uproot
from rich.logging import RichHandler

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    handlers=[RichHandler(rich_tracebacks=True)],
)
log = logging.getLogger(__name__)

HERE = Path(__file__).resolve().parent
PHASE = HERE.parent
ROOT = PHASE.parent
OUT = PHASE / "outputs"
PHASE2_OUT = ROOT / "phase2_exploration" / "outputs"

READ_BRANCHES = [
    "Energy",
    "year",
    "nParticle",
    "pmag",
    "passesNTupleAfterCut",
    "passesTotalChgEnergyMin",
    "passesNTrkMin",
    "passesSTheta",
    "passesMissP",
    "passesISR",
    "passesWW",
    "passesNeuNch",
    "passesAll",
    "missP",
    "missPt",
    "nChargedHadrons",
    "Thrust",
    "Sphericity",
    "Aplanarity",
]
ARCHIVE_CUTFLOW_FLAGS = [
    ("all_events", "All events", None),
    ("passes_ntuples_aftercut", "aftercut flag", "passesNTupleAfterCut"),
    ("passes_total_charged_energy", "charged-energy flag", "passesTotalChgEnergyMin"),
    ("passes_track_multiplicity", "track-multiplicity flag", "passesNTrkMin"),
    ("passes_sphericity_axis", "sphericity-axis flag", "passesSTheta"),
    ("passes_missing_momentum", "missing-momentum flag", "passesMissP"),
    ("passes_isr", "ISR flag", "passesISR"),
    ("passes_ww", "WW flag", "passesWW"),
]
ARCHIVE_FINAL_STEP = ("stored_passes_all_finite", "stored passesAll + finite diagnostics")
EXPLICIT_CUTFLOW_STEPS = [
    ("all_events", "All events"),
    ("finite_core", "finite diagnostics"),
    ("n_charged", "charged multiplicity"),
    ("visible_p", "visible momentum"),
    ("miss_p", "missing momentum"),
    ("miss_pt", "missing transverse momentum"),
]
CUTFLOW_STEP_ORDER = {
    "archive_passes_all": [step[0] for step in ARCHIVE_CUTFLOW_FLAGS] + [ARCHIVE_FINAL_STEP[0]],
    "explicit_loose": [step[0] for step in EXPLICIT_CUTFLOW_STEPS],
    "explicit_tight": [step[0] for step in EXPLICIT_CUTFLOW_STEPS],
}
VARIABLES: dict[str, dict[str, Any]] = {
    "n_charged": {
        "label": "Charged hadron multiplicity",
        "unit": "",
        "edges": np.arange(-0.5, 70.5, 1.0),
    },
    "n_particle": {
        "label": "Particle multiplicity",
        "unit": "",
        "edges": np.arange(-0.5, 90.5, 1.0),
    },
    "visible_p": {
        "label": "Scalar visible momentum",
        "unit": "GeV",
        "edges": np.linspace(0.0, 220.0, 89),
    },
    "miss_p": {
        "label": "Missing momentum",
        "unit": "GeV",
        "edges": np.linspace(0.0, 90.0, 91),
    },
    "miss_pt": {
        "label": "Missing transverse momentum",
        "unit": "GeV",
        "edges": np.linspace(0.0, 90.0, 91),
    },
    "thrust": {
        "label": "Thrust",
        "unit": "",
        "edges": np.linspace(0.5, 1.0, 51),
    },
    "sphericity": {
        "label": "Sphericity",
        "unit": "",
        "edges": np.linspace(0.0, 1.0, 51),
    },
    "aplanarity": {
        "label": "Aplanarity",
        "unit": "",
        "edges": np.linspace(0.0, 0.5, 51),
    },
}
APPROACHES = {
    "archive_passes_all": "Stored `passesAll` archive selection",
    "explicit_loose": "Explicit loose hadronic diagnostic selection",
    "explicit_tight": "Explicit tight hadronic diagnostic selection",
}
FINAL_DIAGNOSTIC_APPROACH = "archive_passes_all"
QUALITY_VARIABLES = [
    "n_charged",
    "n_particle",
    "visible_p",
    "miss_p",
    "miss_pt",
    "thrust",
    "sphericity",
    "aplanarity",
]


def clean_json(value: Any) -> Any:
    if isinstance(value, dict):
        return {str(k): clean_json(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [clean_json(v) for v in value]
    if isinstance(value, np.ndarray):
        return clean_json(value.tolist())
    if isinstance(value, np.integer):
        return int(value)
    if isinstance(value, np.floating):
        number = float(value)
        return None if not math.isfinite(number) else number
    if isinstance(value, np.bool_):
        return bool(value)
    if isinstance(value, float):
        return None if not math.isfinite(value) else value
    return value


def discover_records() -> list[dict[str, Any]]:
    inventory = json.loads((PHASE2_OUT / "sample_inventory.json").read_text())
    return [
        record
        for record in inventory["files"]
        if record.get("root_status") == "ok" and "t" in record.get("trees", {})
    ]


def array_or_default(batch: ak.Array, name: str, default: float = np.nan) -> np.ndarray:
    if name not in batch.fields:
        return np.full(len(batch), default, dtype=np.float64)
    return np.asarray(ak.to_numpy(batch[name]), dtype=np.float64)


def bool_array(batch: ak.Array, name: str, default: bool = False) -> np.ndarray:
    if name not in batch.fields:
        return np.full(len(batch), default, dtype=bool)
    return np.asarray(ak.to_numpy(batch[name]), dtype=bool)


def compute_values(batch: ak.Array) -> dict[str, np.ndarray]:
    n_events = len(batch)
    values = {
        "n_charged": array_or_default(batch, "nChargedHadrons"),
        "n_particle": array_or_default(batch, "nParticle"),
        "miss_p": array_or_default(batch, "missP"),
        "miss_pt": array_or_default(batch, "missPt"),
        "thrust": array_or_default(batch, "Thrust"),
        "sphericity": array_or_default(batch, "Sphericity"),
        "aplanarity": array_or_default(batch, "Aplanarity"),
        "energy": array_or_default(batch, "Energy"),
    }
    if "pmag" in batch.fields:
        values["visible_p"] = np.asarray(ak.to_numpy(ak.sum(batch["pmag"], axis=1)), dtype=np.float64)
    else:
        values["visible_p"] = np.full(n_events, np.nan)
    return values


def finite_mask(values: dict[str, np.ndarray], keys: list[str] | None = None) -> np.ndarray:
    if keys is None:
        keys = ["n_charged", "n_particle", "visible_p", "miss_p", "miss_pt"]
    if not keys:
        first = next(iter(values.values()))
        return np.ones(len(first), dtype=bool)
    masks = [np.isfinite(values[key]) for key in keys]
    return np.logical_and.reduce(masks)


def hist_counts(values: np.ndarray, edges: np.ndarray, mask: np.ndarray) -> np.ndarray:
    axis = hist.axis.Variable(edges, underflow=False, overflow=False)
    histogram = hist.Hist(axis, storage=hist.storage.Double())
    selected = np.asarray(values[mask], dtype=np.float64)
    selected = selected[np.isfinite(selected)]
    if selected.size:
        histogram.fill(selected)
    return np.asarray(histogram.values(), dtype=np.float64)


def collect_passes_all_values(record: dict[str, Any]) -> dict[str, list[float]]:
    if record["sample_type"] != "data":
        return {key: [] for key in ("n_charged", "visible_p", "miss_p", "miss_pt")}
    output = {key: [] for key in ("n_charged", "visible_p", "miss_p", "miss_pt")}
    with uproot.open(record["path"]) as root_file:
        tree = root_file["t"]
        branches = [branch for branch in READ_BRANCHES if branch in tree.keys()]
        for batch in tree.iterate(branches, step_size="100 MB", library="ak"):
            values = compute_values(batch)
            mask = bool_array(batch, "passesAll") & finite_mask(values)
            for key in output:
                selected = values[key][mask]
                output[key].extend(float(value) for value in selected[np.isfinite(selected)])
    return output


def derive_thresholds(records: list[dict[str, Any]]) -> dict[str, Any]:
    max_workers = max(1, min(4, os.cpu_count() or 1, len(records)))
    with ProcessPoolExecutor(max_workers=max_workers) as executor:
        pieces = list(executor.map(collect_passes_all_values, records))
    merged = {key: [] for key in ("n_charged", "visible_p", "miss_p", "miss_pt")}
    for piece in pieces:
        for key, values in piece.items():
            merged[key].extend(values)

    quantiles = {
        key: {
            "p01": float(np.nanpercentile(values, 1.0)),
            "p05": float(np.nanpercentile(values, 5.0)),
            "p10": float(np.nanpercentile(values, 10.0)),
            "p90": float(np.nanpercentile(values, 90.0)),
            "p95": float(np.nanpercentile(values, 95.0)),
            "p99": float(np.nanpercentile(values, 99.0)),
        }
        for key, values in merged.items()
        if values
    }
    thresholds = {
        "source": "quantiles of data events passing the archived `passesAll` flag",
        "usage": "diagnostic approach comparison only; not a measurement optimization",
        "quantiles": quantiles,
        "loose": {
            "n_charged_min": int(math.ceil(quantiles["n_charged"]["p01"])),
            "visible_p_min": quantiles["visible_p"]["p01"],
            "miss_p_max": quantiles["miss_p"]["p99"],
            "miss_pt_max": quantiles["miss_pt"]["p99"],
        },
        "tight": {
            "n_charged_min": int(math.ceil(quantiles["n_charged"]["p10"])),
            "visible_p_min": quantiles["visible_p"]["p10"],
            "miss_p_max": quantiles["miss_p"]["p90"],
            "miss_pt_max": quantiles["miss_pt"]["p90"],
        },
    }
    return thresholds


def explicit_conditions(values: dict[str, np.ndarray], thresholds: dict[str, Any], level: str) -> dict[str, np.ndarray]:
    config = thresholds[level]
    return {
        "finite_core": finite_mask(values),
        "n_charged": values["n_charged"] >= float(config["n_charged_min"]),
        "visible_p": values["visible_p"] >= float(config["visible_p_min"]),
        "miss_p": values["miss_p"] <= float(config["miss_p_max"]),
        "miss_pt": values["miss_pt"] <= float(config["miss_pt_max"]),
    }


def apply_approaches(batch: ak.Array, values: dict[str, np.ndarray], thresholds: dict[str, Any]) -> dict[str, np.ndarray]:
    loose_conditions = explicit_conditions(values, thresholds, "loose")
    tight_conditions = explicit_conditions(values, thresholds, "tight")
    return {
        "archive_passes_all": bool_array(batch, "passesAll") & finite_mask(values),
        "explicit_loose": np.logical_and.reduce(list(loose_conditions.values())),
        "explicit_tight": np.logical_and.reduce(list(tight_conditions.values())),
    }


def sequential_cutflow(
    steps: list[tuple[str, str, np.ndarray]],
    sample_type: str,
    file_name: str,
) -> list[dict[str, Any]]:
    running = np.ones(len(steps[0][2]), dtype=bool)
    rows = []
    previous = int(np.count_nonzero(running))
    for key, label, condition in steps:
        running &= condition
        count = int(np.count_nonzero(running))
        rows.append(
            {
                "sample": sample_type,
                "file": file_name,
                "step": key,
                "label": label,
                "count": count,
                "incremental_efficiency": count / previous if previous else None,
            }
        )
        previous = count
    return rows


def archive_cutflow(
    batch: ak.Array,
    values: dict[str, np.ndarray],
    sample_type: str,
    file_name: str,
) -> list[dict[str, Any]]:
    n_events = len(batch)
    steps = []
    for key, label, branch in ARCHIVE_CUTFLOW_FLAGS:
        if branch is None:
            condition = np.ones(n_events, dtype=bool)
        else:
            condition = bool_array(batch, branch)
        steps.append((key, label, condition))
    final_condition = bool_array(batch, "passesAll") & finite_mask(values)
    steps.append((ARCHIVE_FINAL_STEP[0], ARCHIVE_FINAL_STEP[1], final_condition))
    return sequential_cutflow(steps, sample_type, file_name)


def explicit_cutflow(
    values: dict[str, np.ndarray],
    thresholds: dict[str, Any],
    level: str,
    sample_type: str,
    file_name: str,
) -> list[dict[str, Any]]:
    conditions = explicit_conditions(values, thresholds, level)
    steps = [
        (EXPLICIT_CUTFLOW_STEPS[0][0], EXPLICIT_CUTFLOW_STEPS[0][1], np.ones(len(values["n_charged"]), dtype=bool)),
        (EXPLICIT_CUTFLOW_STEPS[1][0], EXPLICIT_CUTFLOW_STEPS[1][1], conditions["finite_core"]),
        (EXPLICIT_CUTFLOW_STEPS[2][0], EXPLICIT_CUTFLOW_STEPS[2][1], conditions["n_charged"]),
        (EXPLICIT_CUTFLOW_STEPS[3][0], EXPLICIT_CUTFLOW_STEPS[3][1], conditions["visible_p"]),
        (EXPLICIT_CUTFLOW_STEPS[4][0], EXPLICIT_CUTFLOW_STEPS[4][1], conditions["miss_p"]),
        (EXPLICIT_CUTFLOW_STEPS[5][0], EXPLICIT_CUTFLOW_STEPS[5][1], conditions["miss_pt"]),
    ]
    return sequential_cutflow(steps, sample_type, file_name)


def initialize_histograms() -> dict[str, dict[str, np.ndarray]]:
    return {
        approach: {key: np.zeros(len(cfg["edges"]) - 1, dtype=np.float64) for key, cfg in VARIABLES.items()}
        for approach in APPROACHES
    }


def initialize_nminus1_histograms() -> dict[str, np.ndarray]:
    return {
        key: np.zeros(len(VARIABLES[key]["edges"]) - 1, dtype=np.float64)
        for key in ("n_charged", "visible_p", "miss_p", "miss_pt")
    }


def process_file(args: tuple[dict[str, Any], dict[str, Any]]) -> dict[str, Any]:
    record, thresholds = args
    start = time.perf_counter()
    result: dict[str, Any] = {
        "name": record["name"],
        "sample_type": record["sample_type"],
        "entries": 0,
        "status": "ok",
        "cutflows": {
            "archive_passes_all": [],
            "explicit_loose": [],
            "explicit_tight": [],
        },
        "selected_counts": {key: 0 for key in APPROACHES},
        "histograms": initialize_histograms(),
        "nminus1": initialize_nminus1_histograms(),
        "year_counts": Counter(),
    }
    try:
        with uproot.open(record["path"]) as root_file:
            tree = root_file["t"]
            branches = [branch for branch in READ_BRANCHES if branch in tree.keys()]
            for batch in tree.iterate(branches, step_size="100 MB", library="ak"):
                values = compute_values(batch)
                approaches = apply_approaches(batch, values, thresholds)
                result["entries"] += len(batch)
                if "year" in batch.fields:
                    update_counter(result["year_counts"], array_or_default(batch, "year"))
                result["cutflows"]["archive_passes_all"].extend(
                    archive_cutflow(batch, values, record["sample_type"], record["name"])
                )
                result["cutflows"]["explicit_loose"].extend(
                    explicit_cutflow(values, thresholds, "loose", record["sample_type"], record["name"])
                )
                result["cutflows"]["explicit_tight"].extend(
                    explicit_cutflow(values, thresholds, "tight", record["sample_type"], record["name"])
                )
                for approach, mask in approaches.items():
                    result["selected_counts"][approach] += int(np.count_nonzero(mask))
                    for key, cfg in VARIABLES.items():
                        result["histograms"][approach][key] += hist_counts(values[key], cfg["edges"], mask)
                nminus1_masks = nminus1_selection_masks(values, thresholds)
                for key, mask in nminus1_masks.items():
                    result["nminus1"][key] += hist_counts(values[key], VARIABLES[key]["edges"], mask)
    except Exception as exc:  # noqa: BLE001
        result["status"] = "error"
        result["error"] = str(exc)
    result["elapsed_seconds"] = time.perf_counter() - start
    result["year_counts"] = dict(result["year_counts"].most_common())
    return result


def update_counter(counter: Counter[str], values: np.ndarray) -> None:
    finite = values[np.isfinite(values)]
    if finite.size == 0:
        return
    unique, counts = np.unique(finite, return_counts=True)
    for value, count in zip(unique, counts, strict=True):
        counter[str(int(value))] += int(count)


def nminus1_selection_masks(values: dict[str, np.ndarray], thresholds: dict[str, Any]) -> dict[str, np.ndarray]:
    conditions = explicit_conditions(values, thresholds, "loose")
    keys = ("finite_core", "n_charged", "visible_p", "miss_p", "miss_pt")
    output: dict[str, np.ndarray] = {}
    for variable_key, condition_key in (
        ("n_charged", "n_charged"),
        ("visible_p", "visible_p"),
        ("miss_p", "miss_p"),
        ("miss_pt", "miss_pt"),
    ):
        selected_conditions = [conditions[key] for key in keys if key != condition_key]
        output[variable_key] = np.logical_and.reduce(selected_conditions)
    return output


def combine_cutflows(results: list[dict[str, Any]]) -> dict[str, Any]:
    combined: dict[str, Any] = {}
    for approach in APPROACHES:
        by_sample_step: dict[tuple[str, str, str], int] = Counter()
        for result in results:
            if result.get("status") != "ok":
                continue
            for row in result["cutflows"][approach]:
                key = (row["sample"], row["step"], row["label"])
                by_sample_step[key] += int(row["count"])
        rows = []
        for sample in ("data", "mc"):
            for step in CUTFLOW_STEP_ORDER[approach]:
                matches = [
                    (label, count)
                    for (row_sample, row_step, label), count in by_sample_step.items()
                    if row_sample == sample and row_step == step
                ]
                for label, count in matches:
                    rows.append({"sample": sample, "step": step, "label": label, "count": count})
        combined[approach] = rows
    return combined


def combine_results(results: list[dict[str, Any]], thresholds: dict[str, Any]) -> dict[str, Any]:
    totals = {
        "data": {"entries": 0, "selected": Counter(), "year_counts": Counter()},
        "mc": {"entries": 0, "selected": Counter(), "year_counts": Counter()},
    }
    histograms = {
        sample: initialize_histograms()
        for sample in ("data", "mc")
    }
    nminus1 = {
        sample: initialize_nminus1_histograms()
        for sample in ("data", "mc")
    }
    errors = []
    for result in results:
        if result.get("status") != "ok":
            errors.append({"file": result["name"], "error": result.get("error", "unknown")})
            continue
        sample = result["sample_type"]
        totals[sample]["entries"] += int(result["entries"])
        totals[sample]["selected"].update(result["selected_counts"])
        totals[sample]["year_counts"].update(result["year_counts"])
        for approach in APPROACHES:
            for key in VARIABLES:
                histograms[sample][approach][key] += result["histograms"][approach][key]
        for key in nminus1[sample]:
            nminus1[sample][key] += result["nminus1"][key]

    cutflows = combine_cutflows(results)
    selection_comparison = build_selection_comparison(totals, histograms)
    variable_quality = build_variable_quality(histograms)
    for sample in totals:
        totals[sample]["selected"] = dict(totals[sample]["selected"].most_common())
        totals[sample]["year_counts"] = dict(totals[sample]["year_counts"].most_common())

    return {
        "created_utc": datetime.now(UTC).replace(microsecond=0).isoformat(),
        "thresholds": thresholds,
        "final_diagnostic_approach": FINAL_DIAGNOSTIC_APPROACH,
        "approaches": APPROACHES,
        "totals": totals,
        "cutflows": cutflows,
        "selection_comparison": selection_comparison,
        "variable_quality": variable_quality,
        "histograms": histograms,
        "nminus1": nminus1,
        "processing_errors": errors,
    }


def build_selection_comparison(
    totals: dict[str, Any],
    histograms: dict[str, dict[str, dict[str, np.ndarray]]],
) -> dict[str, Any]:
    comparison: dict[str, Any] = {}
    for approach, description in APPROACHES.items():
        chi2_values = []
        variable_chi2: dict[str, float | None] = {}
        for key in QUALITY_VARIABLES:
            survey = survey_variable(
                key,
                histograms["data"][approach][key],
                histograms["mc"][approach][key],
            )
            variable_chi2[key] = survey.get("chi2_ndf")
            if isinstance(survey.get("chi2_ndf"), float):
                chi2_values.append(float(survey["chi2_ndf"]))
        comparison[approach] = {
            "description": description,
            "data_selected": int(totals["data"]["selected"].get(approach, 0)),
            "mc_selected": int(totals["mc"]["selected"].get(approach, 0)),
            "data_retention": retention(totals, "data", approach),
            "mc_retention": retention(totals, "mc", approach),
            "median_diagnostic_chi2_ndf": float(np.median(chi2_values)) if chi2_values else None,
            "variable_chi2_ndf": variable_chi2,
            "decision": "final diagnostic" if approach == FINAL_DIAGNOSTIC_APPROACH else "comparison only",
        }
    return comparison


def retention(totals: dict[str, Any], sample: str, approach: str) -> float | None:
    entries = totals[sample]["entries"]
    if entries <= 0:
        return None
    selected = totals[sample]["selected"].get(approach, 0)
    return selected / entries


def survey_variable(key: str, data_counts: np.ndarray, mc_counts: np.ndarray) -> dict[str, Any]:
    data_total = float(np.sum(data_counts))
    mc_total = float(np.sum(mc_counts))
    if data_total <= 0 or mc_total <= 0:
        return {
            "variable": key,
            "label": VARIABLES[key]["label"],
            "status": "missing",
            "decision": "not usable",
        }
    data_norm = data_counts / data_total
    mc_norm = mc_counts / mc_total
    data_err = np.sqrt(data_counts) / data_total
    mc_err = np.sqrt(mc_counts) / mc_total
    variance = data_err * data_err + mc_err * mc_err
    mask = variance > 0
    populated = int(np.count_nonzero(mask))
    if populated <= 1:
        return {
            "variable": key,
            "label": VARIABLES[key]["label"],
            "status": "not_meaningful",
            "decision": "not usable",
        }
    chi2 = float(np.sum((data_norm[mask] - mc_norm[mask]) ** 2 / variance[mask]))
    ndf = max(populated - 1, 1)
    chi2_ndf = chi2 / ndf
    if chi2_ndf <= 3.0:
        quality = "acceptable diagnostic modelling"
        decision = "diagnostic comparison allowed"
    elif chi2_ndf <= 5.0:
        quality = "marginal diagnostic modelling"
        decision = "diagnostic only, not precision input"
    else:
        quality = "poor diagnostic modelling"
        decision = "reject as precision input; plot only as diagnostic"
    return {
        "variable": key,
        "label": VARIABLES[key]["label"],
        "unit": VARIABLES[key]["unit"],
        "data_entries": data_total,
        "mc_entries": mc_total,
        "populated_bins": populated,
        "chi2": chi2,
        "ndf": ndf,
        "chi2_ndf": chi2_ndf,
        "quality": quality,
        "decision": decision,
    }


def build_variable_quality(histograms: dict[str, dict[str, dict[str, np.ndarray]]]) -> dict[str, Any]:
    return {
        key: survey_variable(
            key,
            histograms["data"][FINAL_DIAGNOSTIC_APPROACH][key],
            histograms["mc"][FINAL_DIAGNOSTIC_APPROACH][key],
        )
        for key in QUALITY_VARIABLES
    }


def write_npz(combined: dict[str, Any]) -> None:
    arrays: dict[str, np.ndarray] = {}
    for key, cfg in VARIABLES.items():
        arrays[f"{key}_edges"] = np.asarray(cfg["edges"], dtype=np.float64)
    for sample in ("data", "mc"):
        for approach in APPROACHES:
            for key in VARIABLES:
                arrays[f"{sample}_{approach}_{key}"] = combined["histograms"][sample][approach][key]
        for key in combined["nminus1"][sample]:
            arrays[f"{sample}_explicit_loose_nminus1_{key}"] = combined["nminus1"][sample][key]
    np.savez(OUT / "hadronic_histograms.npz", **arrays)


def write_json_outputs(combined: dict[str, Any]) -> None:
    cutflows = {
        "created_utc": combined["created_utc"],
        "thresholds": combined["thresholds"],
        "final_diagnostic_approach": combined["final_diagnostic_approach"],
        "approaches": combined["approaches"],
        "totals": combined["totals"],
        "cutflows": combined["cutflows"],
        "processing_errors": combined["processing_errors"],
    }
    comparison = {
        "created_utc": combined["created_utc"],
        "final_diagnostic_approach": combined["final_diagnostic_approach"],
        "approaches": combined["approaches"],
        "selection_comparison": combined["selection_comparison"],
    }
    variable_quality = {
        "created_utc": combined["created_utc"],
        "final_diagnostic_approach": combined["final_diagnostic_approach"],
        "variable_quality": combined["variable_quality"],
    }
    (OUT / "hadronic_cutflows.json").write_text(json.dumps(clean_json(cutflows), indent=2, sort_keys=True) + "\n")
    (OUT / "selection_comparison.json").write_text(
        json.dumps(clean_json(comparison), indent=2, sort_keys=True) + "\n"
    )
    (OUT / "variable_quality.json").write_text(
        json.dumps(clean_json(variable_quality), indent=2, sort_keys=True) + "\n"
    )


def main() -> None:
    multiprocessing.set_start_method("forkserver", force=True)
    OUT.mkdir(parents=True, exist_ok=True)
    records = discover_records()
    log.info("Found %s usable Phase 3 records", len(records))
    thresholds = derive_thresholds(records)
    log.info("Derived diagnostic thresholds from archived passesAll data")
    max_workers = max(1, min(4, os.cpu_count() or 1, len(records)))
    log.info("Processing hadronic diagnostics with %s worker processes", max_workers)
    with ProcessPoolExecutor(max_workers=max_workers) as executor:
        results = list(executor.map(process_file, [(record, thresholds) for record in records]))
    combined = combine_results(results, thresholds)
    write_npz(combined)
    write_json_outputs(combined)
    log.info("Wrote hadronic diagnostic JSON and histogram artifacts")


if __name__ == "__main__":
    main()
