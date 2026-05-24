from __future__ import annotations

import csv
import json
import logging
import math
import re
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import numpy as np
from rich.logging import RichHandler
from scipy.stats import chi2 as chi2_dist

from aleph_ep_99_104_inputs import ALEPH_EP_99_104_INPUTS
from p4b_hadronic_lineshape_gate import (
    PRIMARY_DIAGNOSTIC_SCENARIO,
    clean_json,
    md_table,
    nearest_table21_row,
    table21_uncertainty,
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
OUT = PHASE4 / "4b_partial" / "outputs"
RESULTS = OUT / "results"
P4A_OUT = PHASE4 / "4a_expected" / "outputs"
PHASE3_OUT = ROOT / "phase3_selection" / "outputs"
ARTIFACT = OUT / "HADRONIC_LINESHAPE_GATE_v6.md"
STRATEGY = ROOT / "phase1_strategy" / "outputs" / "STRATEGY.md"

V6_SCENARIO = PRIMARY_DIAGNOSTIC_SCENARIO
FIT_LUMINOSITY_STATUSES = {"measured"}


def created_utc() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat()


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text())


def write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(clean_json(payload), indent=2, sort_keys=True) + "\n")
    log.info("Wrote %s", path)


def strategy_value(pattern: str, text: str) -> tuple[float, float] | None:
    match = re.search(pattern, text)
    if match is None:
        return None
    return float(match.group(1)), float(match.group(2))


def fixed_external_references() -> dict[str, Any]:
    text = STRATEGY.read_text()
    mz = strategy_value(r"M_Z = ([0-9.]+) ± ([0-9.]+)", text)
    gamma = strategy_value(r"\\Gamma_Z = ([0-9.]+) ± ([0-9.]+)", text)
    sigma_peak = strategy_value(r"\\sigma\^0_\\mathrm\{had\} = ([0-9.]+) ± ([0-9.]+)", text)
    source = ALEPH_EP_99_104_INPUTS["source"]
    if mz is None or gamma is None or sigma_peak is None:
        return {
            "status": "blocked_missing_structured_reference_values",
            "reason": "Could not recover fixed external ALEPH reference values from the strategy artifact.",
            "source_attempted": str(STRATEGY.relative_to(ROOT)),
        }
    return {
        "status": "recovered_from_strategy_reference",
        "fixed_external_reference_not_local_result": True,
        "source": {
            "key": source["key"],
            "title": source["title"],
            "doi": source["doi"],
            "url": source["url"],
            "strategy_path": str(STRATEGY.relative_to(ROOT)),
        },
        "fixed_m_z_gev": {"value": mz[0], "uncertainty": mz[1]},
        "fixed_gamma_z_gev": {"value": gamma[0], "uncertainty": gamma[1]},
        "aleph_sigma0_had_reference_nb": {"value": sigma_peak[0], "uncertainty": sigma_peak[1]},
    }


def p4a_row_map() -> dict[str, dict[str, Any]]:
    table = read_json(P4A_OUT / "hadronic_lineshape_input_table.json")
    return {row["row_id"]: row for row in table["rows"]}


def table21_comparison(row: dict[str, Any], candidate: dict[str, Any]) -> dict[str, Any]:
    point = row["published_scan_point"]
    reference = nearest_table21_row(int(point["year"]), float(point["sqrt_s_gev"]))
    if reference is None:
        return {
            "available": False,
            "table21_used_for_calibration": False,
            "validation_only_not_correction": True,
        }
    ref_sigma = float(reference["sigma_had_nb"])
    ref_unc = table21_uncertainty(reference)
    cand_sigma = float(candidate["sigma_nb"])
    cand_unc = float(candidate["total_candidate_uncertainty_nb"])
    combined = math.sqrt(cand_unc * cand_unc + ref_unc * ref_unc)
    return {
        "available": True,
        "row_id": row["row_id"],
        "candidate_sigma_nb": cand_sigma,
        "candidate_uncertainty_nb": cand_unc,
        "table21_sigma_had_nb": ref_sigma,
        "table21_uncertainty_nb": ref_unc,
        "ratio_candidate_to_table21": cand_sigma / ref_sigma,
        "pull_diagonal_validation_only": (cand_sigma - ref_sigma) / combined if combined > 0 else None,
        "table21_year": int(reference["year"]),
        "table21_sqrt_s_gev": float(reference["sqrt_s_gev"]),
        "ratio_only_due_luminosity": bool(reference["ratio_only_due_luminosity"]),
        "table21_used_for_calibration": False,
        "validation_only_not_correction": True,
        "validation_category": "diagnostic_only_table21_ratio_only_due_luminosity"
        if reference["ratio_only_due_luminosity"]
        else "independent_absolute_validation",
    }


