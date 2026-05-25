from __future__ import annotations

import csv
import json
import logging
import math
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import numpy as np
from rich.logging import RichHandler

from p4b_hadronic_lineshape_gate import (
    PRIMARY_DIAGNOSTIC_SCENARIO,
    aggregate_cross_section,
    clean_json,
    combined_luminosity_stat_per_mil,
    covariance_for_scenario,
)
from p4b_reference_input_lineshape import fit_results

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    handlers=[RichHandler(rich_tracebacks=True)],
)
log = logging.getLogger(__name__)

HERE = Path(__file__).resolve().parent
PHASE4 = HERE.parent
ROOT = PHASE4.parent
P4B_OUT = PHASE4 / "4b_partial" / "outputs"
P4B_RESULTS = P4B_OUT / "results"
OUT = PHASE4 / "4c_observed" / "outputs"
RESULTS = OUT / "results"


def created_utc() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat()


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text())


def write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(clean_json(payload), indent=2, sort_keys=True) + "\n")
    log.info("Wrote %s", path)


def selected_pull(partial_selected: int, full_selected: int, fraction: float) -> float | None:
    variance = full_selected * fraction * (1.0 - fraction)
    if variance <= 0:
        return None
    return (partial_selected - fraction * full_selected) / math.sqrt(variance)


def build_full_scan_inputs(gate_inputs: dict[str, Any], p4b_scan_inputs: dict[str, Any]) -> dict[str, Any]:
    rows_by_id = {row["row_id"]: row for row in gate_inputs["rows"]}
    scenarios = p4b_scan_inputs["correction_scenarios"]
    group_rows = []
    comparisons = []
    for row in p4b_scan_inputs["rows"]:
        member_rows = [rows_by_id[row_id] for row_id in row["row_ids"]]
        full_selected = sum(
            int(member["fixed_seed_selected_yields"]["full_selected_count_from_rescan"]) for member in member_rows
        )
        partial_selected = int(row["fixed_seed_selected_yields"]["partial_selected_count"])
        fraction = float(row["fixed_seed_selected_yields"]["partial_fraction"])
        full_lumi = float(row["published_luminosity_nb_inv_full_sum"])
        lumi_stat = combined_luminosity_stat_per_mil(
            [
                {
                    "published_scan_point": {
                        "luminosity_nb_inv": member["published_scan_point"]["luminosity_nb_inv_full"],
                        "stat_error_per_mil": member["published_scan_point"]["stat_error_per_mil"],
                    }
                }
                for member in member_rows
            ]
        )
        scenario_values = {
            scenario_id: aggregate_cross_section(
                selected_count=full_selected,
                partial_luminosity_nb_inv=full_lumi,
                luminosity_stat_error_per_mil=lumi_stat,
                scenario=scenario,
            )
            for scenario_id, scenario in scenarios.items()
        }
        table21 = row["table21_validation_reference"]
        for scenario_id, values in scenario_values.items():
            ref_sigma = table21["luminosity_weighted_sigma_had_nb"]
            ref_unc = table21["luminosity_weighted_uncertainty_nb"]
            cand_sigma = values["sigma_nb"]
            cand_unc = values["total_candidate_uncertainty_nb"]
            denom = math.sqrt(cand_unc * cand_unc + ref_unc * ref_unc)
            comparisons.append(
                {
                    "scan_group": row["scan_group"],
                    "scenario_id": scenario_id,
                    "candidate_sigma_nb": cand_sigma,
                    "candidate_uncertainty_nb": cand_unc,
                    "table21_luminosity_weighted_sigma_had_nb": ref_sigma,
                    "table21_luminosity_weighted_uncertainty_nb": ref_unc,
                    "ratio_candidate_to_table21": cand_sigma / ref_sigma,
                    "pull_diagonal_validation_only": (cand_sigma - ref_sigma) / denom if denom > 0 else None,
                    "table21_used_for_calibration": False,
                    "validation_only_not_correction": True,
                }
            )
        group_rows.append(
            {
                "scan_group": row["scan_group"],
                "row_ids": row["row_ids"],
                "n_rows": row["n_rows"],
                "sqrt_s_luminosity_weighted_gev": row["sqrt_s_luminosity_weighted_gev"],
                "published_luminosity_nb_inv_full_sum": full_lumi,
                "published_luminosity_nb_inv_partial_sum": full_lumi,
                "luminosity_stat_error_per_mil_combined": lumi_stat,
                "fixed_seed_selected_yields": {
                    "partial_data_seed": row["fixed_seed_selected_yields"]["partial_data_seed"],
                    "partial_fraction": fraction,
                    "partial_selected_count": partial_selected,
                    "full_selected_count": full_selected,
                    "expected_partial_selected_from_full": fraction * full_selected,
                    "partial_selected_pull_vs_full": selected_pull(partial_selected, full_selected, fraction),
                    "full_over_partial_scaled_ratio": full_selected / (partial_selected / fraction),
                    "provenance": "measured_from_archived_data",
                },
                "cross_section_candidates": scenario_values,
                "table21_validation_reference": table21,
                "row_status": "full_data_reference_input_check_not_final_measurement",
            }
        )
    return {
        "created_utc": created_utc(),
        "description": "Full-data scan-group hadronic inputs for the approved Phase 4c reference-input check.",
        "primary_diagnostic_scenario": PRIMARY_DIAGNOSTIC_SCENARIO,
        "scan_group_definition": p4b_scan_inputs["scan_group_definition"],
        "anti_tautology_guards": {
            "derive_luminosity_from_counts": False,
            "derive_correction_from_table21_agreement": False,
            "table21_used_for_calibration": False,
            "published_reference_cross_sections_used_for_closure": True,
        },
        "correction_scenarios": scenarios,
        "row_labels": [row["scan_group"] for row in group_rows],
        "rows": group_rows,
        "table21_validation_comparisons": comparisons,
    }


