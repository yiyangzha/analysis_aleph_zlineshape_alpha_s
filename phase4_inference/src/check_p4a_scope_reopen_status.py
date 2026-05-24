from __future__ import annotations

import json
import logging
import re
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
ROOT = HERE.parents[1]
OUTPUTS = HERE.parent / "4a_expected" / "outputs"
RESULTS = OUTPUTS / "results"

STATUS_JSON = RESULTS / "phase4a_scope_reopen_status_20260524T.json"
ARTIFACT_MD = OUTPUTS / "INFERENCE_EXPECTED_SCOPE_REOPEN_20260524T.md"

ALLOWED_PROVENANCE = {
    "measured_from_archived_data",
    "measured_from_MC",
    "published_external_input",
    "theory_input",
}

REQUIRED_BLOCKERS = {
    "exact_local_period_and_luminosity_denominator_mapping",
    "correction_background_applicability",
    "full_generated_to_selected_efficiency",
    "offpeak_acceptance_or_detector_mc",
    "full_fit_covariance",
    "isr_convoluted_fit_implementation",
}


def read_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        payload = json.load(handle)
    if not isinstance(payload, dict):
        raise TypeError(f"{path} did not contain a JSON object")
    return payload


def fail(message: str) -> None:
    raise SystemExit(message)


def require_false(payload: dict[str, Any], key: str, context: str) -> None:
    if payload.get(key) is not False:
        fail(f"{context}: expected {key}=false")


def collect_provenance_values(node: Any, values: set[str]) -> None:
    if isinstance(node, dict):
        for key, value in node.items():
            if key == "provenance" or key.endswith("_provenance"):
                if isinstance(value, str):
                    values.add(value)
            collect_provenance_values(value, values)
    elif isinstance(node, list):
        for item in node:
            collect_provenance_values(item, values)


def check_json(status: dict[str, Any]) -> None:
    if status.get("status") != "phase4a_scope_reopen_status_extension_blocked_for_final_results":
        fail("Unexpected Phase 4a scope-reopen status")

    authorization = status.get("authorization")
    if not isinstance(authorization, dict):
        fail("Missing authorization object")
    for key in [
        "human_gate_package_ready",
        "phase4c_authorized",
        "final_results_authorized",
        "full_unblinding_performed",
        "phase4b_human_gate_authorized",
    ]:
        require_false(authorization, key, "authorization")

    guards = status.get("global_guards")
    if not isinstance(guards, dict):
        fail("Missing global guards")
    for key in [
        "quotes_final_mz_gamma_sigma0_had",
        "quotes_local_leptonic_results",
        "quotes_local_r_l",
        "quotes_local_gamma_l",
        "quotes_local_n_nu",
        "quotes_alpha_s",
        "d19_thrust_revived",
        "replacement_event_shape_result_produced",
        "derives_luminosity_from_counts",
        "uses_table21_for_luminosity_efficiency_correction_or_fit",
    ]:
        require_false(guards, key, "global_guards")

    labels = set(status.get("allowed_provenance_labels", []))
    if labels != ALLOWED_PROVENANCE:
        fail(f"Allowed provenance labels are wrong: {sorted(labels)}")
    seen = set(status.get("provenance_labels_seen", []))
    if seen - ALLOWED_PROVENANCE:
        fail(f"Invalid provenance labels seen: {sorted(seen - ALLOWED_PROVENANCE)}")
    provenance_values: set[str] = set()
    collect_provenance_values(status, provenance_values)
    if provenance_values - ALLOWED_PROVENANCE:
        fail(f"Invalid provenance values in status JSON: {sorted(provenance_values)}")

    hadronic = status.get("hadronic_lineshape")
    if not isinstance(hadronic, dict):
        fail("Missing hadronic_lineshape block")
    if hadronic.get("final_fit_values_authorized") is not False:
        fail("Hadronic final fit values must not be authorized")
    if hadronic.get("table21_role") != "validation_only":
        fail("Table 21 role must be validation_only")

    blockers = hadronic.get("blockers")
    if not isinstance(blockers, list):
        fail("Missing hadronic blocker rows")
    blocker_ids = {row.get("blocker_id") for row in blockers if isinstance(row, dict)}
    if blocker_ids != REQUIRED_BLOCKERS:
        fail(f"Wrong blocker set: {sorted(blocker_ids)}")
    for row in blockers:
        if not isinstance(row, dict):
            fail("Blocker row is not an object")
        if row.get("status_for_phase4a_scope_reopen") != "blocked":
            fail(f"{row.get('blocker_id')}: blocker must remain blocked")
        require_false(row, "passes_human_gate", str(row.get("blocker_id")))
        require_false(row, "phase4c_authorized", str(row.get("blocker_id")))

    d19 = status.get("d19_current_path")
    if not isinstance(d19, dict):
        fail("Missing D19 block")
    if d19.get("status") != "unsupported_downscope_required":
        fail("D19 status must remain unsupported_downscope_required")
    require_false(d19, "approved_for_phase4a", "D19")

    d22 = status.get("d22_replacement_event_shape_support")
    if not isinstance(d22, dict):
        fail("Missing D22 block")
    require_false(d22, "approved_for_phase4a", "D22")
    require_false(d22, "event_shape_measurement_approved", "D22")
    require_false(d22, "alpha_s_authorized", "D22")

    blocked = status.get("blocked_local_branches")
    if not isinstance(blocked, dict):
        fail("Missing blocked local branch block")
    if any(value != "blocked" for value in blocked.values()):
        fail("Every local lepton/R_l/Gamma_l/N_nu branch must remain blocked")


def check_markdown(text: str) -> None:
    normalized = re.sub(r"\s+", " ", text)
    required_phrases = [
        "not a Phase 4b human-gate package",
        "does not authorize Phase 4c",
        "full_unblinding_performed` | `false`",
        "Table 21 remains validation-only",
        "Luminosity is not derived from selected counts",
        "D22 replacement event-shape work remains support-only",
        "`approved_for_phase4a=false`",
    ]
    missing = [phrase for phrase in required_phrases if phrase not in normalized]
    if missing:
        fail(f"Markdown artifact missing required phrases: {missing}")

    forbidden_patterns = [
        r"\bM_Z\s*=",
        r"\bGamma_Z\s*=",
        r"\bsigma0_had\s*=",
        r"\bR_l\s*=",
        r"\bGamma_l\s*=",
        r"\bN_nu\s*=",
        r"\balpha[-_ ]?s\s*=",
        r"human_gate_package_ready`\s*\|\s*`true`",
        r"phase4c_authorized`\s*\|\s*`true`",
        r"final_results_authorized`\s*\|\s*`true`",
        r"full_unblinding_performed`\s*\|\s*`true`",
    ]
    for pattern in forbidden_patterns:
        if re.search(pattern, text):
            fail(f"Markdown artifact matched forbidden pattern: {pattern}")


def main() -> None:
    if not STATUS_JSON.exists():
        fail(f"Missing {STATUS_JSON.relative_to(ROOT)}")
    if not ARTIFACT_MD.exists():
        fail(f"Missing {ARTIFACT_MD.relative_to(ROOT)}")

    status = read_json(STATUS_JSON)
    text = ARTIFACT_MD.read_text(encoding="utf-8")
    check_json(status)
    check_markdown(text)
    log.info("Phase 4a scope-reopen status checks passed")


if __name__ == "__main__":
    main()
