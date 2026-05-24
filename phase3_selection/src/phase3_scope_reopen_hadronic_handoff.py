from __future__ import annotations

import json
import logging
import math
from collections import defaultdict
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
ROOT = PHASE.parent
OUT = PHASE / "outputs"
P4A_OUT = ROOT / "phase4_inference" / "4a_expected" / "outputs"
P4B_RESULTS = ROOT / "phase4_inference" / "4b_partial" / "outputs" / "results"

SCOPE_SOURCE = "phase1_strategy/outputs/STRATEGY_SCOPE_REOPEN_20260524T.md"
PROVENANCE_ARCHIVE = "measured_from_archived_data"
PROVENANCE_MC = "measured_from_MC"
PROVENANCE_PUBLISHED = "published_external_input"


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


def fmt(value: Any, digits: int = 6) -> str:
    if value is None:
        return "n/a"
    if isinstance(value, int):
        return f"{value:,}"
    if isinstance(value, float):
        return f"{value:.{digits}g}"
    return str(value)


def input_table_by_row_id() -> dict[str, dict[str, Any]]:
    path = P4A_OUT / "hadronic_lineshape_input_table.json"
    payload = read_json(path)
    return {row["row_id"]: row for row in payload.get("rows", [])}


def v6_status_by_criterion() -> dict[str, str]:
    payload = read_json(P4B_RESULTS / "hadronic_lineshape_gate_v6_status.json")
    return {
        row["criterion"]: row["status"]
        for row in payload.get("remaining_blockers", [])
    }


def assign_local_yields(
    local_rows: list[dict[str, Any]],
    period_rows: list[dict[str, Any]],
) -> tuple[dict[str, dict[str, Any]], dict[str, Any]]:
    candidates_by_year: dict[int, list[dict[str, Any]]] = defaultdict(list)
    for row in period_rows:
        candidates_by_year[int(row["year"])].append(row)

    assignment: dict[str, dict[str, Any]] = {
        row["row_id"]: {
            "diagnostic_assigned_selected_count": 0,
            "diagnostic_assigned_total_count": 0,
            "local_files": set(),
            "local_energy_values_gev": set(),
            "max_assignment_residual_gev": None,
            "mean_assignment_residual_terms": [],
            "ambiguous_nearest_selected_count": 0,
        }
        for row in period_rows
    }
    unmatched_selected = 0
    unmatched_total = 0

    for local in local_rows:
        year = int(local["year"])
        selected = int(local["selected_count"])
        total = int(local["total_count"])
        candidates = candidates_by_year.get(year, [])
        if not candidates:
            unmatched_selected += selected
            unmatched_total += total
            continue
        local_energy = float(local["local_energy_gev"])
        residuals = [
            (abs(local_energy - float(candidate["sqrt_s_gev"])), candidate)
            for candidate in candidates
        ]
        min_residual, chosen = min(
            residuals,
            key=lambda item: (item[0], str(item[1]["row_id"])),
        )
        ambiguous = sum(
            1 for residual, _candidate in residuals if abs(residual - min_residual) < 1e-9
        ) > 1
        target = assignment[chosen["row_id"]]
        target["diagnostic_assigned_selected_count"] += selected
        target["diagnostic_assigned_total_count"] += total
        target["local_files"].add(local["file"])
        target["local_energy_values_gev"].add(local_energy)
        target["mean_assignment_residual_terms"].append((min_residual, total))
        current_max = target["max_assignment_residual_gev"]
        target["max_assignment_residual_gev"] = (
            min_residual if current_max is None else max(float(current_max), min_residual)
        )
        if ambiguous:
            target["ambiguous_nearest_selected_count"] += selected

    summary = {
        "diagnostic_unassigned_selected_count": unmatched_selected,
        "diagnostic_unassigned_total_count": unmatched_total,
    }
    return assignment, summary


