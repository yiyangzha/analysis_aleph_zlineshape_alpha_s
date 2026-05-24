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
ROOT = HERE.parents[1]
PHASE4 = HERE.parent
OUTPUTS = PHASE4 / "4a_expected" / "outputs"
RESULTS = OUTPUTS / "results"

SCOPE_LABEL = "20260524T"
CREATED_UTC = "2026-05-24T20:00:00+00:00"
STATUS_JSON = RESULTS / f"phase4a_scope_reopen_status_{SCOPE_LABEL}.json"
ARTIFACT_MD = OUTPUTS / f"INFERENCE_EXPECTED_SCOPE_REOPEN_{SCOPE_LABEL}.md"

ALLOWED_PROVENANCE = [
    "measured_from_archived_data",
    "measured_from_MC",
    "published_external_input",
    "theory_input",
]

REQUIRED_AUTHORIZATION_FALSE = [
    "human_gate_package_ready",
    "phase4c_authorized",
    "final_results_authorized",
    "full_unblinding_performed",
]


def read_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        payload = json.load(handle)
    if not isinstance(payload, dict):
        raise TypeError(f"{path} did not contain a JSON object")
    return payload


def write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        json.dump(payload, handle, indent=2, sort_keys=True)
        handle.write("\n")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def require_false(payload: dict[str, Any], key: str, source: str) -> None:
    if payload.get(key) is not False:
        raise ValueError(f"{source} must have {key}=false")


def blocker_lookup(handoff: dict[str, Any]) -> dict[str, dict[str, Any]]:
    rows = handoff.get("blockers")
    if not isinstance(rows, list):
        raise ValueError("Phase 3 hadronic handoff missing blocker rows")
    output = {}
    for row in rows:
        if not isinstance(row, dict):
            raise TypeError("Phase 3 blocker row is not an object")
        blocker_id = row.get("blocker_id")
        if not isinstance(blocker_id, str):
            raise ValueError("Phase 3 blocker row missing blocker_id")
        output[blocker_id] = row
    return output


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


def summarize_blockers(
    handoff: dict[str, Any],
    period_map: dict[str, Any],
    efficiency: dict[str, Any],
    v6_status: dict[str, Any],
) -> list[dict[str, Any]]:
    phase3 = blocker_lookup(handoff)
    v6_rows = {
        row["criterion"]: row
        for row in v6_status.get("remaining_blockers", [])
        if isinstance(row, dict) and isinstance(row.get("criterion"), str)
    }

    ordered_ids = [
        "exact_local_period_and_luminosity_denominator_mapping",
        "correction_background_applicability",
        "full_generated_to_selected_efficiency",
        "offpeak_acceptance_or_detector_mc",
        "full_fit_covariance",
        "isr_convoluted_fit_implementation",
    ]

    output = []
    for blocker_id in ordered_ids:
        row = phase3.get(blocker_id, {})
        v6 = v6_rows.get(blocker_id, {})
        summary: dict[str, Any] = {
            "blocker_id": blocker_id,
            "phase3_status": row.get("status"),
            "phase4b_v6_status": v6.get("status"),
            "passes_human_gate": False,
            "phase4c_authorized": False,
            "status_for_phase4a_scope_reopen": "blocked",
            "source_keys": row.get("source_keys", []),
            "failure_consequence": row.get("failure_consequence"),
        }
        if blocker_id == "exact_local_period_and_luminosity_denominator_mapping":
            summary["phase4a_evidence"] = {
                "official_run_boundary_mapping_recovered": period_map.get(
                    "quantitative_result", {}
                ).get("official_run_boundary_mapping_recovered"),
                "excluded_unmapped_events": period_map.get("excluded_unmapped_events"),
                "luminosity_derived_from_counts": period_map.get(
                    "luminosity_derived_from_counts"
                ),
                "table21_used_for_mapping_or_correction": period_map.get(
                    "table21_used_for_mapping_or_correction"
                ),
            }
        elif blocker_id == "full_generated_to_selected_efficiency":
            summary["phase4a_evidence"] = {
                "candidate_name": efficiency.get("quantitative_result", {}).get(
                    "candidate_name"
                ),
                "candidate_supports_scan_wide_final_efficiency": efficiency.get(
                    "quantitative_result", {}
                ).get("candidate_supports_scan_wide_final_efficiency"),
                "scan_wide_applicability": efficiency.get("scan_wide_applicability"),
                "derive_efficiency_from_table21": efficiency.get(
                    "derive_efficiency_from_table21"
                ),
                "derive_efficiency_from_counts": efficiency.get(
                    "derive_efficiency_from_counts"
                ),
            }
        output.append(summary)
    return output


