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
OUT = PHASE / "outputs"
INVENTORY = OUT / "sample_inventory.json"
DATA_DIR = Path("/sandbox/work/data")
MC_DIR = Path("/sandbox/work/mc")

READ_BRANCHES = [
    "Energy",
    "EventNo",
    "RunNo",
    "year",
    "process",
    "isMC",
    "nParticle",
    "pmag",
    "charge",
    "pid",
    "weight",
    "particleWeight",
    "passesNTupleAfterCut",
    "passesTotalChgEnergyMin",
    "passesNTrkMin",
    "passesSTheta",
    "passesMissP",
    "passesISR",
    "passesWW",
    "passesNeuNch",
    "passesAll",
    "passesLEP1TwoPC",
    "missP",
    "missPt",
    "nChargedHadrons",
    "nChargedHadronsHP",
    "Thrust",
    "Sphericity",
    "Aplanarity",
]
TRUTH_BRANCHES = ["Energy", "year", "process", "nParticle", "pid", "charge", "weight"]

VARIABLES: dict[str, dict[str, Any]] = {
    "energy": {
        "label": "Center-of-mass energy",
        "unit": "GeV",
        "bins": np.linspace(88.8, 93.6, 97),
        "computed": "Energy",
    },
    "n_charged": {
        "label": "Charged hadron multiplicity",
        "unit": "",
        "bins": np.arange(-0.5, 70.5, 1.0),
        "computed": "nChargedHadrons",
    },
    "n_particle": {
        "label": "Particle multiplicity",
        "unit": "",
        "bins": np.arange(-0.5, 90.5, 1.0),
        "computed": "nParticle",
    },
    "visible_p": {
        "label": "Scalar visible momentum",
        "unit": "GeV",
        "bins": np.linspace(0.0, 220.0, 89),
        "computed": "sum_pmag",
    },
    "miss_p": {
        "label": "Missing momentum",
        "unit": "GeV",
        "bins": np.linspace(0.0, 90.0, 91),
        "computed": "missP",
    },
    "miss_pt": {
        "label": "Missing transverse momentum",
        "unit": "GeV",
        "bins": np.linspace(0.0, 90.0, 91),
        "computed": "missPt",
    },
    "thrust": {
        "label": "Thrust",
        "unit": "",
        "bins": np.linspace(0.5, 1.0, 51),
        "computed": "Thrust",
    },
    "sphericity": {
        "label": "Sphericity",
        "unit": "",
        "bins": np.linspace(0.0, 1.0, 51),
        "computed": "Sphericity",
    },
    "aplanarity": {
        "label": "Aplanarity",
        "unit": "",
        "bins": np.linspace(0.0, 0.5, 51),
        "computed": "Aplanarity",
    },
}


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
    if INVENTORY.exists():
        inventory = json.loads(INVENTORY.read_text())
        return [
            record
            for record in inventory["files"]
            if record.get("root_status") == "ok" and "t" in record.get("trees", {})
        ]
    records: list[dict[str, Any]] = []
    for sample_type, directory in (("data", DATA_DIR), ("mc", MC_DIR)):
        for path in sorted(directory.glob("*.root")):
            records.append({"sample_type": sample_type, "path": str(path), "name": path.name})
    return records


def hist_counts(values: np.ndarray, edges: np.ndarray) -> np.ndarray:
    finite = np.asarray(values, dtype=np.float64)
    finite = finite[np.isfinite(finite)]
    axis = hist.axis.Variable(edges, underflow=False, overflow=False)
    histogram = hist.Hist(axis, storage=hist.storage.Double())
    if finite.size:
        histogram.fill(finite)
    return np.asarray(histogram.values(), dtype=np.float64)


def array_or_default(batch: ak.Array, name: str, default: float = np.nan) -> np.ndarray:
    if name not in batch.fields:
        return np.full(len(batch), default, dtype=np.float64)
    return np.asarray(ak.to_numpy(batch[name]), dtype=np.float64)


