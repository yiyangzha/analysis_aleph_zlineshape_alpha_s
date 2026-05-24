from __future__ import annotations

import json
import logging
import math
import time
from collections import Counter, defaultdict
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import awkward as ak
import hist
import numpy as np
import uproot
from rich.logging import RichHandler
from scipy import stats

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
PHASE4A_RESULTS = ROOT / "phase4_inference" / "4a_expected" / "outputs" / "results"

TAU_BINS = np.array([0.0, 0.02, 0.04, 0.06, 0.08, 0.10, 0.12, 0.16, 0.20, 0.30, 0.50])
TAIL_BIN_LABELS = ("0.16-0.20", "0.20-0.30")
BRANCHES = (
    "Thrust",
    "ThrustCorr",
    "ThrustCorrInverse",
    "ThrustWithMissP",
    "Thrust_charged",
    "Thrust_neutral",
    "nChargedHadrons_GT0p4Thrust",
)
COMPONENT_FLAGS_EXCLUDING_NEU_NCH = (
    "passesNTupleAfterCut",
    "passesTotalChgEnergyMin",
    "passesNTrkMin",
    "passesSTheta",
    "passesMissP",
    "passesISR",
    "passesWW",
)
COMPONENT_FLAGS_INCLUDING_NEU_NCH = (*COMPONENT_FLAGS_EXCLUDING_NEU_NCH, "passesNeuNch")
FLAG_BRANCHES = ("passesAll", *COMPONENT_FLAGS_INCLUDING_NEU_NCH)
SELECTIONS = (
    "archive_passes_all",
    "components_excluding_neu_nch",
    "components_including_neu_nch",
    "explicit_loose",
    "explicit_tight",
)
PARTITIONS = (
    "all_scan",
    "peak",
    "1994_near_peak",
    "near_peak_side",
    "low_scan",
    "high_scan",
    "off_peak_sideband",
)
CORE_VARIABLES = ("Energy", "Thrust", "nParticle", "nChargedHadrons")
INPUT_VARIABLES = {
    "n_particle": {
        "branch": "nParticle",
        "label": "Particle multiplicity",
        "unit": "",
        "edges": np.arange(-0.5, 90.5, 1.0),
    },
    "n_charged": {
        "branch": "nChargedHadrons",
        "label": "Charged hadron multiplicity",
        "unit": "",
        "edges": np.arange(-0.5, 70.5, 1.0),
    },
    "visible_p": {
        "branch": "pmag",
        "label": "Scalar visible momentum",
        "unit": "GeV",
        "edges": np.linspace(0.0, 220.0, 89),
    },
    "miss_p": {
        "branch": "missP",
        "label": "Missing momentum",
        "unit": "GeV",
        "edges": np.linspace(0.0, 90.0, 91),
    },
    "miss_pt": {
        "branch": "missPt",
        "label": "Missing transverse momentum",
        "unit": "GeV",
        "edges": np.linspace(0.0, 90.0, 91),
    },
    "sphericity": {
        "branch": "Sphericity",
        "label": "Sphericity",
        "unit": "",
        "edges": np.linspace(0.0, 1.0, 51),
    },
    "aplanarity": {
        "branch": "Aplanarity",
        "label": "Aplanarity",
        "unit": "",
        "edges": np.linspace(0.0, 0.5, 51),
    },
}
THRUST_VARIABLES = {
    branch: {
        "branch": branch,
        "label": branch,
        "unit": "",
        "edges": np.linspace(0.5, 1.0, 51),
    }
    for branch in BRANCHES
}
EVENT_SHAPE_VARIABLES = {**THRUST_VARIABLES, **INPUT_VARIABLES}
RECOMPUTE_DATA_PER_SCAN_GROUP = 25
RECOMPUTE_MC_PER_FILE = 50
RECOMPUTE_MC_FILES = {
    "LEP1MC1994_recons_aftercut-001.root",
    "LEP1MC1994_recons_aftercut-010.root",
    "LEP1MC1994_recons_aftercut-020.root",
    "LEP1MC1994_recons_aftercut-030.root",
    "LEP1MC1994_recons_aftercut-040.root",
}
THRUST_MAX_START_AXES = 12


def created_utc() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat()


