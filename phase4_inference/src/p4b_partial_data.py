from __future__ import annotations

import hashlib
import json
import logging
import math
import re
from collections import Counter
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import awkward as ak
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
PHASE4 = HERE.parent
ROOT = PHASE4.parent
OUT = PHASE4 / "4b_partial" / "outputs"
RESULTS = OUT / "results"
ARRAYS = OUT / "arrays"
PHASE2_OUT = ROOT / "phase2_exploration" / "outputs"
PHASE3_OUT = ROOT / "phase3_selection" / "outputs"
P4A_OUT = PHASE4 / "4a_expected" / "outputs"
P4A_RESULTS = P4A_OUT / "results"

PARTIAL_DATA_SEED = 2026052304
PARTIAL_FRACTION = 0.10
HASH_METHOD = "blake2b_digest64_seed_file_entry_run_event"
TAU_BINS = np.array([0.0, 0.02, 0.04, 0.06, 0.08, 0.10, 0.12, 0.16, 0.20, 0.30, 0.50])
SELECTION_DESCRIPTION = "stored passesAll with finite Energy/Thrust/nParticle/nChargedHadrons"
PRIMARY_THRUST_PARTITION = "peak"
CROSS_CHECK_THRUST_PARTITION = "all_scan"
PARTITION_ORDER = [
    "peak",
    "1994_near_peak",
    "near_peak_side",
    "low_scan",
    "high_scan",
    "off_peak_sideband",
    "all_scan",
]
SCAN_GROUP_NAMES = ("low_scan", "near_peak_side", "peak", "high_scan")
OFF_PEAK_GROUP_NAMES = ("low_scan", "near_peak_side", "high_scan")
PARTITION_DEFINITIONS = {
    "peak": "Fixed-seed 10 percent selected events with local reconstructed Energy in the peak scan window.",
    "1994_near_peak": "Subset of peak events from local year 1994, matching the available near-peak detector-response period most closely.",
    "near_peak_side": "Fixed-seed 10 percent selected events outside the peak window but still close to the Z peak.",
    "low_scan": "Fixed-seed 10 percent selected events in the lower-energy scan side.",
    "high_scan": "Fixed-seed 10 percent selected events in the higher-energy scan side.",
    "off_peak_sideband": "Union of low_scan, near_peak_side, and high_scan partitions; diagnostic only.",
    "all_scan": "Union of all finite-energy scan groups; cross-check only under Phase 1 D19 until scan-dependent response closure exists.",
}
PARTITION_ROLES = {
    "peak": "primary_d19_aligned_validation",
    "1994_near_peak": "response_matched_subset_diagnostic",
    "near_peak_side": "off_peak_diagnostic",
    "low_scan": "off_peak_diagnostic",
    "high_scan": "off_peak_diagnostic",
    "off_peak_sideband": "off_peak_combined_diagnostic",
    "all_scan": "cross_check_only_not_nominal",
}


def created_utc() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat()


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


def write_json(path: Path, payload: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(clean_json(payload), indent=2, sort_keys=True) + "\n")
    log.info("Wrote %s", path)


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text())


def scalar_array(batch: ak.Array, name: str, default: float = np.nan) -> np.ndarray:
    if name not in batch.fields:
        return np.full(len(batch), default, dtype=np.float64)
    return np.asarray(ak.to_numpy(batch[name]), dtype=np.float64)


def bool_array(batch: ak.Array, name: str, default: bool = False) -> np.ndarray:
    if name not in batch.fields:
        return np.full(len(batch), default, dtype=bool)
    return np.asarray(ak.to_numpy(batch[name]), dtype=bool)


def data_records() -> list[dict[str, Any]]:
    inventory = read_json(PHASE2_OUT / "sample_inventory.json")
    return [
        record
        for record in inventory["files"]
        if record.get("sample_type") == "data"
        and record.get("root_status") == "ok"
        and "t" in record.get("trees", {})
    ]


def parse_year(record: dict[str, Any], years: np.ndarray) -> np.ndarray:
    if np.any(np.isfinite(years)) and np.any(years > 0):
        return years.astype(int)
    match = re.search(r"Data(19\d{2})", str(record.get("name", "")))
    fallback = int(match.group(1)) if match else -1
    return np.full(len(years), fallback, dtype=int)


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
        "peak": groups == "peak",
        "1994_near_peak": (groups == "peak") & (years == 1994),
        "near_peak_side": groups == "near_peak_side",
        "low_scan": groups == "low_scan",
        "high_scan": groups == "high_scan",
        "off_peak_sideband": np.isin(groups, OFF_PEAK_GROUP_NAMES),
        "all_scan": np.isin(groups, SCAN_GROUP_NAMES),
    }


def hash_fraction(file_name: str, entry_index: int, run_no: int, event_no: int) -> float:
    message = f"{PARTIAL_DATA_SEED}|{file_name}|{entry_index}|{run_no}|{event_no}".encode()
    digest = hashlib.blake2b(message, digest_size=8).digest()
    return int.from_bytes(digest, "big") / 2**64


def deterministic_mask(file_name: str, entry_indices: np.ndarray, run_no: np.ndarray, event_no: np.ndarray) -> np.ndarray:
    keep = np.zeros(len(entry_indices), dtype=bool)
    for i, (entry, run, event) in enumerate(zip(entry_indices, run_no, event_no, strict=True)):
        keep[i] = hash_fraction(file_name, int(entry), int(run), int(event)) < PARTIAL_FRACTION
    return keep


def selected_mask(batch: ak.Array) -> np.ndarray:
    mask = bool_array(batch, "passesAll")
    for branch in ("Energy", "Thrust", "nParticle", "nChargedHadrons"):
        mask &= np.isfinite(scalar_array(batch, branch))
    return mask