def fit_vectors(scan_inputs: dict[str, Any], covariance: dict[str, Any]) -> dict[str, Any]:
    rows = scan_inputs["rows"]
    return {
        "labels": list(covariance["row_labels"]),
        "rows": rows,
        "sqrt_s_gev": np.asarray([row["sqrt_s_luminosity_weighted_gev"] for row in rows], dtype=np.float64),
        "sigma_nb": np.asarray(
            [row["cross_section_candidates"][PRIMARY_DIAGNOSTIC_SCENARIO]["sigma_nb"] for row in rows],
            dtype=np.float64,
        ),
        "diagonal_uncertainty_nb": np.asarray(
            [
                row["cross_section_candidates"][PRIMARY_DIAGNOSTIC_SCENARIO]["total_candidate_uncertainty_nb"]
                for row in rows
            ],
            dtype=np.float64,
        ),
        "table21_reference_nb": np.asarray(
            [row["table21_validation_reference"]["luminosity_weighted_sigma_had_nb"] for row in rows],
            dtype=np.float64,
        ),
        "table21_reference_uncertainty_nb": np.asarray(
            [row["table21_validation_reference"]["luminosity_weighted_uncertainty_nb"] for row in rows],
            dtype=np.float64,
        ),
        "selected_counts": np.asarray(
            [row["fixed_seed_selected_yields"]["full_selected_count"] for row in rows],
            dtype=np.int64,
        ),
        "partial_luminosity_nb_inv": np.asarray(
            [row["published_luminosity_nb_inv_full_sum"] for row in rows],
            dtype=np.float64,
        ),
        "covariance_nb2": np.asarray(covariance["total_candidate_covariance_nb2"], dtype=np.float64),
    }