def build_row_inputs(gate_inputs: dict[str, Any], p4a_rows: dict[str, dict[str, Any]]) -> dict[str, Any]:
    rows = []
    for row in gate_inputs["rows"]:
        p4a_row = p4a_rows[row["row_id"]]
        assignment = p4a_row["archived_data_assignment"]
        candidate = row["cross_section_candidates"][V6_SCENARIO]
        comparison = table21_comparison(row, candidate)
        rows.append(
            {
                "row_id": row["row_id"],
                "published_scan_point": row["published_scan_point"],
                "fixed_seed_selected_yields": row["fixed_seed_selected_yields"],
                "mapping_diagnostic": {
                    "assignment_method": assignment["assignment_method"],
                    "local_files": assignment["local_files"],
                    "local_energy_values_assigned": assignment.get("local_energy_values_assigned"),
                    "mean_assignment_residual_gev": assignment.get("mean_assignment_residual_gev"),
                    "max_assignment_residual_gev": assignment.get("max_assignment_residual_gev"),
                    "official_run_boundary_mapping_recovered": False,
                    "status": "diagnostic_nearest_energy_mapping_missing_official_run_boundaries",
                },
                "cross_section_candidate": candidate,
                "table21_validation": comparison,
                "row_status": "row_level_candidate_input_not_final_measurement",
                "excluded_from_reduced_fit": row["published_scan_point"]["luminosity_status"]
                not in FIT_LUMINOSITY_STATUSES,
                "exclusion_reason": None
                if row["published_scan_point"]["luminosity_status"] in FIT_LUMINOSITY_STATUSES
                else "published_luminosity_status_not_independent_measured",
            }
        )

    return {
        "created_utc": created_utc(),
        "description": "Phase 4b v6 row-level fixed-seed 10 percent hadronic candidate inputs.",
        "scenario_id": V6_SCENARIO,
        "scenario": gate_inputs["correction_scenarios"][V6_SCENARIO],
        "anti_tautology_guards": {
            "derive_luminosity_from_counts": False,
            "derive_correction_from_table21_agreement": False,
            "derive_correction_from_archive_fraction": False,
            "table21_used_for_calibration": False,
            "fit_or_quote_final_mz_gamma_sigma0_had": False,
        },
        "rows": rows,
    }


def period_mapping_status(row_inputs: dict[str, Any]) -> dict[str, Any]:
    rows = []
    for row in row_inputs["rows"]:
        point = row["published_scan_point"]
        mapping = row["mapping_diagnostic"]
        rows.append(
            {
                "row_id": row["row_id"],
                "year": point["year"],
                "name": point["name"],
                "sqrt_s_gev": point["sqrt_s_gev"],
                "luminosity_status": point["luminosity_status"],
                "local_files": mapping["local_files"],
                "mean_assignment_residual_gev": mapping["mean_assignment_residual_gev"],
                "max_assignment_residual_gev": mapping["max_assignment_residual_gev"],
                "official_run_boundary_mapping_recovered": False,
                "status": mapping["status"],
            }
        )
    return {
        "created_utc": created_utc(),
        "executive_status": "blocked_exact_mapping_not_recovered",
        "human_gate_blocker": True,
        "source_basis": [
            "phase4_inference/4a_expected/outputs/hadronic_lineshape_input_table.json",
            "phase4_inference/4a_expected/outputs/hadronic_period_mapping_diagnostics.json",
            "phase4_inference/input_recovery/outputs/run_period_source_recovery.json",
        ],
        "anti_tautology_guard": {
            "published_luminosity_use": "ALEPH Table 4 external input only",
            "derive_luminosity_from_counts": False,
            "use_archive_fraction_for_mapping_or_correction": False,
            "use_table21_for_mapping_or_correction": False,
        },
        "needed_to_unblock": [
            "Official ALEPH run-period boundaries or file provenance mapping for each local row.",
            "Luminosity denominator and any archive sampling/prescale semantics for local compact files.",
            "Reviewed treatment of rows marked indicative from selected hadrons.",
        ],
        "rows": rows,
    }


def generated_before_semantics(efficiency_inputs: dict[str, Any]) -> dict[str, Any]:
    options = {item["name"]: item for item in efficiency_inputs["efficiency_options"]}
    generated = options[V6_SCENARIO]
    aftercut = options["archive_selection_retention_conditional_on_reconstructed_t"]
    per_file = []
    for summary in efficiency_inputs["tree_summaries"]:
        t_entries = int(summary["t"]["entries"])
        tgen_entries = int(summary["tgen"]["entries"])
        before_entries = int(summary["tgenBefore"]["entries"])
        per_file.append(
            {
                "file": summary["file"],
                "t_entries": t_entries,
                "tgen_entries": tgen_entries,
                "tgenBefore_entries": before_entries,
                "tgenBefore_minus_t_entries": before_entries - t_entries,
                "tgen_matches_t_entry_count": tgen_entries == t_entries,
                "tgenBefore_energy_counts": summary["tgenBefore"]["energy_counts"],
                "t_energy_counts": summary["t"]["energy_counts"],
                "t_passesAll": summary["t"]["flag_counts"]["passesAll"],
            }
        )
    return {
        "created_utc": created_utc(),
        "executive_status": "near_peak_generated_before_candidate_audited_not_scan_wide_final",
        "human_gate_blocker": True,
        "candidate_supports_near_peak_denominator": True,
        "candidate_supports_scan_wide_final_efficiency": False,
        "mc_energy_coverage": efficiency_inputs["mc_energy_coverage"],
        "generated_before_candidate": generated,
        "aftercut_retention_reference": aftercut,
        "per_file_tree_semantics": per_file,
        "limitations": [
            "`tgenBefore` has more entries than `t`, which supports a generated-before interpretation but does not prove final denominator semantics.",
            "Local MC is at one near-peak energy only, so the denominator cannot by itself validate off-peak acceptance.",
            "`tgenBefore` carries no selected-data period mapping or local compact archive sampling semantics.",
            "Selection-equivalence between the local `passesAll` numerator and official ALEPH Table 9 denominators remains unrecovered.",
        ],
        "anti_tautology_guard": {
            "derive_efficiency_from_table21": False,
            "derive_efficiency_from_archive_fraction": False,
            "derive_efficiency_from_counts": False,
        },
    }


