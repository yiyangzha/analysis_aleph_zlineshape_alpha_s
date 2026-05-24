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

PROVENANCE_LABELS = {
    "measured_from_archived_data",
    "measured_from_MC",
    "published_external_input",
    "theory_input",
}
SOURCE_TARGETS = {
    "aleph_2004_event_shapes",
    "opal_2005_event_shape_distributions_moments",
    "opal_2011_resummed_nnlo_event_shapes",
}


def read_json(name: str) -> dict[str, Any]:
    path = OUT / name
    if not path.exists():
        raise SystemExit(f"Missing required output: {path}")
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


def check_no_true_key(payload: dict[str, Any], key_name: str, label: str) -> None:
    for key, value in walk(payload):
        if key == key_name:
            require(value is False, f"{label}: `{key_name}` must be false, got {value!r}")


def check_provenance(payload: dict[str, Any], label: str) -> None:
    for key, value in walk(payload):
        if "provenance" not in key:
            continue
        if isinstance(value, str):
            require(value in PROVENANCE_LABELS, f"{label}: invalid provenance `{value}` at `{key}`")
        elif isinstance(value, list):
            for item in value:
                require(item in PROVENANCE_LABELS, f"{label}: invalid provenance `{item}` at `{key}`")


def check_global_guards(payload: dict[str, Any], label: str) -> None:
    for key in (
        "human_gate_package_ready",
        "phase4c_authorized",
        "final_results_authorized",
    ):
        if key in payload:
            require(payload[key] is False, f"{label}: `{key}` must be false")
    check_no_true_key(payload, "phase4c_authorized", label)
    check_no_true_key(payload, "final_results_authorized", label)
    check_no_true_key(payload, "luminosity_derived_from_counts", label)
    check_no_true_key(payload, "table21_used_for_mapping_or_correction", label)
    check_no_true_key(payload, "table21_used_for_calibration", label)


def check_period_map(payload: dict[str, Any]) -> None:
    required = [
        "blocker_id",
        "status",
        "passing_status_if_satisfied",
        "source_keys",
        "validation_procedure",
        "quantitative_result",
        "failure_consequence",
        "unmatched_included_events",
        "excluded_unmapped_events",
        "rows",
    ]
    for key in required:
        require(key in payload, f"period map missing `{key}`")
    require(payload["blocker_id"] == "exact_local_period_and_luminosity_denominator_mapping", "period blocker id changed")
    require(payload["status"] == "period_lumi_mapping_blocked", "period map must remain blocked")
    require(payload["passing_status_if_satisfied"] == "period_lumi_mapping_passed", "period pass status label changed")
    require(payload["unmatched_included_events"] == 0, "period map should have no included unmatched events")
    require(payload["excluded_unmapped_events"] > 0, "period map should exclude local selected events from final use")
    require(payload["quantitative_result"]["official_run_boundary_mapping_recovered"] is False, "official run-boundary mapping must remain unrecovered")
    require(len(payload["rows"]) >= 1, "period map has no rows")
    for row in payload["rows"]:
        require(row["included_selected_count"] == 0, f"{row['row_id']}: included count must be zero")
        require(row["excluded_unmapped_count"] == row["selected_count"], f"{row['row_id']}: selected count must be excluded")
        require(row["official_run_boundary_mapping_recovered"] is False, f"{row['row_id']}: official boundary mapping unexpectedly true")


def check_efficiency(payload: dict[str, Any]) -> None:
    require(payload["blocker_id"] == "full_generated_to_selected_efficiency", "efficiency blocker id changed")
    require(payload["status"] == "generated_to_selected_efficiency_blocked", "efficiency must remain blocked")
    require(payload["passing_status_if_satisfied"] == "generated_to_selected_efficiency_passed", "efficiency pass status changed")
    require(payload["derive_efficiency_from_archive_fraction"] is False, "archive fraction efficiency derivation forbidden")
    require(payload["derive_efficiency_from_counts"] is False, "count-derived efficiency forbidden")
    require(payload["derive_efficiency_from_table21"] is False, "Table 21 efficiency derivation forbidden")
    options = payload.get("efficiency_options", [])
    require(options, "efficiency options missing")
    generated = [
        row for row in options if row.get("name") == "generated_before_to_reconstructed_selected_efficiency_candidate"
    ]
    require(len(generated) == 1, "generated-before efficiency candidate missing or duplicated")
    row = generated[0]
    require(0 < row["efficiency"] <= 1, "generated-before candidate efficiency outside (0, 1]")
    require(row["provenance"] == "measured_from_MC", "generated-before candidate provenance changed")
    require(row["scan_wide_status"] == "blocked_single_energy_mc_only", "scan-wide block status changed")


