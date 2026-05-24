from __future__ import annotations

import json
import logging
import re
from pathlib import Path

from rich.logging import RichHandler


logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    handlers=[RichHandler(rich_tracebacks=True)],
)
log = logging.getLogger(__name__)

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "phase4_inference" / "4a_expected" / "outputs"
ARTIFACT = OUT / "INFERENCE_EXPECTED.md"
RESULTS = OUT / "results"
THRUST_RESULT = RESULTS / "thrust_expected_result.json"
THRUST_VALIDATION = RESULTS / "thrust_validation.json"
LINESHAPE_STATUS = RESULTS / "hadronic_lineshape_status.json"
PUBLISHED_REFERENCES = RESULTS / "published_reference_quantities.json"
PROVENANCE = RESULTS / "input_provenance.json"
ALEPH_INPUTS = OUT / "aleph_ep_99_104_inputs.json"
ALEPH_MAPPING = OUT / "aleph_ep_99_104_mapping.json"
RESPONSE_DIAGNOSTICS = RESULTS / "thrust_response_diagnostics.json"
COVARIANCE_DECOMPOSITION = RESULTS / "thrust_covariance_decomposition.json"
REDUCED_COVARIANCE_DIAGNOSTICS = RESULTS / "thrust_reduced_covariance_diagnostics.json"
REGRESSION_AUDIT_FROM_4B = RESULTS / "thrust_regression_audit_from_4b.json"
COMMITMENT_STATUS = RESULTS / "commitment_status_phase4a.json"
HADRONIC_INPUT_TABLE = OUT / "hadronic_lineshape_input_table.json"
HADRONIC_CONTINUATION = OUT / "HADRONIC_CONTINUATION.md"
HADRONIC_APPLICABILITY_JSON = OUT / "hadronic_applicability_diagnostics.json"
HADRONIC_APPLICABILITY_CSV = OUT / "hadronic_applicability_diagnostics.csv"
HADRONIC_APPLICABILITY = OUT / "HADRONIC_APPLICABILITY.md"
HADRONIC_PERIOD_MAPPING_JSON = OUT / "hadronic_period_mapping_diagnostics.json"
HADRONIC_PERIOD_MAPPING_CSV = OUT / "hadronic_period_mapping_diagnostics.csv"
HADRONIC_PERIOD_MAPPING = OUT / "HADRONIC_PERIOD_MAPPING.md"
HADRONIC_ISR_MODEL_JSON = OUT / "hadronic_isr_model_contract.json"
HADRONIC_ISR_MODEL = OUT / "HADRONIC_ISR_MODEL_CONTRACT.md"
HADRONIC_COVARIANCE_JSON = OUT / "hadronic_covariance_contract.json"
HADRONIC_COVARIANCE = OUT / "HADRONIC_COVARIANCE_CONTRACT.md"
HADRONIC_CORRECTION_JSON = OUT / "hadronic_correction_contract.json"
HADRONIC_CORRECTION = OUT / "HADRONIC_CORRECTION_CONTRACT.md"
HADRONIC_OFFPEAK_JSON = OUT / "hadronic_offpeak_acceptance.json"
HADRONIC_OFFPEAK = OUT / "HADRONIC_OFFPEAK_ACCEPTANCE.md"
D19_THRUST_STATUS = RESULTS / "d19_thrust_status.json"
PHASE4C_HADRONIC_STATUS = RESULTS / "phase4c_hadronic_status.json"
PHASE4C_THRUST_STATUS = RESULTS / "phase4c_thrust_status.json"
CORRECTED_SCOPE_BRANCH_STATUS = RESULTS / "corrected_scope_branch_status.json"
FIGURES = OUT / "figures"


REQUIRED_PHASE_TRANSITION_GUARDS = {
    "source_preparation_only": True,
    "phase4b_authorized": False,
    "phase4c_authorized": False,
    "human_gate_package_ready": False,
    "unblinding_authorized": False,
    "final_results_authorized": False,
}

FORBIDDEN_RESULT_PATTERNS = [
    r"expected\s+`?\$?M_Z\$?`?\s*[=:]\s*\d",
    r"`?\$?M_Z\$?`?\s*[=:]\s*\d",
    r"`?\$?\\?Gamma_Z\$?`?\s*[=:]\s*\d",
    r"`?sigma0?_?had`?\s*[=:]\s*\d",
    r"`?\$?R_l\$?`?\s*[=:]\s*\d",
    r"`?\$?N_(?:\\nu|nu)\$?`?\s*[=:]\s*\d",
    r"(?:`?\$?R_l\$?`?[- ]?based\s+)?`?alpha_s(?:_M_Z|\(M_Z\))?`?\s*[=:]\s*\d",
    r"`?sigma_(?:ee|mumu|tautau|e|mu|tau)`?\s*[=:]\s*\d",
    r"(?:local\s+)?(?:e\+e-|mu\+mu-|tau\+tau-)\s+(?:cross[- ]section|rate|yield|result)\s*[=:]\s*\d",
]


