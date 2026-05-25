from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Any

import numpy as np
from rich.logging import RichHandler

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    handlers=[RichHandler(rich_tracebacks=True)],
)
log = logging.getLogger(__name__)

HERE = Path(__file__).resolve().parent
PHASE4 = HERE.parent
OUT = PHASE4 / "4b_partial" / "outputs"
RESULTS = OUT / "results"
FIG = OUT / "figures"
ARRAYS = OUT / "arrays"

REQUIRED_JSON = [
    "partial_split_manifest.json",
    "partial_hadronic_yields.json",
    "partial_thrust_data_result.json",
    "partial_validation_comparisons.json",
    "partial_covariance_diagnostics.json",
    "partial_thrust_partition_diagnostics.json",
    "partial_input_provenance.json",
    "partial_commitment_status.json",
    "blinding_guard.json",
    "hadronic_phase4b_scope_status.json",
    "hadronic_lineshape_gate_inputs.json",
    "hadronic_lineshape_scan_group_inputs.json",
    "hadronic_lineshape_gate_covariance.json",
    "hadronic_lineshape_fit_diagnostic.json",
    "hadronic_lineshape_gate_status.json",
    "reference_input_hadronic_lineshape_fit.json",
]
REQUIRED_FIGURES = [
    "partial_split_fraction_by_file",
    "partial_hadronic_yields_by_scan_group",
    "partial_detector_thrust_data_mc_ratio",
    "partial_corrected_thrust_vs_expected",
    "partial_corrected_thrust_pulls",
    "partial_all_scan_detector_thrust_data_mc_ratio",
    "partial_all_scan_corrected_thrust_vs_expected",
    "partial_all_scan_corrected_thrust_pulls",
    "partial_covariance_correlation",
    "partial_partition_chi2_summary",
    "partial_whitened_residuals_peak",
    "partial_whitened_residuals_all_scan",
    "partial_lineshape_readiness",
    "candidate_hadronic_cross_sections",
    "candidate_hadronic_scan_group_cross_sections",
    "candidate_hadronic_fit_residuals",
    "candidate_hadronic_covariance_correlation",
    "reference_input_hadronic_lineshape_fit",
]
FORBIDDEN_KEY_PARTS = [
    "inference_observed",
    "observed_full",
    "local_r_l_result",
    "local_n_nu_result",
    "r_l_alpha_s_result",
    "count_derived_luminosity",
]


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text())