def write_csv(path: Path, scan_inputs: dict[str, Any]) -> None:
    fields = [
        "scan_group",
        "sqrt_s_gev",
        "full_selected_count",
        "partial_selected_count",
        "partial_selected_pull_vs_full",
        "full_luminosity_nb_inv",
        "generated_before_candidate_sigma_nb",
        "table21_reference_sigma_nb",
        "local_reference_pull",
    ]
    comparison_lookup = {
        (row["scan_group"], row["scenario_id"]): row for row in scan_inputs["table21_validation_comparisons"]
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        for row in scan_inputs["rows"]:
            comparison = comparison_lookup[(row["scan_group"], PRIMARY_DIAGNOSTIC_SCENARIO)]
            writer.writerow(
                {
                    "scan_group": row["scan_group"],
                    "sqrt_s_gev": row["sqrt_s_luminosity_weighted_gev"],
                    "full_selected_count": row["fixed_seed_selected_yields"]["full_selected_count"],
                    "partial_selected_count": row["fixed_seed_selected_yields"]["partial_selected_count"],
                    "partial_selected_pull_vs_full": row["fixed_seed_selected_yields"][
                        "partial_selected_pull_vs_full"
                    ],
                    "full_luminosity_nb_inv": row["published_luminosity_nb_inv_full_sum"],
                    "generated_before_candidate_sigma_nb": row["cross_section_candidates"][
                        PRIMARY_DIAGNOSTIC_SCENARIO
                    ]["sigma_nb"],
                    "table21_reference_sigma_nb": comparison["table21_luminosity_weighted_sigma_had_nb"],
                    "local_reference_pull": comparison["pull_diagonal_validation_only"],
                }
            )
    log.info("Wrote %s", path)


def main() -> None:
    gate_inputs = read_json(P4B_RESULTS / "hadronic_lineshape_gate_inputs.json")
    p4b_scan_inputs = read_json(P4B_RESULTS / "hadronic_lineshape_scan_group_inputs.json")
    p4b_fit = read_json(P4B_RESULTS / "reference_input_hadronic_lineshape_fit.json")
    refs = {
        "fixed_m_z_gev": {
            "value": p4b_fit["fit"]["published_reference_corrected"]["fitted_parameters"][
                "m_z_fixed_published_external_input_gev"
            ]
        },
        "fixed_gamma_z_gev": {
            "value": p4b_fit["fit"]["published_reference_corrected"]["fitted_parameters"][
                "gamma_z_fixed_published_external_input_gev"
            ]
        },
    }
    scan_inputs = build_full_scan_inputs(gate_inputs, p4b_scan_inputs)
    covariance = covariance_for_scenario(scan_inputs, PRIMARY_DIAGNOSTIC_SCENARIO)
    fit = fit_results(fit_vectors(scan_inputs, covariance), refs)
    payload = {
        "created_utc": created_utc(),
        "artifact_type": "phase4c_reference_input_hadronic_full_data_check",
        "human_gate_source": "phase4_inference/4b_partial/outputs/REFERENCE_INPUT_HUMAN_GATE_APPROVAL_20260525T.md",
        "input_provenance": {
            "full_selected_hadronic_yields": "measured_from_archived_data",
            "local_mc_generated_before_candidate": "measured_from_MC",
            "published_luminosity_reference_inputs": "published_external_input",
            "published_reference_cross_sections_for_closure": "published_external_input",
            "isr_breit_wigner_model": "theory_input",
        },
        "scope": {
            "reference_input_hadronic_full_data_check": True,
            "published_reference_closure_result": True,
            "independent_archived_data_cross_section_validation": False,
            "independent_aleph_reproduction": False,
            "d19_thrust_revived": False,
        },
        "authorization": {
            "phase4c_reference_input_execution_authorized": True,
            "full_unblinding_limited_to_reference_input_hadronic_check": True,
            "final_physics_results_authorized": False,
            "local_lepton_results_authorized": False,
            "local_R_l_authorized": False,
            "local_Gamma_l_authorized": False,
            "local_N_nu_authorized": False,
            "local_alpha_s_authorized": False,
        },
        "scan_inputs": scan_inputs,
        "candidate_covariance": covariance,
        "fit": fit,
    }
    write_json(RESULTS / "reference_input_observed_hadronic.json", payload)
    write_json(RESULTS / "full_hadronic_scan_group_inputs.json", scan_inputs)
    write_json(RESULTS / "full_hadronic_candidate_covariance.json", covariance)
    write_csv(RESULTS / "reference_input_observed_hadronic.csv", scan_inputs)


if __name__ == "__main__":
    main()
