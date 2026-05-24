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
FIGURES = OUT / "figures"


FORBIDDEN_RESULT_PATTERNS = [
    r"expected\s+\$?M_Z\$?\s*[=:]",
    r"\$?M_Z\$?\s*=\s*\d",
    r"\$?\\Gamma_Z\$?\s*=\s*\d",
    r"sigma0?_?had\s*=\s*\d",
    r"\$?R_l\$?\s*=\s*\d",
    r"\$?N_\\nu\$?\s*=\s*\d",
    r"alpha_s(?:_M_Z|\(M_Z\))?\s*=\s*\d",
]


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
    non_null_results = {
        key: value
        for key, value in lineshape["physics_results"].items()
        if value is not None
    }
    if non_null_results:
        raise RuntimeError(f"Forbidden hadronic lineshape results are non-null: {non_null_results}")
    if references["N_nu"]["local_independent_measurement"]:
        raise RuntimeError("N_nu is incorrectly labelled as a local independent measurement")
    if references["R_l"]["local_independent_measurement"]:
        raise RuntimeError("R_l is incorrectly labelled as a local independent measurement")
    if thrust["alpha_s_status"]["quoted"]:
        raise RuntimeError("Thrust alpha_s is quoted even though theory/hadronization inputs are blocked")

    artifact = ARTIFACT.read_text()
    hits = []
    for pattern in FORBIDDEN_RESULT_PATTERNS:
        if re.search(pattern, artifact, flags=re.IGNORECASE):
            hits.append(pattern)
    if hits:
        raise RuntimeError(f"Artifact contains forbidden result-claim pattern(s): {hits}")

    required_phrases = [
        "does not quote local e+e-",
        "MC-only expected thrust correction",
        "unsupported_downscope_required",
        "superseded for thrust",
        "Hadronic Lineshape Readiness",
        "Named Covariance Decomposition",
        "Detector-Level Cascade Diagnostic",
        "input_provenance.json",
        "published_reference_quantities.json",
        "pixi run p4a",
    ]
    missing = [phrase for phrase in required_phrases if phrase not in artifact]
    if missing:
        raise RuntimeError(f"Artifact is missing required blocked-status phrase(s): {missing}")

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

    log.info("Phase 4a forbidden-result consistency check passed")


if __name__ == "__main__":
    main()