def check_handoff(payload: dict[str, Any]) -> None:
    require(payload["status"] == "phase3_scope_reopen_hadronic_handoff_blocked_for_final_results", "handoff status changed")
    blockers = payload.get("blockers", [])
    expected = {
        "exact_local_period_and_luminosity_denominator_mapping",
        "correction_background_applicability",
        "full_generated_to_selected_efficiency",
        "offpeak_acceptance_or_detector_mc",
        "full_fit_covariance",
        "isr_convoluted_fit_implementation",
    }
    found = {row.get("blocker_id") for row in blockers}
    require(found == expected, f"handoff blockers mismatch: {found}")
    for row in blockers:
        require(row["passes_human_gate"] is False, f"{row['blocker_id']}: human gate must remain false")
        require(row["phase4c_authorized"] is False, f"{row['blocker_id']}: Phase 4c must remain false")


def check_event_shape(payload: dict[str, Any]) -> None:
    require(payload["d22_status"] == "support_only_requires_new_phase1_addendum", "D22 status changed")
    for key in (
        "approved_for_phase4a",
        "human_gate_package_ready",
        "phase4c_authorized",
        "final_results_authorized",
        "full_unblinding_authorized",
        "event_shape_measurement_approved",
        "alpha_s_authorized",
        "uses_current_d19_path",
    ):
        require(payload[key] is False, f"event-shape `{key}` must be false")
    require(payload["predeclared_before_4b_residuals"] is True, "event-shape predeclaration guard missing")
    require(payload["no_tuning_status"] == "attested_no_residual_tuning", "event-shape no-tuning status changed")
    require(payload["d19_failure_summary_present"] is True, "D19 failure summary flag missing")
    require(set(payload["source_targets"]) == SOURCE_TARGETS, "source targets changed")
    check_no_true_key(payload, "approved_for_phase4a", "event-shape")
    check_no_true_key(payload, "uses_current_d19_path", "event-shape")

    d19_source = read_json("phase3_regression_d19_status_from_4a.json")
    expected = {
        "nominal_peak": d19_source["nominal_peak_status"],
        "1994_near_peak": d19_source["nominal_1994_near_peak_status"],
    }
    by_partition = {row["partition"]: row for row in payload["d19_failure_summary"]}
    for partition, source in expected.items():
        require(partition in by_partition, f"D19 failure partition missing: {partition}")
        row = by_partition[partition]
        for key in ("status", "chi2", "ndf", "chi2_ndf", "p_value", "max_abs_pull"):
            require(row[key] == source[key], f"{partition}: D19 `{key}` changed")

    candidates = payload.get("candidates", [])
    require(candidates, "event-shape candidates missing")
    for row in candidates:
        require(row["measurement_definition_status"] == "requires_new_phase1_addendum", f"{row['candidate_id']}: measurement definition status changed")
        require(row["approved_for_phase4a"] is False, f"{row['candidate_id']}: Phase 4a approval forbidden")
        require(row["uses_current_d19_path"] is False, f"{row['candidate_id']}: direct D19 revival forbidden")
        require(row["d19_failure_summary_present"] is True, f"{row['candidate_id']}: D19 summary missing")
        require(row["predeclared_before_4b_residuals"] is True, f"{row['candidate_id']}: predeclaration missing")
        require(row["no_tuning_status"] == "attested_no_residual_tuning", f"{row['candidate_id']}: no-tuning status changed")
        require(set(row["source_targets"]) == SOURCE_TARGETS, f"{row['candidate_id']}: source targets changed")


def check_markdown_outputs() -> None:
    for name, needles in {
        "HADRONIC_BLOCKER_HANDOFF_SCOPE_REOPEN_20260524T.md": [
            "does not authorize the Phase 4b human gate",
            "Table 21 is not used",
            "Status: `period_lumi_mapping_blocked`",
            "Status: `generated_to_selected_efficiency_blocked`",
        ],
        "REPLACEMENT_EVENT_SHAPE_SUPPORT_20260524T.md": [
            "support-only",
            "requires_new_phase1_addendum",
            "Approved for Phase 4a",
            "False",
        ],
    }.items():
        path = OUT / name
        require(path.exists(), f"Missing markdown artifact: {path}")
        text = path.read_text()
        for needle in needles:
            require(needle in text, f"{name} missing `{needle}`")


def main() -> None:
    period_map = read_json("hadronic_period_luminosity_map.json")
    efficiency = read_json("hadronic_generated_to_selected_efficiency.json")
    handoff = read_json("hadronic_blocker_handoff_scope_reopen.json")
    event_shape = read_json("replacement_event_shape_support.json")

    for label, payload in {
        "period map": period_map,
        "efficiency": efficiency,
        "handoff": handoff,
        "event-shape": event_shape,
    }.items():
        check_global_guards(payload, label)
        check_provenance(payload, label)

    check_period_map(period_map)
    check_efficiency(efficiency)
    check_handoff(handoff)
    check_event_shape(event_shape)
    check_markdown_outputs()
    log.info("Phase 3 scope-reopen checks passed")


if __name__ == "__main__":
    main()
