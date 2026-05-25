from __future__ import annotations

import json
import logging
import math
from collections import Counter
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import numpy as np
import uproot
from rich.logging import RichHandler

from p4b_partial_data import (
    PARTITION_DEFINITIONS,
    PARTITION_ORDER,
    PARTITION_ROLES,
    PRIMARY_THRUST_PARTITION,
    TAU_BINS,
    bin_indices,
    clean_json,
    correlation_from_covariance,
    data_records,
    density_covariance,
    density_from_counts,
    parse_year,
    partition_masks,
    scalar_array,
    scan_groups_array,
    selected_mask,
)

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    handlers=[RichHandler(rich_tracebacks=True)],
)
log = logging.getLogger(__name__)

HERE = Path(__file__).resolve().parent
PHASE4 = HERE.parent
ROOT = PHASE4.parent
OUT = PHASE4 / "4c_observed" / "outputs"
RESULTS = OUT / "results"
ARRAYS = OUT / "arrays"
P4A_RESULTS = PHASE4 / "4a_expected" / "outputs" / "results"

RNG_SEED = 2026052505
TOY_REPLICAS = 500
IBU_ITERATIONS = 4
PYTHIA6_EFFECTIVE_ALPHA_S_MZ = 0.127
PYTHIA6_EFFECTIVE_ALPHA_S_UNCERTAINTY = 0.003


def created_utc() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat()


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text())


def write_json(path: Path, payload: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(clean_json(payload), indent=2, sort_keys=True) + "\n")
    log.info("Wrote %s", path)


def aggregate_full_data() -> dict[str, Any]:
    partition_tau_counts = {partition: np.zeros(len(TAU_BINS) - 1, dtype=np.float64) for partition in PARTITION_ORDER}
    partition_total_counter: Counter[str] = Counter()
    partition_selected_counter: Counter[str] = Counter()
    partition_tau_counter: Counter[str] = Counter()
    scan_counter: Counter[tuple[str, str]] = Counter()
    year_counter: Counter[tuple[str, str]] = Counter()
    file_rows = []
    total_entries = 0
    total_selected = 0
    total_selected_tau = 0

    for record in data_records():
        file_name = str(record["name"])
        file_entries = 0
        file_selected = 0
        file_tau = 0
        log.info("Scanning %s for full-data observed thrust", file_name)
        with uproot.open(record["path"]) as root_file:
            tree = root_file["t"]
            branches = [
                branch
                for branch in ("RunNo", "EventNo", "Energy", "year", "Thrust", "passesAll", "nParticle", "nChargedHadrons")
                if branch in tree.keys()
            ]
            for batch in tree.iterate(branches, step_size="100 MB", library="ak"):
                n_batch = len(batch)
                selected = selected_mask(batch)
                energy = scalar_array(batch, "Energy")
                years = parse_year(record, scalar_array(batch, "year", default=-1))
                tau = 1.0 - scalar_array(batch, "Thrust")
                groups = scan_groups_array(np.round(energy, 6))
                masks_by_partition = partition_masks(years, groups)

                file_entries += n_batch
                file_selected += int(np.count_nonzero(selected))
                total_entries += n_batch
                total_selected += int(np.count_nonzero(selected))

                for group in sorted(set(groups[np.isfinite(energy)].tolist())):
                    group_mask = groups == group
                    scan_counter[(group, "total")] += int(np.count_nonzero(group_mask))
                    scan_counter[(group, "selected")] += int(np.count_nonzero(group_mask & selected))

                for year in sorted(set(years.tolist())):
                    year_mask = years == year
                    year_counter[(str(year), "entries")] += int(np.count_nonzero(year_mask))
                    year_counter[(str(year), "selected")] += int(np.count_nonzero(year_mask & selected))

                for partition, partition_mask in masks_by_partition.items():
                    selected_partition = selected & partition_mask
                    partition_total_counter[partition] += int(np.count_nonzero(partition_mask))
                    partition_selected_counter[partition] += int(np.count_nonzero(selected_partition))
                    bins, valid = bin_indices(tau[selected_partition], TAU_BINS)
                    if len(bins):
                        binned = np.bincount(bins[valid], minlength=len(TAU_BINS) - 1).astype(np.float64)
                        partition_tau_counts[partition] += binned
                        partition_tau_counter[partition] += int(np.sum(binned))
                        if partition == PRIMARY_THRUST_PARTITION:
                            file_tau += int(np.sum(binned))

        total_selected_tau += file_tau
        file_rows.append(
            {
                "file": file_name,
                "entries": file_entries,
                "selected_count": file_selected,
                "selected_tau_in_bins": file_tau,
                "selection": "stored passesAll with finite Energy/Thrust/nParticle/nChargedHadrons",
                "provenance": "measured_from_archived_data",
            }
        )

    return {
        "file_rows": file_rows,
        "scan_group_rows": [
            {
                "local_scan_group": group,
                "total_count": int(scan_counter[(group, "total")]),
                "selected_count": int(scan_counter[(group, "selected")]),
                "provenance": "measured_from_archived_data",
            }
            for group in sorted({key[0] for key in scan_counter})
        ],
        "year_rows": [
            {
                "year": year,
                "entries": int(year_counter[(year, "entries")]),
                "selected_count": int(year_counter[(year, "selected")]),
                "provenance": "measured_from_archived_data",
            }
            for year in sorted({key[0] for key in year_counter})
        ],
        "partition_rows": [
            {
                "partition": partition,
                "role": PARTITION_ROLES[partition],
                "definition": PARTITION_DEFINITIONS[partition],
                "total_count": int(partition_total_counter[partition]),
                "selected_count": int(partition_selected_counter[partition]),
                "selected_tau_in_bins": int(partition_tau_counter[partition]),
                "primary_for_observed_thrust": partition == PRIMARY_THRUST_PARTITION,
                "provenance": "measured_from_archived_data",
            }
            for partition in PARTITION_ORDER
        ],
        "totals": {
            "entries_scanned": total_entries,
            "selected_count": total_selected,
            "primary_selected_tau_in_bins": total_selected_tau,
        },
        "partition_tau_counts": partition_tau_counts,
    }


