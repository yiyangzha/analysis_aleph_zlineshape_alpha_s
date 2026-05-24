from __future__ import annotations

import json
import logging
import math
from datetime import UTC, datetime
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

SCOPE_SOURCE = "phase1_strategy/outputs/STRATEGY_SCOPE_REOPEN_20260524T.md"
SOURCE_TARGETS = [
    "aleph_2004_event_shapes",
    "opal_2005_event_shape_distributions_moments",
    "opal_2011_resummed_nnlo_event_shapes",
]
NO_TUNING_STATUS = "attested_no_residual_tuning"


def created_utc() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat()


def clean_json(value: Any) -> Any:
    if isinstance(value, dict):
        return {str(key): clean_json(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [clean_json(item) for item in value]
    if isinstance(value, float):
        return None if not math.isfinite(value) else value
    return value


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text())


def write_json(path: Path, payload: dict[str, Any]) -> None:
    path.write_text(json.dumps(clean_json(payload), indent=2, sort_keys=True) + "\n")
    log.info("Wrote %s", path)


def table(headers: list[str], rows: list[list[Any]]) -> str:
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join(["---"] * len(headers)) + " |",
    ]
    for row in rows:
        lines.append("| " + " | ".join(str(item) for item in row) + " |")
    return "\n".join(lines)


def fmt(value: Any) -> str:
    if value is None:
        return "n/a"
    if isinstance(value, int):
        return f"{value:,}"
    if isinstance(value, float):
        return repr(value)
    return str(value)


def d19_failure_summary(d19: dict[str, Any]) -> list[dict[str, Any]]:
    peak = d19["nominal_peak_status"]
    near_1994 = d19["nominal_1994_near_peak_status"]
    return [
        {
            "partition": "nominal_peak",
            "status": peak["status"],
            "chi2": peak["chi2"],
            "ndf": peak["ndf"],
            "chi2_ndf": peak["chi2_ndf"],
            "p_value": peak["p_value"],
            "max_abs_pull": peak["max_abs_pull"],
        },
        {
            "partition": "1994_near_peak",
            "status": near_1994["status"],
            "chi2": near_1994["chi2"],
            "ndf": near_1994["ndf"],
            "chi2_ndf": near_1994["chi2_ndf"],
            "p_value": near_1994["p_value"],
            "max_abs_pull": near_1994["max_abs_pull"],
        },
    ]


def build_payload(now: str) -> dict[str, Any]:
    d19 = read_json(OUT / "phase3_regression_d19_status_from_4a.json")
    branch_validation = read_json(OUT / "thrust_branch_validation_corrected_scope.json")
    failures = d19_failure_summary(d19)
    candidate = {
        "candidate_id": "d22_support_inventory_no_replacement_measurement_approved",
        "candidate_class": "thrust_distribution",
        "measurement_definition_status": "requires_new_phase1_addendum",
        "approved_for_phase4a": False,
        "uses_current_d19_path": False,
        "d19_failure_summary_present": True,
        "predeclared_before_4b_residuals": True,
        "predeclaration_utc": now,
        "no_tuning_status": NO_TUNING_STATUS,
        "branch_semantics_status": "support_failed_branch_semantics",
        "detector_support_status": "support_failed_detector_alarm",
        "closure_status": "support_closure_not_attempted_measurement_not_defined",
        "covariance_status": "support_covariance_not_attempted_measurement_not_defined",
        "source_targets": SOURCE_TARGETS,
        "support_decision": "support_only_no_replacement_measurement_approved",
        "failure_consequence": "phase4_use_blocked; a new fully specified Phase 1 addendum and review is required before any replacement event-shape measurement can feed Phase 4a, Phase 4b, or Phase 4c",
    }
    return {
        "created_utc": now,
        "scope_source": SCOPE_SOURCE,
        "d22_status": "support_only_requires_new_phase1_addendum",
        "approved_for_phase4a": False,
        "human_gate_package_ready": False,
        "phase4c_authorized": False,
        "final_results_authorized": False,
        "full_unblinding_authorized": False,
        "event_shape_measurement_approved": False,
        "alpha_s_authorized": False,
        "uses_current_d19_path": False,
        "predeclared_before_4b_residuals": True,
        "predeclaration_utc": now,
        "no_tuning_status": NO_TUNING_STATUS,
        "no_tuning_attestation": "Branch, selection, binning, correction, covariance, systematic size, fit range, and method choices were not selected to improve existing or revised 10 percent residuals.",
        "d19_status": d19["d19_status"],
        "d19_failure_summary_present": True,
        "d19_failure_summary": failures,
        "source_targets": SOURCE_TARGETS,
        "branch_inventory": branch_validation.get("branch_map", {}),
        "branch_semantics_warning": branch_validation.get("d19_semantics_warning"),
        "candidates": [candidate],
    }


def write_markdown(payload: dict[str, Any]) -> None:
    failure_rows = [
        [
            row["partition"],
            row["status"],
            fmt(row["chi2_ndf"]),
            fmt(row["p_value"]),
        ]
        for row in payload["d19_failure_summary"]
    ]
    candidate_rows = [
        [
            row["candidate_id"],
            row["candidate_class"],
            row["measurement_definition_status"],
            row["approved_for_phase4a"],
            row["detector_support_status"],
            row["support_decision"],
        ]
        for row in payload["candidates"]
    ]
    lines = [
        "# D22 Replacement Event-Shape Support Inventory",
        "",
        "This artifact is support-only. It does not approve a replacement thrust, moment, restricted, calibrated, charged-only, or different event-shape measurement. It does not authorize Phase 4a use, the Phase 4b human gate, Phase 4c, full unblinding, final event-shape results, or alpha-s.",
        "",
        f"D22 status: `{payload['d22_status']}`. All event-shape measurement status remains `requires_new_phase1_addendum` until a future fully specified Phase 1 addendum and review approve a measurement.",
        "",
        "## Current D19 Failure Summary",
        "",
        "The reviewed D19 failure numbers are preserved exactly from `phase3_regression_d19_status_from_4a.json`.",
        "",
        table(["Partition", "Status", "chi2/ndf", "p-value"], failure_rows),
        "",
        "## Support Inventory",
        "",
        table(
            [
                "Candidate",
                "Class",
                "Measurement definition",
                "Approved for Phase 4a",
                "Detector support",
                "Decision",
            ],
            candidate_rows,
        ),
        "",
        "## No-Tuning Guard",
        "",
        payload["no_tuning_attestation"],
        "",
        "Source targets retained for future work: "
        + ", ".join(f"`{target}`" for target in payload["source_targets"])
        + ".",
        "",
        "## Machine-Readable Output",
        "",
        "- `phase3_selection/outputs/replacement_event_shape_support.json`",
        "",
    ]
    path = OUT / "REPLACEMENT_EVENT_SHAPE_SUPPORT_20260524T.md"
    path.write_text("\n".join(lines))
    log.info("Wrote %s", path)


def main() -> None:
    now = created_utc()
    payload = build_payload(now)
    write_json(OUT / "replacement_event_shape_support.json", payload)
    write_markdown(payload)


if __name__ == "__main__":
    main()