def period_label(row: dict[str, Any]) -> str | None:
    point = row["published_scan_point"]
    year = int(point["year"])
    name = str(point["name"])
    if year == 1992 and name == "lcal":
        return "1992_lcal"
    if year == 1992 and name == "sical":
        return "1992_sical"
    if year in {1993, 1994, 1995}:
        return str(year)
    return None


def period_total_error_relative(label: str) -> float | None:
    table5 = ALEPH_EP_99_104_INPUTS["tables"]["table5_luminosity_systematics"]
    columns = table5["columns"]
    column_by_period = {
        "1992_lcal": "lcal_1992",
        "1992_sical": "sical_1992",
        "1993": "sical_1993",
        "1994": "sical_1994",
        "1995": "sical_1995",
    }
    column = column_by_period.get(label)
    if column is None:
        return None
    value = table5["rows"]["total_error"][columns.index(column)]
    return None if value is None else float(value) * 1.0e-5


def period_correlation(label_a: str, label_b: str) -> float:
    if label_a == label_b:
        return 1.0
    table7 = ALEPH_EP_99_104_INPUTS["tables"]["table7_luminosity_correlation_coefficients"]
    for item in table7["nonzero_coefficients"]:
        row = str(item["row"])
        column = str(item["column"])
        if {row, column} == {label_a, label_b}:
            return float(item["rho"])
    return 0.0


def covariance_for_rows(row_inputs: dict[str, Any]) -> dict[str, Any]:
    rows = row_inputs["rows"]
    labels = [row["row_id"] for row in rows]
    sigma = np.asarray([row["cross_section_candidate"]["sigma_nb"] for row in rows], dtype=np.float64)
    count_unc = np.asarray(
        [row["cross_section_candidate"]["stat_count_uncertainty_nb"] for row in rows],
        dtype=np.float64,
    )
    lumi_stat_unc = np.asarray(
        [
            0.0
            if row["cross_section_candidate"]["luminosity_stat_uncertainty_nb"] is None
            else row["cross_section_candidate"]["luminosity_stat_uncertainty_nb"]
            for row in rows
        ],
        dtype=np.float64,
    )
    eff_unc = np.asarray(
        [row["cross_section_candidate"]["candidate_correction_background_uncertainty_nb"] for row in rows],
        dtype=np.float64,
    )
    count_cov = np.diag(count_unc * count_unc)
    lumi_stat_cov = np.diag(lumi_stat_unc * lumi_stat_unc)
    generated_eff_cov = np.outer(eff_unc, eff_unc)

    lumi_syst_cov = np.zeros((len(rows), len(rows)), dtype=np.float64)
    lumi_syst_rows = []
    for i, row_i in enumerate(rows):
        label_i = period_label(row_i)
        rel_i = period_total_error_relative(label_i) if label_i is not None else None
        active_i = rel_i is not None and row_i["published_scan_point"]["luminosity_status"] in FIT_LUMINOSITY_STATUSES
        lumi_syst_rows.append(
            {
                "row_id": row_i["row_id"],
                "period_label": label_i,
                "relative_total_luminosity_error": rel_i,
                "activated": active_i,
                "inactive_reason": None if active_i else "missing_period_label_or_indicative_luminosity_status",
            }
        )
        if not active_i:
            continue
        for j, row_j in enumerate(rows):
            label_j = period_label(row_j)
            rel_j = period_total_error_relative(label_j) if label_j is not None else None
            active_j = rel_j is not None and row_j["published_scan_point"]["luminosity_status"] in FIT_LUMINOSITY_STATUSES
            if not active_j:
                continue
            rho = period_correlation(str(label_i), str(label_j))
            lumi_syst_cov[i, j] = sigma[i] * sigma[j] * float(rel_i) * float(rel_j) * rho

    total = count_cov + lumi_stat_cov + generated_eff_cov + lumi_syst_cov
    diag = np.sqrt(np.clip(np.diag(total), 0.0, None))
    corr = np.divide(total, np.outer(diag, diag), out=np.zeros_like(total), where=np.outer(diag, diag) > 0)
    eig = np.linalg.eigvalsh(total)
    tolerance = np.finfo(float).eps * max(1.0, float(np.max(np.diag(total)))) * len(rows)
    return {
        "created_utc": created_utc(),
        "scenario_id": V6_SCENARIO,
        "row_labels": labels,
        "fit_row_labels": [
            row["row_id"]
            for row in rows
            if row["published_scan_point"]["luminosity_status"] in FIT_LUMINOSITY_STATUSES
        ],
        "component_matrices": {
            "selected_count_statistical_covariance": count_cov,
            "published_luminosity_statistical_covariance": lumi_stat_cov,
            "generated_before_efficiency_common_covariance": generated_eff_cov,
            "table5_7_luminosity_systematic_candidate_covariance": lumi_syst_cov,
        },
        "total_candidate_covariance": total,
        "total_candidate_correlation": corr,
        "luminosity_systematic_rows": lumi_syst_rows,
        "diagnostics": {
            "rank": int(np.linalg.matrix_rank(total)),
            "min_eigenvalue": float(np.min(eig)),
            "max_eigenvalue": float(np.max(eig)),
            "condition_number": float(np.linalg.cond(total)),
            "is_psd_with_tolerance": bool(np.min(eig) >= -tolerance),
            "psd_tolerance": float(tolerance),
            "finite": bool(np.all(np.isfinite(total))),
            "symmetric": bool(np.allclose(total, total.T)),
            "full_covariance_used_in_reduced_fit": True,
        },
        "source_basis": {
            "selected_counts": "fixed-seed 10 percent selected archived data from v5 gate inputs",
            "published_luminosity_statistical": "ALEPH CERN-EP-99-104 Table 4 stat_error_per_mil",
            "generated_before_efficiency": "phase3_selection/outputs/hadronic_efficiency_inputs_corrected_scope.json",
            "luminosity_systematics": "ALEPH CERN-EP-99-104 Tables 5 and 7 transcribed in aleph_ep_99_104_inputs.py",
        },
        "status": "row_level_candidate_covariance_not_final_fit_covariance",
        "missing_components_for_final_covariance": [
            "Official local period/run-boundary and luminosity denominator mapping.",
            "Correction/background covariance for the local compact aftercut denominator.",
            "Off-peak acceptance covariance matched to the local archive.",
            "Resolved ALEPH Table 2 beam-energy covariance convention.",
            "ALEPH Ref. 41 or equivalent full cross-section/asymmetry covariance package.",
            "Reviewed final corrected-cross-section covariance.",
        ],
    }