def bool_array(batch: ak.Array, name: str) -> np.ndarray:
    if name not in batch.fields:
        return np.zeros(len(batch), dtype=bool)
    return np.asarray(ak.to_numpy(batch[name]), dtype=bool)


def update_counter(counter: Counter[str], values: np.ndarray, precision: int | None = None) -> None:
    if values.size == 0:
        return
    finite = values[np.isfinite(values)] if np.issubdtype(values.dtype, np.floating) else values
    if finite.size == 0:
        return
    if precision is not None:
        finite = np.round(finite.astype(np.float64), precision)
    unique, counts = np.unique(finite, return_counts=True)
    for value, count in zip(unique, counts, strict=True):
        counter[str(value)] += int(count)


def update_range(summary: dict[str, Any], name: str, values: np.ndarray) -> None:
    finite = values[np.isfinite(values)]
    item = summary.setdefault(
        name,
        {"entries": 0, "finite": 0, "min": None, "max": None, "sum": 0.0, "sum2": 0.0},
    )
    item["entries"] += int(values.size)
    item["finite"] += int(finite.size)
    if finite.size == 0:
        return
    item["min"] = float(np.min(finite)) if item["min"] is None else min(item["min"], float(np.min(finite)))
    item["max"] = float(np.max(finite)) if item["max"] is None else max(item["max"], float(np.max(finite)))
    item["sum"] += float(np.sum(finite))
    item["sum2"] += float(np.sum(finite * finite))


def finalize_ranges(ranges: dict[str, Any]) -> dict[str, Any]:
    output: dict[str, Any] = {}
    for name, item in ranges.items():
        mean = item["sum"] / item["finite"] if item["finite"] else None
        std = None
        if item["finite"]:
            variance = max(item["sum2"] / item["finite"] - mean * mean, 0.0)
            std = math.sqrt(variance)
        output[name] = {
            "entries": item["entries"],
            "finite": item["finite"],
            "finite_fraction": item["finite"] / item["entries"] if item["entries"] else None,
            "min": item["min"],
            "max": item["max"],
            "mean": mean,
            "std": std,
        }
    return output


def seed_counts(batch: ak.Array) -> dict[str, int]:
    n = len(batch)
    if n == 0:
        return {
            "strict_two_charged": 0,
            "low_multiplicity": 0,
            "electron_pid_seed": 0,
            "muon_pid_seed": 0,
            "tau_topology_seed": 0,
            "hadronic_seed": 0,
        }

    n_charged = array_or_default(batch, "nChargedHadrons")
    n_particle = array_or_default(batch, "nParticle")
    miss_p = array_or_default(batch, "missP", 0.0)
    passes_all = bool_array(batch, "passesAll")

    charge = batch["charge"] if "charge" in batch.fields else ak.Array([[]] * n)
    pid = batch["pid"] if "pid" in batch.fields else ak.Array([[]] * n)
    net_charge = np.asarray(ak.to_numpy(ak.sum(charge, axis=1)), dtype=np.float64)
    abs_pid = np.abs(pid)
    n_electrons = np.asarray(ak.to_numpy(ak.sum(abs_pid == 11, axis=1)), dtype=np.int64)
    n_muons = np.asarray(ak.to_numpy(ak.sum(abs_pid == 13, axis=1)), dtype=np.int64)

    strict_two = n_charged <= 2
    low_mult = (n_charged <= 4) & (n_particle <= 12) & (np.abs(net_charge) <= 1)
    electron_seed = low_mult & (n_electrons >= 2)
    muon_seed = low_mult & (n_muons >= 2)
    tau_seed = (n_charged <= 6) & (n_particle <= 18) & (miss_p > 5.0) & ~electron_seed & ~muon_seed
    hadronic_seed = (n_charged >= 5) & passes_all
    return {
        "strict_two_charged": int(np.count_nonzero(strict_two)),
        "low_multiplicity": int(np.count_nonzero(low_mult)),
        "electron_pid_seed": int(np.count_nonzero(electron_seed)),
        "muon_pid_seed": int(np.count_nonzero(muon_seed)),
        "tau_topology_seed": int(np.count_nonzero(tau_seed)),
        "hadronic_seed": int(np.count_nonzero(hadronic_seed)),
    }


