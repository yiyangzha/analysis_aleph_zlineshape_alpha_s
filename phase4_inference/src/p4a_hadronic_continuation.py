from __future__ import annotations

import csv
import json
import logging
import math
from collections import defaultdict
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from rich.logging import RichHandler

from aleph_ep_99_104_inputs import ALEPH_EP_99_104_INPUTS

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    handlers=[RichHandler(rich_tracebacks=True)],
)
log = logging.getLogger(__name__)

HERE = Path(__file__).resolve().parent
PHASE4 = HERE.parent
ROOT = PHASE4.parent
PHASE3_OUT = ROOT / "phase3_selection" / "outputs"
OUT = PHASE4 / "4a_expected" / "outputs"
RESULTS = OUT / "results"
INPUT_RECOVERY = PHASE4 / "input_recovery" / "outputs"

PROVENANCE_ARCHIVED = "measured_from_archived_data"
PROVENANCE_MC = "measured_from_MC"
PROVENANCE_PUBLISHED = "published_external_input"
PROVENANCE_THEORY = "theory_input"


def created_utc() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat()


def read_json(path: Path) -> Any:
    return json.loads(path.read_text())


def clean_json(value: Any) -> Any:
    if isinstance(value, dict):
        return {str(k): clean_json(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [clean_json(item) for item in value]
    if isinstance(value, float):
        return None if not math.isfinite(value) else value
    return value


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(clean_json(payload), indent=2, sort_keys=True) + "\n")
    log.info("Wrote %s", path)


def write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    columns = [
        "year",
        "table4_name",
        "sqrt_s_gev",
        "luminosity_nb_inv",
        "luminosity_status",
        "archived_selected_yield",
        "archived_total_count",
        "local_energy_values_assigned",
        "max_assignment_residual_gev",
        "mc_efficiency_status",
        "published_hadronic_correction_candidate_status",
        "background_status",
        "acceptance_status",
        "cross_section_status",
        "fit_input_status",
        "blocking_reasons",
    ]
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow(
                {
                    "year": row["published_scan_point"]["year"],
                    "table4_name": row["published_scan_point"]["name"],
                    "sqrt_s_gev": row["published_scan_point"]["sqrt_s_gev"],
                    "luminosity_nb_inv": row["published_scan_point"]["luminosity_nb_inv"],
                    "luminosity_status": row["published_scan_point"]["luminosity_status"],
                    "archived_selected_yield": row["archived_data_assignment"]["selected_count"],
                    "archived_total_count": row["archived_data_assignment"]["total_count"],
                    "local_energy_values_assigned": row["archived_data_assignment"]["local_energy_values_assigned"],
                    "max_assignment_residual_gev": row["archived_data_assignment"]["max_assignment_residual_gev"],
                    "mc_efficiency_status": row["mc_efficiency"]["status"],
                    "published_hadronic_correction_candidate_status": row[
                        "published_aleph_hadronic_correction_candidates"
                    ]["status"],
                    "background_status": row["background"]["status"],
                    "acceptance_status": row["acceptance"]["status"],
                    "cross_section_status": row["cross_section"]["status"],
                    "fit_input_status": row["fit_input_status"],
                    "blocking_reasons": "; ".join(row["row_blocking_reasons"]),
                }
            )
    log.info("Wrote %s", path)


def table4_rows_by_year() -> dict[int, list[dict[str, Any]]]:
    rows: dict[int, list[dict[str, Any]]] = defaultdict(list)
    for item in ALEPH_EP_99_104_INPUTS["tables"]["table4_data_sample"]:
        rows[int(item["year"])].append(dict(item))
    return dict(rows)


def assign_local_yields_to_table4(
    hadronic_yields: dict[str, Any],
) -> dict[tuple[int, str], dict[str, Any]]:
    table4_by_year = table4_rows_by_year()
    assignments: dict[tuple[int, str], dict[str, Any]] = {}
    for year, paper_rows in table4_by_year.items():
        for paper_row in paper_rows:
            assignments[(year, str(paper_row["name"]))] = {
                "selected_count": 0,
                "total_count": 0,
                "unselected_count": 0,
                "local_energy_values": set(),
                "local_files": set(),
                "residuals": [],
            }

    for local_row in hadronic_yields["local_energy_rows"]:
        year = int(local_row["year"])
        paper_rows = table4_by_year.get(year, [])
        if not paper_rows:
            continue
        energy = float(local_row["local_energy_gev"])
        nearest = min(paper_rows, key=lambda item: abs(energy - float(item["sqrt_s_gev"])))
        key = (year, str(nearest["name"]))
        residual = abs(energy - float(nearest["sqrt_s_gev"]))
        assignment = assignments[key]
        assignment["selected_count"] += int(local_row["selected_count"])
        assignment["total_count"] += int(local_row["total_count"])
        assignment["unselected_count"] += int(local_row["unselected_count"])
        assignment["local_energy_values"].add(energy)
        assignment["local_files"].add(str(local_row["file"]))
        assignment["residuals"].append(residual)

    return assignments


def best_efficiency_candidate(efficiency_inputs: dict[str, Any]) -> dict[str, Any]:
    options = efficiency_inputs["efficiency_options"]
    preferred_name = "archive_selection_retention_conditional_on_reconstructed_t"
    for option in options:
        if option.get("name") == preferred_name:
            return option
    return options[0]


def published_hadronic_candidates() -> dict[str, Any]:
    tables = ALEPH_EP_99_104_INPUTS["tables"]
    table9 = tables["table9_hadronic_selection_correction_candidates"]
    text_candidates = tables["hadronic_selection_text_candidates"]
    offpeak = tables["hadronic_offpeak_acceptance_and_mc_evidence"]
    fit_contract = tables["hadronic_fit_model_contract"]
    return {
        "status": "published_candidates_not_activated_for_local_aftercut_selection",
        "provenance": PROVENANCE_PUBLISHED,
        "source": "ALEPH CERN-EP-99-104 Sections 6.2, 8.1-8.3, 13 and Table 9, transcribed in phase4_inference/src/aleph_ep_99_104_inputs.py",
        "source_recovery": "phase4_inference/input_recovery/outputs/hadronic_correction_candidates_ep_99_104.json",
        "candidate_efficiencies": {
            "charged_track_selection_efficiency_percent": table9["charged_track_selection"]["efficiency_percent"],
            "calorimeter_selection_efficiency_percent": table9["calorimeter_selection"]["efficiency_percent"],
            "source_location": "CERN-EP-99-104 Table 9, paper page 26",
        },
        "candidate_backgrounds": {
            "charged_track": table9["charged_track_selection"]["backgrounds"],
            "calorimeter": table9["calorimeter_selection"]["backgrounds"],
            "beam_gas": text_candidates["beam_gas_background"],
            "cosmic": text_candidates["cosmic_background"],
            "source_location": "CERN-EP-99-104 Sections 8.1-8.2 and Table 9, paper pages 24 and 26-28",
        },
        "candidate_systematics": {
            "charged_track": table9["charged_track_selection"]["systematic_uncertainties_percent"],
            "calorimeter": table9["calorimeter_selection"]["systematic_uncertainties_percent"],
            "combined": table9["combined"],
            "source_location": "CERN-EP-99-104 Section 8.3 and Table 9, paper pages 26 and 28-29",
        },
        "candidate_trigger": text_candidates["trigger_efficiency"],
        "offpeak_acceptance_evidence": offpeak,
        "fit_model_contract": fit_contract,
        "applicability_limitation": table9["applicability_limitation"],
    }


def row_blockers(
    paper_row: dict[str, Any],
    assignment: dict[str, Any],
    efficiency_inputs: dict[str, Any],
) -> list[str]:
    blockers = []
    if assignment["selected_count"] <= 0:
        blockers.append("no archived selected yield assigned to this published scan point")
    if paper_row.get("luminosity_status") != "measured":
        blockers.append(
            "published Table 4 luminosity row is indicative from selected hadrons, not an independent measured luminosity"
        )
    blockers.append("source-specific hadronic background fraction and uncertainty are not activated")
    blockers.append("full generated-to-selected hadronic efficiency is not available from local aftercut MC")
    blockers.append(str(efficiency_inputs["mc_energy_coverage"]) + "; off-peak acceptance is not validated")
    blockers.append("Table 2 and luminosity covariance are transcribed but not activated in a reviewed fit covariance")
    blockers.append("ISR-convoluted Breit-Wigner model is not yet implemented against non-circular corrected cross sections")
    return blockers


def build_input_rows(
    hadronic_yields: dict[str, Any],
    efficiency_inputs: dict[str, Any],
) -> list[dict[str, Any]]:
    assignments = assign_local_yields_to_table4(hadronic_yields)
    efficiency = best_efficiency_candidate(efficiency_inputs)
    published_candidates = published_hadronic_candidates()
    rows = []
    for paper_row in ALEPH_EP_99_104_INPUTS["tables"]["table4_data_sample"]:
        year = int(paper_row["year"])
        name = str(paper_row["name"])
        assignment = assignments[(year, name)]
        residuals = assignment["residuals"]
        blockers = row_blockers(paper_row, assignment, efficiency_inputs)
        rows.append(
            {
                "row_id": f"{year}:{name}",
                "published_scan_point": {
                    "year": year,
                    "name": name,
                    "sqrt_s_gev": paper_row["sqrt_s_gev"],
                    "luminosity_nb_inv": paper_row["luminosity_nb_inv"],
                    "stat_error_per_mil": paper_row["stat_error_per_mil"],
                    "luminosity_status": paper_row["luminosity_status"],
                    "provenance": PROVENANCE_PUBLISHED,
                    "source": "ALEPH CERN-EP-99-104 Table 4, transcribed in phase4_inference/src/aleph_ep_99_104_inputs.py",
                },
                "archived_data_assignment": {
                    "selected_count": assignment["selected_count"],
                    "total_count": assignment["total_count"],
                    "unselected_count": assignment["unselected_count"],
                    "local_energy_values_assigned": len(assignment["local_energy_values"]),
                    "local_files": sorted(assignment["local_files"]),
                    "max_assignment_residual_gev": max(residuals) if residuals else None,
                    "mean_assignment_residual_gev": sum(residuals) / len(residuals) if residuals else None,
                    "provenance": PROVENANCE_ARCHIVED,
                    "source": "phase3_selection/outputs/hadronic_yields_corrected_scope.json",
                    "assignment_method": "same-year nearest ALEPH Table 4 sqrt(s) to local archived-data Energy metadata",
                },
                "mc_efficiency": {
                    "candidate_name": efficiency["name"],
                    "value": efficiency["efficiency"],
                    "stat_uncertainty_binomial": efficiency["stat_uncertainty_binomial"],
                    "status": "candidate_only_not_full_generated_to_selected_efficiency",
                    "limitation": efficiency["limitation"],
                    "provenance": PROVENANCE_MC,
                    "source": "phase3_selection/outputs/hadronic_efficiency_inputs_corrected_scope.json",
                },
                "published_aleph_hadronic_correction_candidates": {
                    "status": published_candidates["status"],
                    "provenance": PROVENANCE_PUBLISHED,
                    "source": published_candidates["source"],
                    "source_recovery": published_candidates["source_recovery"],
                    "efficiency_candidates": published_candidates["candidate_efficiencies"],
                    "background_candidates": published_candidates["candidate_backgrounds"],
                    "systematic_candidates": published_candidates["candidate_systematics"],
                    "trigger_candidate": published_candidates["candidate_trigger"],
                    "offpeak_acceptance_evidence": {
                        "status": "source_evidence_only_not_local_correction",
                        "track_efficiency_decrease_offpeak_less_than_percent": published_candidates[
                            "offpeak_acceptance_evidence"
                        ]["track_selection_energy_dependence"]["efficiency_decrease_offpeak_less_than_percent"],
                        "source_location": published_candidates["offpeak_acceptance_evidence"][
                            "track_selection_energy_dependence"
                        ]["source_location"],
                    },
                    "fit_model_contract": {
                        "status": "future_model_contract_not_implemented",
                        "isr_convolution_source": published_candidates["fit_model_contract"]["isr_convolution"][
                            "source_location"
                        ],
                        "breit_wigner_source": published_candidates["fit_model_contract"]["breit_wigner_contract"][
                            "source_location"
                        ],
                        "fit_covariance_source": published_candidates["fit_model_contract"]["fit_covariance_contract"][
                            "source_location"
                        ],
                    },
                    "applicability_limitation": published_candidates["applicability_limitation"],
                },
                "background": {
                    "status": "published_candidates_available_not_activated",
                    "provenance": PROVENANCE_PUBLISHED,
                    "candidate_source": "ALEPH CERN-EP-99-104 Section 8 and Table 9",
                    "required_input": "reviewed applicability of published candidates or local control-derived hadronic background fractions with uncertainties by scan point or validated grouping",
                },
                "acceptance": {
                    "status": "published_offpeak_evidence_available_not_local_correction",
                    "provenance": PROVENANCE_PUBLISHED,
                    "candidate_source": "ALEPH CERN-EP-99-104 Sections 6.2 and 8.1",
                    "required_input": "off-peak detector MC accessible to this analysis or measured/cited acceptance-versus-energy correction matched to the local compact aftercut schema",
                },
                "theory_model": {
                    "status": "published_fit_contract_available_not_implemented",
                    "provenance": PROVENANCE_THEORY,
                    "candidate_source": "ALEPH CERN-EP-99-104 Section 13",
                    "required_input": "ISR-convoluted Breit-Wigner and electroweak/QED correction convention with citations",
                },
                "cross_section": {
                    "status": "not_quoted",
                    "value_nb": None,
                    "reason": "non-circular background, full efficiency/acceptance, and covariance inputs are incomplete",
                },
                "fit_input_status": "blocked_for_final_fit",
                "row_blocking_reasons": blockers,
            }
        )
    return rows


def hadronic_lineshape_status(rows: list[dict[str, Any]], source_recovery: dict[str, Any]) -> dict[str, Any]:
    assigned_rows = [row for row in rows if row["archived_data_assignment"]["selected_count"] > 0]
    measured_lumi_rows = [
        row
        for row in rows
        if row["published_scan_point"]["luminosity_status"] == "measured"
    ]
    requirements = [
        {
            "item": "published luminosity",
            "status": "partial",
            "evidence": "ALEPH Table 4 rows are transcribed; rows marked indicative_from_selected_hadrons are not independent luminosity inputs.",
        },
        {
            "item": "published beam energy",
            "status": "partial",
            "evidence": "ALEPH Table 4 energies are transcribed; Table 2 covariance is not activated numerically.",
        },
        {
            "item": "archived selected hadronic yields",
            "status": "active",
            "evidence": "Phase 3 corrected-scope selected yields are assigned to Table 4 rows by same-year nearest energy.",
        },
        {
            "item": "hadronic backgrounds",
            "status": "partial_candidate_not_activated",
            "evidence": "ALEPH Section 8 and Table 9 provide published background candidates, but local aftercut applicability and covariance are not reviewed.",
        },
        {
            "item": "hadronic efficiency and acceptance",
            "status": "partial",
            "evidence": "local MC provides candidate aftercut-retention efficiency only; ALEPH Table 9 and Section 8.1 provide published selection-efficiency and off-peak acceptance evidence, but neither is activated as a local compact-aftercut correction.",
        },
        {
            "item": "off-peak detector modelling",
            "status": "partial_candidate_not_activated",
            "evidence": "ALEPH Section 6.2 documents full detector-simulation samples at peak and off-peak, but accessible local detector MC remains single-energy near-peak MC and no matched off-peak local correction is activated.",
        },
        {
            "item": "ISR-convoluted fit model",
            "status": "contract_recovered_not_implemented",
            "evidence": "ALEPH Section 13 gives the ISR-convoluted Breit-Wigner and fit-covariance contract; implementation remains blocked until non-circular corrected cross-section inputs exist.",
        },
        {
            "item": "full fit covariance",
            "status": "blocked",
            "evidence": "beam-energy, luminosity, background, efficiency, and statistical covariance are not activated in one reviewed fit covariance.",
        },
    ]
    return {
        "created_utc": created_utc(),
        "branch": "hadronic_lineshape",
        "status": "active_preparation_fit_not_quoted",
        "phase4a_continuation_status": "active",
        "phase4b_status": "requires_reviewed_non_circular_inputs_before_human_gate",
        "phase4c_hadronic_status": "not_authorized_until_phase4b_hadronic_gate",
        "fit_quoted": False,
        "physics_results": {"M_Z": None, "Gamma_Z": None, "sigma0_had": None},
        "anti_tautology_guard": "No luminosity is derived from local event counts and no local absolute cross-section or lineshape fit is quoted.",
        "input_table": {
            "json": "phase4_inference/4a_expected/outputs/hadronic_lineshape_input_table.json",
            "csv": "phase4_inference/4a_expected/outputs/hadronic_lineshape_input_table.csv",
            "rows": len(rows),
            "rows_with_archived_data_assignment": len(assigned_rows),
            "rows_with_measured_published_luminosity": len(measured_lumi_rows),
        },
        "active_inputs": [
            {"name": "archived selected hadronic yields", "provenance": PROVENANCE_ARCHIVED},
            {"name": "local MC hadronic efficiency candidate", "provenance": PROVENANCE_MC},
            {"name": "ALEPH Table 4 energies and luminosities", "provenance": PROVENANCE_PUBLISHED},
            {"name": "ALEPH published hadronic correction candidates", "provenance": PROVENANCE_PUBLISHED},
        ],
        "published_hadronic_correction_candidates": published_hadronic_candidates(),
        "requirements": requirements,
        "inactive_required_inputs": [
            "reviewed local applicability of source-specific hadronic background fractions and uncertainties",
            "full generated-to-selected hadronic efficiency or reviewed acceptance of published ALEPH correction candidates for the local compact aftercut archive",
            "off-peak acceptance-versus-energy correction or off-peak detector MC matched to the local compact aftercut archive",
            "active beam-energy, luminosity, correction, and statistical covariance",
            "ISR-convoluted Breit-Wigner implementation using the recovered cited correction convention",
        ],
        "aleph_source_recovery": source_recovery,
    }


def d19_thrust_status(d19: dict[str, Any]) -> dict[str, Any]:
    return {
        "created_utc": created_utc(),
        "branch": "d19_thrust",
        "status": d19["d19_status"],
        "source": "phase3_selection/outputs/phase3_regression_d19_status_from_4a.json",
        "blocks": [
            "thrust_alpha_s",
            "observed_thrust_result",
            "D19-based Phase 4b approval",
            "Phase 4c thrust result",
        ],
        "does_not_block": [
            "hadronic archived-data selected-yield preparation",
            "hadronic lineshape input-table construction",
            "published-input-derived external/reference R_l or N_nu context",
        ],
        "phase4b_thrust_human_gate_status": "blocked_by_phase3_d19_downscope",
        "phase4c_thrust_status": "blocked_by_phase3_d19_downscope",
        "no_tuning_guard": d19["no_tuning_guard"],
        "nominal_peak_status": {
            "chi2_ndf": d19["nominal_peak_status"]["chi2_ndf"],
            "p_value": d19["nominal_peak_status"]["p_value"],
            "status": d19["nominal_peak_status"]["status"],
        },
        "nominal_1994_near_peak_status": {
            "chi2_ndf": d19["nominal_1994_near_peak_status"]["chi2_ndf"],
            "p_value": d19["nominal_1994_near_peak_status"]["p_value"],
            "status": d19["nominal_1994_near_peak_status"]["status"],
        },
    }


def phase4c_hadronic_status() -> dict[str, Any]:
    return {
        "created_utc": created_utc(),
        "branch": "hadronic_lineshape",
        "phase4c_hadronic_status": "not_authorized_until_phase4b_hadronic_gate",
        "status_reason": "Hadronic lineshape continuation is active, but no Phase 4b hadronic human-gate approval exists and non-circular fit inputs remain incomplete.",
        "blocked_by_d19_thrust_status": False,
        "full_data_result_quoted": False,
    }


def phase4c_thrust_status(d19: dict[str, Any]) -> dict[str, Any]:
    return {
        "created_utc": created_utc(),
        "branch": "d19_thrust",
        "phase4c_thrust_status": "blocked_by_phase3_d19_downscope",
        "d19_status": d19["d19_status"],
        "blocked_by_d19_thrust_status": True,
        "full_data_result_quoted": False,
    }


def corrected_scope_branch_status(
    hadronic_status: dict[str, Any],
    thrust_status: dict[str, Any],
    phase4c_hadronic: dict[str, Any],
    phase4c_thrust: dict[str, Any],
) -> dict[str, Any]:
    return {
        "created_utc": created_utc(),
        "scope_correction": "D19 downscope blocks only thrust/D19 downstream use, not hadronic lineshape continuation.",
        "independent_four_channel_status": "blocked_for_current_aftercut_archive",
        "local_leptonic_and_R_l_status": {
            "local_e_mu_tau_channels": "blocked",
            "local_R_l": "blocked",
            "local_Gamma_l": "blocked",
            "local_N_nu": "blocked",
            "local_R_l_alpha_s": "blocked",
        },
        "published_input_derived_quantities": {
            "R_l": "external_reference_only",
            "N_nu": "external_reference_only_when_inputs_and_covariance_are_cited",
            "alpha_s_from_R_l": "external_reference_only_not_local_measurement",
        },
        "hadronic_lineshape_status": hadronic_status,
        "d19_thrust_status": thrust_status,
        "phase4c_hadronic_status": phase4c_hadronic,
        "phase4c_thrust_status": phase4c_thrust,
    }


def input_table_payload(rows: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "created_utc": created_utc(),
        "description": "Hadronic lineshape input table for corrected-scope continuation. Rows are preparation inputs only; no cross-section or fit result is quoted.",
        "provenance_classes": [
            PROVENANCE_ARCHIVED,
            PROVENANCE_MC,
            PROVENANCE_PUBLISHED,
            PROVENANCE_THEORY,
        ],
        "anti_tautology_guard": "Published luminosities are read from ALEPH Table 4 and are never back-calculated from selected archived counts.",
        "rows": rows,
    }


def main() -> None:
    hadronic_yields = read_json(PHASE3_OUT / "hadronic_yields_corrected_scope.json")
    efficiency_inputs = read_json(PHASE3_OUT / "hadronic_efficiency_inputs_corrected_scope.json")
    d19 = read_json(PHASE3_OUT / "phase3_regression_d19_status_from_4a.json")
    source_recovery = read_json(INPUT_RECOVERY / "source_recovery.json")

    write_json(OUT / "aleph_ep_99_104_inputs.json", ALEPH_EP_99_104_INPUTS)
    rows = build_input_rows(hadronic_yields, efficiency_inputs)
    h_status = hadronic_lineshape_status(rows, source_recovery)
    t_status = d19_thrust_status(d19)
    p4c_had = phase4c_hadronic_status()
    p4c_thr = phase4c_thrust_status(d19)
    branch_status = corrected_scope_branch_status(h_status, t_status, p4c_had, p4c_thr)

    write_json(OUT / "hadronic_lineshape_input_table.json", input_table_payload(rows))
    write_csv(OUT / "hadronic_lineshape_input_table.csv", rows)
    write_json(RESULTS / "hadronic_lineshape_status.json", h_status)
    write_json(RESULTS / "d19_thrust_status.json", t_status)
    write_json(RESULTS / "phase4c_hadronic_status.json", p4c_had)
    write_json(RESULTS / "phase4c_thrust_status.json", p4c_thr)
    write_json(RESULTS / "corrected_scope_branch_status.json", branch_status)


if __name__ == "__main__":
    main()
