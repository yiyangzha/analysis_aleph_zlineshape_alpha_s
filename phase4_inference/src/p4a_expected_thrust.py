from __future__ import annotations

import json
import logging
import math
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import awkward as ak
import numpy as np
import uproot
from rich.logging import RichHandler
from scipy import optimize, stats

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    handlers=[RichHandler(rich_tracebacks=True)],
)
log = logging.getLogger(__name__)

HERE = Path(__file__).resolve().parent
PHASE4 = HERE.parent
ROOT = PHASE4.parent
OUT = PHASE4 / "4a_expected" / "outputs"
RESULTS = OUT / "results"
PHASE2_OUT = ROOT / "phase2_exploration" / "outputs"
PHASE3_OUT = ROOT / "phase3_selection" / "outputs"
PHASE4B_RESULTS = PHASE4 / "4b_partial" / "outputs" / "results"

BOOTSTRAP_REPLICAS = 500
RANDOM_SEED = 4202304
TAU_BINS = np.array([0.0, 0.02, 0.04, 0.06, 0.08, 0.10, 0.12, 0.16, 0.20, 0.30, 0.50])
STRESS_AMPLITUDES = [0.05, 0.10, 0.20, 0.50]
MIGRATION_STRESS_SCALES = [-0.20, 0.20]
LOCAL_SHAPE_STRESS_AMPLITUDE = 0.20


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


def mc_records() -> list[dict[str, Any]]:
    inventory = read_json(PHASE2_OUT / "sample_inventory.json")
    return [
        record
        for record in inventory["files"]
        if record.get("sample_type") == "mc"
        and record.get("root_status") == "ok"
        and {"t", "tgen", "tgenBefore"}.issubset(set(record.get("trees", {})))
    ]


def before_truth_by_key(tree: uproot.behaviors.TBranch.TTree) -> dict[tuple[int, int], float]:
    arrays = tree.arrays(["RunNo", "EventNo", "Thrust"], library="ak")
    runs = scalar_array(arrays, "RunNo").astype(np.int64)
    events = scalar_array(arrays, "EventNo").astype(np.int64)
    tau = 1.0 - scalar_array(arrays, "Thrust")
    finite = np.isfinite(tau)
    return {
        (int(run), int(event)): float(value)
        for run, event, value in zip(runs[finite], events[finite], tau[finite], strict=True)
    }


def load_pairs(records: list[dict[str, Any]]) -> dict[str, Any]:
    reco_tau_parts: list[np.ndarray] = []
    truth_tau_parts: list[np.ndarray] = []
    before_tau_parts: list[np.ndarray] = []
    split_parts: list[np.ndarray] = []
    source_files: list[dict[str, Any]] = []
    total_t_entries = 0
    total_selected = 0
    matched_before = 0
    selected_with_before = 0

    for file_index, record in enumerate(records):
        with uproot.open(record["path"]) as root_file:
            t_tree = root_file["t"]
            gen_tree = root_file["tgen"]
            before_tree = root_file["tgenBefore"]
            if t_tree.num_entries != gen_tree.num_entries:
                raise RuntimeError(f"{record['name']} has unequal t/tgen entries")
            t_arrays = t_tree.arrays(["Thrust", "passesAll", "RunNo", "EventNo"], library="ak")
            gen_arrays = gen_tree.arrays(["Thrust"], library="ak")
            before_map = before_truth_by_key(before_tree)

        reco_tau = 1.0 - scalar_array(t_arrays, "Thrust")
        truth_tau = 1.0 - scalar_array(gen_arrays, "Thrust")
        selected = bool_array(t_arrays, "passesAll")
        runs = scalar_array(t_arrays, "RunNo").astype(np.int64)
        events = scalar_array(t_arrays, "EventNo").astype(np.int64)
        finite = selected & np.isfinite(reco_tau) & np.isfinite(truth_tau)

        before_tau = np.full(len(reco_tau), np.nan, dtype=np.float64)
        selected_indices = np.flatnonzero(finite)
        selected_with_before += int(selected_indices.size)
        for index in selected_indices:
            value = before_map.get((int(runs[index]), int(events[index])))
            if value is not None:
                before_tau[index] = value
                matched_before += 1

        event_hash = runs * 1_000_003 + events + file_index * 9_176
        derivation_split = (event_hash % 2) == 0

        total_t_entries += int(t_tree.num_entries)
        total_selected += int(np.count_nonzero(selected))
        reco_tau_parts.append(reco_tau[finite])
        truth_tau_parts.append(truth_tau[finite])
        before_tau_parts.append(before_tau[finite])
        split_parts.append(derivation_split[finite])
        source_files.append(
            {
                "file": record["name"],
                "entries_t": int(t_tree.num_entries),
                "selected_passesAll": int(np.count_nonzero(selected)),
                "selected_finite_pairs": int(np.count_nonzero(finite)),
                "before_truth_key_matches": int(np.count_nonzero(np.isfinite(before_tau[finite]))),
            }
        )

    reco = np.concatenate(reco_tau_parts)
    truth = np.concatenate(truth_tau_parts)
    before = np.concatenate(before_tau_parts)
    derivation = np.concatenate(split_parts)
    validation = ~derivation
    return {
        "reco_tau": reco,
        "truth_tau": truth,
        "before_tau": before,
        "derivation_mask": derivation,
        "validation_mask": validation,
        "summary": {
            "source_files": source_files,
            "total_t_entries": total_t_entries,
            "total_passesAll": total_selected,
            "selected_finite_pairs": int(reco.size),
            "derivation_pairs": int(np.count_nonzero(derivation)),
            "validation_pairs": int(np.count_nonzero(validation)),
            "tgenBefore_matched_pairs": matched_before,
            "tgenBefore_match_fraction": matched_before / selected_with_before if selected_with_before else None,
        },
    }


