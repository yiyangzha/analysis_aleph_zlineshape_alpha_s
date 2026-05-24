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
OUTPUTS = HERE.parent / "4b_partial" / "outputs"
RESULTS = OUTPUTS / "results"

STATUS_JSON = RESULTS / "phase4b_scope_reopen_readiness_20260524T.json"
ARTIFACT_MD = OUTPUTS / "PHASE4B_SCOPE_REOPEN_READINESS_20260524T.md"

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


def fail(message: str) -> None:
    raise SystemExit(message)


def read_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        payload = json.load(handle)
    if not isinstance(payload, dict):
        raise TypeError(f"{path} did not contain a JSON object")
    return payload


def require_false(payload: dict[str, Any], key: str, context: str) -> None:
    if payload.get(key) is not False:
        fail(f"{context}: expected {key}=false")


def check_authorization(status: dict[str, Any]) -> None:
    authorization = status.get("authorization")
    if not isinstance(authorization, dict):
        fail("Missing authorization object")
    for key in [
        "phase4b_execution_authorized",
        "human_gate_package_ready",
        "phase4c_authorized",
        "final_results_authorized",
        "full_unblinding_performed",
    ]:
        require_false(authorization, key, "authorization")


def check_blockers(status: dict[str, Any]) -> None:
    blockers = status.get("blockers")
    if not isinstance(blockers, list):
        fail("Missing blockers list")
    blocker_ids = {row.get("blocker_id") for row in blockers if isinstance(row, dict)}
    if blocker_ids != REQUIRED_BLOCKERS:
        fail(f"Wrong blocker set: {sorted(blocker_ids)}")
    if status.get("blockers_currently_passing_count") != 0:
        fail("Expected blockers_currently_passing_count=0")

    for row in blockers:
        if not isinstance(row, dict):
            fail("Blocker row is not an object")
        blocker_id = row.get("blocker_id")
        if row.get("current_passes") is not False:
            fail(f"{blocker_id}: expected current_passes=false")
        for key in [
            "current_status",
            "required_evidence_to_unblock",
            "accepted_inputs_provenance",
            "forbidden_shortcuts",
            "source_status",
        ]:
            if key not in row:
                fail(f"{blocker_id}: missing {key}")
        provenance = set(row.get("accepted_inputs_provenance", []))
        if not provenance:
            fail(f"{blocker_id}: missing accepted provenance labels")
        if provenance - ALLOWED_PROVENANCE:
            fail(f"{blocker_id}: invalid provenance labels {sorted(provenance)}")
        if not row.get("required_evidence_to_unblock"):
            fail(f"{blocker_id}: required evidence list is empty")
        if not row.get("forbidden_shortcuts"):
            fail(f"{blocker_id}: forbidden shortcuts list is empty")


def check_guards(status: dict[str, Any]) -> None:
    labels = set(status.get("accepted_provenance_labels", []))
    if labels != ALLOWED_PROVENANCE:
        fail(f"Accepted provenance labels are wrong: {sorted(labels)}")

    table21 = status.get("table21_role")
    if not isinstance(table21, dict):
        fail("Missing table21_role object")
    if table21.get("role") != "validation_only":
        fail("Table 21 role must be validation_only")
    require_false(table21, "table21_used_for_calibration", "table21_role")

    d19 = status.get("d19_current_path")
    if not isinstance(d19, dict):
        fail("Missing D19 block")
    if d19.get("status") != "unsupported_downscope_required":
        fail("D19 must remain unsupported_downscope_required")
    require_false(d19, "approved_for_phase4a", "D19")

    d22 = status.get("d22_replacement_event_shape_support")
    if not isinstance(d22, dict):
        fail("Missing D22 block")
    if d22.get("status") != "support_only_requires_new_phase1_addendum":
        fail("D22 must remain support_only_requires_new_phase1_addendum")
    require_false(d22, "approved_for_phase4a", "D22")
    require_false(d22, "event_shape_measurement_approved", "D22")

    if status.get("next_action") != "pause_for_external_inputs_or_targeted_blocker_resolution":
        fail("Unexpected next_action")
    if status.get("status") != "blocked_for_phase4b_execution":
        fail("Unexpected readiness status")


def check_markdown(text: str) -> None:
    normalized = re.sub(r"\s+", " ", text)
    required_phrases = [
        "It is a readiness contract only",
        "`phase4b_execution_authorized` | `false`",
        "`human_gate_package_ready` | `false`",
        "`phase4c_authorized` | `false`",
        "`final_results_authorized` | `false`",
        "`full_unblinding_performed` | `false`",
        "Table 21 is validation-only",
        "Luminosity must not be derived from selected counts",
        "D19 remains `unsupported_downscope_required`",
        "D22 remains support-only with `approved_for_phase4a=false`",
        "`pause_for_external_inputs_or_targeted_blocker_resolution`",
    ]
    missing = [phrase for phrase in required_phrases if phrase not in normalized]
    if missing:
        fail(f"Markdown artifact missing required phrases: {missing}")

    for blocker_id in REQUIRED_BLOCKERS:
        if blocker_id not in text:
            fail(f"Markdown artifact missing blocker {blocker_id}")

    forbidden_patterns = [
        r"phase4b_execution_authorized`\s*\|\s*`true`",
        r"human_gate_package_ready`\s*\|\s*`true`",
        r"phase4c_authorized`\s*\|\s*`true`",
        r"final_results_authorized`\s*\|\s*`true`",
        r"full_unblinding_performed`\s*\|\s*`true`",
        r"\bM_Z\s*=",
        r"\bGamma_Z\s*=",
        r"\bsigma0_had\s*=",
        r"\bR_l\s*=",
        r"\bGamma_l\s*=",
        r"\bN_nu\s*=",
        r"\balpha[-_ ]?s\s*=",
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
    check_authorization(status)
    check_blockers(status)
    check_guards(status)
    check_markdown(ARTIFACT_MD.read_text(encoding="utf-8"))
    log.info("Phase 4b scope-reopen readiness checks passed")


if __name__ == "__main__":
    main()