def bin_indices(values: np.ndarray, edges: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    bins = np.digitize(values, edges) - 1
    valid = (bins >= 0) & (bins < len(edges) - 1) & np.isfinite(values)
    return bins, valid


def density_from_counts(counts: np.ndarray) -> np.ndarray:
    widths = np.diff(TAU_BINS)
    total = float(np.sum(counts))
    if total <= 0:
        return np.zeros_like(counts, dtype=np.float64)
    return counts / total / widths


def density_covariance(counts: np.ndarray, count_covariance: np.ndarray) -> np.ndarray:
    widths = np.diff(TAU_BINS)
    total = float(np.sum(counts))
    if total <= 0:
        return np.zeros((len(counts), len(counts)), dtype=np.float64)
    jacobian = np.zeros((len(counts), len(counts)), dtype=np.float64)
    for i in range(len(counts)):
        for j in range(len(counts)):
            jacobian[i, j] = (1.0 if i == j else 0.0) / (total * widths[i])
            jacobian[i, j] -= counts[i] / (total**2 * widths[i])
    return jacobian @ count_covariance @ jacobian.T


def covariance_diagnostics(covariance: np.ndarray) -> dict[str, Any]:
    eig = np.linalg.eigvalsh(covariance)
    positive = eig[eig > 1e-15]
    return {
        "rank": int(np.linalg.matrix_rank(covariance, tol=1e-12)),
        "min_eigenvalue": float(np.min(eig)) if len(eig) else None,
        "max_eigenvalue": float(np.max(eig)) if len(eig) else None,
        "eigenvalues": eig,
        "is_psd_with_tolerance": bool(np.min(eig) >= -1e-9) if len(eig) else False,
        "psd_tolerance": 1e-9,
        "condition_number_positive_eigenvalues": float(np.max(positive) / np.min(positive)) if len(positive) else None,
    }


def chi2_with_covariance(diff: np.ndarray, covariance: np.ndarray, drop_last: bool = True) -> dict[str, Any]:
    vector = diff[:-1] if drop_last else diff
    matrix = covariance[:-1, :-1] if drop_last else covariance
    ndf = int(len(vector))
    if ndf == 0:
        return {"status": "not_computed", "reason": "empty vector", "chi2": None, "ndf": 0, "chi2_ndf": None, "p_value": None}
    try:
        inv = np.linalg.pinv(matrix, hermitian=True)
        chi2 = float(vector.T @ inv @ vector)
    except np.linalg.LinAlgError as exc:
        return {"status": "not_computed", "reason": str(exc), "chi2": None, "ndf": ndf, "chi2_ndf": None, "p_value": None}
    return {
        "status": "computed",
        "chi2": chi2,
        "ndf": ndf,
        "chi2_ndf": chi2 / ndf,
        "p_value": float(stats.chi2.sf(chi2, ndf)),
    }


def pull_values(diff: np.ndarray, covariance: np.ndarray) -> list[float | None]:
    sigma = np.sqrt(np.clip(np.diag(covariance), 0.0, np.inf))
    pulls: list[float | None] = []
    for delta, uncertainty in zip(diff, sigma, strict=True):
        pulls.append(float(delta / uncertainty) if uncertainty > 0 else None)
    return pulls


def pull_summary(pulls: list[float | None]) -> dict[str, Any]:
    finite = np.array([pull for pull in pulls if pull is not None], dtype=np.float64)
    if len(finite) == 0:
        return {
            "pull_rms": None,
            "max_abs_pull": None,
            "n_abs_pull_gt_2": 0,
            "n_abs_pull_gt_3": 0,
        }
    abs_pulls = np.abs(finite)
    return {
        "pull_rms": float(np.sqrt(np.mean(finite**2))),
        "max_abs_pull": float(np.max(abs_pulls)),
        "n_abs_pull_gt_2": int(np.count_nonzero(abs_pulls > 2.0)),
        "n_abs_pull_gt_3": int(np.count_nonzero(abs_pulls > 3.0)),
    }


def eigenmode_diagnostics(diff: np.ndarray, covariance: np.ndarray, drop_last: bool = True) -> dict[str, Any]:
    vector = diff[:-1] if drop_last else diff
    matrix = covariance[:-1, :-1] if drop_last else covariance
    if len(vector) == 0:
        return {"status": "not_computed", "reason": "empty vector"}
    try:
        eigenvalues, eigenvectors = np.linalg.eigh(matrix)
    except np.linalg.LinAlgError as exc:
        return {"status": "not_computed", "reason": str(exc)}
    positive = eigenvalues > 1e-12
    projections = eigenvectors.T @ vector
    whitened = np.full_like(projections, np.nan, dtype=np.float64)
    whitened[positive] = projections[positive] / np.sqrt(eigenvalues[positive])
    contributions = whitened**2
    order = np.argsort(np.nan_to_num(contributions, nan=-np.inf))[::-1]
    return {
        "status": "computed",
        "drop_last_bin": drop_last,
        "eigenvalues": eigenvalues,
        "mode_projections": projections,
        "whitened_residuals": whitened,
        "chi2_contributions": contributions,
        "dominant_modes": [
            {
                "mode_index": int(index),
                "eigenvalue": float(eigenvalues[index]),
                "whitened_residual": None if not math.isfinite(float(whitened[index])) else float(whitened[index]),
                "chi2_contribution": None if not math.isfinite(float(contributions[index])) else float(contributions[index]),
            }
            for index in order[: min(5, len(order))]
        ],
    }


def covariance_component_diagnostics(
    diff: np.ndarray,
    data_stat_cov: np.ndarray,
    expected_model_cov: np.ndarray,
    total_cov: np.ndarray,
) -> dict[str, Any]:
    components = {
        "data_stat_only": data_stat_cov,
        "phase4a_model_only": expected_model_cov,
        "total": total_cov,
    }
    total_trace = float(np.trace(total_cov[:-1, :-1]))
    diagnostics: dict[str, Any] = {}
    for name, covariance in components.items():
        reduced = covariance[:-1, :-1]
        trace = float(np.trace(reduced))
        diagnostics[name] = {
            "full_covariance_chi2": chi2_with_covariance(diff, covariance, drop_last=True),
            "reduced_trace": trace,
            "fraction_of_total_reduced_trace": trace / total_trace if total_trace > 0 else None,
            "covariance_diagnostics_reduced": covariance_diagnostics(reduced),
        }
    return diagnostics


def correlation_from_covariance(covariance: np.ndarray) -> np.ndarray:
    diag = np.sqrt(np.clip(np.diag(covariance), 0.0, np.inf))
    with np.errstate(divide="ignore", invalid="ignore"):
        corr = covariance / np.outer(diag, diag)
    corr[~np.isfinite(corr)] = 0.0
    return corr


def build_partition_diagnostic(
    partition: str,
    tau_counts: np.ndarray,
    correction_factors: np.ndarray,
    expected_model_cov: np.ndarray,
    expected_truth: np.ndarray,
    expected_corrected: np.ndarray,
    detector_mc_density: np.ndarray,
) -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
    corrected_counts = tau_counts * correction_factors
    count_cov = np.diag(np.maximum(tau_counts, 0.0) * correction_factors**2)
    stat_cov = density_covariance(corrected_counts, count_cov)
    total_cov = stat_cov + expected_model_cov
    corrected_density = density_from_counts(corrected_counts)
    detector_density = density_from_counts(tau_counts)
    diff_truth = corrected_density - expected_truth
    diff_corrected = corrected_density - expected_corrected
    primary_chi2 = chi2_with_covariance(diff_truth, total_cov, drop_last=True)
    closure_reference_chi2 = chi2_with_covariance(diff_corrected, total_cov, drop_last=True)
    pulls = pull_values(diff_truth, total_cov)
    with np.errstate(divide="ignore", invalid="ignore"):
        detector_data_mc_ratio = detector_density / detector_mc_density
    detector_data_mc_ratio[~np.isfinite(detector_data_mc_ratio)] = np.nan

    covariance_payload = {
        "data_stat_density_covariance": stat_cov,
        "phase4a_expected_model_covariance_density": expected_model_cov,
        "total_diagnostic_covariance_density": total_cov,
        "total_diagnostic_correlation_density": correlation_from_covariance(total_cov),
        "diagnostics": {
            "data_stat_density_covariance": covariance_diagnostics(stat_cov),
            "phase4a_expected_model_covariance_density": covariance_diagnostics(expected_model_cov),
            "total_diagnostic_covariance_density": covariance_diagnostics(total_cov),
            "total_diagnostic_covariance_reduced_drop_last_bin": covariance_diagnostics(total_cov[:-1, :-1]),
        },
    }
    comparison_payload = {
        "partition": partition,
        "role": PARTITION_ROLES[partition],
        "reference_role": "primary" if partition == PRIMARY_THRUST_PARTITION else PARTITION_ROLES[partition],
        "cross_check_only": partition == CROSS_CHECK_THRUST_PARTITION,
        "corrected_minus_phase4a_truth_density": diff_truth,
        "corrected_minus_phase4a_corrected_expected_density": diff_corrected,
        "pulls_vs_phase4a_truth": pulls,
        "pull_summary_vs_phase4a_truth": pull_summary(pulls),
        "max_abs_pull_vs_phase4a_truth": pull_summary(pulls)["max_abs_pull"],
        "full_covariance_chi2_vs_phase4a_truth": primary_chi2,
        "full_covariance_chi2_vs_phase4a_corrected_expected": closure_reference_chi2,
        "covariance_component_diagnostics_vs_phase4a_truth": covariance_component_diagnostics(
            diff_truth,
            stat_cov,
            expected_model_cov,
            total_cov,
        ),
        "eigenmode_diagnostics_vs_phase4a_truth": eigenmode_diagnostics(diff_truth, total_cov, drop_last=True),
        "status": comparison_status(primary_chi2, pulls),
    }
    thrust_payload = {
        "partition": partition,
        "role": PARTITION_ROLES[partition],
        "definition": PARTITION_DEFINITIONS[partition],
        "primary_for_phase4b_validation": partition == PRIMARY_THRUST_PARTITION,
        "cross_check_only": partition == CROSS_CHECK_THRUST_PARTITION,
        "raw_detector_selected_tau_counts": tau_counts,
        "detector_selected_tau_density": detector_density,
        "phase4a_detector_mc_density": detector_mc_density,
        "detector_selected_data_over_phase4a_mc_ratio": detector_data_mc_ratio,
        "correction_factors_from_phase4a": correction_factors,
        "corrected_partial_counts": corrected_counts,
        "corrected_partial_density": corrected_density,
        "data_stat_density_covariance": stat_cov,
        "total_diagnostic_covariance_density": total_cov,
    }
    return thrust_payload, comparison_payload, covariance_payload


def aggregate_scan_rows(counter: Counter[tuple[str, str]], expected: dict[str, dict[str, int]]) -> list[dict[str, Any]]:
    rows = []
    for group in sorted({key[0] for key in counter} | set(expected)):
        partial_selected = int(counter[(group, "selected")])
        partial_total = int(counter[(group, "total")])
        full_selected = expected.get(group, {}).get("selected_count")
        full_total = expected.get(group, {}).get("total_count")
        rows.append(
            {
                "local_scan_group": group,
                "partial_total_count": partial_total,
                "partial_selected_count": partial_selected,
                "expected_partial_total_from_phase3": None if full_total is None else PARTIAL_FRACTION * full_total,
                "expected_partial_selected_from_phase3": None if full_selected is None else PARTIAL_FRACTION * full_selected,
                "selected_split_pull": binomial_pull(partial_selected, full_selected),
                "selection": SELECTION_DESCRIPTION,
                "provenance": "measured_from_fixed_seed_10_percent_archived_data",
            }
        )
    return rows


def aggregate_partition_rows(
    partition_total_counter: Counter[str],
    partition_selected_counter: Counter[str],
    partition_tau_counter: Counter[str],
) -> list[dict[str, Any]]:
    rows = []
    for partition in PARTITION_ORDER:
        partial_total = int(partition_total_counter[partition])
        partial_selected = int(partition_selected_counter[partition])
        tau_in_bins = int(partition_tau_counter[partition])
        rows.append(
            {
                "partition": partition,
                "role": PARTITION_ROLES[partition],
                "definition": PARTITION_DEFINITIONS[partition],
                "partial_total_count": partial_total,
                "partial_selected_count": partial_selected,
                "partial_selected_tau_in_bins": tau_in_bins,
                "selected_fraction_of_partition": partial_selected / partial_total if partial_total else None,
                "primary_for_phase4b_validation": partition == PRIMARY_THRUST_PARTITION,
                "cross_check_only": partition == CROSS_CHECK_THRUST_PARTITION,
                "provenance": "measured_from_fixed_seed_10_percent_archived_data",
            }
        )
    return rows


def binomial_pull(observed: int, full_count: int | None) -> float | None:
    if full_count is None or full_count <= 0:
        return None
    expected = PARTIAL_FRACTION * full_count
    sigma = math.sqrt(full_count * PARTIAL_FRACTION * (1.0 - PARTIAL_FRACTION))
    return None if sigma <= 0 else (observed - expected) / sigma


def phase3_expected_by_file(phase3_yields: dict[str, Any]) -> dict[str, dict[str, int]]:
    return {
        row["file"]: {
            "entries": int(row["entries"]),
            "selected_count": int(row["selected_count"]),
            "unselected_count": int(row["unselected_count"]),
        }
        for row in phase3_yields.get("file_rows", [])
    }


def phase3_expected_by_scan_group(phase3_yields: dict[str, Any]) -> dict[str, dict[str, int]]:
    return {
        row["local_scan_group"]: {
            "total_count": int(row["total_count"]),
            "selected_count": int(row["selected_count"]),
            "unselected_count": int(row["unselected_count"]),
        }
        for row in phase3_yields.get("local_scan_group_rows", [])
    }


def build_partial_data() -> dict[str, Any]:
    phase3_yields = read_json(PHASE3_OUT / "hadronic_yields_corrected_scope.json")
    expected_by_file = phase3_expected_by_file(phase3_yields)
    expected_by_group = phase3_expected_by_scan_group(phase3_yields)

    tau_counts = np.zeros(len(TAU_BINS) - 1, dtype=np.float64)
    detector_tau_counts_all_partial = np.zeros(len(TAU_BINS) - 1, dtype=np.float64)
    partition_tau_counts = {partition: np.zeros(len(TAU_BINS) - 1, dtype=np.float64) for partition in PARTITION_ORDER}
    scan_counter: Counter[tuple[str, str]] = Counter()
    selected_scan_counter: Counter[tuple[str, str]] = Counter()
    partition_total_counter: Counter[str] = Counter()
    partition_selected_counter: Counter[str] = Counter()
    partition_tau_counter: Counter[str] = Counter()
    file_rows = []
    selected_digest = hashlib.blake2b(digest_size=16)

    total_entries = 0
    partial_entries = 0
    partial_selected = 0
    partial_selected_tau_in_bins = 0

    for record in data_records():
        file_name = str(record["name"])
        file_entries = 0
        file_partial = 0
        file_selected = 0
        file_tau_in_bins = 0
        offset = 0
        log.info("Scanning %s for deterministic 10 percent split", file_name)
        with uproot.open(record["path"]) as root_file:
            tree = root_file["t"]
            branches = [
                branch
                for branch in ("RunNo", "EventNo", "Energy", "year", "Thrust", "passesAll", "nParticle", "nChargedHadrons")
                if branch in tree.keys()
            ]
            for batch in tree.iterate(branches, step_size="100 MB", library="ak"):
                n_batch = len(batch)
                entry_indices = offset + np.arange(n_batch, dtype=np.int64)
                offset += n_batch

                run_no = scalar_array(batch, "RunNo", default=-1).astype(np.int64)
                event_no = scalar_array(batch, "EventNo", default=-1).astype(np.int64)
                keep = deterministic_mask(file_name, entry_indices, run_no, event_no)
                selected = selected_mask(batch)
                partial_selected_mask = keep & selected

                energy = scalar_array(batch, "Energy")
                years = parse_year(record, scalar_array(batch, "year", default=-1))
                thrust = scalar_array(batch, "Thrust")
                tau = 1.0 - thrust
                rounded_energy = np.round(energy, 6)
                groups = scan_groups_array(rounded_energy)
                masks_by_partition = partition_masks(years, groups)

                file_entries += n_batch
                file_partial += int(np.count_nonzero(keep))
                file_selected += int(np.count_nonzero(partial_selected_mask))

                all_partial_bins, all_partial_valid = bin_indices(tau[keep & np.isfinite(tau)], TAU_BINS)
                if len(all_partial_bins):
                    detector_tau_counts_all_partial += np.bincount(
                        all_partial_bins[all_partial_valid],
                        minlength=len(TAU_BINS) - 1,
                    )

                tau_bins, tau_valid = bin_indices(tau[partial_selected_mask], TAU_BINS)
                if len(tau_bins):
                    binned = np.bincount(tau_bins[tau_valid], minlength=len(TAU_BINS) - 1)
                    tau_counts += binned
                    file_tau_in_bins += int(np.sum(binned))

                for partition, partition_mask in masks_by_partition.items():
                    partial_partition_mask = keep & partition_mask
                    selected_partition_mask = partial_selected_mask & partition_mask
                    partition_total_counter[partition] += int(np.count_nonzero(partial_partition_mask))
                    partition_selected_counter[partition] += int(np.count_nonzero(selected_partition_mask))
                    partition_bins, partition_valid = bin_indices(tau[selected_partition_mask], TAU_BINS)
                    if len(partition_bins):
                        partition_binned = np.bincount(
                            partition_bins[partition_valid],
                            minlength=len(TAU_BINS) - 1,
                        )
                        partition_tau_counts[partition] += partition_binned
                        partition_tau_counter[partition] += int(np.sum(partition_binned))

                for entry, run, event in zip(entry_indices[partial_selected_mask], run_no[partial_selected_mask], event_no[partial_selected_mask], strict=True):
                    selected_digest.update(f"{file_name}|{int(entry)}|{int(run)}|{int(event)}\n".encode())

                for group in sorted(set(groups[keep & np.isfinite(rounded_energy)].tolist())):
                    group_mask = keep & (groups == group)
                    scan_counter[(group, "total")] += int(np.count_nonzero(group_mask))
                    scan_counter[(group, "selected")] += int(np.count_nonzero(group_mask & selected))
                for year in sorted(set(years[keep].tolist())):
                    selected_scan_counter[(str(year), "partial_entries")] += int(np.count_nonzero(keep & (years == year)))
                    selected_scan_counter[(str(year), "partial_selected")] += int(np.count_nonzero(partial_selected_mask & (years == year)))

        total_entries += file_entries
        partial_entries += file_partial
        partial_selected += file_selected
        partial_selected_tau_in_bins += file_tau_in_bins
        expected = expected_by_file.get(file_name, {})
        file_rows.append(
            {
                "file": file_name,
                "entries": file_entries,
                "partial_entries": file_partial,
                "partial_entry_fraction": file_partial / file_entries if file_entries else None,
                "partial_selected_count": file_selected,
                "partial_selected_tau_in_bins": file_tau_in_bins,
                "expected_partial_entries_from_phase3": PARTIAL_FRACTION * expected.get("entries", file_entries),
                "expected_partial_selected_from_phase3": None
                if "selected_count" not in expected
                else PARTIAL_FRACTION * expected["selected_count"],
                "entry_split_pull": binomial_pull(file_partial, expected.get("entries", file_entries)),
                "selected_split_pull": binomial_pull(file_selected, expected.get("selected_count")),
                "selection": SELECTION_DESCRIPTION,
                "provenance": "measured_from_fixed_seed_10_percent_archived_data",
            }
        )

    return {
        "file_rows": file_rows,
        "scan_group_rows": aggregate_scan_rows(scan_counter, expected_by_group),
        "partition_rows": aggregate_partition_rows(partition_total_counter, partition_selected_counter, partition_tau_counter),
        "year_rows": [
            {
                "year": year,
                "partial_entries": int(selected_scan_counter[(year, "partial_entries")]),
                "partial_selected_count": int(selected_scan_counter[(year, "partial_selected")]),
            }
            for year in sorted({key[0] for key in selected_scan_counter})
        ],
        "totals": {
            "entries_scanned": total_entries,
            "partial_entries": partial_entries,
            "partial_entry_fraction": partial_entries / total_entries if total_entries else None,
            "partial_selected_count": partial_selected,
            "partial_selected_tau_in_bins": partial_selected_tau_in_bins,
            "partial_selected_fraction_of_scanned_entries": partial_selected / total_entries if total_entries else None,
            "entry_split_pull": binomial_pull(partial_entries, total_entries),
            "selected_split_pull": binomial_pull(partial_selected, phase3_yields["totals"]["selected_count"]),
        },
        "tau_counts": tau_counts,
        "partition_tau_counts": partition_tau_counts,
        "detector_tau_counts_all_partial": detector_tau_counts_all_partial,
        "selected_key_digest": selected_digest.hexdigest(),
    }


def build_thrust_outputs(partial: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any], dict[str, Any], dict[str, Any]]:
    expected = read_json(P4A_RESULTS / "thrust_expected_result.json")
    validation = read_json(P4A_RESULTS / "thrust_validation.json")
    systematics = read_json(P4A_RESULTS / "thrust_systematics.json")

    correction_factors = np.asarray(expected["correction_factors"], dtype=np.float64)
    expected_model_cov = np.asarray(expected["total_covariance_density"], dtype=np.float64)
    expected_truth = np.asarray(expected["validation_truth_density"], dtype=np.float64)
    expected_corrected = np.asarray(expected["corrected_expected_density"], dtype=np.float64)
    detector_mc_counts = np.asarray(expected["validation_reco_counts"], dtype=np.float64)
    detector_mc_density = density_from_counts(detector_mc_counts)

    partition_thrust: dict[str, Any] = {}
    partition_comparisons: dict[str, Any] = {}
    partition_covariances: dict[str, Any] = {}
    for partition in PARTITION_ORDER:
        tau_counts = np.asarray(partial["partition_tau_counts"][partition], dtype=np.float64)
        thrust_payload, comparison_payload, covariance_payload = build_partition_diagnostic(
            partition,
            tau_counts,
            correction_factors,
            expected_model_cov,
            expected_truth,
            expected_corrected,
            detector_mc_density,
        )
        partition_thrust[partition] = thrust_payload
        partition_comparisons[partition] = comparison_payload
        partition_covariances[partition] = covariance_payload

    primary_thrust = partition_thrust[PRIMARY_THRUST_PARTITION]
    primary_comparison = partition_comparisons[PRIMARY_THRUST_PARTITION]
    primary_covariance = partition_covariances[PRIMARY_THRUST_PARTITION]
    all_scan_thrust = partition_thrust[CROSS_CHECK_THRUST_PARTITION]
    detector_all_partial_density = density_from_counts(np.asarray(partial["detector_tau_counts_all_partial"], dtype=np.float64))

    covariance = {
        "created_utc": created_utc(),
        "primary_partition": PRIMARY_THRUST_PARTITION,
        "cross_check_partition": CROSS_CHECK_THRUST_PARTITION,
        "normalization_constraint_note": "The normalized-density covariance is singular by construction; chi2 drops the final tau bin.",
        "partition_definitions": PARTITION_DEFINITIONS,
        "partition_roles": PARTITION_ROLES,
        "partitions": partition_covariances,
        "data_stat_density_covariance": primary_covariance["data_stat_density_covariance"],
        "phase4a_expected_model_covariance_density": expected_model_cov,
        "total_diagnostic_covariance_density": primary_covariance["total_diagnostic_covariance_density"],
        "total_diagnostic_correlation_density": primary_covariance["total_diagnostic_correlation_density"],
        "diagnostics": primary_covariance["diagnostics"],
    }

    thrust = {
        "created_utc": created_utc(),
        "scope": "Phase 4b fixed-seed 10 percent archived-data thrust validation; not a final observed result",
        "primary_partition": PRIMARY_THRUST_PARTITION,
        "cross_check_partition": CROSS_CHECK_THRUST_PARTITION,
        "partition_definitions": PARTITION_DEFINITIONS,
        "partition_roles": PARTITION_ROLES,
        "partition_rows": partial["partition_rows"],
        "partitions": partition_thrust,
        "observable": expected["observable"],
        "bin_edges_tau": TAU_BINS,
        "bin_centers_tau": 0.5 * (TAU_BINS[:-1] + TAU_BINS[1:]),
        "bin_widths_tau": np.diff(TAU_BINS),
        "partial_data_seed": PARTIAL_DATA_SEED,
        "partial_fraction": PARTIAL_FRACTION,
        "raw_detector_selected_tau_counts": primary_thrust["raw_detector_selected_tau_counts"],
        "raw_detector_all_partial_tau_counts": partial["detector_tau_counts_all_partial"],
        "detector_selected_tau_density": primary_thrust["detector_selected_tau_density"],
        "detector_all_partial_tau_density": detector_all_partial_density,
        "phase4a_detector_mc_density": detector_mc_density,
        "detector_selected_data_over_phase4a_mc_ratio": primary_thrust["detector_selected_data_over_phase4a_mc_ratio"],
        "all_scan_detector_selected_tau_density": all_scan_thrust["detector_selected_tau_density"],
        "all_scan_detector_selected_data_over_phase4a_mc_ratio": all_scan_thrust[
            "detector_selected_data_over_phase4a_mc_ratio"
        ],
        "correction_factors_from_phase4a": correction_factors,
        "corrected_partial_counts": primary_thrust["corrected_partial_counts"],
        "corrected_partial_density": primary_thrust["corrected_partial_density"],
        "all_scan_corrected_partial_density": all_scan_thrust["corrected_partial_density"],
        "data_stat_density_covariance": primary_thrust["data_stat_density_covariance"],
        "total_diagnostic_covariance_density": primary_thrust["total_diagnostic_covariance_density"],
        "alpha_s_status": {
            "quoted": False,
            "reason": "Phase 4b is a 10 percent validation gate; alpha_s remains unquoted until Phase 4c approval and theory/hadronization prerequisites.",
        },
        "full_data_result_status": {
            "quoted": False,
            "reason": "Full-data observed results are blinded until human approval after Phase 4b review.",
        },
    }

    comparisons = {
        "created_utc": created_utc(),
        "scope": "10 percent data diagnostics compared to Phase 4a expected references",
        "primary_partition": PRIMARY_THRUST_PARTITION,
        "cross_check_partition": CROSS_CHECK_THRUST_PARTITION,
        "partition_definitions": PARTITION_DEFINITIONS,
        "partition_roles": PARTITION_ROLES,
        "partition_comparisons": partition_comparisons,
        "primary_reference": "phase4a_validation_truth_density",
        "secondary_reference": "phase4a_corrected_expected_density",
        "corrected_minus_phase4a_truth_density": primary_comparison["corrected_minus_phase4a_truth_density"],
        "corrected_minus_phase4a_corrected_expected_density": primary_comparison[
            "corrected_minus_phase4a_corrected_expected_density"
        ],
        "pulls_vs_phase4a_truth": primary_comparison["pulls_vs_phase4a_truth"],
        "pull_summary_vs_phase4a_truth": primary_comparison["pull_summary_vs_phase4a_truth"],
        "max_abs_pull_vs_phase4a_truth": primary_comparison["max_abs_pull_vs_phase4a_truth"],
        "full_covariance_chi2_vs_phase4a_truth": primary_comparison["full_covariance_chi2_vs_phase4a_truth"],
        "full_covariance_chi2_vs_phase4a_corrected_expected": primary_comparison[
            "full_covariance_chi2_vs_phase4a_corrected_expected"
        ],
        "covariance_component_diagnostics_vs_phase4a_truth": primary_comparison[
            "covariance_component_diagnostics_vs_phase4a_truth"
        ],
        "eigenmode_diagnostics_vs_phase4a_truth": primary_comparison["eigenmode_diagnostics_vs_phase4a_truth"],
        "all_scan_cross_check": partition_comparisons[CROSS_CHECK_THRUST_PARTITION],
        "diagonal_chi2_role": "diagnostic_only",
        "diagnostic_thresholds": {
            "chi2_ndf_low_alarm": 0.1,
            "chi2_ndf_high_alarm": 3.0,
            "chi2_p_value_alarm": 0.05,
            "pull_warning_abs": 3.0,
            "pull_blocker_abs": 5.0,
            "result_interpretation": "Threshold crossings are validation findings, not reasons to tune the correction.",
        },
        "status": primary_comparison["status"],
        "all_scan_cross_check_status": partition_comparisons[CROSS_CHECK_THRUST_PARTITION]["status"],
        "phase4a_split_closure_reference": validation["split_closure"]["full_covariance_chi2"],
        "phase4a_systematic_sources_carried": [source["name"] for source in systematics["sources"]],
    }
    return thrust, comparisons, covariance, expected