def build_period_map(
    yields: dict[str, Any],
    period_v6: dict[str, Any],
    input_rows: dict[str, dict[str, Any]],
    now: str,
) -> dict[str, Any]:
    period_rows = period_v6.get("rows", [])
    assignments, assignment_summary = assign_local_yields(
        yields.get("local_energy_rows", []),
        period_rows,
    )
    output_rows = []
    total_selected = int(yields["totals"]["selected_count"])
    total_count = int(yields["totals"]["entries"])

    for row in sorted(period_rows, key=lambda item: (int(item["year"]), float(item["sqrt_s_gev"]), str(item["row_id"]))):
        row_id = row["row_id"]
        assigned = assignments[row_id]
        input_row = input_rows.get(row_id, {})
        scan_point = input_row.get("published_scan_point", {})
        total_for_mean = sum(weight for _residual, weight in assigned["mean_assignment_residual_terms"])
        weighted_mean = (
            sum(residual * weight for residual, weight in assigned["mean_assignment_residual_terms"]) / total_for_mean
            if total_for_mean
            else None
        )
        diagnostic_selected = int(assigned["diagnostic_assigned_selected_count"])
        output_rows.append(
            {
                "row_id": row_id,
                "year": int(row["year"]),
                "local_files": sorted(assigned["local_files"] or set(row.get("local_files", []))),
                "local_energy_values_gev": sorted(assigned["local_energy_values_gev"]),
                "local_scan_group": "diagnostic_nearest_published_row",
                "selected_count": diagnostic_selected,
                "total_count": int(assigned["diagnostic_assigned_total_count"]),
                "selection": "stored passesAll with finite Energy/Thrust/nParticle/nChargedHadrons",
                "published_luminosity_row": {
                    "name": row.get("name"),
                    "year": int(row["year"]),
                    "sqrt_s_gev": float(row["sqrt_s_gev"]),
                    "luminosity_status": row.get("luminosity_status"),
                    "provenance": PROVENANCE_PUBLISHED,
                    "source_key": "ALEPH CERN-EP-99-104 Table 4, transcribed in phase4_inference/src/aleph_ep_99_104_inputs.py",
                },
                "luminosity_nb_inv_full": scan_point.get("luminosity_nb_inv"),
                "sqrt_s_gev": float(row["sqrt_s_gev"]),
                "luminosity_status": row.get("luminosity_status"),
                "source_key": "ALEPH CERN-EP-99-104 Table 4",
                "assignment_method": "same-year nearest ALEPH Table 4 sqrt(s) to local archived-data Energy metadata; diagnostic only",
                "official_run_boundary_mapping_recovered": bool(row.get("official_run_boundary_mapping_recovered")),
                "max_assignment_residual_gev": assigned["max_assignment_residual_gev"],
                "mean_assignment_residual_gev": weighted_mean,
                "ambiguous_nearest_selected_count": int(assigned["ambiguous_nearest_selected_count"]),
                "included_selected_count": 0,
                "excluded_unmapped_count": diagnostic_selected,
                "unmatched_included_events": 0,
                "status": row.get("status", "diagnostic_nearest_energy_mapping_missing_official_run_boundaries"),
                "provenance": PROVENANCE_ARCHIVE,
            }
        )

    return {
        "created_utc": now,
        "scope_source": SCOPE_SOURCE,
        "blocker_id": "exact_local_period_and_luminosity_denominator_mapping",
        "status": "period_lumi_mapping_blocked",
        "passing_status_if_satisfied": "period_lumi_mapping_passed",
        "provenance": PROVENANCE_ARCHIVE,
        "published_inputs_provenance": PROVENANCE_PUBLISHED,
        "anti_tautology_guard": {
            "luminosity_derived_from_counts": False,
            "table21_used_for_mapping_or_correction": False,
            "archive_fraction_used_for_mapping_or_correction": False,
            "reason": "Local selected counts are inventory only until official run-boundary-to-luminosity-denominator mapping is recovered.",
        },
        "source_keys": [
            "phase3_selection/outputs/hadronic_yields_corrected_scope.json",
            "phase4_inference/4b_partial/outputs/results/hadronic_lineshape_period_mapping_v6.json",
            "phase4_inference/4a_expected/outputs/hadronic_lineshape_input_table.json",
            "ALEPH CERN-EP-99-104 Table 4",
        ],
        "validation_procedure": "Assign local energy rows to same-year published luminosity rows only as a diagnostic nearest-energy inventory, then exclude them from final denominator use because official run-period boundaries are not recovered.",
        "quantitative_result": {
            "local_selected_count_total": total_selected,
            "local_total_count": total_count,
            "diagnostic_candidate_rows": len(output_rows),
            "diagnostic_assigned_selected_count": sum(int(row["selected_count"]) for row in output_rows),
            "diagnostic_unassigned_selected_count": assignment_summary["diagnostic_unassigned_selected_count"],
            "official_run_boundary_mapping_recovered": False,
        },
        "failure_consequence": "period_lumi_mapping_blocked; absolute cross sections and final lineshape parameters remain blocked",
        "unmatched_included_events": 0,
        "excluded_unmapped_events": total_selected,
        "luminosity_derived_from_counts": False,
        "table21_used_for_mapping_or_correction": False,
        "human_gate_package_ready": False,
        "phase4c_authorized": False,
        "final_results_authorized": False,
        "rows": output_rows,
    }