def make_status() -> dict[str, Any]:
    handoff = read_json(ROOT / "phase3_selection/outputs/hadronic_blocker_handoff_scope_reopen.json")
    period_map = read_json(ROOT / "phase3_selection/outputs/hadronic_period_luminosity_map.json")
    efficiency = read_json(
        ROOT / "phase3_selection/outputs/hadronic_generated_to_selected_efficiency.json"
    )
    eventshape = read_json(ROOT / "phase3_selection/outputs/replacement_event_shape_support.json")
    v6_status = read_json(
        ROOT
        / "phase4_inference/4b_partial/outputs/results/hadronic_lineshape_gate_v6_status.json"
    )
    existing_4a = read_json(RESULTS / "hadronic_lineshape_status.json")

    for key in ["human_gate_package_ready", "phase4c_authorized", "final_results_authorized"]:
        require_false(handoff, key, "phase3 hadronic handoff")
        require_false(period_map, key, "phase3 period/luminosity map")
        require_false(efficiency, key, "phase3 generated-to-selected efficiency")
        require_false(eventshape, key, "phase3 event-shape support")
        require_false(v6_status, key, "phase4b v6 status")
    require_false(v6_status, "full_unblinding_performed", "phase4b v6 status")

    if eventshape.get("d19_status") != "unsupported_downscope_required":
        raise ValueError("D19 status must remain unsupported_downscope_required")
    if eventshape.get("approved_for_phase4a") is not False:
        raise ValueError("D22 support output must keep approved_for_phase4a=false")

    provenance_values: set[str] = set()
    for payload in [handoff, period_map, efficiency, eventshape, existing_4a]:
        collect_provenance_values(payload, provenance_values)
    invalid_provenance = sorted(set(provenance_values) - set(ALLOWED_PROVENANCE))
    if invalid_provenance:
        raise ValueError(f"Invalid provenance labels found: {invalid_provenance}")

    blockers = summarize_blockers(handoff, period_map, efficiency, v6_status)

    status = {
        "created_utc": CREATED_UTC,
        "scope_label": SCOPE_LABEL,
        "scope_source": "phase1_strategy/outputs/STRATEGY_SCOPE_REOPEN_20260524T.md",
        "status": "phase4a_scope_reopen_status_extension_blocked_for_final_results",
        "artifact": str(ARTIFACT_MD.relative_to(ROOT)),
        "authorization": {
            "human_gate_package_ready": False,
            "phase4c_authorized": False,
            "final_results_authorized": False,
            "full_unblinding_performed": False,
            "phase4b_human_gate_authorized": False,
        },
        "global_guards": {
            "quotes_final_mz_gamma_sigma0_had": False,
            "quotes_local_leptonic_results": False,
            "quotes_local_r_l": False,
            "quotes_local_gamma_l": False,
            "quotes_local_n_nu": False,
            "quotes_alpha_s": False,
            "d19_thrust_revived": False,
            "replacement_event_shape_result_produced": False,
            "derives_luminosity_from_counts": False,
            "uses_table21_for_luminosity_efficiency_correction_or_fit": False,
        },
        "allowed_provenance_labels": ALLOWED_PROVENANCE,
        "provenance_labels_seen": sorted(provenance_values),
        "provenance_labels_valid": True,
        "hadronic_lineshape": {
            "phase4a_scope": "preparation_and_blocker_status_only",
            "branch_status": "active_blocker_resolution_path_not_fit_ready",
            "existing_phase4a_status_source": "phase4_inference/4a_expected/outputs/results/hadronic_lineshape_status.json",
            "existing_phase4a_status": existing_4a.get("status"),
            "phase3_handoff_status": handoff.get("status"),
            "phase4b_v6_status": v6_status.get("phase4b_gate_attempt_status"),
            "blockers": blockers,
            "table21_role": "validation_only",
            "final_fit_values_authorized": False,
            "note_writer_boundary": (
                "Use this package as status/blocker evidence only. Do not quote "
                "local resonance parameters, local lepton quantities, local R_l, "
                "local Gamma_l, local N_nu, alpha-s, D19 thrust, or replacement "
                "event-shape results."
            ),
        },
        "d19_current_path": {
            "status": eventshape.get("d19_status"),
            "approved_for_phase4a": False,
            "failure_summary_present": eventshape.get("d19_failure_summary_present"),
            "failure_summary_role": "diagnostic_blocker_evidence_not_result",
        },
        "d22_replacement_event_shape_support": {
            "status": eventshape.get("d22_status"),
            "approved_for_phase4a": eventshape.get("approved_for_phase4a"),
            "event_shape_measurement_approved": eventshape.get(
                "event_shape_measurement_approved"
            ),
            "alpha_s_authorized": eventshape.get("alpha_s_authorized"),
            "source_targets": eventshape.get("source_targets", []),
            "measurement_use_status": "requires_future_fully_specified_phase1_addendum_review",
        },
        "blocked_local_branches": {
            "local_electron_channel": "blocked",
            "local_muon_channel": "blocked",
            "local_tau_channel": "blocked",
            "local_R_l": "blocked",
            "local_Gamma_l": "blocked",
            "local_N_nu": "blocked",
            "local_R_l_alpha_s": "blocked",
        },
        "checks": {
            "phase3_scope_reopen_review_passed_for_handoff_only": True,
            "phase4a_v4_review_passed_for_preparation_only": True,
            "phase4b_v6_review_passed_for_status_downscope_only": True,
            "table21_used_for_calibration": False,
            "luminosity_derived_from_counts": False,
            "human_gate_blocked": True,
            "phase4c_blocked": True,
            "final_results_blocked": True,
        },
        "source_artifacts": [
            "phase1_strategy/outputs/STRATEGY_SCOPE_REOPEN_20260524T.md",
            "phase1_strategy/review/arbiter/phase1_scope_reopen_arbiter_20260524T.md",
            "phase3_selection/outputs/HADRONIC_BLOCKER_HANDOFF_SCOPE_REOPEN_20260524T.md",
            "phase3_selection/outputs/hadronic_blocker_handoff_scope_reopen.json",
            "phase3_selection/outputs/hadronic_period_luminosity_map.json",
            "phase3_selection/outputs/hadronic_generated_to_selected_efficiency.json",
            "phase3_selection/outputs/replacement_event_shape_support.json",
            "phase3_selection/review/critical/phase3_critical_scope_reopen_review_20260524T.md",
            "phase3_selection/review/validation/phase3_plot_validation_scope_reopen_20260524T.md",
            "phase4_inference/4a_expected/review/arbiter/analysis_note_4a_v4_arbiter_20260524T.md",
            "phase4_inference/4b_partial/review/arbiter/phase4b_v6_arbiter_20260524T.md",
            "phase4_inference/4b_partial/outputs/results/hadronic_lineshape_gate_v6_status.json",
        ],
    }
    return status