def summarize_truth_tree(path: str, tree_name: str) -> dict[str, Any]:
    with uproot.open(path) as root_file:
        if tree_name not in root_file:
            return {"present": False}
        tree = root_file[tree_name]
        branches = [branch for branch in TRUTH_BRANCHES if branch in tree.keys()]
        summary: dict[str, Any] = {
            "present": True,
            "entries": int(tree.num_entries),
            "branches_read": branches,
            "ranges": {},
            "process_counts": Counter(),
            "pid_abs_top": Counter(),
            "energy_counts": Counter(),
        }
        for batch in tree.iterate(branches, step_size="100 MB", library="ak"):
            for name in ("Energy", "nParticle"):
                if name in batch.fields:
                    update_range(summary["ranges"], name, array_or_default(batch, name))
            if "process" in batch.fields:
                update_counter(summary["process_counts"], np.asarray(ak.to_numpy(batch["process"])))
            if "Energy" in batch.fields:
                update_counter(summary["energy_counts"], array_or_default(batch, "Energy"), precision=6)
            if "pid" in batch.fields:
                flat_pid = np.asarray(ak.to_numpy(ak.flatten(np.abs(batch["pid"]), axis=None)), dtype=np.int64)
                update_counter(summary["pid_abs_top"], flat_pid)
        summary["ranges"] = finalize_ranges(summary["ranges"])
        summary["process_counts"] = dict(summary["process_counts"].most_common(20))
        summary["pid_abs_top"] = dict(summary["pid_abs_top"].most_common(30))
        summary["energy_counts"] = dict(summary["energy_counts"].most_common(20))
        return summary


def process_file(record: dict[str, Any]) -> dict[str, Any]:
    path = str(record["path"])
    sample_type = str(record["sample_type"])
    name = str(record["name"])
    start = time.perf_counter()
    result: dict[str, Any] = {
        "name": name,
        "path": path,
        "sample_type": sample_type,
        "status": "ok",
        "entries": 0,
        "branches_read": [],
        "histograms": {key: np.zeros(len(cfg["bins"]) - 1, dtype=np.float64) for key, cfg in VARIABLES.items()},
        "ranges": {},
        "year_counts": Counter(),
        "energy_counts": Counter(),
        "process_counts": Counter(),
        "pid_abs_top": Counter(),
        "flag_counts": Counter(),
        "seed_counts": Counter(),
        "truth_trees": {},
    }
    try:
        with uproot.open(path) as root_file:
            if "t" not in root_file:
                result["status"] = "no_t_tree"
                return result
            tree = root_file["t"]
            branches = [branch for branch in READ_BRANCHES if branch in tree.keys()]
            result["branches_read"] = branches
            for batch in tree.iterate(branches, step_size="100 MB", library="ak"):
                n_events = len(batch)
                result["entries"] += int(n_events)
                values: dict[str, np.ndarray] = {
                    "energy": array_or_default(batch, "Energy"),
                    "n_charged": array_or_default(batch, "nChargedHadrons"),
                    "n_particle": array_or_default(batch, "nParticle"),
                    "miss_p": array_or_default(batch, "missP"),
                    "miss_pt": array_or_default(batch, "missPt"),
                    "thrust": array_or_default(batch, "Thrust"),
                    "sphericity": array_or_default(batch, "Sphericity"),
                    "aplanarity": array_or_default(batch, "Aplanarity"),
                }
                if "pmag" in batch.fields:
                    values["visible_p"] = np.asarray(ak.to_numpy(ak.sum(batch["pmag"], axis=1)), dtype=np.float64)
                else:
                    values["visible_p"] = np.full(n_events, np.nan)

                for key, vals in values.items():
                    result["histograms"][key] += hist_counts(vals, VARIABLES[key]["bins"])
                    update_range(result["ranges"], key, vals)

                if "year" in batch.fields:
                    update_counter(result["year_counts"], np.asarray(ak.to_numpy(batch["year"])))
                if "Energy" in batch.fields:
                    update_counter(result["energy_counts"], values["energy"], precision=6)
                if "process" in batch.fields:
                    update_counter(result["process_counts"], np.asarray(ak.to_numpy(batch["process"])))
                if "pid" in batch.fields:
                    flat_pid = np.asarray(ak.to_numpy(ak.flatten(np.abs(batch["pid"]), axis=None)), dtype=np.int64)
                    update_counter(result["pid_abs_top"], flat_pid)
                for flag in (
                    "passesNTupleAfterCut",
                    "passesTotalChgEnergyMin",
                    "passesNTrkMin",
                    "passesSTheta",
                    "passesMissP",
                    "passesISR",
                    "passesWW",
                    "passesNeuNch",
                    "passesAll",
                    "passesLEP1TwoPC",
                ):
                    if flag in batch.fields:
                        result["flag_counts"][flag] += int(np.count_nonzero(bool_array(batch, flag)))
                result["seed_counts"].update(seed_counts(batch))

            if sample_type == "mc":
                for tree_name in ("tgen", "tgenBefore"):
                    result["truth_trees"][tree_name] = summarize_truth_tree(path, tree_name)
    except Exception as exc:  # noqa: BLE001
        result["status"] = "error"
        result["error"] = str(exc)
    result["elapsed_seconds"] = time.perf_counter() - start
    result["ranges"] = finalize_ranges(result["ranges"])
    result["year_counts"] = dict(result["year_counts"].most_common())
    result["energy_counts"] = dict(result["energy_counts"].most_common(30))
    result["process_counts"] = dict(result["process_counts"].most_common(20))
    result["pid_abs_top"] = dict(result["pid_abs_top"].most_common(30))
    result["flag_counts"] = dict(result["flag_counts"].most_common())
    result["seed_counts"] = dict(result["seed_counts"].most_common())
    return result