def efficiency_row_status(option: dict[str, Any]) -> str:
    name = option.get("name")
    if name == "generated_before_to_reconstructed_selected_efficiency_candidate":
        return "generated_before_candidate_blocked_pending_semantics_and_scan_wide_applicability"
    if name == "archive_selection_retention_conditional_on_reconstructed_t":
        return "selected_denominator_only_blocked"
    if name == "paired_tgen_to_reconstructed_selected_efficiency_candidate":
        return "not_generated_before_denominator_blocked"
    return "not_full_generated_to_selected_efficiency_blocked"


def build_efficiency_payload(
    efficiency_inputs: dict[str, Any],
    generated_v6: dict[str, Any],
    now: str,
) -> dict[str, Any]:
    options = []
    generated_candidate = None
    for option in efficiency_inputs.get("efficiency_options", []):
        row = dict(option)
        row["status"] = efficiency_row_status(option)
        row["denominator_semantics_status"] = (
            "candidate_generated_before_semantics_not_final"
            if option.get("name") == "generated_before_to_reconstructed_selected_efficiency_candidate"
            else "not_generated_before_selection_denominator"
        )
        row["scan_wide_status"] = "blocked_single_energy_mc_only"
        options.append(row)
        if option.get("name") == "generated_before_to_reconstructed_selected_efficiency_candidate":
            generated_candidate = row

    if generated_candidate is None:
        generated_candidate = {}

    return {
        "created_utc": now,
        "scope_source": SCOPE_SOURCE,
        "blocker_id": "full_generated_to_selected_efficiency",
        "status": "generated_to_selected_efficiency_blocked",
        "passing_status_if_satisfied": "generated_to_selected_efficiency_passed",
        "provenance": PROVENANCE_MC,
        "source_keys": [
            "phase3_selection/outputs/hadronic_efficiency_inputs_corrected_scope.json",
            "phase4_inference/4b_partial/outputs/results/hadronic_lineshape_generated_before_semantics_v6.json",
        ],
        "validation_procedure": "Audit local MC tree counts and generated-before candidate denominator semantics without using archive counts, Table 21, or candidate cross-section residuals as calibration.",
        "quantitative_result": {
            "candidate_name": generated_candidate.get("name"),
            "candidate_efficiency": generated_candidate.get("efficiency"),
            "candidate_numerator": generated_candidate.get("numerator"),
            "candidate_denominator": generated_candidate.get("denominator"),
            "candidate_supports_near_peak_denominator": bool(generated_v6.get("candidate_supports_near_peak_denominator")),
            "candidate_supports_scan_wide_final_efficiency": bool(generated_v6.get("candidate_supports_scan_wide_final_efficiency")),
        },
        "failure_consequence": "generated_to_selected_efficiency_blocked; efficiency-corrected scan cross sections and final fit values remain blocked",
        "no_cross_section_back_substitution": True,
        "derive_efficiency_from_archive_fraction": False,
        "derive_efficiency_from_counts": False,
        "derive_efficiency_from_table21": False,
        "mc_energy_coverage": efficiency_inputs.get("mc_energy_coverage"),
        "scan_wide_applicability": "blocked_single_energy_mc_only",
        "human_gate_package_ready": False,
        "phase4c_authorized": False,
        "final_results_authorized": False,
        "efficiency_options": options,
        "per_file_tree_semantics": generated_v6.get("per_file_tree_semantics", []),
    }


def blocker_row(
    blocker_id: str,
    status: str,
    artifact: str,
    phase3_contribution: str,
    downstream_owner: str,
    source_keys: list[str],
    validation_procedure: str,
    quantitative_result: dict[str, Any],
    failure_consequence: str,
    v6_status: str | None,
) -> dict[str, Any]:
    return {
        "blocker_id": blocker_id,
        "status": status,
        "artifact": artifact,
        "phase3_contribution": phase3_contribution,
        "downstream_owner": downstream_owner,
        "source_keys": source_keys,
        "validation_procedure": validation_procedure,
        "quantitative_result": quantitative_result,
        "failure_consequence": failure_consequence,
        "v6_status": v6_status,
        "passes_human_gate": False,
        "phase4c_authorized": False,
    }