def reduced_fit(row_inputs: dict[str, Any], covariance: dict[str, Any], refs: dict[str, Any]) -> dict[str, Any]:
    if refs["status"] != "recovered_from_strategy_reference":
        return {
            "created_utc": created_utc(),
            "fit_status": "not_performed",
            "fit_not_performed_reason": refs["reason"],
            "final_result_authorization": final_result_authorization(),
        }
    rows = [
        row
        for row in row_inputs["rows"]
        if row["published_scan_point"]["luminosity_status"] in FIT_LUMINOSITY_STATUSES
    ]
    labels = covariance["row_labels"]
    fit_labels = [row["row_id"] for row in rows]
    indices = [labels.index(label) for label in fit_labels]
    cov = np.asarray(covariance["total_candidate_covariance"], dtype=np.float64)[np.ix_(indices, indices)]
    inv_cov = np.linalg.pinv(cov)
    x = np.asarray([row["published_scan_point"]["sqrt_s_gev"] for row in rows], dtype=np.float64)
    y = np.asarray([row["cross_section_candidate"]["sigma_nb"] for row in rows], dtype=np.float64)
    e0 = float(refs["fixed_m_z_gev"]["value"])
    width = float(refs["fixed_gamma_z_gev"]["value"])
    basis = (width * width / 4.0) / ((x - e0) * (x - e0) + width * width / 4.0)
    denom = float(basis.T @ inv_cov @ basis)
    if denom <= 0.0:
        return {
            "created_utc": created_utc(),
            "fit_status": "not_performed",
            "fit_not_performed_reason": "Non-positive normal-equation denominator for amplitude-only diagnostic.",
            "final_result_authorization": final_result_authorization(),
        }
    amplitude = float((basis.T @ inv_cov @ y) / denom)
    model = amplitude * basis
    residual = y - model
    chi2 = float(residual.T @ inv_cov @ residual)
    n_parameters = 1
    ndf = len(rows) - n_parameters
    p_value = float(chi2_dist.sf(chi2, ndf)) if ndf > 0 else None
    diag_unc = np.sqrt(np.clip(np.diag(cov), 0.0, None))
    chi2_zero_tolerance = np.finfo(float).eps * max(1.0, float(np.max(np.abs(y)))) * len(rows)
    return {
        "created_utc": created_utc(),
        "fit_status": "computed_reduced_diagnostic_not_final",
        "validation_use": "nonfinal_row_level_scale_and_residual_diagnostic_only",
        "scenario_id": V6_SCENARIO,
        "input_granularity": "row_level_10_percent_candidate",
        "excluded_rows": [
            {
                "row_id": row["row_id"],
                "reason": row["exclusion_reason"],
            }
            for row in row_inputs["rows"]
            if row["excluded_from_reduced_fit"]
        ],
        "model": {
            "name": "toy_lorentzian_fixed_external_mz_gamma_not_isr_convoluted",
            "formula": "sigma = A * (Gamma_Z^2 / 4) / ((sqrt_s - M_Z)^2 + Gamma_Z^2 / 4)",
            "source_status": "diagnostic_only; fixed M_Z and Gamma_Z are external ALEPH reference values, not local results",
            "limitations": [
                "No ISR convolution.",
                "No photon exchange, gamma/Z interference, or electroweak corrections.",
                "No beam-energy spread correction.",
                "Not a ZFITTER, TOPAZ0, or MIZA equivalent.",
            ],
        },
        "fixed_external_parameters": refs,
        "n_points": len(rows),
        "n_parameters": n_parameters,
        "ndf": ndf,
        "chi2": chi2,
        "p_value": p_value,
        "fit_triviality_alarm": bool(ndf <= 0 or abs(chi2) <= chi2_zero_tolerance),
        "full_covariance_used": True,
        "diagnostic_parameters_not_final_results": {
            "toy_amplitude_nb_not_sigma0_had": amplitude,
            "toy_amplitude_uncertainty_nb": math.sqrt(1.0 / denom),
        },
        "row_residuals": [
            {
                "row_id": row["row_id"],
                "sqrt_s_gev": float(x[index]),
                "candidate_sigma_nb": float(y[index]),
                "toy_fit_sigma_nb": float(model[index]),
                "residual_nb": float(residual[index]),
                "diagonal_uncertainty_nb": float(diag_unc[index]),
                "pull_diagonal": float(residual[index] / diag_unc[index]) if diag_unc[index] > 0 else None,
            }
            for index, row in enumerate(rows)
        ],
        "final_result_authorization": final_result_authorization(),
    }