def response_probability(response_counts: np.ndarray) -> np.ndarray:
    truth_counts = response_counts.sum(axis=0)
    return np.divide(
        response_counts,
        truth_counts[np.newaxis, :],
        out=np.zeros_like(response_counts, dtype=np.float64),
        where=truth_counts[np.newaxis, :] > 0,
    )


def ibu_unfold(reco_counts: np.ndarray, response_counts: np.ndarray, iterations: int) -> dict[str, Any]:
    response = response_probability(response_counts)
    prior = response_counts.sum(axis=0).astype(np.float64)
    if prior.sum() <= 0:
        raise RuntimeError("Cannot unfold with empty truth prior")
    prior = prior / prior.sum()
    reco = np.asarray(reco_counts, dtype=np.float64)

    history = []
    unfolded = prior * max(float(np.sum(reco)), 1.0)
    for iteration in range(iterations):
        denominator = response @ prior
        bayes = np.divide(
            response * prior[np.newaxis, :],
            denominator[:, np.newaxis],
            out=np.zeros_like(response),
            where=denominator[:, np.newaxis] > 0,
        )
        unfolded = bayes.T @ reco
        prior = unfolded / unfolded.sum() if unfolded.sum() > 0 else prior
        folded = response @ unfolded
        residual = reco - folded
        history.append(
            {
                "iteration": iteration + 1,
                "folded_detector_counts": folded,
                "detector_residual_counts": residual,
                "residual_norm": float(np.linalg.norm(residual)),
            }
        )
    return {
        "method": "iterative Bayesian unfolding",
        "iterations": iterations,
        "response_matrix_reco_rows_truth_columns": response_counts,
        "response_probability_reco_given_truth": response,
        "prior_source": "Phase 4a MC truth projection",
        "unfolded_counts": unfolded,
        "history": history,
    }


def toy_covariance(reco_counts: np.ndarray, response_counts: np.ndarray, iterations: int) -> tuple[np.ndarray, np.ndarray]:
    rng = np.random.default_rng(RNG_SEED)
    toys = []
    for _ in range(TOY_REPLICAS):
        toy_counts = rng.poisson(np.maximum(reco_counts, 0.0))
        unfolded = ibu_unfold(toy_counts, response_counts, iterations)["unfolded_counts"]
        toys.append(density_from_counts(unfolded))
    toy_array = np.asarray(toys, dtype=np.float64)
    return toy_array, np.cov(toy_array, rowvar=False, ddof=1)


def mean_tau(density: np.ndarray) -> float:
    centers = 0.5 * (TAU_BINS[:-1] + TAU_BINS[1:])
    widths = np.diff(TAU_BINS)
    return float(np.sum(density * widths * centers))


def mean_tau_uncertainty(covariance: np.ndarray) -> float:
    centers = 0.5 * (TAU_BINS[:-1] + TAU_BINS[1:])
    widths = np.diff(TAU_BINS)
    gradient = widths * centers
    variance = float(gradient @ covariance @ gradient)
    return math.sqrt(max(variance, 0.0))