def walk_keys(obj: Any, prefix: str = "") -> list[str]:
    keys: list[str] = []
    if isinstance(obj, dict):
        for key, value in obj.items():
            full = f"{prefix}.{key}" if prefix else str(key)
            keys.append(full)
            keys.extend(walk_keys(value, full))
    elif isinstance(obj, list):
        for index, value in enumerate(obj):
            keys.extend(walk_keys(value, f"{prefix}[{index}]"))
    return keys


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def main() -> None:
    for name in REQUIRED_JSON:
        path = RESULTS / name
        require(path.exists(), f"Missing required JSON: {path}")
        payload = read_json(path)
        forbidden = [
            key
            for key in walk_keys(payload)
            if any(part in key.lower() for part in FORBIDDEN_KEY_PARTS)
        ]
        require(not forbidden, f"Forbidden full-data/local result key(s) in {path}: {forbidden}")

    split = read_json(RESULTS / "partial_split_manifest.json")
    guard = read_json(RESULTS / "blinding_guard.json")
    comparisons = read_json(RESULTS / "partial_validation_comparisons.json")
    covariance = read_json(RESULTS / "partial_covariance_diagnostics.json")
    partitions = read_json(RESULTS / "partial_thrust_partition_diagnostics.json")
    commitments = read_json(RESULTS / "partial_commitment_status.json")
    commitments_v6 = read_json(RESULTS / "partial_commitment_status_v6.json")
    hadronic_scope = read_json(RESULTS / "hadronic_phase4b_scope_status.json")
    gate_inputs = read_json(RESULTS / "hadronic_lineshape_gate_inputs.json")
    gate_covariance = read_json(RESULTS / "hadronic_lineshape_gate_covariance.json")
    gate_fit = read_json(RESULTS / "hadronic_lineshape_fit_diagnostic.json")
    gate_status = read_json(RESULTS / "hadronic_lineshape_gate_status.json")
    gate_v6_status = read_json(RESULTS / "hadronic_lineshape_gate_v6_status.json")
    row_inputs_v6 = read_json(RESULTS / "hadronic_lineshape_row_inputs_v6.json")
    period_mapping_v6 = read_json(RESULTS / "hadronic_lineshape_period_mapping_v6.json")
    generated_before_v6 = read_json(RESULTS / "hadronic_lineshape_generated_before_semantics_v6.json")
    covariance_v6 = read_json(RESULTS / "hadronic_lineshape_covariance_v6.json")
    reduced_fit_v6 = read_json(RESULTS / "hadronic_lineshape_reduced_fit_v6.json")
    unblockability_v6 = read_json(RESULTS / "hadronic_lineshape_unblockability_matrix_v6.json")

    require(split["partial_data_seed"] == 2026052304, "Unexpected Phase 4b split seed")
    require(abs(split["partial_fraction"] - 0.10) < 1e-12, "Unexpected Phase 4b split fraction")
    require(split["full_unblinding_performed"] is False, "Split manifest claims full unblinding")
    require(guard["full_unblinding_performed"] is False, "Blinding guard claims full unblinding")
    require(guard["phase4c_approval_required"] is True, "Phase 4c approval guard is not set")
    require(len(split["selected_key_digest_blake2b16"]) == 32, "Selected-key digest is missing or malformed")

    require(
        hadronic_scope["phase4b_executor_status"] == "reference_input_review_ready_strict_independent_blocked",
        "Hadronic Phase 4b scope status does not mark the corrected reference-input status",
    )
    package = hadronic_scope["phase4b_current_package"]
    require(package["approval_ready"] is False, "Hadronic Phase 4b scope status claims approval before review/gate")
    require(package["status_only"] is False, "Hadronic Phase 4b scope status still marks reference-input package as status-only")
    require(
        package["strict_independent_human_gate_package_ready"] is False,
        "Strict independent ledger is incorrectly human-gate ready",
    )
    require(
        package["reference_input_human_gate_package_ready_after_panel_pass"] is True,
        "Reference-input package is not marked human-gate ready after panel pass",
    )
    require(
        package["review_ready_for_reference_input_package"] is True,
        "Reference-input package is not marked review-ready",
    )
    global_guards = hadronic_scope["global_guards"]
    require(global_guards["fixed_seed_10_percent_only"] is True, "Hadronic status does not enforce 10 percent only")
    require(global_guards["full_unblinding_performed"] is False, "Hadronic status claims full unblinding")
    require(global_guards["phase4c_authorized"] is False, "Hadronic status authorizes Phase 4c")
    require(global_guards["human_gate_package_ready"] is True, "Hadronic status does not mark reference-input human gate package ready")
    require(
        global_guards["strict_independent_human_gate_package_ready"] is False,
        "Hadronic status marks strict independent human gate ready",
    )
    require(
        global_guards["reference_input_human_gate_package_ready_after_panel_pass"] is True,
        "Hadronic status does not mark reference-input human gate ready after panel pass",
    )
    require(global_guards["final_results_authorized"] is False, "Hadronic status authorizes final results")
    require(global_guards["quotes_final_mz_gamma_sigma0_had"] is False, "Hadronic status quotes final lineshape values")
    require(global_guards["quotes_local_leptonic_results"] is False, "Hadronic status quotes local leptonic results")
    require(global_guards["quotes_local_r_l"] is False, "Hadronic status quotes local R_l")
    require(global_guards["quotes_local_n_nu"] is False, "Hadronic status quotes local N_nu")
    require(global_guards["quotes_alpha_s"] is False, "Hadronic status quotes alpha_s")
    require(global_guards["derives_luminosity_from_counts"] is False, "Hadronic status derives luminosity from counts")
    require(
        global_guards["uses_table21_or_archive_fraction_for_correction"] is False,
        "Hadronic status uses Table 21/archive fractions for correction",
    )
    require(
        global_guards["uses_published_reference_cross_sections_for_closure"] is True,
        "Hadronic status does not record the published-reference closure input",
    )
    require(
        hadronic_scope["ledgers"]["strict_independent_reproduction"]["status"] == "blocked",
        "Strict independent ledger is not blocked",
    )
    require(
        hadronic_scope["ledgers"]["reference_input_hadronic_validation"]["status"] == "review_ready",
        "Reference-input ledger is not review-ready",
    )
    hadronic_validation = hadronic_scope["hadronic_10_percent_validation"]
    require(hadronic_validation["valid"] is True, "Hadronic 10 percent split/yield validation is not valid")
    require(
        hadronic_validation["validation_type"] == "split_and_selected_yield_mechanics_only",
        "Hadronic validation is not limited to split/yield mechanics",
    )
    require(hadronic_validation["not_a_cross_section_or_fit"] is True, "Hadronic validation claims a cross-section or fit")
    require(
        hadronic_scope["branch_status"]["hadronic_lineshape"]["final_fit_authorized"] is False,
        "Hadronic branch authorizes a final fit",
    )
    require(
        hadronic_scope["branch_status"]["d19_thrust"]["status"] == "unsupported_downscope_required",
        "D19 status is not preserved in current hadronic status guard",
    )
    require(hadronic_scope["branch_status"]["d19_thrust"]["revived"] is False, "D19 thrust is marked revived")
    require(
        hadronic_scope["branch_status"]["local_lepton_channels"]["fabricated"] is False,
        "Local lepton channels are marked fabricated/active",
    )
    require(hadronic_scope["branch_status"]["local_r_l"]["fabricated"] is False, "Local R_l is marked fabricated/active")
    require(hadronic_scope["branch_status"]["local_n_nu"]["fabricated"] is False, "Local N_nu is marked fabricated/active")
    require(
        hadronic_scope["branch_status"]["alpha_s"]["r_l_alpha_s_fabricated"] is False,
        "R_l alpha_s is marked fabricated/active",
    )
    require(
        hadronic_scope["branch_status"]["alpha_s"]["thrust_alpha_s_revived"] is False,
        "Thrust alpha_s is marked revived",
    )
    require(
        len(hadronic_scope["remaining_blockers"]) >= 5,
        "Hadronic status does not carry the full blocker table",
    )
    require(
        all(row["needed_before_reference_input_human_gate"] is False for row in hadronic_scope["remaining_blockers"]),
        "Strict blockers are still marked as needed before the reference-input human gate",
    )
    require(
        gate_status["phase4b_gate_attempt_status"] == "candidate_diagnostics_human_gate_blocked",
        "Hadronic lineshape gate status is not blocked candidate diagnostics",
    )
    require(gate_status["moves_beyond_status_only"] is True, "Hadronic lineshape gate did not move beyond status-only")
    require(gate_status["human_gate_package_ready"] is False, "Hadronic lineshape gate claims human-gate readiness")
    require(gate_status["phase4c_authorized"] is False, "Hadronic lineshape gate authorizes Phase 4c")
    require(gate_status["final_results_authorized"] is False, "Hadronic lineshape gate authorizes final results")
    require(gate_status["full_unblinding_performed"] is False, "Hadronic lineshape gate claims full unblinding")
    gate_guards = gate_status["global_guards"]
    require(gate_guards["derives_luminosity_from_counts"] is False, "Gate derives luminosity from counts")
    require(
        gate_guards["uses_table21_or_archive_fraction_for_correction"] is False,
        "Gate uses Table 21 or archive fraction for correction",
    )
    require(gate_guards["quotes_final_mz_gamma_sigma0_had"] is False, "Gate quotes final hadronic parameters")
    require(gate_guards["quotes_local_leptonic_results"] is False, "Gate quotes local lepton results")
    require(gate_guards["quotes_local_r_l"] is False, "Gate quotes local R_l")
    require(gate_guards["quotes_local_n_nu"] is False, "Gate quotes local N_nu")
    require(gate_guards["quotes_alpha_s"] is False, "Gate quotes alpha_s")
    require(gate_guards["d19_thrust_revived"] is False, "Gate revives D19 thrust")
    require(
        gate_status["validation"]["row_level_full_rescan_matches_phase4a_assignments"] is True,
        "Gate row-level full rescan does not match Phase 4a assignments",
    )
    require(
        gate_status["validation"]["covariance_psd_with_tolerance"] is True,
        "Gate candidate covariance is not PSD",
    )
    require(
        gate_status["validation"]["fit_diagnostic_status"] == "computed_diagnostic_not_final",
        "Gate fit diagnostic did not run as a non-final diagnostic",
    )
    require(
        gate_status["validation"]["primary_diagnostic_scenario"]
        == "generated_before_to_reconstructed_selected_efficiency_candidate",
        "Gate primary diagnostic scenario is not the generated-before MC candidate",
    )
    require(
        gate_status["validation"]["table21_used_for_calibration"] is False,
        "Gate Table 21 validation is marked as calibration",
    )
    require(
        gate_status["validation"]["fit_triviality_alarm"] is True,
        "Gate does not flag the three-point/three-parameter fit triviality alarm",
    )
    require(len(gate_status["blockers_removed"]) >= 3, "Gate does not document removed status-only blockers")
    require(len(gate_status["remaining_blockers"]) >= 6, "Gate does not document remaining blockers")
    require(
        "isr_convoluted_fit_implementation"
        in {item["blocker"] for item in gate_status["remaining_blockers"]},
        "Gate does not keep ISR-convoluted fit implementation blocked",
    )
    require(
        gate_inputs["anti_tautology_guards"]["derive_luminosity_from_counts"] is False,
        "Gate inputs derive luminosity from counts",
    )
    require(
        gate_inputs["anti_tautology_guards"]["derive_correction_from_table21_agreement"] is False,
        "Gate inputs derive correction from Table 21 agreement",
    )
    require(
        gate_inputs["anti_tautology_guards"]["fabricate_local_leptonic_channels"] is False,
        "Gate inputs fabricate local leptonic channels",
    )
    require(len(gate_inputs["rows"]) == 12, "Gate input table does not contain the 12 assigned hadronic rows")
    require(
        "generated_before_to_reconstructed_selected_efficiency_candidate" in gate_inputs["correction_scenarios"],
        "Gate does not serialize the generated-before MC efficiency candidate",
    )
    scenario_statuses = {item["status"] for item in gate_inputs["correction_scenarios"].values()}
    require(
        all("candidate" in status or "diagnostic" in status for status in scenario_statuses),
        "Gate correction scenarios are not all candidate or diagnostic",
    )
    require(
        any(
            scenario["status"] == "candidate_only_not_full_generated_to_selected_efficiency"
            for scenario in gate_inputs["correction_scenarios"].values()
        ),
        "Gate does not preserve local MC denominator limitation",
    )
    require(
        gate_covariance["diagnostics"]["is_psd_with_tolerance"] is True,
        "Gate covariance diagnostics are not PSD",
    )
    require(
        len(gate_covariance["missing_components_for_final_covariance"]) >= 5,
        "Gate covariance does not serialize missing final-covariance components",
    )
    require(
        gate_fit["model"]["name"] == "toy_lorentzian_in_sqrt_s_not_isr_convoluted_breit_wigner",
        "Gate fit diagnostic is not labelled as a toy non-ISR model",
    )
    require(
        gate_fit["final_result_authorization"]["final_results_authorized"] is False,
        "Gate fit diagnostic authorizes final results",
    )
    require(
        gate_fit["final_result_authorization"]["quotes_final_mz_gamma_sigma0_had"] is False,
        "Gate fit diagnostic quotes final hadronic parameters",
    )
    require(gate_fit["fit_triviality_alarm"] is True, "Gate fit diagnostic does not flag triviality")
    require(
        "not final" in gate_fit["final_result_authorization"]["reason_not_final"].lower(),
        "Gate fit diagnostic does not state why it is not final",
    )
    require(
        gate_v6_status["phase4b_gate_attempt_status"] == "v6_row_level_diagnostics_downscope_package",
        "V6 gate status is not the row-level downscope package",
    )
    require(gate_v6_status["human_gate_package_ready"] is False, "V6 gate claims human-gate readiness")
    require(gate_v6_status["phase4c_authorized"] is False, "V6 gate authorizes Phase 4c")
    require(gate_v6_status["final_results_authorized"] is False, "V6 gate authorizes final results")
    require(gate_v6_status["full_unblinding_performed"] is False, "V6 gate claims full unblinding")
    require(
        gate_v6_status["downscope_recommendation"] == "formal_review_required",
        "V6 gate lacks the formal-review downscope recommendation",
    )
    gate_v6_guards = gate_v6_status["global_guards"]
    require(gate_v6_guards["fixed_seed_10_percent_only"] is True, "V6 gate is not limited to fixed-seed 10 percent")
    require(gate_v6_guards["derives_luminosity_from_counts"] is False, "V6 gate derives luminosity from counts")
    require(
        gate_v6_guards["uses_table21_or_archive_fraction_for_correction"] is False,
        "V6 gate uses Table 21 or archive fractions for correction",
    )
    require(gate_v6_guards["quotes_final_mz_gamma_sigma0_had"] is False, "V6 gate quotes final hadronic parameters")
    require(gate_v6_guards["quotes_local_leptonic_results"] is False, "V6 gate quotes local leptonic results")
    require(gate_v6_guards["quotes_local_r_l"] is False, "V6 gate quotes local R_l")
    require(gate_v6_guards["quotes_local_n_nu"] is False, "V6 gate quotes local N_nu")
    require(gate_v6_guards["quotes_alpha_s"] is False, "V6 gate quotes alpha_s")
    require(gate_v6_guards["d19_thrust_revived"] is False, "V6 gate revives D19 thrust")
    require(gate_v6_status["validation"]["row_count"] == 12, "V6 gate does not serialize 12 row-level inputs")
    require(
        gate_v6_status["validation"]["table21_used_for_calibration"] is False,
        "V6 gate marks Table 21 as calibration",
    )
    require(
        gate_v6_status["validation"]["covariance_psd_with_tolerance"] is True,
        "V6 candidate covariance is not PSD",
    )
    require(
        gate_v6_status["validation"]["full_covariance_used_in_reduced_fit"] is True,
        "V6 reduced fit does not use the full candidate covariance",
    )
    require(
        gate_v6_status["validation"]["fit_status"] == "computed_reduced_diagnostic_not_final",
        "V6 reduced fit did not run as a non-final diagnostic",
    )
    require(gate_v6_status["validation"]["fit_ndf"] > 0, "V6 reduced fit has non-positive degrees of freedom")
    require(
        gate_v6_status["validation"]["fit_triviality_alarm"] is False,
        "V6 reduced fit still triggers the triviality alarm",
    )
    v6_blockers = {item["criterion"] for item in gate_v6_status["remaining_blockers"]}
    required_v6_blockers = {
        "exact_local_period_and_luminosity_denominator_mapping",
        "correction_background_applicability",
        "full_generated_to_selected_efficiency",
        "offpeak_acceptance_or_detector_mc",
        "full_fit_covariance",
        "isr_convoluted_fit_implementation",
    }
    require(
        required_v6_blockers.issubset(v6_blockers),
        f"V6 gate does not preserve all human-gate blockers: {required_v6_blockers - v6_blockers}",
    )
    require(
        row_inputs_v6["anti_tautology_guards"]["derive_luminosity_from_counts"] is False,
        "V6 row inputs derive luminosity from counts",
    )
    require(
        row_inputs_v6["anti_tautology_guards"]["derive_correction_from_table21_agreement"] is False,
        "V6 row inputs derive corrections from Table 21 agreement",
    )
    require(
        row_inputs_v6["anti_tautology_guards"]["derive_correction_from_archive_fraction"] is False,
        "V6 row inputs derive corrections from archive fractions",
    )
    require(
        row_inputs_v6["anti_tautology_guards"]["table21_used_for_calibration"] is False,
        "V6 row inputs mark Table 21 as calibration",
    )
    require(len(row_inputs_v6["rows"]) == 12, "V6 row input table does not contain 12 rows")
    require(
        all(row["table21_validation"]["table21_used_for_calibration"] is False for row in row_inputs_v6["rows"]),
        "At least one V6 row marks Table 21 as calibration",
    )
    require(
        any(row["excluded_from_reduced_fit"] is True for row in row_inputs_v6["rows"]),
        "V6 row inputs do not identify rows excluded from the reduced diagnostic fit",
    )
    require(
        period_mapping_v6["executive_status"] == "blocked_exact_mapping_not_recovered",
        "V6 period mapping does not preserve the exact-mapping blocker",
    )
    require(period_mapping_v6["human_gate_blocker"] is True, "V6 period mapping is not marked as a human-gate blocker")
    require(
        generated_before_v6["executive_status"]
        == "near_peak_generated_before_candidate_audited_not_scan_wide_final",
        "V6 generated-before audit has an unexpected status",
    )
    require(
        generated_before_v6["candidate_supports_near_peak_denominator"] is True,
        "V6 generated-before audit lost near-peak candidate support",
    )
    require(
        generated_before_v6["candidate_supports_scan_wide_final_efficiency"] is False,
        "V6 generated-before audit claims scan-wide final efficiency support",
    )
    require(
        generated_before_v6["anti_tautology_guard"]["derive_efficiency_from_table21"] is False,
        "V6 generated-before audit derives efficiency from Table 21",
    )
    require(len(covariance_v6["row_labels"]) == 12, "V6 covariance is not row-level over 12 rows")
    require(
        covariance_v6["diagnostics"]["is_psd_with_tolerance"] is True,
        "V6 covariance diagnostics are not PSD",
    )
    require(
        covariance_v6["diagnostics"]["full_covariance_used_in_reduced_fit"] is True,
        "V6 covariance does not record full-covariance reduced-fit use",
    )
    require(
        len(covariance_v6["missing_components_for_final_covariance"]) >= 5,
        "V6 covariance does not serialize missing final-covariance components",
    )
    require(
        reduced_fit_v6["fit_status"] == "computed_reduced_diagnostic_not_final",
        "V6 reduced fit was not computed as a non-final diagnostic",
    )
    require(reduced_fit_v6["ndf"] > 0, "V6 reduced fit has non-positive degrees of freedom")
    require(reduced_fit_v6["fit_triviality_alarm"] is False, "V6 reduced fit triggers the triviality alarm")
    require(reduced_fit_v6["full_covariance_used"] is True, "V6 reduced fit does not use the full covariance")
    require(
        reduced_fit_v6["model"]["name"] == "toy_lorentzian_fixed_external_mz_gamma_not_isr_convoluted",
        "V6 reduced fit is not labelled as a toy non-ISR model",
    )
    require(
        reduced_fit_v6["fixed_external_parameters"]["fixed_external_reference_not_local_result"] is True,
        "V6 reduced fit fixed references are not marked external",
    )
    require(
        reduced_fit_v6["final_result_authorization"]["final_results_authorized"] is False,
        "V6 reduced fit authorizes final results",
    )
    require(
        reduced_fit_v6["final_result_authorization"]["quotes_final_mz_gamma_sigma0_had"] is False,
        "V6 reduced fit quotes final hadronic parameters",
    )
    v6_reason = reduced_fit_v6["final_result_authorization"]["reason_not_final"].lower()
    require(
        "not final" in v6_reason or "non-final" in v6_reason,
        "V6 reduced fit does not state why it is not final",
    )
    require(unblockability_v6["human_gate_package_ready"] is False, "V6 unblockability marks human gate ready")
    require(unblockability_v6["phase4c_authorized"] is False, "V6 unblockability authorizes Phase 4c")
    require(unblockability_v6["final_results_authorized"] is False, "V6 unblockability authorizes final results")
    require(
        unblockability_v6["downscope_recommendation"] == "formal_review_required",
        "V6 unblockability lacks the formal-review downscope recommendation",
    )
    require(
        required_v6_blockers.issubset(
            {item["criterion"] for item in unblockability_v6["criteria"] if item["needed_before_human_gate"]}
        ),
        "V6 unblockability matrix omits at least one required human-gate blocker",
    )
    require(
        all(
            item["passes_human_gate"] is False
            for item in unblockability_v6["criteria"]
            if item["needed_before_human_gate"]
        ),
        "V6 unblockability matrix passes a required human-gate blocker",
    )
    require(
        any(
            item["criterion"] == "fit_triviality_alarm_for_diagnostic" and item["passes_human_gate"] is True
            for item in unblockability_v6["criteria"]
        ),
        "V6 unblockability matrix does not document the cleared diagnostic triviality alarm",
    )
    require(
        (RESULTS / "hadronic_lineshape_row_inputs_v6.csv").exists(),
        "Missing V6 row-level CSV output",
    )

    frac = split["totals"]["partial_entry_fraction"]
    require(0.095 <= frac <= 0.105, f"Partial entry fraction outside broad 10 percent check: {frac}")
    require(comparisons["full_covariance_chi2_vs_phase4a_truth"]["status"] == "computed", "Primary chi2 was not computed")
    require(comparisons["primary_partition"] == "peak", "Primary thrust validation is not the D19 peak partition")
    require(comparisons["cross_check_partition"] == "all_scan", "Cross-check thrust partition is not all_scan")
    require("D19" in commitments, "Commitment status does not explicitly clear D19")
    require(
        commitments["D19"].startswith("unsupported_downscope_required"),
        "Commitment status does not carry the reviewed D19 unsupported downscope",
    )
    downstream_d19 = commitments.get("downstream_d19_downscope", {})
    require(
        downstream_d19.get("d19_status") == "unsupported_downscope_required",
        "Partial commitment status lacks the reviewed D19 downscope object",
    )
    require(
        commitments.get("phase4b_human_gate_status") == "reference_input_hadronic_review_ready_d19_thrust_blocked",
        "Phase 4b human gate status does not distinguish reference-input readiness from D19 thrust block",
    )
    require(
        commitments.get("phase4c_hadronic_status") == "not_authorized_until_phase4b_hadronic_gate",
        "Phase 4c hadronic status is not split from the D19 block",
    )
    require(
        commitments.get("phase4c_thrust_status") == "blocked_by_phase3_d19_downscope",
        "Phase 4c thrust is not blocked in partial commitment status",
    )
    require(
        commitments_v6.get("status_generation_scope") == "v6_overlay_on_base_phase4b_partial_commitment_status",
        "V6 commitment status is not marked as a v6 overlay",
    )
    require(
        "non-final toy-fit diagnostic" in commitments_v6["D8"].lower(),
        "V6 D8 status does not distinguish the reduced diagnostic from a final fit",
    )
    d8_v6 = commitments_v6["D8_v6_fit_diagnostic"]
    require(
        d8_v6["fit_status"] == "computed_reduced_diagnostic_not_final",
        "V6 D8 status does not point to the reduced non-final diagnostic fit",
    )
    require(d8_v6["final_results_authorized"] is False, "V6 D8 status authorizes final results")
    require(d8_v6["human_gate_package_ready"] is False, "V6 D8 status marks the human gate ready")
    require(d8_v6["phase4c_authorized"] is False, "V6 D8 status authorizes Phase 4c")
    require(
        d8_v6["quotes_final_mz_gamma_sigma0_had"] is False,
        "V6 D8 status quotes final hadronic parameters",
    )
    require(partitions["primary_partition"] == "peak", "Partition diagnostics primary partition is not peak")
    require(partitions["cross_check_partition"] == "all_scan", "Partition diagnostics cross-check partition is not all_scan")
    require(
        partitions["partitions"]["all_scan"]["thrust"]["cross_check_only"] is True,
        "all_scan partition is not labelled cross-check only",
    )
    no_tuning = partitions["no_tuning_contract"]
    require(no_tuning["correction_factors_retuned_after_10_percent_data"] is False, "Correction factors were marked retuned")
    require(no_tuning["covariance_resized_after_10_percent_data"] is False, "Covariance was marked resized")
    require(no_tuning["systematic_sizes_changed_after_10_percent_data"] is False, "Systematic sizes were marked changed")
    require(no_tuning["binning_or_fit_range_changed_after_10_percent_data"] is False, "Binning or fit range was marked changed")
    require(
        covariance["diagnostics"]["total_diagnostic_covariance_reduced_drop_last_bin"]["is_psd_with_tolerance"] is True,
        "Reduced total diagnostic covariance is not PSD within tolerance",
    )

    arrays_path = ARRAYS / "partial_thrust_arrays.npz"
    require(arrays_path.exists(), f"Missing arrays file: {arrays_path}")
    arrays = np.load(arrays_path)
    require("corrected_partial_density" in arrays.files, "Arrays file lacks corrected_partial_density")
    require("partition_corrected_partial_density" in arrays.files, "Arrays file lacks partition corrected densities")
    require("partition_pulls_vs_phase4a_truth" in arrays.files, "Arrays file lacks partition pulls")
    require(np.all(np.isfinite(arrays["corrected_partial_density"])), "Corrected partial density contains non-finite values")
    require(arrays["partition_corrected_partial_density"].shape[0] == 7, "Arrays file does not contain all seven partitions")

    captions = read_json(OUT / "figure_captions.json")
    for name in REQUIRED_FIGURES:
        require((FIG / f"{name}.pdf").exists(), f"Missing PDF figure: {name}")
        require((FIG / f"{name}.png").exists(), f"Missing PNG figure: {name}")
        caption = captions.get(name, "")
        sentence_count = caption.count(".")
        require(sentence_count >= 2, f"Caption for {name} is too short")

    artifact = OUT / "INFERENCE_PARTIAL.md"
    require(artifact.exists(), f"Missing artifact: {artifact}")
    text = artifact.read_text()
    require("not a final observed result" in text.lower(), "Artifact does not clearly distinguish 10 percent diagnostics")
    require("reference-input hadronic validation package" in text.lower(), "Artifact lacks reference-input framing")
    require("strict independent aleph reproduction" in text.lower(), "Artifact does not distinguish strict reproduction ledger")
    require("published-reference closure" in text.lower(), "Artifact does not identify the nominal fit as a published-reference closure")
    require(
        "not an independent archived-data cross-section validation" in text.lower(),
        "Artifact still frames the published-reference closure as independent archived-data validation",
    )
    require("count-derived luminosity" in text.lower(), "Artifact lacks count-derived luminosity guard")
    require("d19" in text.lower(), "Artifact does not document the D19 partition scope")
    require("unsupported_downscope_required" in text, "Artifact does not document the reviewed D19 downscope")
    require("ready for review as the **reference-input** phase 4b human-gate package" in text.lower(), "Artifact does not authorize reference-input human-gate review")
    require("hadronic lineshape branch remains active" in text.lower(), "Artifact does not preserve hadronic continuation")
    require("reference-input hadronic validation is the active 4b path" in text.lower(), "Artifact does not instruct note writer to preserve reference-input scope")
    require("all_scan" in text, "Artifact does not document the all_scan cross-check")
    gate_artifact = OUT / "HADRONIC_LINESHAPE_GATE.md"
    require(gate_artifact.exists(), f"Missing hadronic lineshape gate artifact: {gate_artifact}")
    gate_text = gate_artifact.read_text()
    require("moves beyond the previous status-only package" in gate_text, "Gate artifact lacks beyond-status-only framing")
    require("not a Phase 4b human-gate approval package" in gate_text, "Gate artifact does not block human gate")
    require("No final local" in gate_text, "Gate artifact lacks final-result guard")
    require("generated-before" in gate_text, "Gate artifact does not document the generated-before candidate path")
    require("table21_used_for_calibration=false" in gate_text, "Gate artifact lacks Table 21 validation-only guard")
    require("toy Lorentzian" in gate_text, "Gate artifact does not label the fit as toy")
    require("must not be quoted as final" in gate_text, "Gate artifact does not block final parameter quoting")
    reference_artifact = OUT / "REFERENCE_INPUT_HADRONIC_LINESHAPE_4B.md"
    require(reference_artifact.exists(), f"Missing reference-input artifact: {reference_artifact}")
    reference_text = reference_artifact.read_text().lower()
    require("reference-input hadronic path" in reference_text, "Reference artifact lacks reference-input framing")
    require("retired v6 row-level" in reference_text, "Reference artifact does not retire v6 row-level path")
    require("published external inputs" in reference_text, "Reference artifact lacks published-input correction framing")
    require("not the deconvolved lep `sigma0_had` pseudo-observable" in reference_text, "Reference artifact misframes ISR amplitude")
    reference_payload = read_json(RESULTS / "reference_input_hadronic_lineshape_fit.json")
    require(
        reference_payload["authorization"]["reference_input_phase4b_validation_result"] is True,
        "Reference payload does not authorize reference-input validation",
    )
    require(
        reference_payload["fit"]["validation_status"]
        == "published_reference_model_plumbing_closure_not_archived_data_validation",
        "Reference payload does not label the nominal fit as a published-reference closure",
    )
    require(
        reference_payload["fit"]["published_reference_corrected"]["full_covariance_used"] is False,
        "Reference payload incorrectly labels diagonal published-reference uncertainties as full covariance",
    )
    require(
        reference_payload["authorization"]["phase4c_authorized"] is False,
        "Reference payload incorrectly authorizes Phase 4c",
    )
    require(
        reference_payload["fit"]["published_reference_corrected"]["p_value"] > 0.05,
        "Reference-input nominal fit does not pass p-value threshold",
    )
    log.info("Phase 4b partial artifact checks passed")


if __name__ == "__main__":
    main()