def scan_forbidden_result_claims(path: Path) -> None:
    text = path.read_text()
    hits = []
    for pattern in FORBIDDEN_RESULT_PATTERNS:
        if re.search(pattern, text, flags=re.IGNORECASE):
            hits.append(pattern)
    if hits:
        raise RuntimeError(f"{path.name} contains forbidden result-claim pattern(s): {hits}")


def require_phrases(path: Path, phrases: list[str]) -> None:
    text = " ".join(path.read_text().split())
    missing = [phrase for phrase in phrases if phrase not in text]
    if missing:
        raise RuntimeError(f"{path.name} is missing required blocked-status phrase(s): {missing}")


def component_by_id(components: list[dict], component_id: str) -> dict:
    matches = [component for component in components if component.get("component_id") == component_id]
    if len(matches) != 1:
        raise RuntimeError(f"Expected exactly one covariance component {component_id}, found {len(matches)}")
    return matches[0]


def require_matrix_shape(component: dict, shape: tuple[int, int]) -> None:
    matrix = component.get("matrix")
    if len(matrix) != shape[0] or any(len(row) != shape[1] for row in matrix):
        raise RuntimeError(
            f"Covariance component {component.get('component_id')} has wrong matrix shape; expected {shape}"
        )
    validation_shape = component.get("validation", {}).get("shape")
    if validation_shape != list(shape):
        raise RuntimeError(
            f"Covariance component {component.get('component_id')} has wrong validation shape: {validation_shape}"
        )


def truthy_key_paths(payload: object, key_names: set[str], prefix: str = "") -> list[str]:
    if isinstance(payload, dict):
        hits = []
        for key, value in payload.items():
            path = f"{prefix}.{key}" if prefix else str(key)
            if key in key_names and value:
                hits.append(path)
            hits.extend(truthy_key_paths(value, key_names, path))
        return hits
    if isinstance(payload, list):
        hits = []
        for index, value in enumerate(payload):
            hits.extend(truthy_key_paths(value, key_names, f"{prefix}[{index}]"))
        return hits
    return []


def require_no_truthy_final_flags(payload: dict, label: str) -> None:
    final_flag_names = {
        "activated",
        "activated_for_local_correction",
        "activated_for_subtraction",
        "any_component_activated_for_local_final_correction",
        "applies_ep_99_104_offpeak_decrease_to_local_archive",
        "derives_luminosity_from_counts",
        "derive_correction_from_local_archive_fraction",
        "derive_correction_from_table21_agreement",
        "derive_luminosity_from_counts",
        "final_corrected_cross_sections_quoted",
        "final_fit_unblocked",
        "final_result_quoted",
        "final_results_quoted",
        "final_lineshape_parameters_quoted",
        "fit_mz_gamma_z_sigma0_had",
        "fit_performed",
        "offpeak_correction_activated",
        "quote_final_corrected_cross_sections",
        "quotes_final_results",
        "table21_or_archive_fraction_used_for_correction",
        "uses_archive_fraction_for_correction",
        "uses_final_lineshape_parameters",
        "uses_table21_agreement_for_correction",
    }
    hits = truthy_key_paths(payload, final_flag_names)
    if hits:
        raise RuntimeError(f"{label} has truthy final-result/anti-tautology flag(s): {hits}")


def require_phase_transition_guards(payload: dict, label: str) -> None:
    guards = payload.get("phase_transition_guards")
    if guards != REQUIRED_PHASE_TRANSITION_GUARDS:
        raise RuntimeError(
            f"{label} has wrong phase-transition guard contract: {guards}; "
            f"expected {REQUIRED_PHASE_TRANSITION_GUARDS}"
        )