def final_result_authorization() -> dict[str, Any]:
    return {
        "final_results_authorized": False,
        "human_gate_package_ready": False,
        "phase4c_authorized": False,
        "quotes_final_mz_gamma_sigma0_had": False,
        "reason_not_final": (
            "The v6 fit, if present, is a non-final row-level diagnostic with candidate inputs, incomplete covariance, "
            "and a toy non-ISR model. It is not a local M_Z, Gamma_Z, or sigma0_had measurement."
        ),
    }


def unblockability_matrix(
    period: dict[str, Any],
    correction_contract: dict[str, Any],
    generated: dict[str, Any],
    offpeak: dict[str, Any],
    covariance: dict[str, Any],
    fit: dict[str, Any],
) -> dict[str, Any]:
    offpeak_executive = offpeak.get("executive_status")
    if isinstance(offpeak_executive, dict):
        offpeak_status = (
            offpeak_executive.get("blocker_evidence", {}).get("status")
            or offpeak_executive.get("status")
            or offpeak.get("blocker_evidence", {}).get("status")
        )
    else:
        offpeak_status = offpeak.get("blocker_evidence", {}).get("status") or str(offpeak_executive)
    criteria = [
        {
            "criterion": "exact_local_period_and_luminosity_denominator_mapping",
            "status": period["executive_status"],
            "passes_human_gate": False,
            "needed_before_human_gate": True,
        },
        {
            "criterion": "correction_background_applicability",
            "status": "candidate_only_not_activated"
            if correction_contract["executive_status"]["any_component_activated_for_local_final_correction"] is False
            else "active",
            "passes_human_gate": False,
            "needed_before_human_gate": True,
        },
        {
            "criterion": "full_generated_to_selected_efficiency",
            "status": generated["executive_status"],
            "passes_human_gate": False,
            "needed_before_human_gate": True,
        },
        {
            "criterion": "offpeak_acceptance_or_detector_mc",
            "status": offpeak_status,
            "passes_human_gate": False,
            "needed_before_human_gate": True,
        },
        {
            "criterion": "full_fit_covariance",
            "status": covariance["status"],
            "passes_human_gate": False,
            "needed_before_human_gate": True,
        },
        {
            "criterion": "isr_convoluted_fit_implementation",
            "status": "reduced_toy_diagnostic_not_zfitter_equivalent"
            if fit["fit_status"] != "not_performed"
            else "blocked_not_performed",
            "passes_human_gate": False,
            "needed_before_human_gate": True,
        },
        {
            "criterion": "fit_triviality_alarm_for_diagnostic",
            "status": "cleared_for_reduced_diagnostic"
            if fit.get("fit_triviality_alarm") is False
            else "active_or_not_evaluable",
            "passes_human_gate": fit.get("fit_triviality_alarm") is False,
            "needed_before_human_gate": False,
        },
    ]
    return {
        "created_utc": created_utc(),
        "human_gate_package_ready": all(item["passes_human_gate"] for item in criteria if item["needed_before_human_gate"]),
        "phase4c_authorized": False,
        "final_results_authorized": False,
        "downscope_recommendation": "formal_review_required",
        "recommended_action": "reviewed_downscope_or_pause_for_external_inputs",
        "criteria": criteria,
        "required_external_inputs": [
            "Official ALEPH run-period and local archive denominator mapping.",
            "Selection-equivalence and source-specific correction/background applicability for local compact aftercut files.",
            "Off-peak detector-level MC or citable schema-matched acceptance-versus-energy correction with covariance.",
            "ALEPH Ref. 41 or equivalent full covariance package, plus resolved Table 2 beam-energy covariance convention.",
            "ZFITTER/TOPAZ0-equivalent ISR/EW model implementation or a reviewed maintained equivalent.",
        ],
    }