def comparison_status(chi2: dict[str, Any], pulls: list[float | None]) -> str:
    if chi2.get("status") != "computed":
        return "blocker_chi2_not_computed"
    chi2_ndf = chi2.get("chi2_ndf")
    p_value = chi2.get("p_value")
    finite_pulls = [abs(pull) for pull in pulls if pull is not None]
    max_pull = max(finite_pulls) if finite_pulls else 0.0
    if chi2_ndf is not None and (chi2_ndf < 0.1 or chi2_ndf > 3.0):
        return "review_required_chi2_alarm"
    if p_value is not None and p_value < 0.05:
        return "review_required_chi2_pvalue_alarm"
    if max_pull > 5.0:
        return "review_required_pull_blocker"
    if max_pull > 3.0:
        return "review_required_pull_warning"
    return "passes_predeclared_diagnostic_thresholds"


def build_split_manifest(partial: dict[str, Any]) -> dict[str, Any]:
    return {
        "created_utc": created_utc(),
        "partial_data_seed": PARTIAL_DATA_SEED,
        "partial_fraction": PARTIAL_FRACTION,
        "hash_method": HASH_METHOD,
        "selection": SELECTION_DESCRIPTION,
        "branches_read": ["RunNo", "EventNo", "Energy", "year", "Thrust", "passesAll", "nParticle", "nChargedHadrons"],
        "file_rows": partial["file_rows"],
        "totals": partial["totals"],
        "selected_key_digest_blake2b16": partial["selected_key_digest"],
        "deterministic_reproducibility_contract": "Rerunning p4b-partial on the same files must reproduce the selected counts and selected-key digest exactly.",
        "full_unblinding_performed": False,
    }