def build_handoff_payload(
    period_map: dict[str, Any],
    efficiency: dict[str, Any],
    now: str,
) -> dict[str, Any]:
    v6_status = v6_status_by_criterion()
    rows = [
        blocker_row(
            "exact_local_period_and_luminosity_denominator_mapping",
            period_map["status"],
            "phase3_selection/outputs/hadronic_period_luminosity_map.json",
            "Full archived selected-yield inventory and diagnostic same-year nearest published-row assignment; final denominator use remains excluded without official run-boundary mapping.",
            "Phase 3 plus external source recovery",
            period_map["source_keys"],
            period_map["validation_procedure"],
            period_map["quantitative_result"],
            period_map["failure_consequence"],
            v6_status.get("exact_local_period_and_luminosity_denominator_mapping"),
        ),
        blocker_row(
            "correction_background_applicability",
            "correction_background_applicability_blocked",
            "phase4_inference/input_recovery/outputs/hadronic_correction_background_applicability.json",
            "Phase 3 provides selected-yield provenance and no-Table-21-calibration guard only.",
            "Phase 4 input recovery",
            ["phase3_selection/outputs/hadronic_yields_corrected_scope.json"],
            "No Phase 3 activation of correction or background rows.",
            {"phase3_active_correction_rows": 0},
            "correction_background_applicability_blocked; corrected cross sections and final resonance parameters remain blocked",
            v6_status.get("correction_background_applicability"),
        ),
        blocker_row(
            "full_generated_to_selected_efficiency",
            efficiency["status"],
            "phase3_selection/outputs/hadronic_generated_to_selected_efficiency.json",
            "Local MC generated-before candidate denominator inventory and semantics audit.",
            "Phase 3 plus external semantic review",
            efficiency["source_keys"],
            efficiency["validation_procedure"],
            efficiency["quantitative_result"],
            efficiency["failure_consequence"],
            v6_status.get("full_generated_to_selected_efficiency"),
        ),
        blocker_row(
            "offpeak_acceptance_or_detector_mc",
            "offpeak_acceptance_blocked",
            "phase4_inference/input_recovery/outputs/offpeak_acceptance_model.json",
            "Phase 3 confirms local MC reconstructed energy coverage is peak-only.",
            "Phase 4 input recovery",
            ["phase3_selection/outputs/hadronic_efficiency_inputs_corrected_scope.json"],
            "Check local MC energy coverage before any off-peak extrapolation.",
            {"mc_energy_coverage": efficiency.get("mc_energy_coverage")},
            "offpeak_acceptance_blocked; off-peak corrected cross sections and scan-dependent final lineshape fits remain blocked",
            v6_status.get("offpeak_acceptance_or_detector_mc"),
        ),
        blocker_row(
            "full_fit_covariance",
            "fit_covariance_blocked",
            "phase4_inference/4a_expected/outputs/hadronic_fit_covariance.json",
            "Phase 3 provides count and candidate-efficiency inputs only, not a final covariance.",
            "Phase 4 expected inference",
            [
                "phase3_selection/outputs/hadronic_period_luminosity_map.json",
                "phase3_selection/outputs/hadronic_generated_to_selected_efficiency.json",
            ],
            "Phase 3 has no authority to assemble final statistical, luminosity, beam-energy, efficiency, background, correction, acceptance, and model covariance.",
            {"phase3_final_fit_covariance_components": 0},
            "fit_covariance_blocked; no final M_Z, Gamma_Z, sigma0_had, or human-gate package may quote the fit",
            v6_status.get("full_fit_covariance"),
        ),
        blocker_row(
            "isr_convoluted_fit_implementation",
            "isr_fit_contract_blocked",
            "phase4_inference/4a_expected/outputs/isr_convoluted_fit_contract.json",
            "No Phase 3 implementation ownership; Phase 3 only preserves non-final handoff status.",
            "Phase 4 expected inference",
            [SCOPE_SOURCE],
            "No ISR-convoluted fit is implemented or validated in Phase 3.",
            {"phase3_isr_fit_implementations": 0},
            "isr_fit_contract_blocked; resonance-parameter fits remain diagnostics only",
            v6_status.get("isr_convoluted_fit_implementation"),
        ),
    ]
    return {
        "created_utc": now,
        "scope_source": SCOPE_SOURCE,
        "status": "phase3_scope_reopen_hadronic_handoff_blocked_for_final_results",
        "human_gate_package_ready": False,
        "phase4c_authorized": False,
        "final_results_authorized": False,
        "luminosity_derived_from_counts": False,
        "table21_used_for_mapping_or_correction": False,
        "table21_used_for_calibration": False,
        "blockers": rows,
    }