def gate_status(
    row_inputs: dict[str, Any],
    period: dict[str, Any],
    generated: dict[str, Any],
    covariance: dict[str, Any],
    fit: dict[str, Any],
    unblockability: dict[str, Any],
) -> dict[str, Any]:
    return {
        "created_utc": created_utc(),
        "phase4b_gate_attempt_status": "v6_row_level_diagnostics_downscope_package",
        "human_gate_package_ready": unblockability["human_gate_package_ready"],
        "phase4c_authorized": False,
        "final_results_authorized": False,
        "full_unblinding_performed": False,
        "downscope_recommendation": unblockability["downscope_recommendation"],
        "global_guards": {
            "fixed_seed_10_percent_only": True,
            "derives_luminosity_from_counts": False,
            "uses_table21_or_archive_fraction_for_correction": False,
            "quotes_final_mz_gamma_sigma0_had": False,
            "quotes_local_leptonic_results": False,
            "quotes_local_r_l": False,
            "quotes_local_n_nu": False,
            "quotes_alpha_s": False,
            "d19_thrust_revived": False,
        },
        "implemented": [
            "row-level twelve-point generated-before candidate diagnostics",
            "period/luminosity mapping blocker ledger",
            "generated-before denominator semantics audit",
            "row-level candidate covariance with full-covariance reduced diagnostic fit",
            "explicit unblockability/downscope matrix",
        ],
        "validation": {
            "row_count": len(row_inputs["rows"]),
            "table21_used_for_calibration": False,
            "covariance_psd_with_tolerance": covariance["diagnostics"]["is_psd_with_tolerance"],
            "full_covariance_used_in_reduced_fit": fit.get("full_covariance_used", False),
            "fit_status": fit["fit_status"],
            "fit_triviality_alarm": fit.get("fit_triviality_alarm"),
            "fit_ndf": fit.get("ndf"),
        },
        "remaining_blockers": [
            item for item in unblockability["criteria"] if item["needed_before_human_gate"] and not item["passes_human_gate"]
        ],
    }


def commitment_status_v6(
    fit: dict[str, Any],
    status: dict[str, Any],
) -> dict[str, Any]:
    base = read_json(RESULTS / "partial_commitment_status.json")
    payload = dict(base)
    payload.update(
        {
            "created_utc": created_utc(),
            "status_generation_scope": "v6_overlay_on_base_phase4b_partial_commitment_status",
            "base_status_source": "phase4_inference/4b_partial/outputs/results/partial_commitment_status.json",
            "v6_status_source": "phase4_inference/4b_partial/outputs/results/hadronic_lineshape_gate_v6_status.json",
            "D8": (
                "Hadronic lineshape final fit remains unauthorized. Phase 4b v6 adds a reduced non-final "
                f"toy-fit diagnostic with fit_status={fit['fit_status']}; this is not a final hadronic "
                "lineshape fit and does not authorize local resonance-parameter results."
            ),
            "D8_v6_fit_diagnostic": {
                "fit_status": fit["fit_status"],
                "validation_use": fit.get("validation_use"),
                "final_results_authorized": fit["final_result_authorization"]["final_results_authorized"],
                "human_gate_package_ready": fit["final_result_authorization"]["human_gate_package_ready"],
                "phase4c_authorized": fit["final_result_authorization"]["phase4c_authorized"],
                "quotes_final_mz_gamma_sigma0_had": fit["final_result_authorization"][
                    "quotes_final_mz_gamma_sigma0_had"
                ],
                "reason_not_final": fit["final_result_authorization"]["reason_not_final"],
            },
            "remaining_hadronic_human_gate_blockers_v6": status["remaining_blockers"],
        }
    )
    return payload


def write_row_csv(row_inputs: dict[str, Any]) -> None:
    path = RESULTS / "hadronic_lineshape_row_inputs_v6.csv"
    fields = [
        "row_id",
        "sqrt_s_gev",
        "partial_selected_count",
        "partial_luminosity_nb_inv",
        "sigma_nb",
        "total_candidate_uncertainty_nb",
        "table21_sigma_had_nb",
        "ratio_candidate_to_table21",
        "pull_diagonal_validation_only",
        "table21_used_for_calibration",
        "row_status",
    ]
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        for row in row_inputs["rows"]:
            comparison = row["table21_validation"]
            writer.writerow(
                {
                    "row_id": row["row_id"],
                    "sqrt_s_gev": row["published_scan_point"]["sqrt_s_gev"],
                    "partial_selected_count": row["fixed_seed_selected_yields"]["partial_selected_count"],
                    "partial_luminosity_nb_inv": row["published_scan_point"]["luminosity_nb_inv_partial"],
                    "sigma_nb": row["cross_section_candidate"]["sigma_nb"],
                    "total_candidate_uncertainty_nb": row["cross_section_candidate"][
                        "total_candidate_uncertainty_nb"
                    ],
                    "table21_sigma_had_nb": comparison.get("table21_sigma_had_nb"),
                    "ratio_candidate_to_table21": comparison.get("ratio_candidate_to_table21"),
                    "pull_diagonal_validation_only": comparison.get("pull_diagonal_validation_only"),
                    "table21_used_for_calibration": comparison["table21_used_for_calibration"],
                    "row_status": row["row_status"],
                }
            )
    log.info("Wrote %s", path)