def build_yields(partial: dict[str, Any]) -> dict[str, Any]:
    return {
        "created_utc": created_utc(),
        "description": "Fixed-seed 10 percent hadronic selected-yield diagnostics from archived ALEPH aftercut data.",
        "anti_tautology_guard": "No luminosity is derived from counts; these are split and shape diagnostics only.",
        "partial_data_seed": PARTIAL_DATA_SEED,
        "partial_fraction": PARTIAL_FRACTION,
        "file_rows": partial["file_rows"],
        "scan_group_rows": partial["scan_group_rows"],
        "partition_rows": partial["partition_rows"],
        "year_rows": partial["year_rows"],
        "totals": partial["totals"],
    }


def build_provenance() -> dict[str, Any]:
    return {
        "created_utc": created_utc(),
        "inputs": [
            {
                "name": "10 percent archived ALEPH hadronic data",
                "path": "/sandbox/work/data",
                "provenance": "measured_from_fixed_seed_archived_data",
                "role": "Phase 4b validation diagnostics only",
            },
            {
                "name": "Phase 4a thrust correction factors and covariance",
                "path": str(P4A_RESULTS / "thrust_expected_result.json"),
                "provenance": "measured_from_MC",
                "role": "Detector correction and expected comparison reference",
            },
            {
                "name": "Phase 3 corrected-scope hadronic yields",
                "path": str(PHASE3_OUT / "hadronic_yields_corrected_scope.json"),
                "provenance": "measured_from_archived_data",
                "role": "Split-fraction expectation only, not luminosity",
            },
            {
                "name": "Published R_l and N_nu context",
                "path": str(P4A_RESULTS / "published_reference_quantities.json"),
                "provenance": "published_external_reference",
                "role": "Context only; not a local measurement",
            },
        ],
    }