def require_hadronic_correction_contract(contract: dict) -> None:
    status = contract.get("executive_status", {})
    if status.get("status") != "nonfinal_applicability_contract_source_traced":
        raise RuntimeError("Hadronic correction contract has wrong executive status")
    if not status.get("all_published_correction_components_candidate_only"):
        raise RuntimeError("Hadronic correction contract does not preserve candidate-only component status")
    if not status.get("blocked_for_final_cross_sections"):
        raise RuntimeError("Hadronic correction contract does not block final corrected cross sections")
    require_no_truthy_final_flags(contract, "Hadronic correction contract")
    require_phase_transition_guards(contract, "Hadronic correction contract")

    required_statuses = {
        "published_candidate_only",
        "local_denominator_not_proven",
        "blocked_for_final_cross_sections",
    }
    observed_statuses = set(contract.get("blocked_statuses", []))
    for item in contract.get("published_correction_candidates", []):
        observed_statuses.update(
            str(item.get(key))
            for key in [
                "published_status",
                "local_applicability_status",
                "final_cross_section_status",
            ]
        )
    for item in contract.get("correction_activation_matrix", []):
        observed_statuses.update(
            str(item.get(key))
            for key in [
                "candidate_status",
                "local_applicability_status",
                "blocking_status",
            ]
        )
    missing_statuses = sorted(required_statuses - observed_statuses)
    if missing_statuses:
        raise RuntimeError(f"Hadronic correction contract is missing required blocked status(es): {missing_statuses}")

    if any(item.get("activated_for_local_correction") for item in contract.get("published_correction_candidates", [])):
        raise RuntimeError("Hadronic correction contract activates a local correction candidate")
    if any(item.get("activated") for item in contract.get("correction_activation_matrix", [])):
        raise RuntimeError("Hadronic correction activation matrix contains an active component")
    if any(item.get("activated_for_subtraction") for item in contract.get("background_applicability_components", [])):
        raise RuntimeError("Hadronic correction contract activates a background subtraction")

    guards = contract.get("anti_circularity_guards", {})
    for guard in [
        "derive_correction_from_table21_agreement",
        "derive_correction_from_local_archive_fraction",
        "derive_luminosity_from_counts",
    ]:
        if guards.get(guard) is not False:
            raise RuntimeError(f"Hadronic correction contract anti-tautology guard {guard} is not false")
    if guards.get("allowed_use_of_table21_or_archive_fraction") != "external_diagnostic_only_not_correction":
        raise RuntimeError("Hadronic correction contract does not restrict Table 21/archive fractions to diagnostics")

    final_guard = contract.get("final_result_guard", "")
    for phrase in [
        "No hadronic correction/background component is active",
        "Final cross sections",
        "remain blocked",
    ]:
        if phrase not in final_guard:
            raise RuntimeError(f"Hadronic correction contract final guard is stale or incomplete: {phrase}")


def require_hadronic_offpeak_contract(contract: dict) -> None:
    status = contract.get("executive_status", {})
    for required_status in [
        "local_detector_mc_peak_only",
        "missing_local_offpeak_mc",
        "missing_schema_matched_acceptance_model",
        "blocked_for_final_cross_sections",
        "published_offpeak_context_candidate",
    ]:
        if not status.get(required_status):
            raise RuntimeError(f"Hadronic off-peak contract status {required_status} is not true")
    require_no_truthy_final_flags(contract, "Hadronic off-peak contract")
    require_phase_transition_guards(contract, "Hadronic off-peak contract")

    source_context = contract.get("source_context", {})
    claims = source_context.get("ep_99_104_offpeak_claims", {})
    if claims.get("status") != "published_offpeak_context_candidate":
        raise RuntimeError("Hadronic off-peak contract does not preserve published context as candidate-only")
    if contract.get("activation_contract", {}).get("current_decision") != "blocked_for_final_cross_sections":
        raise RuntimeError("Hadronic off-peak activation contract does not block final corrected cross sections")
    if contract.get("local_coverage_summary", {}).get("coverage_use") != "diagnostic_only_not_a_correction":
        raise RuntimeError("Hadronic off-peak coverage is not restricted to diagnostic-only use")
    if not any(
        row.get("local_detector_mc", {}).get("coverage_assessment") == "missing_local_offpeak_mc"
        for row in contract.get("coverage_rows", [])
    ):
        raise RuntimeError("Hadronic off-peak contract has no row preserving missing off-peak detector MC")
    if any(row.get("offpeak_acceptance", {}).get("active_correction") for row in contract.get("coverage_rows", [])):
        raise RuntimeError("Hadronic off-peak contract activates an off-peak acceptance correction")
    if not all(
        row.get("offpeak_acceptance", {}).get("status") == "missing_schema_matched_acceptance_model"
        for row in contract.get("coverage_rows", [])
    ):
        raise RuntimeError("Hadronic off-peak contract has stale acceptance-model status")

    guards = contract.get("anti_tautology_guard", {})
    for guard in [
        "uses_table21_agreement_for_correction",
        "uses_archive_fraction_for_correction",
        "derives_luminosity_from_counts",
    ]:
        if guards.get(guard) is not False:
            raise RuntimeError(f"Hadronic off-peak anti-tautology guard {guard} is not false")


