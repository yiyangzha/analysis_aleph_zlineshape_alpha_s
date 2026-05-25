from __future__ import annotations

import json
import logging
import sys
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from rich.logging import RichHandler

from p4b_hadronic_lineshape_gate import clean_json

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

sys.path.insert(0, str(ROOT / "phase5_documentation" / "src"))
from plot_ref_style_comparisons import (  # noqa: E402
    ALEPH_REFERENCE,
    LEP_REFERENCE,
    PDG_ALPHA_S_2024,
    REF_PDF_FULL_DATA,
    alpha_s_from_r_l,
    alpha_s_from_r_l_ref_effective,
    build_ref_method_inputs,
    fit_lineshape,
    nnu_from_lineshape,
)


def created_utc() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat()


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text())


def write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(clean_json(payload), indent=2, sort_keys=True) + "\n")
    log.info("Wrote %s", path)


def build_payload() -> dict[str, Any]:
    p4c_payload = read_json(RESULTS / "reference_input_observed_hadronic.json")
    gate_inputs = read_json(PHASE4 / "4b_partial" / "outputs" / "results" / "hadronic_lineshape_gate_inputs.json")
    inputs = build_ref_method_inputs(p4c_payload, gate_inputs)
    fit = fit_lineshape(inputs)
    nnu = nnu_from_lineshape(fit)
    alpha_s = alpha_s_from_r_l()
    alpha_s_ref_effective = alpha_s_from_r_l_ref_effective()
    return {
        "created_utc": created_utc(),
        "artifact_type": "phase4c_codex_ref_method_hadronic_measurement",
        "result_label": "Codex",
        "ref_pdf_result_label": "Claude",
        "method_source": "user-supplied ref.pdf",
        "scope": {
            "hadronic_lineshape_parameters_measured": True,
            "lineshape_fit_uses_local_selected_hadronic_yields": True,
            "published_luminosities_external": True,
            "published_background_fractions_external": True,
            "published_isr_acceptance_convention_external": True,
            "local_mc_hadronic_selection_efficiency": True,
            "derived_N_nu_uses_published_R_l": True,
            "alpha_s_from_R_l_uses_published_R_l": True,
            "alpha_s_from_R_l_uses_N4LO_QCD": True,
            "independent_local_lepton_measurement": False,
            "independent_local_R_l_measurement": False,
            "independent_local_Gamma_l_measurement": False,
            "independent_ALEPH_official_reproduction": False,
        },
        "input_provenance": {
            "selected_hadronic_yields": "measured_from_archived_data",
            "local_mc_selection_efficiency": "measured_from_MC",
            "published_luminosities": "published_external_input",
            "published_background_fractions": "published_external_input",
            "published_isr_acceptance_convention": "published_external_input",
            "published_R_l_for_derived_N_nu_and_alpha_s": "published_external_input",
            "published_R_nu_over_l_for_N_nu": "published_external_input",
            "isr_convolved_breit_wigner": "theory_input",
            "derived_width_formula": "theory_input",
            "qcd_R_l_inversion": "theory_input",
        },
        "anti_fabrication_guards": {
            "fabricated_lepton_channels": False,
            "local_R_l_claimed": False,
            "local_Gamma_l_claimed": False,
            "N_nu_claimed_as_independent_local_lepton_result": False,
            "alpha_s_R_l_claimed_as_independent_local_lepton_result": False,
        },
        "ref_method_inputs": inputs,
        "lineshape_fit": fit,
        "derived_N_nu": nnu,
        "alpha_s_from_R_l": alpha_s,
        "alpha_s_from_R_l_ref_effective": alpha_s_ref_effective,
        "comparison_references": {
            "Claude": REF_PDF_FULL_DATA,
            "ALEPH": ALEPH_REFERENCE,
            "LEP": LEP_REFERENCE,
            "PDG_alpha_s_2024": PDG_ALPHA_S_2024,
        },
    }


def main() -> None:
    write_json(RESULTS / "codex_ref_method_measurement.json", build_payload())


if __name__ == "__main__":
    main()