def alpha_s_from_template(
    unfolded_density: np.ndarray,
    covariance: np.ndarray,
    mc_truth_density: np.ndarray,
    method_shift_density: np.ndarray,
) -> dict[str, Any]:
    data_mean = mean_tau(unfolded_density)
    mc_mean = mean_tau(mc_truth_density)
    stat_mean_unc = mean_tau_uncertainty(covariance)
    method_mean_unc = abs(mean_tau(method_shift_density))
    if mc_mean <= 0:
        raise RuntimeError("Cannot form alpha_s template estimate with non-positive MC mean tau")
    alpha = PYTHIA6_EFFECTIVE_ALPHA_S_MZ * data_mean / mc_mean
    stat = alpha * stat_mean_unc / data_mean if data_mean > 0 else math.nan
    method = PYTHIA6_EFFECTIVE_ALPHA_S_MZ * method_mean_unc / mc_mean
    mc_alpha = alpha * PYTHIA6_EFFECTIVE_ALPHA_S_UNCERTAINTY / PYTHIA6_EFFECTIVE_ALPHA_S_MZ
    total = math.sqrt(stat * stat + method * method + mc_alpha * mc_alpha)
    return {
        "method": "linearized thrust-template alpha_s from unfolded mean tau",
        "status": "quoted_as_hadronic_thrust_template_measurement_not_NNLO_NLLA",
        "value": alpha,
        "total_uncertainty": total,
        "uncertainty_components": {
            "data_stat_from_unfolding_toys": stat,
            "unfolding_method_shift_ibu_minus_bin_by_bin": method,
            "pythia6_effective_alpha_s_input": mc_alpha,
        },
        "inputs": {
            "unfolded_mean_tau": data_mean,
            "unfolded_mean_tau_stat_uncertainty": stat_mean_unc,
            "mc_truth_mean_tau": mc_mean,
            "pythia6_effective_alpha_s_M_Z": PYTHIA6_EFFECTIVE_ALPHA_S_MZ,
            "pythia6_effective_alpha_s_uncertainty": PYTHIA6_EFFECTIVE_ALPHA_S_UNCERTAINTY,
        },
        "provenance": {
            "unfolded_mean_tau": "measured_from_archived_data",
            "mc_truth_mean_tau": "measured_from_MC",
            "pythia6_effective_alpha_s_M_Z": "published_external_input",
            "linear_template_scaling": "theory_input",
        },
        "limitations": [
            "This is not an NNLO+NLLA event-shape fit.",
            "The result uses the available local PYTHIA/JETSET-like MC as the shape template.",
            "The hadronization/model uncertainty is represented only by the template alpha_s input and unfolding-method shift in this first reopened implementation.",
        ],
    }