def bin_indices(values: np.ndarray, edges: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    indices = np.searchsorted(edges, values, side="right") - 1
    valid = (indices >= 0) & (indices < len(edges) - 1)
    return indices, valid


def response_matrix(
    reco_tau: np.ndarray,
    truth_tau: np.ndarray,
    weights: np.ndarray | None = None,
) -> tuple[np.ndarray, np.ndarray]:
    reco_bins, reco_valid = bin_indices(reco_tau, TAU_BINS)
    truth_bins, truth_valid = bin_indices(truth_tau, TAU_BINS)
    valid = reco_valid & truth_valid
    matrix = np.zeros((len(TAU_BINS) - 1, len(TAU_BINS) - 1), dtype=np.float64)
    sumw2 = np.zeros_like(matrix)
    if weights is None:
        w = np.ones(np.count_nonzero(valid), dtype=np.float64)
    else:
        w = weights[valid]
    np.add.at(matrix, (reco_bins[valid], truth_bins[valid]), w)
    np.add.at(sumw2, (reco_bins[valid], truth_bins[valid]), w * w)
    return matrix, sumw2


def correction_from_matrix(matrix: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    reco_counts = matrix.sum(axis=1)
    truth_counts = matrix.sum(axis=0)
    factors = np.divide(
        truth_counts,
        reco_counts,
        out=np.full_like(truth_counts, np.nan, dtype=np.float64),
        where=reco_counts > 0,
    )
    variance = np.full_like(factors, np.nan, dtype=np.float64)
    valid = (truth_counts > 0) & (reco_counts > 0)
    variance[valid] = factors[valid] * factors[valid] * (
        1.0 / truth_counts[valid] + 1.0 / reco_counts[valid]
    )
    return factors, np.sqrt(variance)


def corrected_counts(reco_counts: np.ndarray, factors: np.ndarray) -> np.ndarray:
    return np.where(np.isfinite(factors), reco_counts * factors, np.nan)


def count_covariance_from_bootstrap(
    derivation_matrix: np.ndarray,
    validation_matrix: np.ndarray,
    rng: np.random.Generator,
) -> tuple[np.ndarray, np.ndarray]:
    deriv_flat = derivation_matrix.ravel()
    val_flat = validation_matrix.ravel()
    if deriv_flat.sum() <= 0 or val_flat.sum() <= 0:
        raise RuntimeError("Cannot bootstrap empty response matrices")
    deriv_prob = deriv_flat / deriv_flat.sum()
    val_prob = val_flat / val_flat.sum()
    replicas = []
    for _ in range(BOOTSTRAP_REPLICAS):
        deriv_draw = rng.multinomial(int(round(deriv_flat.sum())), deriv_prob).reshape(derivation_matrix.shape)
        val_draw = rng.multinomial(int(round(val_flat.sum())), val_prob).reshape(validation_matrix.shape)
        factors, _ = correction_from_matrix(deriv_draw.astype(np.float64))
        replicas.append(corrected_counts(val_draw.sum(axis=1), factors))
    replica_array = np.asarray(replicas, dtype=np.float64)
    covariance = np.cov(replica_array, rowvar=False, ddof=1)
    return replica_array, covariance


def density_from_counts(counts: np.ndarray) -> np.ndarray:
    widths = np.diff(TAU_BINS)
    total = np.nansum(counts)
    if total <= 0:
        return np.full_like(counts, np.nan, dtype=np.float64)
    return counts / (total * widths)


def density_covariance(counts: np.ndarray, count_covariance: np.ndarray) -> np.ndarray:
    widths = np.diff(TAU_BINS)
    total = float(np.nansum(counts))
    jacobian = np.zeros((len(counts), len(counts)), dtype=np.float64)
    for i in range(len(counts)):
        for j in range(len(counts)):
            jacobian[i, j] = (((1.0 if i == j else 0.0) * total) - counts[i]) / (
                total * total * widths[i]
            )
    return jacobian @ count_covariance @ jacobian.T


def covariance_diagnostics(covariance: np.ndarray, drop_last: bool = False) -> dict[str, Any]:
    matrix = 0.5 * (covariance + covariance.T)
    if drop_last and matrix.shape[0] > 1:
        matrix = matrix[:-1, :-1]
    eigenvalues = np.linalg.eigvalsh(matrix)
    tolerance = 1.0e-9 * max(1.0, float(np.max(np.abs(eigenvalues))) if eigenvalues.size else 1.0)
    positive = eigenvalues[eigenvalues > tolerance]
    condition = float(np.max(positive) / np.min(positive)) if positive.size >= 2 else None
    return {
        "min_eigenvalue": float(np.min(eigenvalues)) if eigenvalues.size else None,
        "max_eigenvalue": float(np.max(eigenvalues)) if eigenvalues.size else None,
        "eigenvalues": eigenvalues,
        "psd_tolerance": tolerance,
        "is_psd_with_tolerance": bool(eigenvalues.size and np.min(eigenvalues) >= -tolerance),
        "condition_number_positive_eigenvalues": condition,
        "rank": int(np.linalg.matrix_rank(matrix, tol=tolerance)),
    }


def covariance_reduced_trace(covariance: np.ndarray, drop_index: int | None = -1) -> float:
    matrix = covariance
    if drop_index is not None:
        matrix = np.delete(np.delete(matrix, drop_index, axis=0), drop_index, axis=1)
    return float(np.trace(matrix))


def leading_eigenmodes(covariance: np.ndarray, n_modes: int = 3, drop_last: bool = True) -> list[dict[str, Any]]:
    matrix = 0.5 * (covariance + covariance.T)
    if drop_last and matrix.shape[0] > 1:
        matrix = matrix[:-1, :-1]
    eigenvalues, eigenvectors = np.linalg.eigh(matrix)
    order = np.argsort(eigenvalues)[::-1]
    modes = []
    for rank, index in enumerate(order[:n_modes], start=1):
        modes.append(
            {
                "rank": rank,
                "mode_index": int(index),
                "eigenvalue": float(eigenvalues[index]),
                "eigenvector_reduced": eigenvectors[:, index],
            }
        )
    return modes


def normalization_null_basis(widths: np.ndarray) -> np.ndarray:
    constraint = np.asarray(widths, dtype=np.float64)
    constraint = constraint / np.linalg.norm(constraint)
    _, _, vt = np.linalg.svd(constraint[np.newaxis, :], full_matrices=True)
    return vt[1:].T


def chi2_sum_zero_projection(diff: np.ndarray, covariance: np.ndarray) -> dict[str, Any]:
    basis = normalization_null_basis(np.diff(TAU_BINS))
    vector = basis.T @ diff
    matrix = basis.T @ covariance @ basis
    sym = 0.5 * (matrix + matrix.T)
    diagnostics = covariance_diagnostics(sym)
    if diagnostics["rank"] <= 0:
        return {"chi2": None, "ndf": 0, "p_value": None, "status": "invalid_covariance"}
    inv = np.linalg.pinv(sym, rcond=1.0e-10)
    chi2 = float(vector @ inv @ vector)
    ndf = int(diagnostics["rank"])
    return {
        "chi2": chi2,
        "ndf": ndf,
        "chi2_ndf": chi2 / ndf if ndf else None,
        "p_value": float(stats.chi2.sf(chi2, ndf)) if ndf else None,
        "status": "computed",
        "basis": "orthonormal_null_space_of_bin_width_constraint",
        "covariance_diagnostics": diagnostics,
    }


def chi2_drop_bin(diff: np.ndarray, covariance: np.ndarray, drop_index: int) -> dict[str, Any]:
    vector = np.delete(diff, drop_index)
    matrix = np.delete(np.delete(covariance, drop_index, axis=0), drop_index, axis=1)
    sym = 0.5 * (matrix + matrix.T)
    diagnostics = covariance_diagnostics(sym)
    if diagnostics["rank"] <= 0:
        return {"chi2": None, "ndf": 0, "p_value": None, "status": "invalid_covariance"}
    inv = np.linalg.pinv(sym, rcond=1.0e-10)
    chi2 = float(vector @ inv @ vector)
    ndf = int(diagnostics["rank"])
    return {
        "drop_bin_index": int(drop_index),
        "drop_bin_range": [float(TAU_BINS[drop_index]), float(TAU_BINS[drop_index + 1])],
        "chi2": chi2,
        "ndf": ndf,
        "chi2_ndf": chi2 / ndf if ndf else None,
        "p_value": float(stats.chi2.sf(chi2, ndf)) if ndf else None,
        "status": "computed",
        "condition_number_positive_eigenvalues": diagnostics["condition_number_positive_eigenvalues"],
    }


def drop_bin_scan(diff: np.ndarray, covariance: np.ndarray) -> dict[str, Any]:
    rows = [chi2_drop_bin(diff, covariance, index) for index in range(len(diff))]
    chi2_values = np.asarray([row["chi2"] for row in rows if row["chi2"] is not None], dtype=np.float64)
    p_values = np.asarray([row["p_value"] for row in rows if row["p_value"] is not None], dtype=np.float64)
    return {
        "rows": rows,
        "chi2_min": float(np.min(chi2_values)) if chi2_values.size else None,
        "chi2_max": float(np.max(chi2_values)) if chi2_values.size else None,
        "chi2_relative_spread": float((np.max(chi2_values) - np.min(chi2_values)) / np.mean(chi2_values))
        if chi2_values.size and np.mean(chi2_values) != 0
        else None,
        "p_value_min": float(np.min(p_values)) if p_values.size else None,
        "p_value_max": float(np.max(p_values)) if p_values.size else None,
    }


def chi2_with_covariance(diff: np.ndarray, covariance: np.ndarray, drop_last: bool = True) -> dict[str, Any]:
    vector = diff[:-1] if drop_last else diff
    matrix = covariance[:-1, :-1] if drop_last else covariance
    sym = 0.5 * (matrix + matrix.T)
    diagnostics = covariance_diagnostics(sym)
    if diagnostics["rank"] <= 0:
        return {"chi2": None, "ndf": 0, "p_value": None, "status": "invalid_covariance"}
    inv = np.linalg.pinv(sym, rcond=1.0e-10)
    chi2 = float(vector @ inv @ vector)
    ndf = int(diagnostics["rank"])
    return {
        "chi2": chi2,
        "ndf": ndf,
        "chi2_ndf": chi2 / ndf if ndf else None,
        "p_value": float(stats.chi2.sf(chi2, ndf)) if ndf else None,
        "status": "computed",
    }


def diagonal_chi2(diff: np.ndarray, covariance: np.ndarray, drop_last: bool = True) -> dict[str, Any]:
    vector = diff[:-1] if drop_last else diff
    diag = np.diag(covariance[:-1, :-1] if drop_last else covariance)
    valid = diag > 0
    if not np.any(valid):
        return {"chi2": None, "ndf": 0, "p_value": None}
    chi2 = float(np.sum(vector[valid] * vector[valid] / diag[valid]))
    ndf = int(np.count_nonzero(valid))
    return {
        "chi2": chi2,
        "ndf": ndf,
        "chi2_ndf": chi2 / ndf if ndf else None,
        "p_value": float(stats.chi2.sf(chi2, ndf)) if ndf else None,
    }


def pull_rms(pulls: np.ndarray, drop_last: bool = True) -> float | None:
    values = pulls[:-1] if drop_last else pulls
    finite = values[np.isfinite(values)]
    if finite.size == 0:
        return None
    return float(np.sqrt(np.mean(finite * finite)))


def nnls_unfold(derivation_matrix: np.ndarray, reco_counts: np.ndarray) -> dict[str, Any]:
    truth_counts = derivation_matrix.sum(axis=0)
    response = np.divide(
        derivation_matrix,
        truth_counts[np.newaxis, :],
        out=np.zeros_like(derivation_matrix, dtype=np.float64),
        where=truth_counts[np.newaxis, :] > 0,
    )
    solution, residual_norm = optimize.nnls(response, reco_counts)
    return {
        "method": "non-negative least squares inversion of P(reco bin | truth bin)",
        "unfolded_counts": solution,
        "residual_norm": float(residual_norm),
        "response_column_sums": response.sum(axis=0),
    }


def stress_from_weights(
    validation_reco_tau: np.ndarray,
    validation_truth_tau: np.ndarray,
    factors: np.ndarray,
    factor_uncertainty: np.ndarray,
    weights: np.ndarray,
    label: str,
) -> dict[str, Any]:
    matrix, sumw2 = response_matrix(validation_reco_tau, validation_truth_tau, weights)
    reco_counts = matrix.sum(axis=1)
    reco_sumw2 = sumw2.sum(axis=1)
    truth_counts = matrix.sum(axis=0)
    truth_sumw2 = sumw2.sum(axis=0)
    corrected = corrected_counts(reco_counts, factors)
    reco_variance_counts = factors * factors * reco_sumw2
    factor_variance_counts = reco_counts * reco_counts * factor_uncertainty * factor_uncertainty
    truth_variance_counts = truth_sumw2
    variance_counts = reco_variance_counts + factor_variance_counts + truth_variance_counts
    count_cov = np.diag(np.where(np.isfinite(variance_counts), variance_counts, 0.0))
    corrected_density = density_from_counts(corrected)
    truth_density = density_from_counts(truth_counts)
    density_cov = density_covariance(corrected, count_cov)
    diff = corrected_density - truth_density
    full_chi2 = chi2_with_covariance(diff, density_cov, drop_last=True)
    sigma = np.sqrt(np.diag(density_cov))
    pulls = np.divide(diff, sigma, out=np.zeros_like(diff), where=sigma > 0)
    return {
        "label": label,
        "min_weight": float(np.min(weights)),
        "max_weight": float(np.max(weights)),
        "corrected_density": corrected_density,
        "truth_density": truth_density,
        "closure_difference_density": diff,
        "pulls": pulls,
        "pull_rms_reduced": pull_rms(pulls, drop_last=True),
        "max_abs_pull": float(np.max(np.abs(pulls[np.isfinite(pulls)]))) if pulls.size else None,
        "full_covariance_chi2": full_chi2,
        "passes": bool(
            (full_chi2.get("p_value") is not None and full_chi2["p_value"] > 0.05)
            and np.max(np.abs(pulls[np.isfinite(pulls)])) < 5.0
        ),
    }


def weighted_stress(
    validation_reco_tau: np.ndarray,
    validation_truth_tau: np.ndarray,
    factors: np.ndarray,
    factor_uncertainty: np.ndarray,
    amplitude: float,
) -> dict[str, Any]:
    mean_tau = float(np.mean(validation_truth_tau))
    scale = float(np.max(np.abs(validation_truth_tau - mean_tau)))
    z = (validation_truth_tau - mean_tau) / scale if scale > 0 else np.zeros_like(validation_truth_tau)
    weights = 1.0 + amplitude * z
    matrix, sumw2 = response_matrix(validation_reco_tau, validation_truth_tau, weights)
    reco_counts = matrix.sum(axis=1)
    reco_sumw2 = sumw2.sum(axis=1)
    truth_counts = matrix.sum(axis=0)
    truth_sumw2 = sumw2.sum(axis=0)
    corrected = corrected_counts(reco_counts, factors)
    reco_variance_counts = factors * factors * reco_sumw2
    factor_variance_counts = reco_counts * reco_counts * factor_uncertainty * factor_uncertainty
    truth_variance_counts = truth_sumw2
    variance_counts = reco_variance_counts + factor_variance_counts + truth_variance_counts
    count_cov = np.diag(np.where(np.isfinite(variance_counts), variance_counts, 0.0))
    corrected_density = density_from_counts(corrected)
    truth_density = density_from_counts(truth_counts)
    density_cov = density_covariance(corrected, count_cov)
    reco_density_cov = density_covariance(
        corrected,
        np.diag(np.where(np.isfinite(reco_variance_counts), reco_variance_counts, 0.0)),
    )
    factor_density_cov = density_covariance(
        corrected,
        np.diag(np.where(np.isfinite(factor_variance_counts), factor_variance_counts, 0.0)),
    )
    truth_density_cov = density_covariance(
        truth_counts,
        np.diag(np.where(np.isfinite(truth_variance_counts), truth_variance_counts, 0.0)),
    )
    diff = corrected_density - truth_density
    full_chi2 = chi2_with_covariance(diff, density_cov, drop_last=True)
    chi2 = diagonal_chi2(diff, density_cov, drop_last=True)
    sigma = np.sqrt(np.diag(density_cov))
    pulls = np.divide(diff, sigma, out=np.zeros_like(diff), where=sigma > 0)
    reco_sigma = np.sqrt(np.clip(np.diag(reco_density_cov), 0.0, None))
    factor_sigma = np.sqrt(np.clip(np.diag(factor_density_cov), 0.0, None))
    truth_sigma = np.sqrt(np.clip(np.diag(truth_density_cov), 0.0, None))
    pull_rms_full = pull_rms(pulls, drop_last=True)
    max_abs_pull = float(np.max(np.abs(pulls[np.isfinite(pulls)]))) if pulls.size else None
    variance_sum = float(np.nansum(np.diag(density_cov[:-1, :-1])))
    component_sums = {
        "corrected_reco_weighted_counts": float(np.nansum(np.diag(reco_density_cov[:-1, :-1]))),
        "correction_factor_uncertainty": float(np.nansum(np.diag(factor_density_cov[:-1, :-1]))),
        "weighted_truth_reference_counts": float(np.nansum(np.diag(truth_density_cov[:-1, :-1]))),
    }
    dominant_component = max(component_sums, key=component_sums.get) if component_sums else None
    return {
        "amplitude": amplitude,
        "weight_formula": "1 + amplitude * (tau_truth - mean_tau_truth) / max_abs_deviation",
        "min_weight": float(np.min(weights)),
        "max_weight": float(np.max(weights)),
        "corrected_density": corrected_density,
        "truth_density": truth_density,
        "closure_difference_density": diff,
        "pulls": pulls,
        "pull_rms_reduced": pull_rms_full,
        "full_covariance_chi2": full_chi2,
        "diagonal_chi2": chi2,
        "diagonal_chi2_role": "diagnostic_only",
        "max_abs_pull": max_abs_pull,
        "coverage_diagnostics": {
            "pull_rms_threshold": 0.7,
            "status": "overcovered" if pull_rms_full is not None and pull_rms_full < 0.7 else "nominal",
            "variance_trace_reduced": variance_sum,
            "variance_trace_components_reduced": component_sums,
            "dominant_variance_component_reduced": dominant_component,
            "component_fraction_reduced": {
                key: value / variance_sum if variance_sum > 0 else None
                for key, value in component_sums.items()
            },
            "median_sigma_components_reduced": {
                "corrected_reco_weighted_counts": float(np.nanmedian(reco_sigma[:-1])),
                "correction_factor_uncertainty": float(np.nanmedian(factor_sigma[:-1])),
                "weighted_truth_reference_counts": float(np.nanmedian(truth_sigma[:-1])),
                "total": float(np.nanmedian(sigma[:-1])),
            },
            "interpretation": "Pull RMS below 0.7 reflects limited resolving power for these smooth truth-shape tilts once validation-target statistics, corrected reco statistics, and correction-factor uncertainty are all included.",
        },
        "passes": bool(
            (full_chi2.get("p_value") is not None and full_chi2["p_value"] > 0.05)
            and (max_abs_pull is not None and max_abs_pull < 5.0)
        ),
    }


def migration_stress(
    validation_reco_tau: np.ndarray,
    validation_truth_tau: np.ndarray,
    factors: np.ndarray,
    factor_uncertainty: np.ndarray,
    scale: float,
) -> dict[str, Any]:
    shifted_reco = validation_truth_tau + (1.0 + scale) * (validation_reco_tau - validation_truth_tau)
    shifted_reco = np.clip(shifted_reco, TAU_BINS[0] + 1.0e-12, TAU_BINS[-1] - 1.0e-12)
    weights = np.ones_like(shifted_reco)
    result = stress_from_weights(
        shifted_reco,
        validation_truth_tau,
        factors,
        factor_uncertainty,
        weights,
        f"migration_residual_scale_{scale:+.2f}",
    )
    matrix, _ = response_matrix(shifted_reco, validation_truth_tau)
    result.update(
        {
            "scale": scale,
            "definition": "MC-only diagnostic: scale validation reco-minus-truth tau residuals before applying frozen bin-by-bin correction.",
            "response_diagonal_fraction": float(np.trace(matrix) / np.sum(matrix)),
        }
    )
    return result


def local_shape_stress_suite(
    validation_reco_tau: np.ndarray,
    validation_truth_tau: np.ndarray,
    factors: np.ndarray,
    factor_uncertainty: np.ndarray,
) -> dict[str, Any]:
    truth_bins, truth_valid = bin_indices(validation_truth_tau, TAU_BINS)
    rows = []
    for sign in (-1.0, 1.0):
        for index in range(len(TAU_BINS) - 1):
            weights = np.ones_like(validation_truth_tau)
            mask = truth_valid & (truth_bins == index)
            weights[mask] = 1.0 + sign * LOCAL_SHAPE_STRESS_AMPLITUDE
            result = stress_from_weights(
                validation_reco_tau,
                validation_truth_tau,
                factors,
                factor_uncertainty,
                weights,
                f"local_bin_{index}_{'up' if sign > 0 else 'down'}",
            )
            rows.append(
                {
                    "bin_index": index,
                    "bin_range": [float(TAU_BINS[index]), float(TAU_BINS[index + 1])],
                    "relative_weight_shift": float(sign * LOCAL_SHAPE_STRESS_AMPLITUDE),
                    "full_covariance_chi2": result["full_covariance_chi2"],
                    "pull_rms_reduced": result["pull_rms_reduced"],
                    "max_abs_pull": result["max_abs_pull"],
                    "passes": result["passes"],
                }
            )
    max_pull_row = max(rows, key=lambda row: row["max_abs_pull"] or -np.inf)
    min_p_row = min(rows, key=lambda row: row["full_covariance_chi2"].get("p_value") or 1.0)
    return {
        "definition": "MC-only diagnostic: independently shift each truth tau bin by +/-20% before applying frozen bin-by-bin correction.",
        "amplitude": LOCAL_SHAPE_STRESS_AMPLITUDE,
        "rows": rows,
        "worst_max_abs_pull": max_pull_row,
        "worst_p_value": min_p_row,
        "all_pass": bool(all(row["passes"] for row in rows)),
        "status": "validation_only_not_added_to_total_covariance",
    }


def correlation_from_covariance(covariance: np.ndarray) -> np.ndarray:
    sigma = np.sqrt(np.clip(np.diag(covariance), 0.0, None))
    denom = np.outer(sigma, sigma)
    return np.divide(covariance, denom, out=np.zeros_like(covariance), where=denom > 0)


def response_condition_diagnostics(matrix: np.ndarray) -> dict[str, Any]:
    truth_counts = matrix.sum(axis=0)
    response = np.divide(
        matrix,
        truth_counts[np.newaxis, :],
        out=np.zeros_like(matrix, dtype=np.float64),
        where=truth_counts[np.newaxis, :] > 0,
    )
    singular_values = np.linalg.svd(response, compute_uv=False)
    positive = singular_values[singular_values > 1.0e-12]
    return {
        "diagonal_fraction": float(np.trace(matrix) / np.sum(matrix)) if np.sum(matrix) > 0 else None,
        "off_diagonal_fraction": float(1.0 - np.trace(matrix) / np.sum(matrix)) if np.sum(matrix) > 0 else None,
        "row_counts_detector": matrix.sum(axis=1),
        "column_counts_particle": truth_counts,
        "column_normalized_response": response,
        "singular_values": singular_values,
        "condition_number_positive_singular_values": float(np.max(positive) / np.min(positive))
        if positive.size >= 2
        else None,
        "min_column_count": float(np.min(truth_counts)) if truth_counts.size else None,
        "max_column_count": float(np.max(truth_counts)) if truth_counts.size else None,
    }


def covariance_source_payload(
    name: str,
    variation_size_source: str,
    status: str,
    included_in_total: bool,
    covariance: np.ndarray,
    shift: np.ndarray | None = None,
) -> dict[str, Any]:
    impact = np.sqrt(np.clip(np.diag(covariance), 0.0, None))
    return {
        "name": name,
        "variation_size_source": variation_size_source,
        "status": status,
        "included_in_total_covariance": included_in_total,
        "shift_density": shift,
        "covariance_density": covariance,
        "impact_density": impact,
        "max_abs_impact_density": float(np.max(np.abs(impact))) if impact.size else None,
        "reduced_trace_drop_last": covariance_reduced_trace(covariance, drop_index=-1),
        "diagnostics_reduced_drop_last": covariance_diagnostics(covariance, drop_last=True),
        "leading_eigenmodes_reduced_drop_last": leading_eigenmodes(covariance, n_modes=3, drop_last=True),
    }


def build_covariance_decomposition(
    stat_cov: np.ndarray,
    method_shift: np.ndarray,
    semantic_shift: np.ndarray,
    stress_shift: np.ndarray,
    total_cov: np.ndarray,
) -> dict[str, Any]:
    sources = [
        covariance_source_payload(
            "mc_statistical_correction_uncertainty",
            "500-replica MC category bootstrap of derivation response and validation reconstructed pseudo-data",
            "included_in_total",
            True,
            stat_cov,
        ),
        covariance_source_payload(
            "correction_method_migration_uncertainty",
            "measured density difference between bin-by-bin correction and NNLS response-matrix correction",
            "included_in_total_as_outer_product",
            True,
            np.outer(method_shift, method_shift),
            method_shift,
        ),
        covariance_source_payload(
            "truth_branch_semantics_uncertainty",
            "matched event-key density difference between tgenBefore and tgen truth branches",
            "included_in_total_as_outer_product_but_semantics_remain_blocker",
            True,
            np.outer(semantic_shift, semantic_shift),
            semantic_shift,
        ),
        covariance_source_payload(
            "stress_nonclosure_shape_dependence",
            "maximum MC-only graded smooth truth-shape stress residual across tested amplitudes",
            "validation_only_not_in_total",
            False,
            np.outer(stress_shift, stress_shift),
            stress_shift,
        ),
    ]
    included_sum = sum(
        (np.asarray(source["covariance_density"], dtype=np.float64) for source in sources if source["included_in_total_covariance"]),
        np.zeros_like(total_cov),
    )
    total_trace = covariance_reduced_trace(total_cov, drop_index=-1)
    for source in sources:
        source_trace = float(source["reduced_trace_drop_last"])
        source["fraction_of_total_reduced_trace"] = source_trace / total_trace if total_trace > 0 else None
        diag = np.diag(np.asarray(source["covariance_density"], dtype=np.float64))
        total_diag = np.diag(total_cov)
        source["fraction_of_total_diagonal_by_bin"] = np.divide(
            diag,
            total_diag,
            out=np.full_like(diag, np.nan, dtype=np.float64),
            where=total_diag > 0,
        )

    trace_flags = [
        {
            "name": source["name"],
            "fraction_of_total_reduced_trace": source["fraction_of_total_reduced_trace"],
        }
        for source in sources
        if source["included_in_total_covariance"]
        and source["fraction_of_total_reduced_trace"] is not None
        and source["fraction_of_total_reduced_trace"] > 0.80
    ]
    diag_flags = []
    for source in sources:
        if not source["included_in_total_covariance"]:
            continue
        fractions = np.asarray(source["fraction_of_total_diagonal_by_bin"], dtype=np.float64)
        flagged = np.flatnonzero(np.isfinite(fractions) & (fractions > 0.80))
        for index in flagged:
            diag_flags.append(
                {
                    "name": source["name"],
                    "bin_index": int(index),
                    "bin_range": [float(TAU_BINS[index]), float(TAU_BINS[index + 1])],
                    "fraction_of_total_diagonal": float(fractions[index]),
                }
            )

    return {
        "created_utc": created_utc(),
        "scope": "Phase 4a named covariance-source decomposition in normalized-density space",
        "normalization_constraint": "The density integrates to unity; reduced diagnostics drop the final bin unless stated otherwise.",
        "bin_edges_tau": TAU_BINS,
        "sources": sources,
        "included_total_source_names": [
            source["name"] for source in sources if source["included_in_total_covariance"]
        ],
        "total_covariance_density": total_cov,
        "sum_included_covariance_density": included_sum,
        "sum_reconstructs_total_max_abs_delta": float(np.max(np.abs(included_sum - total_cov))),
        "total_diagnostics_reduced_drop_last": covariance_diagnostics(total_cov, drop_last=True),
        "total_reduced_trace_drop_last": total_trace,
        "dominance_audit": {
            "trace_threshold": 0.80,
            "diagonal_threshold": 0.80,
            "single_source_reduced_trace_gt_threshold": trace_flags,
            "single_source_diagonal_gt_threshold": diag_flags,
            "status": "review_required" if trace_flags or diag_flags else "pass_no_single_included_source_above_threshold",
        },
    }


def build_reduced_covariance_diagnostics(
    closure_diff: np.ndarray,
    method_shift: np.ndarray,
    stat_cov: np.ndarray,
    total_cov: np.ndarray,
) -> dict[str, Any]:
    closure_drop_final = chi2_with_covariance(closure_diff, stat_cov, drop_last=True)
    closure_projection = chi2_sum_zero_projection(closure_diff, stat_cov)
    method_drop_final = chi2_with_covariance(method_shift, stat_cov, drop_last=True)
    method_projection = chi2_sum_zero_projection(method_shift, stat_cov)
    total_projection = chi2_sum_zero_projection(closure_diff, total_cov)
    return {
        "created_utc": created_utc(),
        "scope": "Reduced-covariance basis audit for normalized thrust densities",
        "constraint": "sum_i density_i * bin_width_i = 1",
        "current_nominal_basis": "drop_final_bin",
        "split_closure_stat_covariance": {
            "drop_final_bin": closure_drop_final,
            "drop_each_bin_scan": drop_bin_scan(closure_diff, stat_cov),
            "sum_zero_projection": closure_projection,
        },
        "alternative_method_shift_stat_covariance": {
            "drop_final_bin": method_drop_final,
            "drop_each_bin_scan": drop_bin_scan(method_shift, stat_cov),
            "sum_zero_projection": method_projection,
        },
        "split_closure_total_covariance_budget_diagnostic": {
            "drop_final_bin": chi2_with_covariance(closure_diff, total_cov, drop_last=True),
            "sum_zero_projection": total_projection,
        },
        "interpretation": "Drop-bin and projection bases are diagnostics of normalization-constraint handling; they are not tuned with 10 percent data.",
    }


def build_response_diagnostics(
    full_matrix: np.ndarray,
    derivation_matrix: np.ndarray,
    validation_matrix: np.ndarray,
    before_matrix: np.ndarray,
    factors: np.ndarray,
    factor_uncertainty: np.ndarray,
    alternative: dict[str, Any],
    method_shift: np.ndarray,
    semantic_shift: np.ndarray,
    split_summary: dict[str, Any],
) -> dict[str, Any]:
    before_total = float(np.sum(before_matrix))
    tgen_before_semantics = {
        "entry_count_semantics": "tgenBefore has more entries than t in local MC and is not entry-aligned; selected t events are matched by RunNo/EventNo keys.",
        "matched_selected_pairs": split_summary["tgenBefore_matched_pairs"],
        "match_fraction_selected_pairs": split_summary["tgenBefore_match_fraction"],
        "response_entries_in_bins": before_total,
        "density_shift_tgenBefore_minus_tgen": semantic_shift,
        "max_abs_density_shift": float(np.max(np.abs(semantic_shift))) if semantic_shift.size else None,
        "nominal_use_status": "not_promoted_to_nominal_without_archive_semantic_documentation",
    }
    return {
        "created_utc": created_utc(),
        "scope": "Response, correction, branch-semantics, and bin-by-bin adequacy audit",
        "no_tuning_guard": "No response, binning, method, covariance, or systematic choice in this artifact is selected using the 10 percent data p-value.",
        "observable": {
            "name": "tau = 1 - T",
            "detector_level_branch": "t/Thrust",
            "nominal_truth_branch": "tgen/Thrust",
            "alternative_truth_branch": "tgenBefore/Thrust event-key matched to selected t events",
        },
        "particle_level_definition_audit": [
            {
                "requirement": "stable particles with c tau > 10 mm",
                "status": "defined_by_D19_not_proven_by_local_branch_names",
                "evidence": "Phase 1 D19 and cited Rivet metadata define the target; local ROOT branch names do not document the lifetime threshold.",
            },
            {
                "requirement": "neutrinos and photons included",
                "status": "unresolved_for_local_truth_branches",
                "evidence": "Published ALEPH/Rivet context supports event-shape particle-level definitions, but local tgen/tgenBefore branch metadata do not independently prove inclusion.",
            },
            {
                "requirement": "full particle-level phase space with ISR/FSR convention",
                "status": "unresolved_for_final_alpha_s",
                "evidence": "tgen and tgenBefore are numerically identical in matched bins, but the archive-level ISR/FSR semantics remain undocumented.",
            },
        ],
        "nominal_t_to_tgen_response": response_condition_diagnostics(full_matrix),
        "derivation_response": response_condition_diagnostics(derivation_matrix),
        "validation_response": response_condition_diagnostics(validation_matrix),
        "tgenBefore_matched_response": response_condition_diagnostics(before_matrix),
        "tgenBefore_semantics": tgen_before_semantics,
        "correction_factor_diagnostics": {
            "correction_factors": factors,
            "correction_factor_uncertainties": factor_uncertainty,
            "min_factor": float(np.nanmin(factors)),
            "max_factor": float(np.nanmax(factors)),
            "max_relative_factor_uncertainty": float(np.nanmax(factor_uncertainty / factors)),
        },
        "bin_by_bin_adequacy": {
            "response_diagonal_fraction": float(np.trace(full_matrix) / np.sum(full_matrix)),
            "status": "adequate_for_phase4a_readiness_only_with_nnls_cross_check_and_covariance_component",
            "reason": "The diagonal fraction is far below unity, so bin-by-bin correction is not accepted without an explicit response-matrix alternative and method-difference covariance.",
            "nnls_residual_norm": alternative["residual_norm"],
            "nnls_difference_from_bin_by_bin_density": method_shift,
            "max_abs_nnls_difference_density": float(np.max(np.abs(method_shift))),
            "condition_note": "Final alpha_s remains blocked until theory, hadronization, and truth semantics are resolved.",
        },
    }


def build_detector_cascade_audit() -> dict[str, Any]:
    comparison_path = PHASE4B_RESULTS / "partial_validation_comparisons.json"
    partition_path = PHASE4B_RESULTS / "partial_thrust_partition_diagnostics.json"
    if not comparison_path.exists() or not partition_path.exists():
        return {
            "created_utc": created_utc(),
            "scope": "Phase 4b detector-level cascade diagnostic",
            "status": "phase4b_evidence_not_available",
            "used_for_nominal_phase4a_model": False,
        }
    comparisons = read_json(comparison_path)
    partitions = read_json(partition_path)
    rows = []
    for name in ("peak", "1994_near_peak"):
        thrust = partitions["partitions"][name]["thrust"]
        ratio = np.asarray(thrust["detector_selected_data_over_phase4a_mc_ratio"], dtype=np.float64)
        rows.append(
            {
                "partition": name,
                "role": thrust["role"],
                "detector_data_mc_ratio": ratio,
                "min_ratio": float(np.nanmin(ratio)),
                "max_ratio": float(np.nanmax(ratio)),
                "tail_0p16_0p30_ratios": {
                    "0.16-0.20": float(ratio[7]),
                    "0.20-0.30": float(ratio[8]),
                },
                "corrected_validation_status": comparisons["partition_comparisons"][name]["status"],
                "corrected_chi2_vs_phase4a_truth": comparisons["partition_comparisons"][name][
                    "full_covariance_chi2_vs_phase4a_truth"
                ],
            }
        )
    peak = next(row for row in rows if row["partition"] == "peak")
    near_peak = next(row for row in rows if row["partition"] == "1994_near_peak")
    cascade = (
        peak["corrected_chi2_vs_phase4a_truth"]["p_value"] is not None
        and peak["corrected_chi2_vs_phase4a_truth"]["p_value"] < 0.05
        and near_peak["corrected_chi2_vs_phase4a_truth"]["p_value"] is not None
        and near_peak["corrected_chi2_vs_phase4a_truth"]["p_value"] < 0.05
        and (
            peak["tail_0p16_0p30_ratios"]["0.16-0.20"] < 0.95
            or peak["tail_0p16_0p30_ratios"]["0.20-0.30"] < 0.95
        )
    )
    return {
        "created_utc": created_utc(),
        "scope": "Phase 4b detector-level cascade diagnostic",
        "used_for_nominal_phase4a_model": False,
        "no_tuning_guard": "The 10 percent data are used only to diagnose whether the validation failure is already visible before correction.",
        "rows": rows,
        "status": "phase3_cascade_recommended" if cascade else "no_phase3_cascade_recommended_from_detector_ratios",
        "recommendation": (
            "Open a Phase 3 regression before further Phase 4b approval: peak and 1994_near_peak corrected validations fail, and the peak detector-level tail deficit is already visible before applying Phase 4a correction."
            if cascade
            else "Do not open Phase 3 regression based on this detector-level diagnostic alone."
        ),
        "source_paths": [str(comparison_path.relative_to(ROOT)), str(partition_path.relative_to(ROOT))],
    }


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    RESULTS.mkdir(parents=True, exist_ok=True)
    records = mc_records()
    if not records:
        raise RuntimeError("No MC records with t/tgen/tgenBefore trees found")
    log.info("Loading thrust pairs from %s MC files", len(records))
    pairs = load_pairs(records)
    reco_tau = pairs["reco_tau"]
    truth_tau = pairs["truth_tau"]
    before_tau = pairs["before_tau"]
    derivation_mask = pairs["derivation_mask"]
    validation_mask = pairs["validation_mask"]

    derivation_matrix, _ = response_matrix(reco_tau[derivation_mask], truth_tau[derivation_mask])
    validation_matrix, _ = response_matrix(reco_tau[validation_mask], truth_tau[validation_mask])
    full_matrix = derivation_matrix + validation_matrix
    factors, factor_uncertainty = correction_from_matrix(derivation_matrix)

    reco_validation = validation_matrix.sum(axis=1)
    truth_validation = validation_matrix.sum(axis=0)
    expected_counts = corrected_counts(reco_validation, factors)
    rng = np.random.default_rng(RANDOM_SEED)
    bootstrap_replicas, bootstrap_cov_counts = count_covariance_from_bootstrap(
        derivation_matrix,
        validation_matrix,
        rng,
    )
    stat_density_cov = density_covariance(expected_counts, bootstrap_cov_counts)
    expected_density = density_from_counts(expected_counts)
    truth_density = density_from_counts(truth_validation)

    alternative = nnls_unfold(derivation_matrix, reco_validation)
    alternative_counts = np.asarray(alternative["unfolded_counts"], dtype=np.float64)
    alternative_density = density_from_counts(alternative_counts)
    method_shift_density = alternative_density - expected_density

    before_mask = validation_mask & np.isfinite(before_tau)
    before_matrix, _ = response_matrix(reco_tau[before_mask], before_tau[before_mask])
    before_full_matrix, _ = response_matrix(reco_tau[np.isfinite(before_tau)], before_tau[np.isfinite(before_tau)])
    before_truth_density = density_from_counts(before_matrix.sum(axis=0))
    semantic_shift_density = before_truth_density - density_from_counts(
        response_matrix(reco_tau[before_mask], truth_tau[before_mask])[0].sum(axis=0)
    )

    method_cov_density = np.outer(method_shift_density, method_shift_density)
    semantic_cov_density = np.outer(semantic_shift_density, semantic_shift_density)
    total_density_cov = stat_density_cov + method_cov_density + semantic_cov_density
    total_count_cov = bootstrap_cov_counts

    closure_diff = expected_density - truth_density
    closure_full = chi2_with_covariance(closure_diff, stat_density_cov, drop_last=True)
    closure_diag = diagonal_chi2(closure_diff, stat_density_cov, drop_last=True)
    closure_sigma = np.sqrt(np.clip(np.diag(stat_density_cov), 0.0, None))
    closure_pulls = np.divide(
        closure_diff,
        closure_sigma,
        out=np.zeros_like(closure_diff),
        where=closure_sigma > 0,
    )

    validation_reco_tau = reco_tau[validation_mask]
    validation_truth_tau = truth_tau[validation_mask]
    stress_tests = [
        weighted_stress(validation_reco_tau, validation_truth_tau, factors, factor_uncertainty, amplitude)
        for amplitude in STRESS_AMPLITUDES
    ]
    migration_stress_tests = [
        migration_stress(validation_reco_tau, validation_truth_tau, factors, factor_uncertainty, scale)
        for scale in MIGRATION_STRESS_SCALES
    ]
    local_shape_stress = local_shape_stress_suite(
        validation_reco_tau,
        validation_truth_tau,
        factors,
        factor_uncertainty,
    )
    stress_shift_density = np.asarray(
        [
            max(abs(float(test["closure_difference_density"][i])) for test in stress_tests)
            for i in range(len(TAU_BINS) - 1)
        ],
        dtype=np.float64,
    )

    normalized_cov_diag = covariance_diagnostics(stat_density_cov)
    reduced_cov_diag = covariance_diagnostics(stat_density_cov, drop_last=True)
    total_cov_diag = covariance_diagnostics(total_density_cov, drop_last=True)
    method_comparison = chi2_with_covariance(method_shift_density, total_density_cov, drop_last=True)
    method_comparison_stat = chi2_with_covariance(method_shift_density, stat_density_cov, drop_last=True)
    max_method_pull = float(
        np.max(
            np.abs(
                np.divide(
                    method_shift_density,
                    np.sqrt(np.clip(np.diag(stat_density_cov), 0.0, None)),
                    out=np.zeros_like(method_shift_density),
                    where=np.diag(stat_density_cov) > 0,
                )
            )
        )
    )

    covariance_decomposition = build_covariance_decomposition(
        stat_density_cov,
        method_shift_density,
        semantic_shift_density,
        stress_shift_density,
        total_density_cov,
    )
    response_diagnostics = build_response_diagnostics(
        full_matrix,
        derivation_matrix,
        validation_matrix,
        before_full_matrix,
        factors,
        factor_uncertainty,
        alternative,
        method_shift_density,
        semantic_shift_density,
        pairs["summary"],
    )
    reduced_covariance_audit = build_reduced_covariance_diagnostics(
        closure_diff,
        method_shift_density,
        stat_density_cov,
        total_density_cov,
    )
    detector_cascade_audit = build_detector_cascade_audit()

    result = {
        "created_utc": created_utc(),
        "scope": "Phase 4a MC-only expected thrust correction; no real-data result",
        "observable": {
            "name": "tau = 1 - T",
            "particle_level_definition": "Phase 1 D19: stable particles with c tau > 10 mm, neutrinos and photons included, full particle-level phase space, ISR selection matching, FSR inclusion.",
            "detector_level_branch": "t/Thrust",
            "truth_level_branch": "tgen/Thrust",
            "truth_semantics_status": "numerically cross-checked with tgenBefore, but archive-documentation semantics remain unresolved for final alpha_s",
        },
        "random_seed": RANDOM_SEED,
        "bootstrap_replicas": BOOTSTRAP_REPLICAS,
        "bin_edges_tau": TAU_BINS,
        "bin_centers_tau": 0.5 * (TAU_BINS[:-1] + TAU_BINS[1:]),
        "bin_widths_tau": np.diff(TAU_BINS),
        "split_summary": pairs["summary"],
        "response_matrix_reco_rows_truth_columns": full_matrix,
        "derivation_response_matrix": derivation_matrix,
        "validation_response_matrix": validation_matrix,
        "response_diagonal_fraction": float(np.trace(full_matrix) / np.sum(full_matrix)),
        "correction_factors": factors,
        "correction_factor_uncertainties": factor_uncertainty,
        "validation_reco_counts": reco_validation,
        "validation_truth_counts": truth_validation,
        "corrected_expected_counts": expected_counts,
        "corrected_expected_density": expected_density,
        "validation_truth_density": truth_density,
        "stat_covariance_density": stat_density_cov,
        "total_covariance_density": total_density_cov,
        "total_correlation_density": correlation_from_covariance(total_density_cov),
        "bootstrap_covariance_counts": bootstrap_cov_counts,
        "named_covariance_sources_path": str((RESULTS / "thrust_covariance_decomposition.json").relative_to(ROOT)),
        "response_diagnostics_path": str((RESULTS / "thrust_response_diagnostics.json").relative_to(ROOT)),
        "systematic_components": {
            "correction_method_density_shift": method_shift_density,
            "truth_tree_semantics_density_shift": semantic_shift_density,
            "included_in_total_covariance": ["correction_method_density_shift", "truth_tree_semantics_density_shift"],
            "stress_nonclosure": "reported as validation, not added as a systematic component",
        },
        "alpha_s_status": {
            "quoted": False,
            "reason": "Corrected thrust validation is preparation-level and perturbative theory, fit range, and hadronization/nonperturbative corrections are not implemented in this executor pass.",
        },
    }

    validation = {
        "created_utc": created_utc(),
        "scope": "Phase 4a MC-only thrust validation",
        "split_closure": {
            "corrected_minus_truth_density": closure_diff,
            "pulls": closure_pulls,
            "full_covariance_chi2": closure_full,
            "diagonal_chi2": closure_diag,
            "passes": bool(
                closure_full.get("p_value") is not None
                and closure_full["p_value"] > 0.05
                and np.max(np.abs(closure_pulls)) < 5.0
            ),
        },
        "stress_tests": stress_tests,
        "migration_stress_tests": migration_stress_tests,
        "local_shape_stress_suite": local_shape_stress,
        "alternative_method_cross_check": {
            **alternative,
            "unfolded_density": alternative_density,
            "difference_from_bin_by_bin_density": method_shift_density,
            "stat_covariance_chi2": method_comparison_stat,
            "primary_chi2": method_comparison_stat,
            "primary_chi2_covariance": "stat_density_covariance_reduced_drop_last_bin",
            "total_covariance_chi2_budget_diagnostic": method_comparison,
            "max_abs_stat_covariance_pull": max_method_pull,
            "passes": bool(
                method_comparison_stat.get("p_value") is not None
                and method_comparison_stat["p_value"] > 0.05
                and max_method_pull < 5.0
            ),
        },
        "truth_tree_semantics_cross_check": {
            "matched_validation_pairs": int(np.count_nonzero(before_mask)),
            "match_fraction_of_validation_pairs": float(np.count_nonzero(before_mask) / np.count_nonzero(validation_mask)),
            "tgenBefore_truth_density": before_truth_density,
            "density_shift_tgenBefore_minus_tgen": semantic_shift_density,
            "max_abs_density_shift": float(np.nanmax(np.abs(semantic_shift_density))),
            "status": "candidate_systematic; final particle-level semantics still require documentation",
        },
        "covariance_diagnostics": {
            "stat_density_covariance": normalized_cov_diag,
            "stat_density_covariance_reduced_drop_last_bin": reduced_cov_diag,
            "total_density_covariance_reduced_drop_last_bin": total_cov_diag,
            "normalization_constraint_note": "The normalized-density covariance is singular by construction; closure chi2 drops the final bin.",
            "reduced_covariance_diagnostics_path": str(
                (RESULTS / "thrust_reduced_covariance_diagnostics.json").relative_to(ROOT)
            ),
        },
        "remediation_attempts": [
            {
                "attempt": "independent_even_odd_split",
                "purpose": "avoid same-sample algebraic closure",
                "outcome": "implemented as nominal split closure",
            },
            {
                "attempt": "response_matrix_nnls_cross_check",
                "purpose": "test a correction method independent of bin-by-bin factors",
                "outcome": "implemented as alternative method cross-check",
            },
            {
                "attempt": "truth_tree_semantics_variation",
                "purpose": "quantify tgen versus matched tgenBefore sensitivity",
                "outcome": "implemented as candidate semantic systematic; final alpha_s remains blocked",
            },
            {
                "attempt": "graded_shape_stress_tests",
                "purpose": "test 5, 10, 20, and 50 percent truth-shape deformations",
                "outcome": "implemented and serialized",
            },
            {
                "attempt": "migration_and_local_shape_stress_suite",
                "purpose": "test MC-only migration broadening/narrowing and bin-local deformations without tuning to 10 percent data",
                "outcome": "implemented as validation-only diagnostics",
            },
            {
                "attempt": "named_covariance_decomposition",
                "purpose": "replace aggregate Phase 4a model covariance with named machine-readable source matrices and dominance audit",
                "outcome": "implemented in thrust_covariance_decomposition.json",
            },
        ],
    }

    systematics = {
        "created_utc": created_utc(),
        "sources": [
            {
                "name": "MC statistical uncertainty",
                "variation_size_source": "event-category bootstrap equivalent to event-level resampling for this binned correction chain",
                "impact_density": np.sqrt(np.clip(np.diag(stat_density_cov), 0.0, None)),
                "status": "propagated",
            },
            {
                "name": "Correction method",
                "variation_size_source": "measured difference between bin-by-bin correction and NNLS response-matrix correction",
                "impact_density": method_shift_density,
                "status": "propagated_as_outer_product",
            },
            {
                "name": "Truth-tree semantics",
                "variation_size_source": "measured difference between matched tgen and tgenBefore truth densities",
                "impact_density": semantic_shift_density,
                "status": "candidate_systematic_blocks_final_alpha_s_without_documentation",
            },
            {
                "name": "Stress non-closure",
                "variation_size_source": "graded shape-deformation closure residuals",
                "impact_density": stress_shift_density,
                "status": "validation_only_not_added_to_total_covariance",
            },
        ],
        "named_covariance_sources_path": str((RESULTS / "thrust_covariance_decomposition.json").relative_to(ROOT)),
    }

    write_json(RESULTS / "thrust_expected_result.json", result)
    write_json(RESULTS / "thrust_validation.json", validation)
    write_json(RESULTS / "thrust_systematics.json", systematics)
    write_json(RESULTS / "thrust_response_diagnostics.json", response_diagnostics)
    write_json(RESULTS / "thrust_covariance_decomposition.json", covariance_decomposition)
    write_json(RESULTS / "thrust_reduced_covariance_diagnostics.json", reduced_covariance_audit)
    write_json(RESULTS / "thrust_regression_audit_from_4b.json", detector_cascade_audit)


if __name__ == "__main__":
    main()