def prototype_estimate(records: list[dict[str, Any]]) -> dict[str, Any]:
    candidates = records[:1] + [record for record in records if record["sample_type"] == "mc"][:1]
    measurements = []
    for record in candidates:
        path = record["path"]
        with uproot.open(path) as root_file:
            tree = root_file["t"]
            branches = [branch for branch in READ_BRANCHES if branch in tree.keys()]
            start = time.perf_counter()
            arrays = tree.arrays(branches, entry_stop=min(1000, tree.num_entries), library="ak")
            elapsed = time.perf_counter() - start
            measurements.append(
                {
                    "file": record["name"],
                    "sample_type": record["sample_type"],
                    "entries_loaded": len(arrays),
                    "tree_entries": int(tree.num_entries),
                    "elapsed_seconds": elapsed,
                    "estimated_full_file_seconds": elapsed * tree.num_entries / max(len(arrays), 1),
                }
            )
    total_entries = sum(int(record.get("trees", {}).get("t", {}).get("num_entries", 0)) for record in records)
    representative = np.mean([item["elapsed_seconds"] / max(item["entries_loaded"], 1) for item in measurements])
    return {
        "prototype_entries_per_file": 1000,
        "measurements": measurements,
        "total_t_entries": total_entries,
        "estimated_serial_seconds_from_slice": float(representative * total_entries),
        "production_mode": "ProcessPoolExecutor with forkserver, four workers",
    }