def build_commitment_status(comparison_status_value: str) -> dict[str, Any]:
    return {
        "created_utc": created_utc(),
        "downstream_d19_downscope": {
            "d19_status": "unsupported_downscope_required",
            "d19_status_source": "phase3_selection/outputs/phase3_regression_d19_status_from_4a.json",
            "phase4_status": "d19_thrust_blocked_hadronic_lineshape_active",
            "phase4b_human_gate_status": "reference_input_hadronic_review_ready_d19_thrust_blocked",
            "phase4c_hadronic_status": "not_authorized_until_phase4b_hadronic_gate",
            "phase4c_thrust_status": "blocked_by_phase3_d19_downscope",
            "superseded_for": [
                "thrust_alpha_s",
                "observed_thrust_result",
                "D19-based phase4b_human_gate",
                "phase4c_thrust",
            ],
            "not_superseded_for": [
                "hadronic selected-yield preparation",
                "hadronic lineshape input preparation",
                "published-input-derived external/reference quantities",
            ],
            "nominal_peak_chi2_ndf": 23.23012479024515,
            "nominal_peak_p_value": 4.1419635703757814e-40,
            "nominal_1994_near_peak_chi2_ndf": 22.45166577685869,
            "nominal_1994_near_peak_p_value": 1.2225575164546584e-38,
        },
        "D1": "Resolved guard remains active: no count-derived luminosity or absolute cross section is formed.",
        "D5": "Resolved guard remains active: no local four-channel classification is attempted.",
        "D7": "Blocked guard remains active: no local R_l is formed from archived aftercut files.",
        "D8": "Hadronic lineshape strict-independent extraction remains blocked; the corrected reference-input path adds a published-reference closure fit.",
        "D10": "The 10 percent thrust diagnostic is retained as audit history only; thrust alpha_s is downscoped because D19 is unsupported for the current local archive.",
        "D11": "No systematic is resized after seeing 10 percent data; Phase 4a covariance is carried forward.",
        "D15": "Corrected four-channel and hadronic-readiness guards are preserved, but the prior active thrust branch is superseded by the Phase 3 D19 downscope.",
        "D17": "Unfolding/correction conventions remain binding for any future thrust scope; current thrust diagnostics are audit-only after the D19 downscope.",
        "D18": "Published R_l and N_nu remain external reference context only.",
        "D19": "unsupported_downscope_required: reviewed Phase 3 nominal peak and 1994_near_peak detector-level thrust gates fail; this Phase 4b artifact is superseded for D19-based human-gate and Phase 4c thrust use.",
        "D21": "Published-input anti-tautology rule preserved.",
        "phase4b_validation_status": comparison_status_value,
        "phase4b_human_gate_status": "reference_input_hadronic_review_ready_d19_thrust_blocked",
        "phase4c_hadronic_status": "not_authorized_until_phase4b_hadronic_gate",
        "phase4c_thrust_status": "blocked_by_phase3_d19_downscope",
    }