def require_covariance_contract(covariance: dict, aleph_inputs: dict) -> None:
    if covariance.get("executive_status") != "partial_covariance_contract_recovered_not_fit_ready":
        raise RuntimeError("Hadronic covariance contract has wrong executive status")
    if covariance.get("final_fit_unblocked"):
        raise RuntimeError("Hadronic covariance contract incorrectly unblocks the final fit")
    for flag_name in [
        "fit_performed",
        "final_results_quoted",
        "final_result_quoted",
        "quotes_final_results",
    ]:
        if covariance.get(flag_name):
            raise RuntimeError(f"Hadronic covariance contract final-result flag {flag_name} is not false")
    no_final_results = covariance.get("no_final_results", {})
    if not no_final_results or any(no_final_results.values()):
        raise RuntimeError(f"Hadronic covariance contract final-result guards are not all false: {no_final_results}")

    components = covariance.get("components", [])
    summaries = covariance.get("matrix_summaries", [])
    readiness = covariance.get("readiness_table", [])
    required_component_ids = {
        "archived_selected_count_statistical_covariance",
        "table4_luminosity_statistical_covariance",
        "table5_7_luminosity_systematic_period_relative_covariance",
        "table2_beam_energy_printed_base_matrix",
        "hadronic_correction_background_covariance",
        "aleph_ref41_full_covariance_package",
    }
    observed_component_ids = {component.get("component_id") for component in components}
    if observed_component_ids != required_component_ids:
        raise RuntimeError(f"Hadronic covariance components are wrong or stale: {observed_component_ids}")

    summary_by_id = {summary.get("component_id"): summary for summary in summaries}
    readiness_by_id = {entry.get("component_id"): entry for entry in readiness}

    selected_counts = component_by_id(components, "archived_selected_count_statistical_covariance")
    if selected_counts.get("status") != "active_preparation_component":
        raise RuntimeError("Selected-count covariance is not active for preparation")
    if selected_counts.get("units") != "selected_event_count_squared":
        raise RuntimeError("Selected-count covariance units are wrong")
    if "not a final fit input" not in selected_counts.get("scope_limitation", ""):
        raise RuntimeError("Selected-count covariance is not explicitly preparation-only/non-final")
    require_matrix_shape(selected_counts, (12, 12))
    if len(selected_counts.get("row_labels", [])) != 12:
        raise RuntimeError("Selected-count covariance does not carry 12 row labels")
    if summary_by_id["archived_selected_count_statistical_covariance"].get("dimensions") != [12, 12]:
        raise RuntimeError("Selected-count covariance summary has wrong dimensions")

    table4_measured_rows = [
        row
        for row in aleph_inputs["tables"]["table4_data_sample"]
        if row.get("luminosity_status") == "measured" and row.get("stat_error_per_mil") is not None
    ]
    expected_table4_shape = (len(table4_measured_rows), len(table4_measured_rows))
    luminosity_stat = component_by_id(components, "table4_luminosity_statistical_covariance")
    if luminosity_stat.get("status") != "active_preparation_component":
        raise RuntimeError("Table 4 luminosity statistical covariance is not active for preparation")
    if "Preparation-only" not in luminosity_stat.get("scope_limitation", ""):
        raise RuntimeError("Table 4 luminosity statistical covariance is not explicitly preparation-only")
    require_matrix_shape(luminosity_stat, expected_table4_shape)
    if summary_by_id["table4_luminosity_statistical_covariance"].get("dimensions") != list(expected_table4_shape):
        raise RuntimeError("Table 4 luminosity statistical covariance summary has wrong dimensions")

    luminosity_systematic = component_by_id(components, "table5_7_luminosity_systematic_period_relative_covariance")
    if luminosity_systematic.get("status") != "active_preparation_component":
        raise RuntimeError("Table 5/7 luminosity systematic covariance is not active for preparation")

    beam_energy = component_by_id(components, "table2_beam_energy_printed_base_matrix")
    if beam_energy.get("status") != "inactive_ambiguous_source_convention":
        raise RuntimeError("Beam-energy covariance source is not preserved as inactive/ambiguous")
    if beam_energy.get("validation", {}).get("psd_applicable"):
        raise RuntimeError("Inactive beam-energy printed-base matrix was treated as an active covariance")

    blocking_components = [
        "hadronic_correction_background_covariance",
        "aleph_ref41_full_covariance_package",
    ]
    for component_id in blocking_components:
        component = component_by_id(components, component_id)
        if component.get("status") != "missing_required_source":
            raise RuntimeError(f"{component_id} is not marked as a missing required source")
        if component.get("matrix") is not None:
            raise RuntimeError(f"{component_id} unexpectedly contains a matrix")
        if component.get("matrix_status") != "not_constructed_missing_required_source":
            raise RuntimeError(f"{component_id} does not preserve the missing-source matrix status")

    for component_id in blocking_components + ["final_corrected_cross_section_covariance"]:
        if readiness_by_id[component_id].get("status") != "missing_required_source":
            raise RuntimeError(f"{component_id} readiness status is not missing_required_source")

    for component_id in blocking_components:
        if "block" not in readiness_by_id[component_id].get("implication", ""):
            raise RuntimeError(f"{component_id} readiness entry does not preserve blocking implication")

    for component_id, status in [
        ("archived_selected_count_statistical_covariance", "active_preparation_component"),
        ("table4_luminosity_statistical_covariance", "active_preparation_component"),
        ("table2_beam_energy_printed_base_matrix", "inactive_ambiguous_source_convention"),
    ]:
        if readiness_by_id[component_id].get("status") != status:
            raise RuntimeError(f"{component_id} readiness status is wrong")
        if summary_by_id[component_id].get("status") != status:
            raise RuntimeError(f"{component_id} matrix summary status is wrong")