def combine_results(results: list[dict[str, Any]], prototype: dict[str, Any]) -> dict[str, Any]:
    histograms = {
        sample: {key: np.zeros(len(cfg["bins"]) - 1, dtype=np.float64) for key, cfg in VARIABLES.items()}
        for sample in ("data", "mc")
    }
    totals = {
        "data": {"entries": 0, "seed_counts": Counter(), "year_counts": Counter(), "process_counts": Counter()},
        "mc": {"entries": 0, "seed_counts": Counter(), "year_counts": Counter(), "process_counts": Counter()},
    }
    truth_summary = {"tgen": {"entries": 0, "process_counts": Counter(), "pid_abs_top": Counter()}, "tgenBefore": {"entries": 0, "process_counts": Counter(), "pid_abs_top": Counter()}}
    for result in results:
        if result.get("status") != "ok":
            continue
        sample = result["sample_type"]
        totals[sample]["entries"] += int(result["entries"])
        totals[sample]["seed_counts"].update(result["seed_counts"])
        totals[sample]["year_counts"].update(result["year_counts"])
        totals[sample]["process_counts"].update(result["process_counts"])
        for key in VARIABLES:
            histograms[sample][key] += result["histograms"][key]
        for tree_name, tree_summary in result.get("truth_trees", {}).items():
            if not tree_summary.get("present"):
                continue
            truth_summary[tree_name]["entries"] += int(tree_summary["entries"])
            truth_summary[tree_name]["process_counts"].update(tree_summary.get("process_counts", {}))
            truth_summary[tree_name]["pid_abs_top"].update(tree_summary.get("pid_abs_top", {}))

    for sample in totals:
        for key, counter in list(totals[sample].items()):
            if isinstance(counter, Counter):
                totals[sample][key] = dict(counter.most_common())
    for tree_name in truth_summary:
        truth_summary[tree_name]["process_counts"] = dict(truth_summary[tree_name]["process_counts"].most_common(20))
        truth_summary[tree_name]["pid_abs_top"] = dict(truth_summary[tree_name]["pid_abs_top"].most_common(30))

    variable_survey: dict[str, Any] = {}
    for key, cfg in VARIABLES.items():
        data_counts = histograms["data"][key]
        mc_counts = histograms["mc"][key]
        variable_survey[key] = survey_variable(key, cfg, data_counts, mc_counts)

    lepton_gate = evaluate_lepton_gate(totals, truth_summary)
    return {
        "created_utc": datetime.now(UTC).replace(microsecond=0).isoformat(),
        "prototype_runtime_estimate": prototype,
        "files": results,
        "totals": totals,
        "truth_summary": truth_summary,
        "lepton_recoverability": lepton_gate,
        "variable_survey": variable_survey,
        "histograms": histograms,
    }


def survey_variable(key: str, cfg: dict[str, Any], data_counts: np.ndarray, mc_counts: np.ndarray) -> dict[str, Any]:
    data_total = float(np.sum(data_counts))
    mc_total = float(np.sum(mc_counts))
    if data_total <= 0 or mc_total <= 0:
        return {"label": cfg["label"], "status": "missing", "reason": "zero data or MC entries"}
    data_norm = data_counts / data_total
    mc_norm = mc_counts / mc_total
    data_err = np.sqrt(data_counts) / data_total
    mc_err = np.sqrt(mc_counts) / mc_total
    variance = data_err * data_err + mc_err * mc_err
    mask = variance > 0
    populated = int(np.count_nonzero(mask))
    if populated <= 1:
        return {"label": cfg["label"], "status": "not_meaningful", "reason": "fewer than two populated bins"}
    chi2 = float(np.sum((data_norm[mask] - mc_norm[mask]) ** 2 / variance[mask]))
    ndf = max(populated - 1, 1)
    chi2_ndf = chi2 / ndf
    if chi2_ndf <= 3.0:
        quality = "acceptable"
    elif chi2_ndf <= 5.0:
        quality = "marginal"
    else:
        quality = "poor"
    return {
        "label": cfg["label"],
        "unit": cfg["unit"],
        "data_entries": data_total,
        "mc_entries": mc_total,
        "populated_bins": populated,
        "chi2": chi2,
        "ndf": ndf,
        "chi2_ndf": chi2_ndf,
        "quality": quality,
    }


