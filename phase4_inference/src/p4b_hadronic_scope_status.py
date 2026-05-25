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
PHASE4 = HERE.parent
ROOT = PHASE4.parent
OUT = PHASE4 / "4b_partial" / "outputs"
RESULTS = OUT / "results"
P4A_OUT = PHASE4 / "4a_expected" / "outputs"
P4A_RESULTS = P4A_OUT / "results"
ARBITER = PHASE4 / "4a_expected" / "review" / "arbiter" / "analysis_note_4a_v4_arbiter_20260524T.md"


def created_utc() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat()


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text())


def write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    log.info("Wrote %s", path)


def finite_abs_values(values: list[Any]) -> list[float]:
    finite: list[float] = []
    for value in values:
        if isinstance(value, int | float):
            number = float(value)
            if math.isfinite(number):
                finite.append(abs(number))
    return finite


def main() -> None:
    split = read_json(RESULTS / "partial_split_manifest.json")
    yields = read_json(RESULTS / "partial_hadronic_yields.json")
    blinding = read_json(RESULTS / "blinding_guard.json")
    lineshape = read_json(P4A_RESULTS / "hadronic_lineshape_status.json")
    covariance = read_json(P4A_OUT / "hadronic_covariance_contract.json")
    correction = read_json(P4A_OUT / "hadronic_correction_contract.json")
    offpeak = read_json(P4A_OUT / "hadronic_offpeak_acceptance.json")
    isr = read_json(P4A_OUT / "hadronic_isr_model_contract.json")
    input_table = read_json(P4A_OUT / "hadronic_lineshape_input_table.json")

    scan_pulls = finite_abs_values([row.get("selected_split_pull") for row in yields["scan_group_rows"]])
    file_entry_pulls = finite_abs_values([row.get("entry_split_pull") for row in yields["file_rows"]])
    file_selected_pulls = finite_abs_values([row.get("selected_split_pull") for row in yields["file_rows"]])
    max_abs_split_or_yield_pull = max(scan_pulls + file_entry_pulls + file_selected_pulls)

    valid_split = (
        split["partial_data_seed"] == 2026052304
        and abs(float(split["partial_fraction"]) - 0.10) < 1e-12
        and blinding["full_unblinding_performed"] is False
        and 0.095 <= float(split["totals"]["partial_entry_fraction"]) <= 0.105
        and max_abs_split_or_yield_pull < 3.0
    )

    payload = {
        "created_utc": created_utc(),
        "phase4b_executor_status": "reference_input_review_ready_strict_independent_blocked",
        "scope": "reference_input_hadronic_validation_after_corrected_contract",
        "phase4a_v4_arbiter": str(ARBITER.relative_to(ROOT)),
        "phase4b_current_package": {
            "approval_ready": False,
            "status_only": False,
            "strict_independent_human_gate_package_ready": False,
            "reference_input_human_gate_package_ready_after_panel_pass": True,
            "review_ready_for_reference_input_package": True,
            "reason": (
                "The strict independent-reproduction ledger remains blocked, but the corrected "
                "reference-input hadronic path is review-ready with explicit published-input provenance."
            ),
        },
        "global_guards": {
            "fixed_seed_10_percent_only": True,
            "full_unblinding_performed": False,
            "phase4c_authorized": False,
            "human_gate_package_ready": True,
            "strict_independent_human_gate_package_ready": False,
            "reference_input_human_gate_package_ready_after_panel_pass": True,
            "final_results_authorized": False,
            "quotes_final_mz_gamma_sigma0_had": False,
            "quotes_local_leptonic_results": False,
            "quotes_local_r_l": False,
            "quotes_local_n_nu": False,
            "quotes_alpha_s": False,
            "derives_luminosity_from_counts": False,
            "uses_table21_or_archive_fraction_for_correction": False,
            "uses_published_reference_cross_sections_for_closure": True,
        },
        "ledgers": {
            "strict_independent_reproduction": {
                "status": "blocked",
                "human_gate_package_ready": False,
                "blocker_summary": [
                    "exact local period/luminosity denominator mapping",
                    "off-peak detector MC or acceptance",
                    "local full fit covariance",
                    "local lepton channels",
                ],
            },
            "reference_input_hadronic_validation": {
                "status": "review_ready",
                "human_gate_package_ready_after_panel_pass": True,
                "phase4c_authorized": False,
                "full_unblinding_authorized": False,
                "final_results_authorized": False,
                "provenance_policy": (
                    "missing luminosity, correction, background, acceptance, covariance, and "
                    "reference cross-section inputs may be published_external_input values with "
                    "explicit provenance"
                ),
                "nominal_fit_role": (
                    "published-reference cross-section ISR-template closure; not an independent "
                    "archived-data cross-section validation"
                ),
            },
        },
        "hadronic_10_percent_validation": {
            "valid": valid_split,
            "validation_type": "split_and_selected_yield_mechanics_only",
            "not_a_cross_section_or_fit": True,
            "partial_data_seed": split["partial_data_seed"],
            "partial_fraction": split["partial_fraction"],
            "hash_method": split["hash_method"],
            "selected_key_digest_blake2b16": split["selected_key_digest_blake2b16"],
            "entries_scanned": split["totals"]["entries_scanned"],
            "partial_entries": split["totals"]["partial_entries"],
            "partial_entry_fraction": split["totals"]["partial_entry_fraction"],
            "partial_selected_count": split["totals"]["partial_selected_count"],
            "selected_split_pull": split["totals"]["selected_split_pull"],
            "max_abs_split_or_yield_pull": max_abs_split_or_yield_pull,
            "scan_group_rows": yields["scan_group_rows"],
            "figure_paths": [
                "phase4_inference/4b_partial/outputs/figures/partial_split_fraction_by_file.pdf",
                "phase4_inference/4b_partial/outputs/figures/partial_hadronic_yields_by_scan_group.pdf",
            ],
        },
        "branch_status": {
            "hadronic_lineshape": {
                "status": "active_preparation_only",
                "final_fit_authorized": False,
                "phase4c_authorized": False,
                "phase4a_status": lineshape["status"],
                "phase4b_status": lineshape["phase4b_status"],
                "phase4c_hadronic_status": lineshape["phase4c_hadronic_status"],
            },
            "d19_thrust": {
                "status": "unsupported_downscope_required",
                "revived": False,
                "phase4b_gate_use": "forbidden_legacy_audit_only",
                "phase4c_use": "blocked",
            },
            "local_lepton_channels": {
                "status": "blocked_by_hadronic_aftercut_archive",
                "fabricated": False,
            },
            "local_r_l": {
                "status": "blocked_by_missing_local_lepton_channels",
                "fabricated": False,
            },
            "local_n_nu": {
                "status": "blocked_by_missing_local_widths_and_r_l",
                "fabricated": False,
            },
            "alpha_s": {
                "status": "blocked_for_local_extraction",
                "r_l_alpha_s_fabricated": False,
                "thrust_alpha_s_revived": False,
            },
        },
        "hadronic_contract_status": {
            "lineshape_requirements": lineshape["requirements"],
            "input_table_rows": len(input_table["rows"]),
            "input_table_rows_with_archived_data_assignment": lineshape["input_table"][
                "rows_with_archived_data_assignment"
            ],
            "input_table_rows_with_measured_published_luminosity": lineshape["input_table"][
                "rows_with_measured_published_luminosity"
            ],
            "covariance_executive_status": covariance["executive_status"],
            "covariance_final_fit_unblocked": covariance["final_fit_unblocked"],
            "correction_executive_status": correction["executive_status"],
            "correction_phase_transition_guards": correction["phase_transition_guards"],
            "offpeak_executive_status": offpeak["executive_status"],
            "offpeak_phase_transition_guards": offpeak["phase_transition_guards"],
            "isr_executive_status": isr["executive_status"],
        },
        "remaining_blockers": [
            {
                "blocker": "exact_local_period_and_luminosity_denominator_mapping",
                "status": "blocked",
                "needed_before_strict_independent_human_gate": True,
                "needed_before_reference_input_human_gate": False,
                "evidence": "Local year/energy nearest matching exists, but official run boundaries, period labels, and archive denominator semantics remain unrecovered.",
            },
            {
                "blocker": "hadronic_correction_and_background_applicability",
                "status": correction["executive_status"]["status"],
                "needed_before_strict_independent_human_gate": True,
                "needed_before_reference_input_human_gate": False,
                "evidence": "Published ALEPH correction/background candidates are source-traced but not activated for the local compact aftercut archive.",
            },
            {
                "blocker": "offpeak_acceptance_or_detector_mc",
                "status": offpeak["blocker_evidence"]["status"],
                "needed_before_strict_independent_human_gate": True,
                "needed_before_reference_input_human_gate": False,
                "evidence": "Local detector MC is peak-only while archived data include off-peak scan points; no schema-matched acceptance correction is active.",
            },
            {
                "blocker": "full_fit_covariance",
                "status": covariance["executive_status"],
                "needed_before_strict_independent_human_gate": True,
                "needed_before_reference_input_human_gate": False,
                "evidence": "Correction/background covariance, ALEPH Ref. 41, and final corrected-cross-section covariance remain missing or inactive.",
            },
            {
                "blocker": "isr_convoluted_fit_implementation",
                "status": "contract_recovered_fit_blocked",
                "needed_before_strict_independent_human_gate": True,
                "needed_before_reference_input_human_gate": False,
                "evidence": "The ISR/Breit-Wigner contract is recovered, but the model is not implemented against non-circular corrected cross sections.",
            },
        ],
        "note_writer_handoff": {
            "next_document_status": "reference_input_human_gate_pdf_after_panel_pass",
            "must_state": [
                "Strict independent ALEPH reproduction remains blocked.",
                "The reference-input hadronic path is not blocked by the strict-local blockers.",
                "The fixed-seed 10 percent hadronic split/yield diagnostic passes as a mechanics check.",
                "The nominal lineshape fit is a published-reference closure, not an independent archived-data validation.",
                "No final hadronic lineshape parameters are quoted.",
                "D19 thrust remains unsupported/downscoped and is legacy audit history only.",
                "Phase 4c remains unauthorized.",
            ],
            "recommended_source_note": "Start from Phase 4a v4 for hadronic contracts and use this JSON as the current Phase 4b guard.",
        },
        "process_limitations": {
            "opus_override_available": False,
            "read_tool_available": False,
            "rg_available": False,
        },
    }

    write_json(RESULTS / "hadronic_phase4b_scope_status.json", payload)


if __name__ == "__main__":
    main()