def main() -> None:
    if not ARTIFACT.exists():
        raise FileNotFoundError(ARTIFACT)
    for required in [
        THRUST_RESULT,
        THRUST_VALIDATION,
        LINESHAPE_STATUS,
        PUBLISHED_REFERENCES,
        PROVENANCE,
        ALEPH_INPUTS,
        ALEPH_MAPPING,
        RESPONSE_DIAGNOSTICS,
        COVARIANCE_DECOMPOSITION,
        REDUCED_COVARIANCE_DIAGNOSTICS,
        REGRESSION_AUDIT_FROM_4B,
        COMMITMENT_STATUS,
        HADRONIC_INPUT_TABLE,
        HADRONIC_CONTINUATION,
        HADRONIC_APPLICABILITY_JSON,
        HADRONIC_APPLICABILITY_CSV,
        HADRONIC_APPLICABILITY,
        HADRONIC_PERIOD_MAPPING_JSON,
        HADRONIC_PERIOD_MAPPING_CSV,
        HADRONIC_PERIOD_MAPPING,
        HADRONIC_ISR_MODEL_JSON,
        HADRONIC_ISR_MODEL,
        HADRONIC_COVARIANCE_JSON,
        HADRONIC_COVARIANCE,
        HADRONIC_CORRECTION_JSON,
        HADRONIC_CORRECTION,
        HADRONIC_OFFPEAK_JSON,
        HADRONIC_OFFPEAK,
        D19_THRUST_STATUS,
        PHASE4C_HADRONIC_STATUS,
        PHASE4C_THRUST_STATUS,
        CORRECTED_SCOPE_BRANCH_STATUS,
    ]:
        if not required.exists():
            raise FileNotFoundError(required)

    thrust = json.loads(THRUST_RESULT.read_text())
    validation = json.loads(THRUST_VALIDATION.read_text())
    lineshape = json.loads(LINESHAPE_STATUS.read_text())
    references = json.loads(PUBLISHED_REFERENCES.read_text())
    aleph_inputs = json.loads(ALEPH_INPUTS.read_text())
    aleph_mapping = json.loads(ALEPH_MAPPING.read_text())
    response_diagnostics = json.loads(RESPONSE_DIAGNOSTICS.read_text())
    covariance_decomposition = json.loads(COVARIANCE_DECOMPOSITION.read_text())
    reduced_covariance = json.loads(REDUCED_COVARIANCE_DIAGNOSTICS.read_text())
    regression_audit = json.loads(REGRESSION_AUDIT_FROM_4B.read_text())
    commitment_status = json.loads(COMMITMENT_STATUS.read_text())
    hadronic_input_table = json.loads(HADRONIC_INPUT_TABLE.read_text())
    hadronic_applicability = json.loads(HADRONIC_APPLICABILITY_JSON.read_text())
    hadronic_period_mapping = json.loads(HADRONIC_PERIOD_MAPPING_JSON.read_text())
    hadronic_isr_model = json.loads(HADRONIC_ISR_MODEL_JSON.read_text())
    hadronic_covariance = json.loads(HADRONIC_COVARIANCE_JSON.read_text())
    hadronic_correction = json.loads(HADRONIC_CORRECTION_JSON.read_text())
    hadronic_offpeak = json.loads(HADRONIC_OFFPEAK_JSON.read_text())
    d19_thrust_status = json.loads(D19_THRUST_STATUS.read_text())
    phase4c_hadronic_status = json.loads(PHASE4C_HADRONIC_STATUS.read_text())
    phase4c_thrust_status = json.loads(PHASE4C_THRUST_STATUS.read_text())
    branch_status = json.loads(CORRECTED_SCOPE_BRANCH_STATUS.read_text())
    non_null_results = {
        key: value
        for key, value in lineshape["physics_results"].items()
        if value is not None
    }
    if non_null_results:
        raise RuntimeError(f"Forbidden hadronic lineshape results are non-null: {non_null_results}")
    if lineshape.get("status") != "active_preparation_fit_not_quoted":
        raise RuntimeError("Hadronic lineshape status must remain active for preparation")
    if lineshape.get("phase4a_continuation_status") != "active":
        raise RuntimeError("Hadronic lineshape continuation is not marked active")
    if lineshape.get("phase4c_hadronic_status") != "not_authorized_until_phase4b_hadronic_gate":
        raise RuntimeError("Phase 4c hadronic status is not split from the D19 thrust block")
    if d19_thrust_status.get("status") != "unsupported_downscope_required":
        raise RuntimeError("D19 thrust status must preserve unsupported_downscope_required")
    if "hadronic lineshape input-table construction" not in d19_thrust_status.get("does_not_block", []):
        raise RuntimeError("D19 status does not explicitly spare hadronic lineshape continuation")
    if phase4c_hadronic_status.get("blocked_by_d19_thrust_status"):
        raise RuntimeError("Phase 4c hadronic status is incorrectly blocked by D19 thrust")
    if not phase4c_thrust_status.get("blocked_by_d19_thrust_status"):
        raise RuntimeError("Phase 4c thrust status is not blocked by D19 thrust")
    if branch_status.get("scope_correction") != "D19 downscope blocks only thrust/D19 downstream use, not hadronic lineshape continuation.":
        raise RuntimeError("Corrected branch status missing D19-vs-hadronic scope correction")
    provenance_classes = set(hadronic_input_table.get("provenance_classes", []))
    expected_provenance = {
        "measured_from_archived_data",
        "measured_from_MC",
        "published_external_input",
        "theory_input",
    }
    if provenance_classes != expected_provenance:
        raise RuntimeError(f"Hadronic input table provenance classes are wrong: {provenance_classes}")
    if any(row["cross_section"]["value_nb"] is not None for row in hadronic_input_table["rows"]):
        raise RuntimeError("Hadronic continuation table quoted a non-final cross-section")
    if hadronic_applicability.get("fit_quoted"):
        raise RuntimeError("Hadronic applicability diagnostic incorrectly quotes a fit")
    if any(value is not None for value in hadronic_applicability.get("physics_results", {}).values()):
        raise RuntimeError("Hadronic applicability diagnostic contains final lineshape values")
    if hadronic_applicability["anti_tautology_guard"]["calibration_from_table21"]:
        raise RuntimeError("Hadronic applicability diagnostic uses Table 21 as a calibration")
    if hadronic_period_mapping.get("fit_quoted"):
        raise RuntimeError("Hadronic period mapping diagnostic incorrectly quotes a fit")
    if any(value is not None for value in hadronic_period_mapping.get("physics_results", {}).values()):
        raise RuntimeError("Hadronic period mapping diagnostic contains final lineshape values")
    if hadronic_period_mapping["anti_tautology_guard"]["archive_fraction_used_as_correction"]:
        raise RuntimeError("Hadronic period mapping diagnostic uses archive fraction as a correction")
    if hadronic_period_mapping["anti_tautology_guard"]["calibration_from_table21"]:
        raise RuntimeError("Hadronic period mapping diagnostic uses Table 21 as a calibration")
    if not hadronic_period_mapping["denominator_semantics"]["diagnostic_archive_fraction_rows"]:
        raise RuntimeError("Hadronic period mapping diagnostic has no archive-fraction rows")
    isr_status = hadronic_isr_model["executive_status"]
    for required_status in [
        "contract_recovered",
        "toy_sanity_only",
        "missing_zfitter_equivalent",
        "missing_full_covariance",
        "blocked_for_final_fit",
    ]:
        if not isr_status.get(required_status):
            raise RuntimeError(f"Hadronic ISR model status {required_status} is not true")
    if isr_status.get("fit_performed") or isr_status.get("final_results_quoted"):
        raise RuntimeError("Hadronic ISR model contract performed a fit or quoted final results")
    if hadronic_isr_model["anti_tautology_guard"]["fit_local_archived_data"]:
        raise RuntimeError("Hadronic ISR model contract fits local archived data")
    if hadronic_isr_model["anti_tautology_guard"]["fit_published_table21_data"]:
        raise RuntimeError("Hadronic ISR model contract fits published Table 21 data")
    if hadronic_isr_model["toy_not_fit_authorized"]["uses_archived_data_yields"]:
        raise RuntimeError("Hadronic ISR toy uses archived data yields")
    if hadronic_isr_model["toy_not_fit_authorized"]["uses_final_lineshape_parameters"]:
        raise RuntimeError("Hadronic ISR toy uses final lineshape parameters")
    if hadronic_isr_model["toy_not_fit_authorized"]["uses_local_or_published_cross_sections"]:
        raise RuntimeError("Hadronic ISR toy uses local or published cross sections")
    require_covariance_contract(hadronic_covariance, aleph_inputs)
    require_hadronic_correction_contract(hadronic_correction)
    require_hadronic_offpeak_contract(hadronic_offpeak)
    generated_before_status = [
        item["status"]
        for item in hadronic_applicability["model_summaries"]
        if item["model_name"] == "generated_before_to_reconstructed_selected_efficiency_candidate"
    ]
    allowed_generated_before_statuses = {
        "readiness_candidate_requires_semantic_review",
        "incompatible_or_requires_additional_acceptance_semantics",
    }
    if len(generated_before_status) != 1 or generated_before_status[0] not in allowed_generated_before_statuses:
        raise RuntimeError("Generated-before MC candidate has an unexpected applicability status")
    if references["N_nu"]["local_independent_measurement"]:
        raise RuntimeError("N_nu is incorrectly labelled as a local independent measurement")
    if references["R_l"]["local_independent_measurement"]:
        raise RuntimeError("R_l is incorrectly labelled as a local independent measurement")
    if thrust["alpha_s_status"]["quoted"]:
        raise RuntimeError("Thrust alpha_s is quoted even though theory/hadronization inputs are blocked")

    scan_forbidden_result_claims(ARTIFACT)
    scan_forbidden_result_claims(HADRONIC_APPLICABILITY)
    scan_forbidden_result_claims(HADRONIC_PERIOD_MAPPING)
    scan_forbidden_result_claims(HADRONIC_ISR_MODEL)
    scan_forbidden_result_claims(HADRONIC_COVARIANCE)
    scan_forbidden_result_claims(HADRONIC_CORRECTION)
    scan_forbidden_result_claims(HADRONIC_OFFPEAK)

    required_phrases = [
        "does not quote local e+e-",
        "MC-only expected thrust correction",
        "unsupported_downscope_required",
        "superseded for thrust",
        "Hadronic Lineshape Readiness",
        "hadronic lineshape branch is active",
        "Named Covariance Decomposition",
        "Detector-Level Cascade Diagnostic",
        "input_provenance.json",
        "published_reference_quantities.json",
        "pixi run p4a",
    ]
    artifact = ARTIFACT.read_text()
    require_phrases(ARTIFACT, required_phrases)

    applicability_required_phrases = [
        "does not quote final `M_Z`, `Gamma_Z`, or `sigma0_had`",
        "local lepton-channel",
        "local `R_l`",
        "local `N_nu`",
        "local `R_l` alpha_s path is revived by this diagnostic",
        "No D19 thrust",
        "not final",
    ]
    require_phrases(HADRONIC_APPLICABILITY, applicability_required_phrases)

    period_mapping_required_phrases = [
        "does not quote final `M_Z`, `Gamma_Z`, `sigma0_had`",
        "local lepton-channel quantities",
        "Diagnostic archive fractions inferred from ALEPH Table 21 are external-reference checks only",
        "not corrections, calibrations, or fit inputs",
        "D19 thrust remains `unsupported_downscope_required`",
    ]
    require_phrases(HADRONIC_PERIOD_MAPPING, period_mapping_required_phrases)

    isr_required_phrases = [
        "blocked_for_final_fit",
        "missing_zfitter_equivalent",
        "missing_full_covariance",
        "toy_not_fit_authorized",
        "Final `M_Z`, `Gamma_Z`, `sigma0_had`, `R_l`, `N_nu`, and `alpha_s` values are deliberately unquoted.",
    ]
    require_phrases(HADRONIC_ISR_MODEL, isr_required_phrases)

    covariance_required_phrases = [
        "partial_covariance_contract_recovered_not_fit_ready",
        "active_preparation_component",
        "inactive_ambiguous_source_convention",
        "hadronic_correction_background_covariance",
        "aleph_ref41_full_covariance_package",
        "final_corrected_cross_section_covariance",
        "missing_required_source",
        "does not unblock final corrected cross sections",
    ]
    require_phrases(HADRONIC_COVARIANCE, covariance_required_phrases)

    correction_required_phrases = [
        "nonfinal_applicability_contract_source_traced",
        "Every published correction/background component remains candidate-only",
        "blocked_for_final_cross_sections",
        "No correction factor, efficiency, background normalization, archive fraction, luminosity, or acceptance factor is derived from Table 21 agreement or from local implied archive fractions.",
        "does not quote final corrected cross sections or fit `M_Z`, `Gamma_Z`, or `sigma0_had`",
        "Final cross sections and fitted `M_Z`, `Gamma_Z`, and `sigma0_had` remain blocked",
        "source preparation only; it authorizes no Phase 4b, no Phase 4c, no human-gate/unblinding package, and no final results.",
        "source_preparation_only = true",
        "phase4b_authorized = false",
        "phase4c_authorized = false",
        "human_gate_package_ready = false",
        "unblinding_authorized = false",
        "final_results_authorized = false",
    ]
    require_phrases(HADRONIC_CORRECTION, correction_required_phrases)

    offpeak_required_phrases = [
        "does not quote final corrected cross sections, final `M_Z`, `Gamma_Z`, or `sigma0_had`",
        "does not activate an off-peak correction",
        "local_detector_mc_peak_only",
        "missing_schema_matched_acceptance_model",
        "blocked_for_final_cross_sections",
        "published_offpeak_context_candidate",
        "Table 21 agreement, implied archive fractions, and selected-rate ratios are not used to infer an acceptance correction.",
        "source preparation only; it authorizes no Phase 4b, no Phase 4c, no human-gate/unblinding package, and no final results.",
        "source_preparation_only = true",
        "phase4b_authorized = false",
        "phase4c_authorized = false",
        "human_gate_package_ready = false",
        "unblinding_authorized = false",
        "final_results_authorized = false",
    ]
    require_phrases(HADRONIC_OFFPEAK, offpeak_required_phrases)

    table4_rows = aleph_inputs["tables"]["table4_data_sample"]
    if len(table4_rows) < 27:
        raise RuntimeError("ALEPH Table 4 transcription is unexpectedly incomplete")
    required_tables = [
        "table2_energy_covariance",
        "table5_luminosity_systematics",
        "table6_luminosity_correlated_systematics",
        "table7_luminosity_correlation_coefficients",
        "table21_cross_sections_local_years",
    ]
    missing_tables = [
        table
        for table in required_tables
        if table not in aleph_inputs["tables"]
    ]
    if missing_tables:
        raise RuntimeError(f"ALEPH source transcription is missing table(s): {missing_tables}")
    if not aleph_mapping["no_luminosity_fit_or_event_count_luminosity_derivation"]:
        raise RuntimeError("ALEPH mapping artifact does not assert the circular-luminosity guard")
    required_figures = [
        "thrust_response_matrix",
        "thrust_correction_factors",
        "thrust_expected_distribution",
        "thrust_closure_pulls",
        "thrust_stress_tests",
        "thrust_covariance_correlation",
        "thrust_systematic_impacts",
        "thrust_covariance_source_trace",
        "thrust_response_semantics",
        "thrust_method_comparison",
        "thrust_reduced_covariance_basis",
        "hadronic_lineshape_readiness",
        "hadronic_applicability_cross_sections",
        "hadronic_period_mapping_archive_fraction",
    ]
    if regression_audit["status"] != "phase4b_evidence_not_available":
        required_figures.append("thrust_detector_cascade_diagnostic")
    missing_figures = [
        name
        for name in required_figures
        for suffix in (".pdf", ".png")
        if not (FIGURES / f"{name}{suffix}").exists()
    ]
    if missing_figures:
        raise RuntimeError(f"Missing required Phase 4a figure outputs: {missing_figures}")
    if validation["covariance_diagnostics"]["stat_density_covariance_reduced_drop_last_bin"][
        "condition_number_positive_eigenvalues"
    ] is None:
        raise RuntimeError("Reduced covariance condition number is missing")
    if not validation["covariance_diagnostics"]["stat_density_covariance"]["is_psd_with_tolerance"]:
        raise RuntimeError("Statistical covariance failed PSD validation")
    if response_diagnostics["nominal_t_to_tgen_response"]["diagonal_fraction"] is None:
        raise RuntimeError("Response diagnostics are missing the nominal diagonal fraction")
    if "not_promoted_to_nominal" not in response_diagnostics["tgenBefore_semantics"]["nominal_use_status"]:
        raise RuntimeError("tgenBefore semantic status does not preserve the nominal-use guard")
    required_sources = {
        "mc_statistical_correction_uncertainty",
        "correction_method_migration_uncertainty",
        "truth_branch_semantics_uncertainty",
        "stress_nonclosure_shape_dependence",
    }
    observed_sources = {source["name"] for source in covariance_decomposition["sources"]}
    if missing_sources := sorted(required_sources - observed_sources):
        raise RuntimeError(f"Named covariance decomposition is missing source(s): {missing_sources}")
    if covariance_decomposition["sum_reconstructs_total_max_abs_delta"] > 1.0e-12:
        raise RuntimeError("Named included covariance sources do not reconstruct the total covariance")
    if not covariance_decomposition["total_diagnostics_reduced_drop_last"]["is_psd_with_tolerance"]:
        raise RuntimeError("Total named covariance failed PSD validation")
    closure_drop = reduced_covariance["split_closure_stat_covariance"]["drop_final_bin"]["chi2"]
    closure_projection = reduced_covariance["split_closure_stat_covariance"]["sum_zero_projection"]["chi2"]
    if abs(float(closure_drop) - float(closure_projection)) > 1.0e-8:
        raise RuntimeError("Reduced-covariance projection chi2 does not match drop-final-bin chi2")
    if regression_audit["used_for_nominal_phase4a_model"]:
        raise RuntimeError("Phase 4b 10 percent data are incorrectly marked as used for the nominal Phase 4a model")
    downstream_d19 = commitment_status.get("downstream_d19_downscope", {})
    if downstream_d19.get("d19_status") != "unsupported_downscope_required":
        raise RuntimeError("Phase 4a commitment status does not carry the reviewed D19 downscope")
    if commitment_status.get("D19", {}).get("status_label") != "unsupported_downscope_required":
        raise RuntimeError("Phase 4a D19 commitment row is not marked unsupported_downscope_required")
    if downstream_d19.get("phase4b_human_gate_status") != "blocked_by_phase3_d19_downscope":
        raise RuntimeError("Phase 4b human-gate status is not blocked by the Phase 3 D19 downscope")
    if downstream_d19.get("phase4c_hadronic_status") != "not_authorized_until_phase4b_hadronic_gate":
        raise RuntimeError("Commitment status does not split Phase 4c hadronic status from D19 thrust")
    if downstream_d19.get("phase4c_thrust_status") != "blocked_by_phase3_d19_downscope":
        raise RuntimeError("Commitment status does not preserve the D19 thrust Phase 4c block")

    continuation_text = HADRONIC_CONTINUATION.read_text()
    continuation_required = [
        "D19 status `unsupported_downscope_required` blocks the current thrust",
        "does not block the hadronic archived-data lineshape preparation",
        "Published-input-derived `R_l`, `N_nu`",
        "alpha_s quantities may appear only as external/reference-derived quantities",
        "No physics result is quoted here",
    ]
    missing_continuation = [phrase for phrase in continuation_required if phrase not in continuation_text]
    if missing_continuation:
        raise RuntimeError(f"Hadronic continuation artifact missing required phrase(s): {missing_continuation}")

    log.info("Phase 4a forbidden-result consistency check passed")


if __name__ == "__main__":
    main()