def evaluate_lepton_gate(totals: dict[str, Any], truth_summary: dict[str, Any]) -> dict[str, Any]:
    data_seeds = totals["data"]["seed_counts"]
    mc_seeds = totals["mc"]["seed_counts"]
    process_counts = totals["mc"]["process_counts"]
    tgen_process = truth_summary["tgen"]["process_counts"]
    strict_two = int(data_seeds.get("strict_two_charged", 0))
    electron_seed = int(data_seeds.get("electron_pid_seed", 0))
    muon_seed = int(data_seeds.get("muon_pid_seed", 0))
    tau_seed = int(data_seeds.get("tau_topology_seed", 0))
    has_truth_channel_labels = len(process_counts) > 1 or len(tgen_process) > 1
    pass_gate = strict_two > 0 and electron_seed > 0 and muon_seed > 0 and tau_seed > 0 and has_truth_channel_labels
    status = "pass" if pass_gate else "fail"
    reasons: list[str] = []
    if strict_two == 0:
        reasons.append("No data events have nChargedHadrons <= 2, the expected strict two-prong topology for e+e- or mu+mu- candidates.")
    if electron_seed == 0:
        reasons.append("No data events satisfy the low-multiplicity seed with at least two abs(pid)=11 particles.")
    if muon_seed == 0:
        reasons.append("No data events satisfy the low-multiplicity seed with at least two abs(pid)=13 particles.")
    if not has_truth_channel_labels:
        reasons.append("The local MC exposes process and pid branches but no non-trivial channel label separating q qbar, e+e-, mu+mu-, and tau+tau-.")
        reasons.append("The pid branch is not mapped to a validated ALEPH lepton-ID schema in the local files; PID-based e and mu seeds are therefore diagnostic only.")
        if tau_seed > 0:
            reasons.append("Topology-only tau-like seeds exist, but they cannot satisfy the Phase 1 gate without an objective purity or contamination estimate from truth labels or sidebands.")
    if tau_seed == 0:
        reasons.append("No objective tau-pair purity estimate is available; topology-only tau seeds cannot satisfy the Phase 1 gate without channel labels or sideband closure.")
    return {
        "status": status,
        "data_seed_counts": dict(data_seeds),
        "mc_seed_counts": dict(mc_seeds),
        "mc_process_counts": dict(process_counts),
        "tgen_process_counts": dict(tgen_process),
        "has_truth_channel_labels": has_truth_channel_labels,
        "reasons": reasons,
        "strategy_revision_input": status != "pass",
    }


def write_npz(combined: dict[str, Any]) -> None:
    arrays: dict[str, np.ndarray] = {}
    for key, cfg in VARIABLES.items():
        arrays[f"{key}_edges"] = np.asarray(cfg["bins"], dtype=np.float64)
        arrays[f"{key}_data"] = combined["histograms"]["data"][key]
        arrays[f"{key}_mc"] = combined["histograms"]["mc"][key]
    np.savez(OUT / "histograms.npz", **arrays)


def write_json_outputs(combined: dict[str, Any]) -> None:
    histograms = combined.pop("histograms")
    event_summary = {
        key: value
        for key, value in combined.items()
        if key not in {"variable_survey"}
    }
    (OUT / "event_summary.json").write_text(json.dumps(clean_json(event_summary), indent=2, sort_keys=True) + "\n")
    (OUT / "yields.json").write_text(json.dumps(clean_json(combined["totals"]), indent=2, sort_keys=True) + "\n")
    (OUT / "variable_survey.json").write_text(
        json.dumps(clean_json(combined["variable_survey"]), indent=2, sort_keys=True) + "\n"
    )
    combined["histograms"] = histograms


def main() -> None:
    multiprocessing.set_start_method("forkserver", force=True)
    OUT.mkdir(parents=True, exist_ok=True)
    records = discover_records()
    log.info("Found %s usable records with t trees", len(records))
    prototype = prototype_estimate(records)
    max_workers = max(1, min(4, os.cpu_count() or 1, len(records)))
    log.info("Processing event summaries with %s worker processes", max_workers)
    with ProcessPoolExecutor(max_workers=max_workers) as executor:
        results = list(executor.map(process_file, records))
    combined = combine_results(results, prototype)
    write_npz(combined)
    write_json_outputs(combined)
    log.info("Wrote event summary, yields, variable survey, and histogram artifacts")


if __name__ == "__main__":
    main()