def write_artifact(
    row_inputs: dict[str, Any],
    period: dict[str, Any],
    generated: dict[str, Any],
    covariance: dict[str, Any],
    fit: dict[str, Any],
    unblockability: dict[str, Any],
    status: dict[str, Any],
) -> None:
    rows = row_inputs["rows"]
    row_table = [
        [
            row["row_id"],
            row["published_scan_point"]["sqrt_s_gev"],
            row["published_scan_point"]["luminosity_nb_inv_partial"],
            row["fixed_seed_selected_yields"]["partial_selected_count"],
            row["cross_section_candidate"]["sigma_nb"],
            row["cross_section_candidate"]["total_candidate_uncertainty_nb"],
            row["table21_validation"].get("ratio_candidate_to_table21"),
        ]
        for row in rows
    ]
    blocker_table = [
        [item["criterion"], item["status"], item["passes_human_gate"], item["needed_before_human_gate"]]
        for item in unblockability["criteria"]
    ]
    fit_rows = [
        ["fit status", fit["fit_status"]],
        ["n points", fit.get("n_points")],
        ["n parameters", fit.get("n_parameters")],
        ["ndf", fit.get("ndf")],
        ["chi2", fit.get("chi2")],
        ["p-value", fit.get("p_value")],
        ["fit triviality alarm", fit.get("fit_triviality_alarm")],
        ["human gate package ready", status["human_gate_package_ready"]],
        ["phase4c authorized", status["phase4c_authorized"]],
    ]
    text = f"""# Phase 4b Hadronic Lineshape Gate v6

This artifact is a Phase 4b v6 hadronic-lineshape gate continuation. It is versioned and non-destructive relative to v5. It adds twelve row-level candidate inputs, a generated-before denominator audit, a row-level candidate covariance, and an explicit unblockability/downscope matrix.

The package is not a final result. It quotes no local `M_Z`, `Gamma_Z`, `sigma0_had`, local lepton-channel result, local `R_l`, local `N_nu`, `alpha_s`, D19 thrust result, Phase 4c result, or full-data result. Table 21 is used only as a validation overlay and is not used for calibration, tuning, luminosity, corrections, efficiency, or fit choices.

## Row-Level Candidate Inputs

The selected yields are the fixed-seed 10 percent archived hadronic split. Published luminosities are ALEPH Table 4 external inputs scaled by the split fraction. The generated-before MC efficiency remains candidate-only and is not promoted to a final scan-wide correction.

{md_table(["Row", "sqrt(s) GeV", "10 percent lumi nb^-1", "Selected", "Candidate sigma nb", "Candidate unc nb", "Ratio to Table 21"], row_table)}

![V6 row-level candidate hadronic cross sections. The points use fixed-seed 10 percent selected archived hadronic yields, published ALEPH Table 4 luminosities, and the generated-before MC efficiency candidate. Published Table 21 cross sections are drawn only as validation references and are not used to tune or calibrate the candidate inputs.](figures/hadronic_lineshape_v6_row_cross_sections.pdf){{#fig:hadronic-lineshape-v6-row-cross-sections}}

![V6 Table 21 validation ratios. The ratios localize where candidate row-level inputs differ from the published ALEPH validation table. This diagnostic does not define any correction, scale factor, luminosity, efficiency, or fit target.](figures/hadronic_lineshape_v6_table21_ratios.pdf){{#fig:hadronic-lineshape-v6-table21-ratios}}

## Generated-Before Denominator Audit

The generated-before candidate is improved relative to v5 only as a documented near-peak candidate. The local MC has one reconstructed energy and `tgenBefore` has more entries than `t`, but no recovered source proves final generated-denominator semantics, scan-wide off-peak applicability, or local selection-equivalence to ALEPH Table 9.

| Item | Value |
| --- | --- |
| audit status | {generated["executive_status"]} |
| near-peak candidate support | {generated["candidate_supports_near_peak_denominator"]} |
| scan-wide final efficiency support | {generated["candidate_supports_scan_wide_final_efficiency"]} |
| MC energy coverage | {generated["mc_energy_coverage"]} |

## Candidate Covariance

The v6 covariance is row-level and uses selected-count statistics, published luminosity statistical terms where available, a common generated-before MC-efficiency candidate term, and source-backed ALEPH Tables 5 and 7 luminosity systematic candidates where the luminosity row is measured. It is still not the final fit covariance because correction/background, off-peak acceptance, beam-energy, Ref. 41, and final corrected-cross-section covariance terms remain incomplete.

{md_table(["Diagnostic", "Value"], [["rank", covariance["diagnostics"]["rank"]], ["min eigenvalue", covariance["diagnostics"]["min_eigenvalue"]], ["condition number", covariance["diagnostics"]["condition_number"]], ["PSD", covariance["diagnostics"]["is_psd_with_tolerance"]]])}

![V6 row-level candidate covariance correlation. The matrix shows correlations among the twelve row-level generated-before candidate inputs, including common candidate-efficiency and candidate luminosity systematic components. This is a diagnostic covariance only, not the final hadronic lineshape fit covariance.](figures/hadronic_lineshape_v6_covariance_correlation.pdf){{#fig:hadronic-lineshape-v6-covariance-correlation}}

## Reduced Fit Diagnostic

The v6 reduced fit is a non-final diagnostic only. It fixes external ALEPH reference `M_Z` and `Gamma_Z` values from the cited strategy/source artifacts, fits only a toy amplitude, uses the row-level candidate covariance, and has positive degrees of freedom when computed. It is not ISR-convoluted, not ZFITTER-equivalent, and not a measurement of any resonance parameter.

{md_table(["Item", "Value"], fit_rows)}

![V6 reduced fit residuals. The residuals compare row-level candidate inputs to a non-final toy Lorentzian with fixed external ALEPH reference `M_Z` and `Gamma_Z`. This figure is a scale and residual diagnostic only and does not authorize final local resonance-parameter results.](figures/hadronic_lineshape_v6_reduced_fit_residuals.pdf){{#fig:hadronic-lineshape-v6-reduced-fit-residuals}}

## Gate And Downscope Status

The v6 package remains blocked for Phase 4b human-gate approval because required inputs are still unavailable. It should be reviewed as an explicit unblockability/downscope package, not as approval to unblind or proceed to Phase 4c.

The machine-readable downscope recommendation is `{status["downscope_recommendation"]}`. The recommended action is reviewed downscope or pause for external inputs, not Phase 4c authorization.

{md_table(["Criterion", "Status", "Passes human gate", "Needed before human gate"], blocker_table)}

![V6 blocker matrix. The matrix summarizes which human-gate criteria are still failed, partially improved, or diagnostic-only. The purpose is to make the downscope/unblocking decision reviewable without quoting any final physics result.](figures/hadronic_lineshape_v6_blocker_matrix.pdf){{#fig:hadronic-lineshape-v6-blocker-matrix}}

## Machine-Readable Outputs

- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_gate_v6_status.json`
- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_row_inputs_v6.json`
- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_row_inputs_v6.csv`
- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_period_mapping_v6.json`
- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_generated_before_semantics_v6.json`
- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_covariance_v6.json`
- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_reduced_fit_v6.json`
- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_unblockability_matrix_v6.json`

## Reproduction

```bash
pixi run p4b-hadronic-lineshape-gate-v6
pixi run p4b-hadronic-lineshape-plots-v6
pixi run p4b-check
```
"""
    ARTIFACT.write_text(text)
    log.info("Wrote %s", ARTIFACT)


