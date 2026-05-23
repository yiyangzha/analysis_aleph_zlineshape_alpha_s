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

BOOTSTRAP_REPLICAS = 500
RANDOM_SEED = 4202304
TAU_BINS = np.array([0.0, 0.02, 0.04, 0.06, 0.08, 0.10, 0.12, 0.16, 0.20, 0.30, 0.50])
STRESS_AMPLITUDES = [0.05, 0.10, 0.20, 0.50]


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


def correlation_from_covariance(covariance: np.ndarray) -> np.ndarray:
    sigma = np.sqrt(np.clip(np.diag(covariance), 0.0, None))
    denom = np.outer(sigma, sigma)
    return np.divide(covariance, denom, out=np.zeros_like(covariance), where=denom > 0)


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
                "impact_density": np.asarray(
                    [
                        max(abs(float(test["closure_difference_density"][i])) for test in stress_tests)
                        for i in range(len(TAU_BINS) - 1)
                    ],
                    dtype=np.float64,
                ),
                "status": "validation_only_not_added_to_total_covariance",
            },
        ],
    }

    write_json(RESULTS / "thrust_expected_result.json", result)
    write_json(RESULTS / "thrust_validation.json", validation)
    write_json(RESULTS / "thrust_systematics.json", systematics)


if __name__ == "__main__":
    main()