def clean_json(value: Any) -> Any:
    if isinstance(value, dict):
        return {str(k): clean_json(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [clean_json(item) for item in value]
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


def write_json(path: Path, payload: dict[str, Any]) -> None:
    path.write_text(json.dumps(clean_json(payload), indent=2, sort_keys=True) + "\n")
    log.info("Wrote %s", path)


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text())


def discover_records() -> list[dict[str, Any]]:
    inventory = read_json(PHASE2_OUT / "sample_inventory.json")
    records = [
        record
        for record in inventory["files"]
        if record.get("root_status") == "ok" and "t" in record.get("trees", {})
    ]
    return sorted(records, key=lambda item: (item["sample_type"], item["name"]))


def scalar_array(batch: ak.Array, name: str, default: float = np.nan) -> np.ndarray:
    if name not in batch.fields:
        return np.full(len(batch), default, dtype=np.float64)
    return np.asarray(ak.to_numpy(batch[name]), dtype=np.float64)


def bool_array(batch: ak.Array, name: str, default: bool = False) -> np.ndarray:
    if name not in batch.fields:
        return np.full(len(batch), default, dtype=bool)
    return np.asarray(ak.to_numpy(batch[name]), dtype=bool)


def visible_momentum(batch: ak.Array) -> np.ndarray:
    if "pmag" not in batch.fields:
        return np.full(len(batch), np.nan, dtype=np.float64)
    return np.asarray(ak.to_numpy(ak.sum(batch["pmag"], axis=1)), dtype=np.float64)


def scan_group(energy: float) -> str:
    if not math.isfinite(energy):
        return "missing_energy"
    if energy < 90.3:
        return "low_scan"
    if energy > 92.1:
        return "high_scan"
    if 91.10 <= energy <= 91.30:
        return "peak"
    return "near_peak_side"


def scan_groups_array(energy: np.ndarray) -> np.ndarray:
    return np.array([scan_group(float(value)) for value in energy], dtype=object)


def partition_masks(years: np.ndarray, groups: np.ndarray) -> dict[str, np.ndarray]:
    return {
        "all_scan": np.ones(len(years), dtype=bool),
        "peak": groups == "peak",
        "1994_near_peak": (groups == "peak") & (years == 1994),
        "near_peak_side": groups == "near_peak_side",
        "low_scan": groups == "low_scan",
        "high_scan": groups == "high_scan",
        "off_peak_sideband": np.isin(groups, ("low_scan", "near_peak_side", "high_scan")),
    }


def finite_core_mask(batch: ak.Array) -> np.ndarray:
    if len(batch) == 0:
        return np.array([], dtype=bool)
    mask = np.ones(len(batch), dtype=bool)
    for branch in CORE_VARIABLES:
        if branch in batch.fields:
            mask &= np.isfinite(scalar_array(batch, branch))
    return mask


def load_thresholds() -> dict[str, Any]:
    cutflows = read_json(OUT / "hadronic_cutflows.json")
    return cutflows["thresholds"]


def explicit_conditions(batch: ak.Array, thresholds: dict[str, Any], level: str) -> dict[str, np.ndarray]:
    config = thresholds[level]
    n_charged = scalar_array(batch, "nChargedHadrons")
    miss_p = scalar_array(batch, "missP")
    miss_pt = scalar_array(batch, "missPt")
    visible_p = visible_momentum(batch)
    finite = (
        np.isfinite(n_charged)
        & np.isfinite(scalar_array(batch, "nParticle"))
        & np.isfinite(visible_p)
        & np.isfinite(miss_p)
        & np.isfinite(miss_pt)
    )
    return {
        "finite_core": finite,
        "n_charged": n_charged >= float(config["n_charged_min"]),
        "visible_p": visible_p >= float(config["visible_p_min"]),
        "miss_p": miss_p <= float(config["miss_p_max"]),
        "miss_pt": miss_pt <= float(config["miss_pt_max"]),
    }


def selection_masks(batch: ak.Array, thresholds: dict[str, Any]) -> dict[str, np.ndarray]:
    finite_core = finite_core_mask(batch)
    component_excluding = np.logical_and.reduce(
        [bool_array(batch, branch) for branch in COMPONENT_FLAGS_EXCLUDING_NEU_NCH]
    )
    component_including = np.logical_and.reduce(
        [bool_array(batch, branch) for branch in COMPONENT_FLAGS_INCLUDING_NEU_NCH]
    )
    loose = explicit_conditions(batch, thresholds, "loose")
    tight = explicit_conditions(batch, thresholds, "tight")
    return {
        "archive_passes_all": bool_array(batch, "passesAll") & finite_core,
        "components_excluding_neu_nch": component_excluding & finite_core,
        "components_including_neu_nch": component_including & finite_core,
        "explicit_loose": np.logical_and.reduce(list(loose.values())),
        "explicit_tight": np.logical_and.reduce(list(tight.values())),
    }


def hist_counts(values: np.ndarray, edges: np.ndarray, mask: np.ndarray) -> np.ndarray:
    axis = hist.axis.Variable(edges, underflow=False, overflow=False)
    histogram = hist.Hist(axis, storage=hist.storage.Double())
    selected = np.asarray(values[mask], dtype=np.float64)
    selected = selected[np.isfinite(selected)]
    if selected.size:
        histogram.fill(selected)
    return np.asarray(histogram.values(), dtype=np.float64)


def empty_tau_counts() -> np.ndarray:
    return np.zeros(len(TAU_BINS) - 1, dtype=np.float64)


def empty_variable_counts(variable: str) -> np.ndarray:
    return np.zeros(len(EVENT_SHAPE_VARIABLES[variable]["edges"]) - 1, dtype=np.float64)


def increment_array(counter: dict[Any, np.ndarray], key: Any, values: np.ndarray) -> None:
    if key not in counter:
        counter[key] = np.zeros_like(values, dtype=np.float64)
    counter[key] += values


def tau_counts_from_branch(batch: ak.Array, branch: str, mask: np.ndarray) -> np.ndarray:
    values = scalar_array(batch, branch)
    finite = mask & np.isfinite(values)
    tau = 1.0 - values
    return hist_counts(tau, TAU_BINS, finite)


def variable_values(batch: ak.Array, variable: str) -> np.ndarray:
    config = EVENT_SHAPE_VARIABLES[variable]
    if variable == "visible_p":
        return visible_momentum(batch)
    return scalar_array(batch, config["branch"])


def branch_stat_update(stat: dict[str, Any], values: np.ndarray, mask: np.ndarray) -> None:
    selected = values[mask & np.isfinite(values)]
    stat["selected_entries"] += int(selected.size)
    if selected.size == 0:
        return
    stat["in_unit_interval"] += int(np.count_nonzero((selected >= 0.0) & (selected <= 1.0)))
    stat["in_thrust_display_range"] += int(np.count_nonzero((selected >= 0.5) & (selected <= 1.0)))
    stat["min"] = min(float(np.min(selected)), stat["min"]) if stat["min"] is not None else float(np.min(selected))
    stat["max"] = max(float(np.max(selected)), stat["max"]) if stat["max"] is not None else float(np.max(selected))
    stat["sum"] += float(np.sum(selected))
    stat["sum2"] += float(np.sum(selected * selected))


def make_branch_stat() -> dict[str, Any]:
    return {
        "selected_entries": 0,
        "in_unit_interval": 0,
        "in_thrust_display_range": 0,
        "min": None,
        "max": None,
        "sum": 0.0,
        "sum2": 0.0,
    }


def finalize_branch_stat(stat: dict[str, Any]) -> dict[str, Any]:
    entries = int(stat["selected_entries"])
    mean = stat["sum"] / entries if entries else None
    variance = stat["sum2"] / entries - mean * mean if entries and mean is not None else None
    rms = math.sqrt(max(variance, 0.0)) if variance is not None else None
    return {
        "selected_entries": entries,
        "min": stat["min"],
        "max": stat["max"],
        "mean": mean,
        "rms": rms,
        "fraction_in_unit_interval": stat["in_unit_interval"] / entries if entries else None,
        "fraction_in_thrust_display_range": stat["in_thrust_display_range"] / entries if entries else None,
        "candidate_thrust_scale": bool(entries and stat["in_unit_interval"] / entries > 0.99),
    }


def comparison_stats(data_counts: np.ndarray, mc_counts: np.ndarray) -> dict[str, Any]:
    data_total = float(np.sum(data_counts))
    mc_total = float(np.sum(mc_counts))
    if data_total <= 0.0 or mc_total <= 0.0:
        return {
            "status": "missing_counts",
            "data_entries_in_bins": data_total,
            "mc_entries_in_bins": mc_total,
        }
    data_norm = data_counts / data_total
    mc_norm = mc_counts / mc_total
    data_err = np.sqrt(data_counts) / data_total
    mc_err = np.sqrt(mc_counts) / mc_total
    variance = data_err * data_err + mc_err * mc_err
    mask = variance > 0.0
    populated = int(np.count_nonzero(mask))
    if populated <= 1:
        return {
            "status": "insufficient_populated_bins",
            "data_entries_in_bins": data_total,
            "mc_entries_in_bins": mc_total,
            "populated_bins": populated,
        }
    diff = data_norm - mc_norm
    pulls = np.full_like(diff, np.nan, dtype=np.float64)
    pulls[mask] = diff[mask] / np.sqrt(variance[mask])
    chi2 = float(np.sum(diff[mask] * diff[mask] / variance[mask]))
    ndf = max(populated - 1, 1)
    ratio = np.full_like(data_norm, np.nan, dtype=np.float64)
    ratio_err = np.full_like(data_norm, np.nan, dtype=np.float64)
    ratio_mask = (data_norm > 0.0) & (mc_norm > 0.0)
    ratio[ratio_mask] = data_norm[ratio_mask] / mc_norm[ratio_mask]
    ratio_err[ratio_mask] = ratio[ratio_mask] * np.sqrt(
        (data_err[ratio_mask] / data_norm[ratio_mask]) ** 2
        + (mc_err[ratio_mask] / mc_norm[ratio_mask]) ** 2
    )
    tail = {
        label: float(ratio[index]) if np.isfinite(ratio[index]) else None
        for label, index in zip(TAIL_BIN_LABELS, (7, 8), strict=True)
    }
    max_abs_pull = float(np.nanmax(np.abs(pulls[mask]))) if np.any(mask) else None
    status = "pass_predeclared_detector_gate"
    if chi2 / ndf > 3.0 or (max_abs_pull is not None and max_abs_pull > 5.0):
        status = "fail_chi2_alarm"
    elif stats.chi2.sf(chi2, ndf) < 0.05:
        status = "fail_p_value_alarm"
    return {
        "status": status,
        "data_entries_in_bins": data_total,
        "mc_entries_in_bins": mc_total,
        "data_normalized": data_norm.tolist(),
        "mc_normalized": mc_norm.tolist(),
        "data_mc_ratio": ratio.tolist(),
        "data_mc_ratio_uncertainty": ratio_err.tolist(),
        "pulls": pulls.tolist(),
        "chi2": chi2,
        "ndf": ndf,
        "chi2_ndf": chi2 / ndf,
        "p_value": float(stats.chi2.sf(chi2, ndf)),
        "max_abs_pull": max_abs_pull,
        "tail_0p16_0p30_ratios": tail,
        "predeclared_gate": "fail if chi2/ndf > 3, p < 0.05, or any single pull > 5",
    }


def quality_from_chi2(chi2_ndf: float | None) -> tuple[str, str]:
    if chi2_ndf is None:
        return "missing", "not usable"
    if chi2_ndf <= 3.0:
        return "acceptable detector-level modelling", "allowed as validation input"
    if chi2_ndf <= 5.0:
        return "marginal detector-level modelling", "diagnostic only unless restricted support is justified"
    return "poor detector-level modelling", "reject as precision support input"


def thrust_value(momentum: np.ndarray) -> float:
    norms = np.linalg.norm(momentum, axis=1)
    valid = np.isfinite(norms) & (norms > 0.0)
    vectors = momentum[valid]
    norms = norms[valid]
    denominator = float(np.sum(norms))
    if vectors.size == 0 or denominator <= 0.0:
        return math.nan

    order = np.argsort(norms)[::-1]
    starts = [vectors[index] / norms[index] for index in order[:THRUST_MAX_START_AXES]]
    starts.extend(
        [
            np.array([1.0, 0.0, 0.0]),
            np.array([0.0, 1.0, 0.0]),
            np.array([0.0, 0.0, 1.0]),
        ]
    )
    best = 0.0
    for start in starts:
        axis = start.astype(np.float64)
        axis_norm = np.linalg.norm(axis)
        if axis_norm <= 0.0:
            continue
        axis /= axis_norm
        previous_value = -1.0
        for _ in range(50):
            projections = vectors @ axis
            signed_sum = np.sum(vectors * np.where(projections >= 0.0, 1.0, -1.0)[:, None], axis=0)
            signed_norm = np.linalg.norm(signed_sum)
            if signed_norm <= 0.0:
                break
            axis = signed_sum / signed_norm
            value = float(np.sum(np.abs(vectors @ axis)) / denominator)
            if abs(value - previous_value) < 1.0e-12:
                break
            previous_value = value
        best = max(best, previous_value)
    return best


def evenly_spaced_indices(indices: np.ndarray, limit: int) -> np.ndarray:
    if indices.size <= limit:
        return indices
    positions = np.linspace(0, indices.size - 1, limit, dtype=np.int64)
    return indices[positions]


def recompute_thrust_stratified(records: list[dict[str, Any]]) -> dict[str, Any]:
    rows = []
    start_time = time.perf_counter()
    for record in records:
        if record["sample_type"] == "mc" and record["name"] not in RECOMPUTE_MC_FILES:
            continue
        with uproot.open(record["path"]) as root_file:
            tree = root_file["t"]
            scalar = tree.arrays(["Energy", "year", "passesAll", "Thrust"], library="ak")
            energy = scalar_array(scalar, "Energy")
            years = scalar_array(scalar, "year").astype(np.int64)
            selected = bool_array(scalar, "passesAll") & np.isfinite(scalar_array(scalar, "Thrust"))
            groups = scan_groups_array(energy)
            chosen: list[int] = []
            if record["sample_type"] == "data":
                for group in sorted(set(groups.tolist())):
                    group_indices = np.flatnonzero(selected & (groups == group))
                    chosen.extend(evenly_spaced_indices(group_indices, RECOMPUTE_DATA_PER_SCAN_GROUP).tolist())
            else:
                group_indices = np.flatnonzero(selected)
                chosen.extend(evenly_spaced_indices(group_indices, RECOMPUTE_MC_PER_FILE).tolist())
            diffs_by_group: dict[str, list[float]] = defaultdict(list)
            for index in sorted(set(chosen)):
                batch = tree.arrays(["px", "py", "pz", "Thrust"], entry_start=index, entry_stop=index + 1, library="ak")
                px = np.asarray(ak.to_numpy(batch["px"][0]), dtype=np.float64)
                py = np.asarray(ak.to_numpy(batch["py"][0]), dtype=np.float64)
                pz = np.asarray(ak.to_numpy(batch["pz"][0]), dtype=np.float64)
                momentum = np.column_stack([px, py, pz])
                recomputed = thrust_value(momentum)
                archive = float(scalar_array(batch, "Thrust")[0])
                if math.isfinite(recomputed) and math.isfinite(archive):
                    diffs_by_group[str(groups[index])].append(recomputed - archive)
            for group, diffs in sorted(diffs_by_group.items()):
                diff_array = np.asarray(diffs, dtype=np.float64)
                rows.append(
                    {
                        "sample_type": record["sample_type"],
                        "file": record["name"],
                        "year": int(np.median(years)) if years.size else None,
                        "local_scan_group": group,
                        "entries_compared": int(diff_array.size),
                        "median_abs_delta": float(np.median(np.abs(diff_array))) if diff_array.size else None,
                        "rms_delta": float(np.sqrt(np.mean(diff_array * diff_array))) if diff_array.size else None,
                        "max_abs_delta": float(np.max(np.abs(diff_array))) if diff_array.size else None,
                        "fraction_abs_delta_lt_1e_minus_3": float(np.mean(np.abs(diff_array) < 1.0e-3))
                        if diff_array.size
                        else None,
                    }
                )
    return {
        "scope": "stratified detector-level thrust recomputation by data file/scan group and representative MC files",
        "algorithm": "iterative multi-start maximization of sum |p dot n| / sum |p| using reconstructed px/py/pz",
        "data_events_per_file_scan_group_target": RECOMPUTE_DATA_PER_SCAN_GROUP,
        "mc_events_per_representative_file_target": RECOMPUTE_MC_PER_FILE,
        "representative_mc_files": sorted(RECOMPUTE_MC_FILES),
        "elapsed_seconds": time.perf_counter() - start_time,
        "rows": rows,
        "status": "pass_mechanical_recompute"
        if rows and all((row["median_abs_delta"] or 1.0) < 1.0e-3 for row in rows)
        else "investigate_mechanical_recompute",
    }


def build_d19_status(detector_tau: dict[str, Any], event_shape: dict[str, Any]) -> dict[str, Any]:
    nominal_peak = detector_tau["comparisons"]["archive_passes_all"]["Thrust"]["peak"]
    nominal_1994 = detector_tau["comparisons"]["archive_passes_all"]["Thrust"]["1994_near_peak"]
    variable_rows = event_shape["partitions"]["peak"]["variables"]
    poor_inputs = [
        name
        for name, item in variable_rows.items()
        if item.get("quality") == "poor detector-level modelling"
        and name in {"n_particle", "n_charged", "visible_p", "miss_p", "aplanarity", "sphericity"}
    ]
    nominal_passes = (
        nominal_peak.get("status") == "pass_predeclared_detector_gate"
        and nominal_1994.get("status") == "pass_predeclared_detector_gate"
    )
    if nominal_passes and not poor_inputs:
        status = "supported_for_phase4a"
        rationale = (
            "Nominal stored `passesAll` detector-level `Thrust` passes the predeclared peak and "
            "1994 near-peak detector gates, and selected support inputs do not show poor modelling."
        )
    elif nominal_1994.get("status") == "pass_predeclared_detector_gate" and nominal_peak.get("status") != "pass_predeclared_detector_gate":
        status = "supported_only_with_restricted_conditions"
        rationale = (
            "The response-matched 1994 near-peak subset passes while the full peak partition fails; "
            "any support would have to be restricted to the predeclared 1994 near-peak condition and "
            "reviewed before Phase 4a is rebuilt."
        )
    else:
        status = "unsupported_downscope_required"
        rationale = (
            "The nominal stored `passesAll` detector-level `Thrust` comparison fails the predeclared "
            "peak and/or response-matched 1994 near-peak detector gate. Alternative branches or "
            "selection intersections are not promoted without archive semantic documentation because "
            "that would tune the analysis to the 10 percent validation failure."
        )
    return {
        "created_utc": created_utc(),
        "d19_status": status,
        "rationale": rationale,
        "support_determination_policy": {
            "supported_for_phase4a": (
                "Requires nominal `t/Thrust` with stored `passesAll` to pass peak and 1994_near_peak "
                "detector-level gates and no poor modelling in selected support inputs."
            ),
            "supported_only_with_restricted_conditions": (
                "Allowed only for a predeclared restriction traceable to archive semantics, MC-only "
                "closure/response evidence, or Phase 3 detector-level diagnostics before any revised "
                "Phase 4b p-value is examined."
            ),
            "unsupported_downscope_required": (
                "Required when the local archive cannot validate selected detector-level thrust under "
                "the nominal branch/selection contract without choosing alternatives based on the "
                "10 percent validation residual."
            ),
        },
        "nominal_peak_status": nominal_peak,
        "nominal_1994_near_peak_status": nominal_1994,
        "poor_peak_support_inputs": poor_inputs,
        "no_tuning_guard": (
            "The Phase 4b 10 percent data are used only to diagnose the failure origin. They are not "
            "used to tune Phase 3 selection, branch choice, binning, correction factors, covariance "
            "sizes, systematic magnitudes, fit ranges, or method choice."
        ),
        "phase4_status": "blocked_pending_separate_downstream_scope_and_review",
    }


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    records = discover_records()
    thresholds = load_thresholds()
    log.info("Running Phase 3 regression diagnostics for %s records", len(records))

    tau_histograms: dict[str, dict[str, dict[str, dict[str, np.ndarray]]]] = {
        "data": {
            selection: {branch: {partition: empty_tau_counts() for partition in PARTITIONS} for branch in BRANCHES}
            for selection in SELECTIONS
        },
        "mc": {selection: {branch: {"mc_reference": empty_tau_counts()} for branch in BRANCHES} for selection in SELECTIONS},
    }
    variable_histograms: dict[str, dict[str, dict[str, np.ndarray]]] = {
        "data": {partition: {variable: empty_variable_counts(variable) for variable in EVENT_SHAPE_VARIABLES} for partition in PARTITIONS},
        "mc": {"mc_reference": {variable: empty_variable_counts(variable) for variable in EVENT_SHAPE_VARIABLES}},
    }
    branch_stats = {
        sample: {branch: make_branch_stat() for branch in BRANCHES}
        for sample in ("data", "mc")
    }
    selection_counts = {
        sample: {selection: 0 for selection in SELECTIONS}
        for sample in ("data", "mc")
    }
    total_entries = Counter()
    flag_combo_counts: dict[str, Counter[str]] = {"data": Counter(), "mc": Counter()}
    composition_counts: dict[Any, np.ndarray] = {}
    file_selected = Counter()
    file_total = Counter()
    year_selected = Counter()
    year_total = Counter()
    group_selected = Counter()
    group_total = Counter()
    exact_energy_selected = Counter()
    exact_energy_total = Counter()

    read_branches = sorted(
        set(
            [
                "Energy",
                "year",
                "pmag",
                "nParticle",
                "nChargedHadrons",
                "missP",
                "missPt",
                "Sphericity",
                "Aplanarity",
                *BRANCHES,
                *FLAG_BRANCHES,
            ]
        )
    )

    for record in records:
        sample = record["sample_type"]
        with uproot.open(record["path"]) as root_file:
            tree = root_file["t"]
            branches = [branch for branch in read_branches if branch in tree.keys()]
            for batch in tree.iterate(branches, step_size="100 MB", library="ak"):
                total_entries[sample] += len(batch)
                energy = np.round(scalar_array(batch, "Energy"), 6)
                years = scalar_array(batch, "year").astype(np.int64)
                groups = scan_groups_array(energy)
                partitions = partition_masks(years, groups)
                masks = selection_masks(batch, thresholds)
                archive = masks["archive_passes_all"]
                component_excluding = masks["components_excluding_neu_nch"]
                component_including = masks["components_including_neu_nch"]
                passes_neu_nch = bool_array(batch, "passesNeuNch")
                passes_all = bool_array(batch, "passesAll")
                combo_code = (
                    passes_all.astype(np.int8)
                    + 2 * component_excluding.astype(np.int8)
                    + 4 * component_including.astype(np.int8)
                    + 8 * passes_neu_nch.astype(np.int8)
                )
                unique_combo, combo_counts = np.unique(combo_code, return_counts=True)
                for code, count in zip(unique_combo, combo_counts, strict=True):
                    flag_combo_counts[sample][str(int(code))] += int(count)
                for selection, mask in masks.items():
                    selection_counts[sample][selection] += int(np.count_nonzero(mask))
                    for branch in BRANCHES:
                        if branch in batch.fields:
                            counts = tau_counts_from_branch(batch, branch, mask)
                            if sample == "data":
                                for partition, partition_mask in partitions.items():
                                    tau_histograms[sample][selection][branch][partition] += tau_counts_from_branch(
                                        batch,
                                        branch,
                                        mask & partition_mask,
                                    )
                            else:
                                tau_histograms[sample][selection][branch]["mc_reference"] += counts
                for branch in BRANCHES:
                    if branch in batch.fields:
                        branch_stat_update(branch_stats[sample][branch], scalar_array(batch, branch), archive)
                if sample == "data":
                    for partition, partition_mask in partitions.items():
                        selected_partition = archive & partition_mask
                        for variable in EVENT_SHAPE_VARIABLES:
                            if EVENT_SHAPE_VARIABLES[variable]["branch"] in batch.fields:
                                values = variable_values(batch, variable)
                                variable_histograms["data"][partition][variable] += hist_counts(
                                    values,
                                    EVENT_SHAPE_VARIABLES[variable]["edges"],
                                    selected_partition & np.isfinite(values),
                                )
                    selected = archive
                    for file_name, year, group, energy_value in zip(
                        np.repeat(record["name"], len(batch)),
                        years,
                        groups,
                        energy,
                        strict=True,
                    ):
                        file_total[(file_name, int(year))] += 1
                        year_total[int(year)] += 1
                        group_total[str(group)] += 1
                        exact_energy_total[(file_name, int(year), float(energy_value), str(group))] += 1
                    selected_indices = np.flatnonzero(selected)
                    for partition, partition_mask in partitions.items():
                        increment_array(
                            composition_counts,
                            ("partition", partition),
                            tau_counts_from_branch(batch, "Thrust", selected & partition_mask),
                        )
                    for index in selected_indices:
                        file_name = record["name"]
                        year = int(years[index])
                        group = str(groups[index])
                        energy_value = float(energy[index])
                        file_selected[(file_name, year)] += 1
                        year_selected[year] += 1
                        group_selected[group] += 1
                        exact_energy_selected[(file_name, year, energy_value, group)] += 1
                    for key in set(zip(np.repeat(record["name"], len(batch)), years, groups, strict=True)):
                        file_name, year, group = key
                        group_mask = (years == int(year)) & (groups == group)
                        increment_array(
                            composition_counts,
                            ("file", file_name, int(year), str(group)),
                            tau_counts_from_branch(batch, "Thrust", selected & group_mask),
                        )
                    for year in np.unique(years):
                        year_mask = years == int(year)
                        increment_array(
                            composition_counts,
                            ("year", int(year)),
                            tau_counts_from_branch(batch, "Thrust", selected & year_mask),
                        )
                    for group in sorted(set(groups.tolist())):
                        group_mask = groups == group
                        increment_array(
                            composition_counts,
                            ("scan_group", str(group)),
                            tau_counts_from_branch(batch, "Thrust", selected & group_mask),
                        )
                    for energy_value in sorted(set(energy.tolist())):
                        energy_mask = energy == energy_value
                        year_values = sorted(set(years[energy_mask].tolist()))
                        for year in year_values:
                            exact_mask = energy_mask & (years == int(year))
                            group_values = sorted(set(groups[exact_mask].tolist()))
                            for group in group_values:
                                key = (record["name"], int(year), float(energy_value), str(group))
                                increment_array(
                                    composition_counts,
                                    ("exact_energy", *key),
                                    tau_counts_from_branch(batch, "Thrust", selected & exact_mask & (groups == group)),
                                )
                else:
                    for variable in EVENT_SHAPE_VARIABLES:
                        if EVENT_SHAPE_VARIABLES[variable]["branch"] in batch.fields:
                            values = variable_values(batch, variable)
                            variable_histograms["mc"]["mc_reference"][variable] += hist_counts(
                                values,
                                EVENT_SHAPE_VARIABLES[variable]["edges"],
                                archive & np.isfinite(values),
                            )

    log.info("Finished event loop; building regression outputs")
    branch_semantics = {
        "created_utc": created_utc(),
        "scope": "Phase 3 regression audit of detector-level thrust branch semantics after Phase 4a cascade",
        "observable": "tau = 1 - detector-level thrust branch",
        "branches_audited": list(BRANCHES),
        "branch_stats_after_archive_passes_all": {
            sample: {branch: finalize_branch_stat(stat) for branch, stat in stats_by_branch.items()}
            for sample, stats_by_branch in branch_stats.items()
        },
        "stratified_recompute": recompute_thrust_stratified(records),
        "truth_branch_caution": (
            "`tgen` and `tgenBefore` truth semantics remain separate from detector-level branch mechanics; "
            "this regression does not promote `tgenBefore` to nominal based on Phase 4b data."
        ),
        "no_tuning_guard": (
            "The Phase 4b 10 percent data are diagnostic origin evidence only and are not used to choose a branch."
        ),
    }

    selection_flags = {
        "created_utc": created_utc(),
        "scope": "Relationship of stored `passesAll` to component flags and explicit diagnostic selections",
        "component_flags_excluding_passesNeuNch": list(COMPONENT_FLAGS_EXCLUDING_NEU_NCH),
        "component_flags_including_passesNeuNch": list(COMPONENT_FLAGS_INCLUDING_NEU_NCH),
        "selection_definitions": {
            "archive_passes_all": "stored `passesAll` plus finite Energy/Thrust/nParticle/nChargedHadrons",
            "components_excluding_neu_nch": "intersection of component flags excluding passesNeuNch plus finite core",
            "components_including_neu_nch": "intersection of component flags including passesNeuNch plus finite core",
            "explicit_loose": "existing explicit loose diagnostic selection from Phase 3 quantiles",
            "explicit_tight": "existing explicit tight diagnostic selection from Phase 3 quantiles",
        },
        "total_entries": dict(total_entries),
        "selected_counts": selection_counts,
        "flag_combo_encoding": {
            "bit_0": "passesAll",
            "bit_1": "component intersection excluding passesNeuNch",
            "bit_2": "component intersection including passesNeuNch",
            "bit_3": "passesNeuNch",
        },
        "flag_combo_counts": {sample: dict(counter) for sample, counter in flag_combo_counts.items()},
        "no_tuning_guard": "Component-flag rows are diagnostic semantics checks, not selection tuning from Phase 4b.",
    }

    comparisons: dict[str, dict[str, dict[str, Any]]] = {}
    for selection in SELECTIONS:
        comparisons[selection] = {}
        for branch in BRANCHES:
            comparisons[selection][branch] = {}
            mc_counts = tau_histograms["mc"][selection][branch]["mc_reference"]
            for partition in PARTITIONS:
                comparisons[selection][branch][partition] = comparison_stats(
                    tau_histograms["data"][selection][branch][partition],
                    mc_counts,
                )
    detector_tau = {
        "created_utc": created_utc(),
        "scope": "Detector-level data/MC tau-bin ratios before Phase 4a correction",
        "tau_bins": TAU_BINS.tolist(),
        "binning_source": "Phase 4a/4b D19 tau bins, frozen before this regression",
        "mc_reference": "all local 1994 near-peak detector-level MC at Energy = 91.199997 GeV",
        "comparisons": comparisons,
        "phase4b_10_percent_origin_context": read_json(PHASE4A_RESULTS / "thrust_regression_audit_from_4b.json"),
        "used_for_tuning": False,
        "no_tuning_guard": (
            "The Phase 4b 10 percent detector ratios are included only as origin context. "
            "They do not select the branch, selection, binning, correction, covariance, systematic, fit range, or method."
        ),
    }

    mc_nominal = tau_histograms["mc"]["archive_passes_all"]["Thrust"]["mc_reference"]

    def composition_row(kind: str, key: tuple[Any, ...], counts: np.ndarray, total: int, selected_count: int) -> dict[str, Any]:
        stats_payload = comparison_stats(counts, mc_nominal)
        row = {
            "kind": kind,
            "total_count": int(total),
            "selected_count": int(selected_count),
            "selected_tau_entries_in_bins": int(np.sum(counts)),
            "tau_counts": counts.tolist(),
            "comparison_to_mc_reference": stats_payload,
        }
        if kind == "file":
            _, file_name, year, group = key
            row.update({"file": file_name, "year": int(year), "local_scan_group": group})
        elif kind == "year":
            _, year = key
            row.update({"year": int(year)})
        elif kind == "scan_group":
            _, group = key
            row.update({"local_scan_group": group})
        elif kind == "exact_energy":
            _, file_name, year, energy_value, group = key
            row.update(
                {
                    "file": file_name,
                    "year": int(year),
                    "local_energy_gev": float(energy_value),
                    "local_scan_group": group,
                }
            )
        elif kind == "partition":
            _, partition = key
            row.update({"partition": partition})
        return row

    file_rows = [
        composition_row("file", key, counts, file_total[(key[1], key[2])], file_selected[(key[1], key[2])])
        for key, counts in sorted(composition_counts.items(), key=lambda item: str(item[0]))
        if key[0] == "file"
    ]
    year_rows = [
        composition_row("year", key, counts, year_total[key[1]], year_selected[key[1]])
        for key, counts in sorted(composition_counts.items(), key=lambda item: str(item[0]))
        if key[0] == "year"
    ]
    scan_group_rows = [
        composition_row("scan_group", key, counts, group_total[key[1]], group_selected[key[1]])
        for key, counts in sorted(composition_counts.items(), key=lambda item: str(item[0]))
        if key[0] == "scan_group"
    ]
    partition_rows = [
        composition_row("partition", key, counts, int(np.sum(counts)), int(np.sum(counts)))
        for key, counts in sorted(composition_counts.items(), key=lambda item: str(item[0]))
        if key[0] == "partition"
    ]
    exact_energy_rows = [
        composition_row("exact_energy", key, counts, exact_energy_total[key[1:]], exact_energy_selected[key[1:]])
        for key, counts in sorted(composition_counts.items(), key=lambda item: str(item[0]))
        if key[0] == "exact_energy"
    ]
    composition = {
        "created_utc": created_utc(),
        "scope": "Year/file/local-energy detector-level thrust composition for stored `passesAll`",
        "tau_bins": TAU_BINS.tolist(),
        "mc_reference": "stored `passesAll` local MC `t/Thrust`",
        "file_rows": file_rows,
        "year_rows": year_rows,
        "scan_group_rows": scan_group_rows,
        "partition_rows": partition_rows,
        "exact_energy_rows": exact_energy_rows,
        "local_mc_limitation": "Local detector-level MC is single-energy 1994 near-peak only.",
    }

    event_partitions: dict[str, Any] = {}
    for partition in ("all_scan", "peak", "1994_near_peak"):
        event_partitions[partition] = {"variables": {}}
        for variable, config in EVENT_SHAPE_VARIABLES.items():
            stats_payload = comparison_stats(
                variable_histograms["data"][partition][variable],
                variable_histograms["mc"]["mc_reference"][variable],
            )
            chi2_ndf = stats_payload.get("chi2_ndf") if isinstance(stats_payload.get("chi2_ndf"), float) else None
            quality, decision = quality_from_chi2(chi2_ndf)
            event_partitions[partition]["variables"][variable] = {
                "label": config["label"],
                "unit": config["unit"],
                "comparison": stats_payload,
                "quality": quality,
                "decision": decision,
                "support_implication": (
                    "Blocks unrestricted D19 support if this variable is part of the nominal thrust selection or "
                    "observable support and remains poor without a documented restriction."
                )
                if quality == "poor detector-level modelling"
                else "Does not independently block D19 support at Phase 3 detector-level gate.",
            }
    event_shape = {
        "created_utc": created_utc(),
        "scope": "Selected event-shape and selection-input data/MC diagnostics after stored `passesAll`",
        "partitions": event_partitions,
        "mc_reference": "stored `passesAll` local 1994 MC",
        "no_tuning_guard": "Variable decisions diagnose support/downscope status and do not tune the selection.",
    }

    d19_status = build_d19_status(detector_tau, event_shape)

    write_json(OUT / "phase3_regression_branch_semantics_from_4a.json", branch_semantics)
    write_json(OUT / "phase3_regression_selection_flags_from_4a.json", selection_flags)
    write_json(OUT / "phase3_regression_composition_from_4a.json", composition)
    write_json(OUT / "phase3_regression_detector_tau_ratios_from_4a.json", detector_tau)
    write_json(OUT / "phase3_regression_event_shape_diagnostics_from_4a.json", event_shape)
    write_json(OUT / "phase3_regression_d19_status_from_4a.json", d19_status)
    log.info("D19 regression status: %s", d19_status["d19_status"])


if __name__ == "__main__":
    main()