def main() -> None:
    gate_inputs = read_json(RESULTS / "hadronic_lineshape_gate_inputs.json")
    efficiency_inputs = read_json(PHASE3_OUT / "hadronic_efficiency_inputs_corrected_scope.json")
    correction_contract = read_json(P4A_OUT / "hadronic_correction_contract.json")
    offpeak = read_json(P4A_OUT / "hadronic_offpeak_acceptance.json")
    p4a_rows = p4a_row_map()
    row_inputs = build_row_inputs(gate_inputs, p4a_rows)
    period = period_mapping_status(row_inputs)
    generated = generated_before_semantics(efficiency_inputs)
    covariance = covariance_for_rows(row_inputs)
    refs = fixed_external_references()
    fit = reduced_fit(row_inputs, covariance, refs)
    unblockability = unblockability_matrix(period, correction_contract, generated, offpeak, covariance, fit)
    status = gate_status(row_inputs, period, generated, covariance, fit, unblockability)
    commitments_v6 = commitment_status_v6(fit, status)

    write_json(RESULTS / "hadronic_lineshape_row_inputs_v6.json", row_inputs)
    write_row_csv(row_inputs)
    write_json(RESULTS / "hadronic_lineshape_period_mapping_v6.json", period)
    write_json(RESULTS / "hadronic_lineshape_generated_before_semantics_v6.json", generated)
    write_json(RESULTS / "hadronic_lineshape_covariance_v6.json", covariance)
    write_json(RESULTS / "hadronic_lineshape_reduced_fit_v6.json", fit)
    write_json(RESULTS / "hadronic_lineshape_unblockability_matrix_v6.json", unblockability)
    write_json(RESULTS / "hadronic_lineshape_gate_v6_status.json", status)
    write_json(RESULTS / "partial_commitment_status_v6.json", commitments_v6)
    write_artifact(row_inputs, period, generated, covariance, fit, unblockability, status)


if __name__ == "__main__":
    main()
