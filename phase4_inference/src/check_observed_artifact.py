from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Any

from rich.logging import RichHandler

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
FIG = OUT / "figures"

REQUIRED_FIGURES = [
    "full_hadronic_yields_by_scan_group",
    "full_vs_partial_hadronic_yield_ratio",
    "reference_input_hadronic_lineshape_fit_full",
]


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text())


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def main() -> None:
    payload_path = RESULTS / "reference_input_observed_hadronic.json"
    require(payload_path.exists(), f"Missing {payload_path}")
    payload = read_json(payload_path)
    require((RESULTS / "full_hadronic_scan_group_inputs.json").exists(), "Missing full scan-group JSON")
    require((RESULTS / "full_hadronic_candidate_covariance.json").exists(), "Missing covariance JSON")
    require((RESULTS / "reference_input_observed_hadronic.csv").exists(), "Missing compact CSV")
    ref_method_path = RESULTS / "codex_ref_method_measurement.json"
    require(ref_method_path.exists(), "Missing Codex ref-method measurement JSON")
    require((OUT / "INFERENCE_OBSERVED.md").exists(), "Missing INFERENCE_OBSERVED.md")
    require((OUT / "figure_captions.json").exists(), "Missing figure captions")

    approval = ROOT / payload["human_gate_source"]
    require(approval.exists(), "Missing Phase 4b human-gate approval record")
    auth = payload["authorization"]
    require(auth["phase4c_reference_input_execution_authorized"] is True, "Phase 4c reference-input execution not authorized")
    require(
        auth["full_unblinding_limited_to_reference_input_hadronic_check"] is True,
        "Full-data use is not limited to the approved reference-input check",
    )
    require(auth["final_physics_results_authorized"] is False, "Final physics results are incorrectly authorized")
    for key in [
        "local_lepton_results_authorized",
        "local_R_l_authorized",
        "local_Gamma_l_authorized",
        "local_N_nu_authorized",
        "local_alpha_s_authorized",
    ]:
        require(auth[key] is False, f"Forbidden output authorized: {key}")

    scope = payload["scope"]
    require(scope["published_reference_closure_result"] is True, "Nominal closure is not labelled")
    require(
        scope["independent_archived_data_cross_section_validation"] is False,
        "Payload claims independent archived-data cross-section validation",
    )
    require(scope["independent_aleph_reproduction"] is False, "Payload claims independent ALEPH reproduction")
    require(scope["d19_thrust_revived"] is False, "Payload revives D19 thrust")

    provenance = set(payload["input_provenance"].values())
    allowed = {"measured_from_archived_data", "measured_from_MC", "published_external_input", "theory_input"}
    require(provenance.issubset(allowed), f"Unexpected provenance labels: {provenance - allowed}")
    guards = payload["scan_inputs"]["anti_tautology_guards"]
    require(guards["derive_luminosity_from_counts"] is False, "Luminosity is derived from counts")
    require(guards["derive_correction_from_table21_agreement"] is False, "Correction is derived from Table 21 agreement")
    require(guards["table21_used_for_calibration"] is False, "Table 21 marked as calibration")
    require(guards["published_reference_cross_sections_used_for_closure"] is True, "Published-reference closure not declared")

    rows = payload["scan_inputs"]["rows"]
    require({row["scan_group"] for row in rows} == {"low_scan", "peak", "high_scan"}, "Unexpected scan groups")
    for row in rows:
        yields = row["fixed_seed_selected_yields"]
        require(yields["full_selected_count"] > 0, "Full selected yield is non-positive")
        require(yields["partial_selected_count"] > 0, "Partial selected yield is non-positive")
        require(yields["provenance"] == "measured_from_archived_data", "Yield provenance is not local data")

    fit = payload["fit"]["published_reference_corrected"]
    require(fit["full_covariance_used"] is False, "Published-reference closure claims full covariance")
    require("published-reference" in fit["fit_label"], "Nominal fit label does not identify published-reference closure")
    require(fit["p_value"] > 0.05, "Published-reference closure p-value fails")
    local_fit = payload["fit"]["local_generated_before_candidate"]
    require(local_fit["full_covariance_used"] is True, "Local candidate cross-check does not use candidate covariance")

    ref_method = read_json(ref_method_path)
    require(ref_method["result_label"] == "Codex", "Ref-method result is not labelled Codex")
    require(ref_method["ref_pdf_result_label"] == "Claude", "ref.pdf comparison result is not labelled Claude")
    ref_scope = ref_method["scope"]
    require(ref_scope["hadronic_lineshape_parameters_measured"] is True, "Codex lineshape measurement not declared")
    require(
        ref_scope["lineshape_fit_uses_local_selected_hadronic_yields"] is True,
        "Codex lineshape fit does not declare local selected-yield input",
    )
    for key in [
        "independent_local_lepton_measurement",
        "independent_local_R_l_measurement",
        "independent_local_Gamma_l_measurement",
        "independent_ALEPH_official_reproduction",
    ]:
        require(ref_scope[key] is False, f"Forbidden ref-method scope claim: {key}")
    ref_provenance = set(ref_method["input_provenance"].values())
    require(ref_provenance.issubset(allowed), f"Unexpected ref-method provenance labels: {ref_provenance - allowed}")
    for key in ["M_Z", "Gamma_Z", "sigma0_had"]:
        require(ref_method["lineshape_fit"]["parameters"][key]["value"] > 0, f"Missing positive {key}")
        require(ref_method["lineshape_fit"]["parameters"][key]["stat_uncertainty"] > 0, f"Missing {key} uncertainty")
    require(ref_method["derived_N_nu"]["value"] > 0, "Missing positive derived N_nu")
    require(ref_method["alpha_s_from_R_l"]["value"] > 0, "Missing positive R_l alpha-s")
    require(
        ref_method["alpha_s_from_R_l"]["inputs"]["coefficients"] == [1.0, 1.4092, -12.7671, -79.9806],
        "Nominal R_l alpha-s is not the N4LO coefficient implementation",
    )
    require(
        ref_method["alpha_s_from_R_l_ref_effective"]["inputs"]["coefficients"] == [1.06, 0.85, -15.0],
        "Missing ref.pdf effective alpha-s cross-check",
    )

    captions = read_json(OUT / "figure_captions.json")
    for name in REQUIRED_FIGURES:
        require((FIG / f"{name}.pdf").exists(), f"Missing PDF figure {name}")
        require((FIG / f"{name}.png").exists(), f"Missing PNG figure {name}")
        require(captions.get(name, "").count(".") >= 2, f"Caption too short for {name}")

    text = (OUT / "INFERENCE_OBSERVED.md").read_text()
    lower = text.lower()
    require("published-reference" in lower, "Artifact lacks published-reference framing")
    require("not an independent" in lower, "Artifact lacks independent-validation guard")
    require("not an official aleph reproduction" in lower or "not an official" in lower, "Artifact lacks ALEPH guard")
    require("local alpha-s" in lower, "Artifact lacks alpha-s guard")
    require("codex" in lower, "Artifact lacks Codex result label")
    require("claude" in lower, "Artifact lacks Claude comparison label")
    log.info("Phase 4c observed artifact checks passed")


if __name__ == "__main__":
    main()