def markdown_table(rows: list[dict[str, Any]]) -> str:
    lines = [
        "| Blocker | Phase 3 status | Phase 4b v6 status | Phase 4a scope-reopen outcome |",
        "| --- | --- | --- | --- |",
    ]
    for row in rows:
        lines.append(
            "| {blocker} | `{phase3}` | `{v6}` | blocked; no human gate or final result |".format(
                blocker=row["blocker_id"],
                phase3=row.get("phase3_status"),
                v6=row.get("phase4b_v6_status"),
            )
        )
    return "\n".join(lines)


def make_markdown(status: dict[str, Any]) -> str:
    blockers = status["hadronic_lineshape"]["blockers"]
    table = markdown_table(blockers)
    authorization = status["authorization"]
    return f"""# Phase 4a Expected-Results Scope-Reopen Status Extension

Date: 2026-05-24 UTC

This is a non-destructive Phase 4a expected-results/status extension after the
reviewed Phase 1 scope-reopen addendum and reviewed Phase 3 scope-reopen
handoff. It prepares the hadronic lineshape blocker-resolution path for review
and downstream note writing. It is not a Phase 4b human-gate package and does
not authorize Phase 4c, full unblinding, or any final physics result.

## Summary

The reviewed Phase 3 handoff keeps the hadronic lineshape branch active only
as a preparation and blocker-resolution path. It does not provide the exact
local period/luminosity denominator mapping or final generated-to-selected
efficiency needed for corrected scan cross sections. Phase 4-owned blockers
for correction/background applicability, off-peak acceptance, full fit
covariance, and an ISR-convoluted fit implementation also remain unresolved.

## Authorization Flags

| Flag | Value |
| --- | --- |
| `human_gate_package_ready` | `{str(authorization["human_gate_package_ready"]).lower()}` |
| `phase4c_authorized` | `{str(authorization["phase4c_authorized"]).lower()}` |
| `final_results_authorized` | `{str(authorization["final_results_authorized"]).lower()}` |
| `full_unblinding_performed` | `{str(authorization["full_unblinding_performed"]).lower()}` |

## Hadronic Lineshape Blocker Status

{table}

Table 21 remains validation-only. It is not used to tune, calibrate, map
luminosity, derive efficiency, choose corrections, or fit. Luminosity is not
derived from selected counts.

## D19 And D22 Status

The current D19 implementation remains `unsupported_downscope_required`.
Existing D19 failure diagnostics are blocker evidence only and are not
reported as an event-shape result.

D22 replacement event-shape work remains support-only. The support inventory
has `approved_for_phase4a=false`, no replacement event-shape measurement is
approved, and any replacement event-shape measurement requires a future fully
specified Phase 1 addendum and review before Phase 4 use.

## Blocked Local Branches

Independent local electron, muon, and tau channels remain blocked by the
hadronic-aftercut archive. Therefore local `R_l`, local `Gamma_l`, local
`N_nu`, and local `R_l` alpha-s remain blocked and are not quoted here.

## Provenance Labels

New machine-readable outputs use only the required provenance labels:
`measured_from_archived_data`, `measured_from_MC`,
`published_external_input`, and `theory_input`.

## Outputs

- `phase4_inference/4a_expected/outputs/results/phase4a_scope_reopen_status_20260524T.json`
- `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED_SCOPE_REOPEN_20260524T.md`

## Code Reference

Reproduce this status package with:

```bash
pixi run p4a-scope-reopen-status
pixi run p4a-scope-reopen-check
```
"""


def main() -> None:
    status = make_status()
    write_json(STATUS_JSON, status)
    write_text(ARTIFACT_MD, make_markdown(status))
    log.info("Wrote %s", STATUS_JSON.relative_to(ROOT))
    log.info("Wrote %s", ARTIFACT_MD.relative_to(ROOT))


if __name__ == "__main__":
    main()