def build_observed_thrust() -> dict[str, Any]:
    expected = read_json(P4A_RESULTS / "thrust_expected_result.json")
    response_counts = np.asarray(expected["response_matrix_reco_rows_truth_columns"], dtype=np.float64)
    correction_factors = np.asarray(expected["correction_factors"], dtype=np.float64)
    expected_model_cov = np.asarray(expected["total_covariance_density"], dtype=np.float64)
    mc_truth_density = np.asarray(expected["validation_truth_density"], dtype=np.float64)

    full = aggregate_full_data()
    partitions = {}
    for partition in PARTITION_ORDER:
        reco_counts = np.asarray(full["partition_tau_counts"][partition], dtype=np.float64)
        ibu = ibu_unfold(reco_counts, response_counts, IBU_ITERATIONS)
        unfolded_counts = np.asarray(ibu["unfolded_counts"], dtype=np.float64)
        unfolded_density = density_from_counts(unfolded_counts)
        toys, stat_cov = toy_covariance(reco_counts, response_counts, IBU_ITERATIONS)
        total_cov = stat_cov + expected_model_cov
        bin_by_bin_counts = reco_counts * correction_factors
        bin_by_bin_density = density_from_counts(bin_by_bin_counts)
        method_shift = unfolded_density - bin_by_bin_density
        partitions[partition] = {
            "partition": partition,
            "role": PARTITION_ROLES[partition],
            "definition": PARTITION_DEFINITIONS[partition],
            "raw_detector_selected_tau_counts": reco_counts,
            "detector_selected_tau_density": density_from_counts(reco_counts),
            "ibu_unfolded_counts": unfolded_counts,
            "ibu_unfolded_density": unfolded_density,
            "bin_by_bin_corrected_counts": bin_by_bin_counts,
            "bin_by_bin_corrected_density": bin_by_bin_density,
            "ibu_minus_bin_by_bin_density": method_shift,
            "ibu_stat_toy_covariance_density": stat_cov,
            "phase4a_model_covariance_density": expected_model_cov,
            "total_covariance_density": total_cov,
            "total_correlation_density": correlation_from_covariance(total_cov),
            "toy_replicas": TOY_REPLICAS,
            "toy_density_replicas_mean": np.mean(toys, axis=0),
            "mean_tau": {
                "detector": mean_tau(density_from_counts(reco_counts)),
                "ibu_unfolded": mean_tau(unfolded_density),
                "bin_by_bin_corrected": mean_tau(bin_by_bin_density),
                "mc_truth_reference": mean_tau(mc_truth_density),
            },
            "provenance": {
                "raw_detector_selected_tau_counts": "measured_from_archived_data",
                "response_matrix": "measured_from_MC",
                "phase4a_model_covariance": "measured_from_MC",
                "unfolding_algorithm": "theory_input",
            },
        }

    primary = partitions[PRIMARY_THRUST_PARTITION]
    alpha_s = alpha_s_from_template(
        np.asarray(primary["ibu_unfolded_density"], dtype=np.float64),
        np.asarray(primary["total_covariance_density"], dtype=np.float64),
        mc_truth_density,
        np.asarray(primary["ibu_minus_bin_by_bin_density"], dtype=np.float64),
    )
    return {
        "created_utc": created_utc(),
        "artifact_type": "phase4c_observed_hadronic_thrust_unfolding",
        "scope": {
            "hadronic_thrust_unfolding": True,
            "thrust_alpha_s_template_measurement": True,
            "independent_four_channel_reproduction": False,
            "independent_local_R_l_or_lepton_measurement": False,
            "d19_official_reproduction": False,
        },
        "input_provenance": {
            "full_selected_hadronic_thrust_counts": "measured_from_archived_data",
            "mc_detector_to_particle_response": "measured_from_MC",
            "mc_model_covariance": "measured_from_MC",
            "pythia6_effective_alpha_s_M_Z": "published_external_input",
            "iterative_bayesian_unfolding": "theory_input",
            "linearized_template_alpha_s_scaling": "theory_input",
        },
        "observable": expected["observable"],
        "bin_edges_tau": TAU_BINS,
        "bin_centers_tau": 0.5 * (TAU_BINS[:-1] + TAU_BINS[1:]),
        "bin_widths_tau": np.diff(TAU_BINS),
        "primary_partition": PRIMARY_THRUST_PARTITION,
        "partition_rows": full["partition_rows"],
        "file_rows": full["file_rows"],
        "scan_group_rows": full["scan_group_rows"],
        "year_rows": full["year_rows"],
        "totals": full["totals"],
        "unfolding": {
            "method": "iterative Bayesian unfolding",
            "iterations": IBU_ITERATIONS,
            "toy_replicas": TOY_REPLICAS,
            "response_source": str(P4A_RESULTS / "thrust_expected_result.json"),
        },
        "partitions": partitions,
        "alpha_s_M_Z_from_thrust": alpha_s,
    }


def save_arrays(payload: dict[str, Any]) -> None:
    ARRAYS.mkdir(parents=True, exist_ok=True)
    primary = payload["partitions"][payload["primary_partition"]]
    np.savez_compressed(
        ARRAYS / "observed_thrust_arrays.npz",
        bin_edges_tau=np.asarray(payload["bin_edges_tau"], dtype=np.float64),
        bin_centers_tau=np.asarray(payload["bin_centers_tau"], dtype=np.float64),
        detector_counts=np.asarray(primary["raw_detector_selected_tau_counts"], dtype=np.float64),
        detector_density=np.asarray(primary["detector_selected_tau_density"], dtype=np.float64),
        ibu_unfolded_density=np.asarray(primary["ibu_unfolded_density"], dtype=np.float64),
        bin_by_bin_corrected_density=np.asarray(primary["bin_by_bin_corrected_density"], dtype=np.float64),
        total_covariance_density=np.asarray(primary["total_covariance_density"], dtype=np.float64),
    )
    log.info("Wrote %s", ARRAYS / "observed_thrust_arrays.npz")


def main() -> None:
    RESULTS.mkdir(parents=True, exist_ok=True)
    payload = build_observed_thrust()
    write_json(RESULTS / "observed_thrust_result.json", payload)
    save_arrays(payload)


if __name__ == "__main__":
    main()
