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
PHASE = HERE.parent
OUT = PHASE / "outputs"

TIMESTAMP_LABEL = "20260524T"
SCAN_JSON = OUT / f"replacement_event_shape_support_scan_{TIMESTAMP_LABEL}.json"
SCAN_MD = OUT / f"REPLACEMENT_EVENT_SHAPE_SUPPORT_SCAN_{TIMESTAMP_LABEL}.md"
PROVENANCE_LABELS = {
    "measured_from_archived_data",
    "measured_from_MC",
    "published_external_input",
    "theory_input",
}
GUARD_FALSE_KEYS = (
    "approved_for_phase4a",
    "event_shape_measurement_approved",
    "alpha_s_authorized",
    "phase4c_authorized",
    "human_gate_package_ready",
    "final_results_authorized",
)


def read_json(path: Path) -> dict[str, Any]:
    if not path.exists():
        raise SystemExit(f"Missing required JSON: {path}")
    return json.loads(path.read_text())


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(message)


def walk(value: Any) -> Any:
    if isinstance(value, dict):
        for key, item in value.items():
            yield key, item
            yield from walk(item)
    elif isinstance(value, list):
        for item in value:
            yield from walk(item)


def check_no_true_key(payload: dict[str, Any], key_name: str) -> None:
    for key, value in walk(payload):
        if key == key_name:
            require(value is False, f"`{key_name}` must be false, got {value!r}")


def check_provenance(payload: dict[str, Any]) -> None:
    for key, value in walk(payload):
        if "provenance" not in key:
            continue
        if isinstance(value, str):
            require(value in PROVENANCE_LABELS, f"Invalid provenance `{value}` at `{key}`")
        elif isinstance(value, list):
            for item in value:
                require(item in PROVENANCE_LABELS, f"Invalid provenance `{item}` at `{key}`")


def check_d19_preserved(payload: dict[str, Any]) -> None:
    d19 = read_json(OUT / "phase3_regression_d19_status_from_4a.json")
    expected = {
        "nominal_peak": d19["nominal_peak_status"],
        "1994_near_peak": d19["nominal_1994_near_peak_status"],
    }
    by_partition = {row["partition"]: row for row in payload["d19_failure_summary"]}
    for partition, source in expected.items():
        require(partition in by_partition, f"Missing D19 failure partition `{partition}`")
        row = by_partition[partition]
        for key in ("status", "chi2", "ndf", "chi2_ndf", "p_value", "max_abs_pull"):
            require(row[key] == source[key], f"{partition}: D19 `{key}` changed")


def check_candidate(candidate: dict[str, Any]) -> None:
    require(candidate["measurement_definition_status"] == "requires_new_phase1_addendum", f"{candidate['branch']}: measurement status changed")
    require(candidate["uses_current_d19_path"] is False, f"{candidate['branch']}: direct D19 path use must be false")
    for key in ("approved_for_phase4a", "event_shape_measurement_approved"):
        require(candidate[key] is False, f"{candidate['branch']}: `{key}` must be false")
    require(candidate["predeclared_before_4b_residuals"] is True, f"{candidate['branch']}: predeclaration flag missing")
    require(candidate["no_tuning_status"] == "attested_no_residual_tuning", f"{candidate['branch']}: no-tuning status changed")
    for partition in ("peak", "1994_near_peak"):
        comparison = candidate["comparisons"][partition]
        detector_passes = candidate["detector_support_status"] == "support_passed"
        if detector_passes:
            require(comparison["chi2_ndf"] <= 3.0, f"{candidate['branch']} {partition}: passing branch has chi2/ndf > 3")
            require(comparison["p_value"] >= 0.05, f"{candidate['branch']} {partition}: passing branch has p < 0.05")
            require(comparison["max_abs_pull"] <= 5.0, f"{candidate['branch']} {partition}: passing branch has pull > 5")


def main() -> None:
    payload = read_json(SCAN_JSON)
    require(SCAN_MD.exists(), f"Missing markdown artifact: {SCAN_MD}")
    require(payload["d22_status"] == "support_only_requires_new_phase1_addendum", "D22 status changed")
    require(payload["measurement_definition_status"] == "requires_new_phase1_addendum", "Measurement status changed")
    require(payload["phase4b_residuals_used_for_choices"] is False, "Phase 4b residual tuning flag must be false")
    for key in GUARD_FALSE_KEYS:
        require(payload[key] is False, f"`{key}` must be false")
        check_no_true_key(payload, key)
    check_no_true_key(payload, "approved_for_phase4a")
    check_no_true_key(payload, "final_results_authorized")
    check_no_true_key(payload, "uses_current_d19_path")
    check_provenance(payload)
    check_d19_preserved(payload)
    require(payload["branch_inventory"]["inventory_consistent"] is True, "Candidate inventories are not consistent")
    require(payload["candidates"], "No candidates reported")
    for candidate in payload["candidates"]:
        check_candidate(candidate)
    text = SCAN_MD.read_text()
    for needle in (
        "support-only",
        "approved_for_phase4a=false",
        "Phase 4b 10 percent residuals were not read",
        "requires a future fully specified Phase 1 addendum",
    ):
        require(needle in text, f"Markdown missing `{needle}`")
    log.info("D22 support scan checks passed")


if __name__ == "__main__":
    main()