def build_blinding_guard(outputs: list[str]) -> dict[str, Any]:
    return {
        "created_utc": created_utc(),
        "partial_data_seed": PARTIAL_DATA_SEED,
        "partial_fraction": PARTIAL_FRACTION,
        "fixed_seed_10_percent_only": True,
        "full_unblinding_performed": False,
        "phase4c_approval_required": True,
        "forbidden_outputs_absent": [
            "Phase 4c observed result",
            "full-data corrected thrust distribution",
            "local lepton-channel yields",
            "local R_l",
            "local N_nu",
            "local R_l-based alpha_s",
            "count-derived luminosity",
        ],
        "produced_outputs": outputs,
    }


def save_arrays(thrust: dict[str, Any], comparisons: dict[str, Any], covariance: dict[str, Any], expected: dict[str, Any]) -> None:
    ARRAYS.mkdir(parents=True, exist_ok=True)
    partition_counts = np.vstack(
        [
            np.asarray(thrust["partitions"][partition]["raw_detector_selected_tau_counts"], dtype=np.float64)
            for partition in PARTITION_ORDER
        ]
    )
    partition_corrected_density = np.vstack(
        [np.asarray(thrust["partitions"][partition]["corrected_partial_density"], dtype=np.float64) for partition in PARTITION_ORDER]
    )
    partition_pulls = np.vstack(
        [
            np.asarray(
                [
                    np.nan if pull is None else pull
                    for pull in comparisons["partition_comparisons"][partition]["pulls_vs_phase4a_truth"]
                ],
                dtype=np.float64,
            )
            for partition in PARTITION_ORDER
        ]
    )
    partition_chi2 = np.asarray(
        [
            comparisons["partition_comparisons"][partition]["full_covariance_chi2_vs_phase4a_truth"]["chi2"]
            for partition in PARTITION_ORDER
        ],
        dtype=np.float64,
    )
    partition_chi2_ndf = np.asarray(
        [
            comparisons["partition_comparisons"][partition]["full_covariance_chi2_vs_phase4a_truth"]["chi2_ndf"]
            for partition in PARTITION_ORDER
        ],
        dtype=np.float64,
    )
    partition_p_values = np.asarray(
        [
            comparisons["partition_comparisons"][partition]["full_covariance_chi2_vs_phase4a_truth"]["p_value"]
            for partition in PARTITION_ORDER
        ],
        dtype=np.float64,
    )
    np.savez_compressed(
        ARRAYS / "partial_thrust_arrays.npz",
        bin_edges_tau=np.asarray(thrust["bin_edges_tau"], dtype=np.float64),
        bin_centers_tau=np.asarray(thrust["bin_centers_tau"], dtype=np.float64),
        partition_order=np.asarray(PARTITION_ORDER),
        primary_partition=np.asarray([PRIMARY_THRUST_PARTITION]),
        cross_check_partition=np.asarray([CROSS_CHECK_THRUST_PARTITION]),
        partition_raw_detector_selected_tau_counts=partition_counts,
        partition_corrected_partial_density=partition_corrected_density,
        partition_pulls_vs_phase4a_truth=partition_pulls,
        partition_chi2=partition_chi2,
        partition_chi2_ndf=partition_chi2_ndf,
        partition_p_values=partition_p_values,
        raw_detector_selected_tau_counts=np.asarray(thrust["raw_detector_selected_tau_counts"], dtype=np.float64),
        corrected_partial_counts=np.asarray(thrust["corrected_partial_counts"], dtype=np.float64),
        corrected_partial_density=np.asarray(thrust["corrected_partial_density"], dtype=np.float64),
        phase4a_validation_truth_density=np.asarray(expected["validation_truth_density"], dtype=np.float64),
        phase4a_corrected_expected_density=np.asarray(expected["corrected_expected_density"], dtype=np.float64),
        pulls_vs_phase4a_truth=np.asarray(
            [np.nan if pull is None else pull for pull in comparisons["pulls_vs_phase4a_truth"]],
            dtype=np.float64,
        ),
        total_diagnostic_covariance_density=np.asarray(covariance["total_diagnostic_covariance_density"], dtype=np.float64),
        total_diagnostic_correlation_density=np.asarray(covariance["total_diagnostic_correlation_density"], dtype=np.float64),
    )
    log.info("Wrote %s", ARRAYS / "partial_thrust_arrays.npz")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    RESULTS.mkdir(parents=True, exist_ok=True)
    ARRAYS.mkdir(parents=True, exist_ok=True)

    partial = build_partial_data()
    thrust, comparisons, covariance, expected = build_thrust_outputs(partial)
    split_manifest = build_split_manifest(partial)
    yields = build_yields(partial)
    provenance = build_provenance()
    commitments = build_commitment_status(comparisons["status"])
    partition_diagnostics = {
        "created_utc": created_utc(),
        "scope": "Fixed-seed 10 percent Phase 4b thrust diagnostics by D19-relevant data partition.",
        "primary_partition": PRIMARY_THRUST_PARTITION,
        "cross_check_partition": CROSS_CHECK_THRUST_PARTITION,
        "partition_definitions": PARTITION_DEFINITIONS,
        "partition_roles": PARTITION_ROLES,
        "partition_rows": partial["partition_rows"],
        "partitions": {
            partition: {
                "thrust": thrust["partitions"][partition],
                "comparison": comparisons["partition_comparisons"][partition],
                "covariance": covariance["partitions"][partition],
            }
            for partition in PARTITION_ORDER
        },
        "no_tuning_contract": {
            "correction_factors_retuned_after_10_percent_data": False,
            "covariance_resized_after_10_percent_data": False,
            "systematic_sizes_changed_after_10_percent_data": False,
            "binning_or_fit_range_changed_after_10_percent_data": False,
            "interpretation": "Partition diagnostics localize the validation alarm; they do not authorize data-driven retuning.",
        },
    }

    outputs = [
        "partial_split_manifest.json",
        "partial_hadronic_yields.json",
        "partial_thrust_data_result.json",
        "partial_validation_comparisons.json",
        "partial_covariance_diagnostics.json",
        "partial_thrust_partition_diagnostics.json",
        "partial_input_provenance.json",
        "partial_commitment_status.json",
        "blinding_guard.json",
        "partial_thrust_arrays.npz",
    ]
    blinding = build_blinding_guard(outputs)

    write_json(RESULTS / "partial_split_manifest.json", split_manifest)
    write_json(RESULTS / "partial_hadronic_yields.json", yields)
    write_json(RESULTS / "partial_thrust_data_result.json", thrust)
    write_json(RESULTS / "partial_validation_comparisons.json", comparisons)
    write_json(RESULTS / "partial_covariance_diagnostics.json", covariance)
    write_json(RESULTS / "partial_thrust_partition_diagnostics.json", partition_diagnostics)
    write_json(RESULTS / "partial_input_provenance.json", provenance)
    write_json(RESULTS / "partial_commitment_status.json", commitments)
    write_json(RESULTS / "blinding_guard.json", blinding)
    save_arrays(thrust, comparisons, covariance, expected)


if __name__ == "__main__":
    main()