def write_handoff_markdown(handoff: dict[str, Any], period_map: dict[str, Any], efficiency: dict[str, Any]) -> None:
    blocker_rows = [
        [
            row["blocker_id"],
            row["status"],
            row["downstream_owner"],
            row["phase3_contribution"],
        ]
        for row in handoff["blockers"]
    ]
    period_summary_rows = [
        [
            "local selected count",
            fmt(period_map["quantitative_result"]["local_selected_count_total"]),
        ],
        [
            "excluded from final denominator use",
            fmt(period_map["excluded_unmapped_events"]),
        ],
        [
            "diagnostic candidate rows",
            fmt(period_map["quantitative_result"]["diagnostic_candidate_rows"]),
        ],
        [
            "official run-boundary mapping recovered",
            period_map["quantitative_result"]["official_run_boundary_mapping_recovered"],
        ],
    ]
    efficiency_summary = efficiency["quantitative_result"]
    efficiency_rows = [
        ["candidate", efficiency_summary.get("candidate_name")],
        ["efficiency", fmt(efficiency_summary.get("candidate_efficiency"))],
        ["numerator", fmt(efficiency_summary.get("candidate_numerator"))],
        ["denominator", fmt(efficiency_summary.get("candidate_denominator"))],
        ["scan-wide final support", efficiency_summary.get("candidate_supports_scan_wide_final_efficiency")],
    ]
    lines = [
        "# Phase 3 Scope-Reopen Hadronic Blocker Handoff",
        "",
        "This artifact is additive and non-destructive. It does not overwrite prior Phase 3 selection artifacts and does not authorize the Phase 4b human gate, Phase 4c, full unblinding, final lineshape parameters, event-shape measurements, or alpha-s.",
        "",
        "Luminosity is not derived from selected counts. Table 21 is not used for period mapping, correction, calibration, or tuning. Local selected yields are inventory only until official run-boundary-to-luminosity-denominator mapping is recovered.",
        "",
        "## Blocker Summary",
        "",
        table(["Blocker", "Status", "Owner", "Phase 3 contribution"], blocker_rows),
        "",
        "## Period And Luminosity Mapping",
        "",
        f"Status: `{period_map['status']}`.",
        "",
        table(["Quantity", "Value"], period_summary_rows),
        "",
        "Every local selected event is excluded from final denominator use in this Phase 3 handoff because official run-boundary mapping is not recovered. The nearest-energy assignment is retained only as diagnostic inventory for downstream source recovery.",
        "",
        "## Generated-To-Selected Efficiency",
        "",
        f"Status: `{efficiency['status']}`.",
        "",
        table(["Quantity", "Value"], efficiency_rows),
        "",
        "The generated-before candidate is measured from local MC and remains blocked for final scan-wide use until denominator semantics and scan-wide applicability are reviewed.",
        "",
        "## Machine-Readable Outputs",
        "",
        "- `phase3_selection/outputs/hadronic_blocker_handoff_scope_reopen.json`",
        "- `phase3_selection/outputs/hadronic_period_luminosity_map.json`",
        "- `phase3_selection/outputs/hadronic_generated_to_selected_efficiency.json`",
        "",
    ]
    path = OUT / "HADRONIC_BLOCKER_HANDOFF_SCOPE_REOPEN_20260524T.md"
    path.write_text("\n".join(lines))
    log.info("Wrote %s", path)


def main() -> None:
    now = created_utc()
    yields = read_json(OUT / "hadronic_yields_corrected_scope.json")
    efficiency_inputs = read_json(OUT / "hadronic_efficiency_inputs_corrected_scope.json")
    period_v6 = read_json(P4B_RESULTS / "hadronic_lineshape_period_mapping_v6.json")
    generated_v6 = read_json(P4B_RESULTS / "hadronic_lineshape_generated_before_semantics_v6.json")
    period_map = build_period_map(yields, period_v6, input_table_by_row_id(), now)
    efficiency = build_efficiency_payload(efficiency_inputs, generated_v6, now)
    handoff = build_handoff_payload(period_map, efficiency, now)

    write_json(OUT / "hadronic_period_luminosity_map.json", period_map)
    write_json(OUT / "hadronic_generated_to_selected_efficiency.json", efficiency)
    write_json(OUT / "hadronic_blocker_handoff_scope_reopen.json", handoff)
    write_handoff_markdown(handoff, period_map, efficiency)


if __name__ == "__main__":
    main()
