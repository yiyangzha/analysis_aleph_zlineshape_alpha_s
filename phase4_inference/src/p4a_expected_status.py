from __future__ import annotations

import json
import logging
import math
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import numpy as np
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
OUT = PHASE4 / "4a_expected" / "outputs"
RESULTS = OUT / "results"
PHASE3_OUT = ROOT / "phase3_selection" / "outputs"


def created_utc() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat()


def clean_json(value: Any) -> Any:
    if isinstance(value, dict):
        return {str(k): clean_json(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [clean_json(v) for v in value]
    if isinstance(value, np.ndarray):
        return clean_json(value.tolist())
    if isinstance(value, np.integer):
        return int(value)
    if isinstance(value, np.floating):
        number = float(value)
        return None if not math.isfinite(number) else number
    if isinstance(value, np.bool_):
        return bool(value)
    if isinstance(value, float):
        return None if not math.isfinite(value) else value
    return value


def write_json(path: Path, payload: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(clean_json(payload), indent=2, sort_keys=True) + "\n")
    log.info("Wrote %s", path)


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text())


def table4_rows_by_year() -> dict[int, list[dict[str, Any]]]:
    by_year: dict[int, list[dict[str, Any]]] = {}
    for row in ALEPH_EP_99_104_INPUTS["tables"]["table4_data_sample"]:
        by_year.setdefault(int(row["year"]), []).append(row)
    return by_year


def build_aleph_mapping(hadronic_yields: dict[str, Any]) -> dict[str, Any]:
    by_year = table4_rows_by_year()
    file_rows: dict[str, list[dict[str, Any]]] = {}
    for row in hadronic_yields["local_energy_rows"]:
        file_rows.setdefault(row["file"], []).append(row)

    mappings = []
    for file_name, rows in sorted(file_rows.items()):
        year = int(rows[0]["year"])
        paper_rows = by_year.get(year, [])
        assigned_counts = {str(row["name"]): 0 for row in paper_rows}
        residuals = []
        total = 0
        for local_row in rows:
            if not paper_rows:
                continue
            energy = float(local_row["local_energy_gev"])
            count = int(local_row["total_count"])
            nearest = min(paper_rows, key=lambda item: abs(energy - float(item["sqrt_s_gev"])))
            residual = abs(energy - float(nearest["sqrt_s_gev"]))
            assigned_counts[str(nearest["name"])] += count
            residuals.extend([residual] * min(count, 2000))
            total += count
        mappings.append(
            {
                "file": file_name,
                "year": year,
                "local_energy_min_gev": min(float(row["local_energy_gev"]) for row in rows),
                "local_energy_max_gev": max(float(row["local_energy_gev"]) for row in rows),
                "local_unique_energy_values": len(rows),
                "local_entries_with_energy": total,
                "nearest_table4_assignment_event_counts": assigned_counts,
                "entries_assigned_to_nearest_table4_point": sum(assigned_counts.values()),
                "assigned_fraction": sum(assigned_counts.values()) / total if total else None,
                "residual_p95_gev": float(np.percentile(residuals, 95)) if residuals else None,
                "max_residual_gev": float(max(residuals)) if residuals else None,
            }
        )

    return {
        "source": "ALEPH CERN-EP-99-104 Table 4 mapped to local Phase 3 Energy metadata by year and nearest centre-of-mass energy.",
        "no_luminosity_fit_or_event_count_luminosity_derivation": True,
        "file_mappings": mappings,
        "conclusion": "Published ALEPH luminosity and beam-energy inputs are recovered and nearest-assigned for preparation only; exact period labels, covariance activation, background inputs, and off-peak detector corrections remain required before a fit.",
    }


def derive_published_cross_section_ratios() -> list[dict[str, Any]]:
    rows = []
    for row in ALEPH_EP_99_104_INPUTS["tables"]["table21_cross_sections_local_years"]["rows"]:
        lepton_sigmas = [float(row["sigma_ee_nb"]), float(row["sigma_mumu_nb"]), float(row["sigma_tautau_nb"])]
        mean_lepton = float(np.mean(lepton_sigmas))
        rows.append(
            {
                "year": row["year"],
                "sqrt_s_gev": row["sqrt_s_gev"],
                "source": "ALEPH CERN-EP-99-104 Table 21",
                "provenance": "published_external_input",
                "independence_classification_D21": "external_published_reference_derived_from_published_cross_sections_not_local_measurement",
                "sigma_had_nb": row["sigma_had_nb"],
                "mean_sigma_lepton_nb": mean_lepton,
                "R_l_row_ratio_sigma_had_over_mean_leptonic_sigma": float(float(row["sigma_had_nb"]) / mean_lepton),
                "uncertainty_status": "not propagated here because full published covariance is not activated",
                "ratio_only_due_luminosity": row["ratio_only_due_luminosity"],
            }
        )
    return rows


def commitment_status_entries() -> dict[str, Any]:
    return {
        "D1": {
            "status_label": "resolved_guard_no_count_derived_luminosity",
            "resolution_class": "resolved",
            "evidence_path": "phase4_inference/4a_expected/outputs/results/input_provenance.json",
            "summary": "Published luminosity inputs are preparation-only; no luminosity is derived from local event counts.",
        },
        "D2": {
            "status_label": "local_independent_N_nu_blocked_published_reference_only",
            "resolution_class": "blocked",
            "evidence_path": "phase4_inference/4a_expected/outputs/results/published_reference_quantities.json",
            "summary": "Independent invisible-width extraction is blocked by missing local lepton-channel inputs.",
        },
        "D3": {
            "status_label": "R_l_alpha_s_blocked_thrust_alpha_s_downscoped",
            "resolution_class": "downscoped",
            "evidence_path": "phase3_selection/outputs/phase3_regression_d19_status_from_4a.json",
            "summary": "The local R_l path remains blocked; the current local D19 thrust alpha_s path is unsupported/downscoped by the reviewed Phase 3 regression.",
        },
        "D4": {
            "status_label": "validation_targets_loaded_as_references",
            "resolution_class": "resolved",
            "evidence_path": "phase4_inference/4a_expected/outputs/references.bib",
            "summary": "ALEPH, LEP EWWG, and event-shape method references are cited for context and targets where applicable.",
        },
        "D5": {
            "status_label": "four_channel_path_not_used_on_aftercut_files",
            "resolution_class": "resolved",
            "evidence_path": "phase4_inference/4a_expected/outputs/results/published_reference_quantities.json",
            "summary": "Phase 4a preserves the blocked e, mu, and tau branch evidence and does not train or quote four-channel yields.",
        },
        "D6": {
            "status_label": "four_channel_mva_infeasible_without_labels",
            "resolution_class": "not_applicable",
            "evidence_path": "phase3_selection/outputs/blocked_lepton_evidence_corrected_scope.json",
            "summary": "No validated channel labels are available, so Phase 4a does not use an MVA classifier.",
        },
        "D7": {
            "status_label": "local_R_l_blocked_external_R_l_labelled",
            "resolution_class": "blocked",
            "evidence_path": "phase4_inference/4a_expected/outputs/results/published_reference_quantities.json",
            "summary": "R_l rows are external published-reference quantities and not local archived-data measurements.",
        },
        "D8": {
            "status_label": "lineshape_fit_blocked_preparation_active",
            "resolution_class": "blocked",
            "evidence_path": "phase4_inference/4a_expected/outputs/results/hadronic_lineshape_status.json",
            "summary": "The hadronic lineshape branch lacks exact period mapping, backgrounds, off-peak acceptance, ISR fit model, and active covariance.",
        },
        "D9": {
            "status_label": "direct_missing_energy_N_nu_not_used",
            "resolution_class": "resolved",
            "evidence_path": "phase4_inference/4a_expected/outputs/results/published_reference_quantities.json",
            "summary": "No direct missing-energy N_nu path is attempted.",
        },
        "D10": {
            "status_label": "thrust_alpha_s_downscoped_d19_unsupported",
            "resolution_class": "downscoped",
            "evidence_path": "phase3_selection/outputs/phase3_regression_d19_status_from_4a.json",
            "summary": "The Phase 4a MC-only thrust correction is retained as audit history only; it cannot support thrust alpha_s, Phase 4b human-gate approval, or Phase 4c under the current D19 status.",
        },
        "D11": {
            "status_label": "no_arbitrary_systematic_variations_audit_only_for_thrust",
            "resolution_class": "resolved_guard",
            "evidence_path": "phase4_inference/4a_expected/outputs/results/thrust_systematics.json",
            "summary": "The no-arbitrary-variation guard remains satisfied for the archived Phase 4a thrust audit, but the thrust path is superseded for downstream use by the D19 downscope.",
        },
        "D12": {
            "status_label": "electron_channel_nominal_R_l_not_used",
            "resolution_class": "not_applicable",
            "evidence_path": "phase3_selection/outputs/blocked_lepton_evidence_corrected_scope.json",
            "summary": "The independent lepton-channel branch is blocked, so no electron-channel R_l average is formed.",
        },
        "D13": {
            "status_label": "archived_MC_response_audit_superseded_by_d19_downscope",
            "resolution_class": "downscoped",
            "evidence_path": "phase3_selection/outputs/phase3_regression_d19_status_from_4a.json",
            "summary": "Archived MC response products remain audit history only because selected detector-level thrust support failed the reviewed Phase 3 D19 gates.",
        },
        "D14": {
            "status_label": "machine_readable_inputs_partial_fit_covariance_not_active",
            "resolution_class": "blocked",
            "evidence_path": "phase4_inference/4a_expected/outputs/aleph_ep_99_104_inputs.json",
            "summary": "ALEPH inputs are machine-readable, but the reviewed active fit covariance is not complete.",
        },
        "D15": {
            "status_label": "corrected_scope_thrust_branch_superseded_by_d19_downscope",
            "resolution_class": "downscoped",
            "evidence_path": "phase3_selection/outputs/phase3_regression_d19_status_from_4a.json",
            "summary": "The blocked four-channel status is preserved; the prior active thrust branch is superseded and must be rebuilt through a separate scope-change review before downstream use.",
        },
        "D16": {
            "status_label": "input_provenance_table_written",
            "resolution_class": "resolved",
            "evidence_path": "phase4_inference/4a_expected/outputs/results/input_provenance.json",
            "summary": "Every active input class carries a provenance label.",
        },
        "D17": {
            "status_label": "unfolding_conventions_guard_retained_thrust_audit_superseded",
            "resolution_class": "downscoped",
            "evidence_path": "phase3_selection/outputs/phase3_regression_d19_status_from_4a.json",
            "summary": "Unfolding conventions remain binding for any future thrust scope; the current Phase 4a thrust validation products are audit-only after the D19 downscope.",
        },
        "D18": {
            "status_label": "published_R_l_N_nu_context_external_only",
            "resolution_class": "resolved",
            "evidence_path": "phase4_inference/4a_expected/outputs/results/published_reference_quantities.json",
            "summary": "Published-input-derived R_l context is labelled external and local independent N_nu is not computed.",
        },
        "D19": {
            "status_label": "unsupported_downscope_required",
            "resolution_class": "downscoped",
            "evidence_path": "phase3_selection/outputs/phase3_regression_d19_status_from_4a.json",
            "summary": "Nominal peak and 1994_near_peak detector-level thrust fail the reviewed Phase 3 D19 gates; prior Phase 4a thrust support claims are superseded for alpha_s, human-gate, and Phase 4c use.",
        },
        "D20": {
            "status_label": "method_parity_audit_only_d19_unsupported",
            "resolution_class": "downscoped",
            "evidence_path": "phase3_selection/outputs/phase3_regression_d19_status_from_4a.json",
            "summary": "The bin-by-bin and NNLS method-parity products remain audit history only because current D19 thrust support is unsupported/downscoped.",
        },
        "D21": {
            "status_label": "published_input_anti_tautology_classification_present",
            "resolution_class": "resolved",
            "evidence_path": "phase4_inference/4a_expected/outputs/results/published_reference_quantities.json",
            "summary": "Published R_l rows carry D21 external-reference classification and are not interpreted as local validation.",
        },
    }


def downstream_d19_downscope_status() -> dict[str, Any]:
    return {
        "d19_status": "unsupported_downscope_required",
        "d19_status_source": "phase3_selection/outputs/phase3_regression_d19_status_from_4a.json",
        "phase4_status": "d19_thrust_blocked_hadronic_lineshape_active",
        "phase4b_human_gate_status": "blocked_by_phase3_d19_downscope",
        "phase4c_hadronic_status": "not_authorized_until_phase4b_hadronic_gate",
        "phase4c_thrust_status": "blocked_by_phase3_d19_downscope",
        "superseded_for": [
            "thrust_alpha_s",
            "observed_thrust_result",
            "D19-based phase4b_human_gate",
            "phase4c_thrust",
        ],
        "not_superseded_for": [
            "hadronic selected-yield preparation",
            "hadronic lineshape input preparation",
            "published-input-derived external/reference quantities",
        ],
        "nominal_peak_chi2_ndf": 23.23012479024515,
        "nominal_peak_p_value": 4.1419635703757814e-40,
        "nominal_1994_near_peak_chi2_ndf": 22.45166577685869,
        "nominal_1994_near_peak_p_value": 1.2225575164546584e-38,
    }


def thrust_reference_recovery_record() -> dict[str, Any]:
    return {
        "created_utc": created_utc(),
        "status": "published_binned_values_not_recovered_in_this_environment",
        "required_comparison": "Numerical published/reference thrust overlay with chi2, if recoverable.",
        "sources_searched": [
            {
                "source": "Rivet LEP plots index",
                "url": "https://ippp.dur.ac.uk/~dreichelt/lep/",
                "search_or_path": "ALEPH_2004_S5765862 entry, HepData link, analysis reference link",
                "outcome": "Confirmed ALEPH 2004 event-shape HEPData/Rivet record exists and states the 91.2 GeV data were reprocessed and corrected to include neutrinos.",
            },
            {
                "source": "HEPData legacy record",
                "url": "https://hepdata.cedar.ac.uk/view/irn5765862",
                "search_or_path": "Link target from Rivet LEP plots index",
                "outcome": "Fetch failed in this environment with a certificate hostname mismatch for hepdata.cedar.ac.uk.",
            },
            {
                "source": "HEPData public search",
                "url": "https://www.hepdata.net/search/",
                "search_or_path": "Queries: ALEPH thrust 91.2 GeV, ALEPH_2004_S5765862 thrust, 1-T event shapes",
                "outcome": "Search snippets showed relevant ALEPH event-shape records, but no machine-readable table was recovered through the available tool path.",
            },
            {
                "source": "arXiv and public web search",
                "url": "https://arxiv.org/",
                "search_or_path": "Queries: HEPData ALEPH thrust distribution 91.2 GeV 1-T; Rivet ALEPH 2004 thrust 91.2 GeV HEPData",
                "outcome": "Recovered references and metadata, not a usable binned table with covariance or bin uncertainties.",
            },
        ],
        "failure_mode": "The session can verify that relevant published ALEPH event-shape data exist, but it did not recover a machine-readable binned thrust table with uncertainties suitable for a chi2 overlay.",
        "same_mc_truth_not_independent": "The current Phase 4a corrected MC pseudo-data are compared to validation-half MC truth from the same local MC production. That is a closure test of the correction chain, not an independent published physics comparison.",
        "phase4a_resolution": "Documented failed recovery attempt accepted as the Phase 4a fallback; a published thrust overlay remains a carry-forward requirement before a final thrust alpha_s or observed-data result.",
    }


def main() -> None:
    RESULTS.mkdir(parents=True, exist_ok=True)
    hadronic_yields = read_json(PHASE3_OUT / "hadronic_yields_corrected_scope.json")
    efficiency_inputs = read_json(PHASE3_OUT / "hadronic_efficiency_inputs_corrected_scope.json")
    comparison = read_json(PHASE3_OUT / "phase3_comparison_corrected_scope.json")
    blocked_leptons = read_json(PHASE3_OUT / "blocked_lepton_evidence_corrected_scope.json")
    aleph_mapping = build_aleph_mapping(hadronic_yields)

    source_recovery = {
        "status": "published_pdf_inputs_transcribed_mapping_partial",
        "source_tables": {
            "table2_energy_covariance": "transcribed_not_numerically_activated",
            "table4_energies_luminosities": "transcribed_and_mapping_tested",
            "table5_luminosity_systematics": "transcribed",
            "table6_correlated_luminosity_systematics": "transcribed",
            "table7_luminosity_correlation_coefficients": "transcribed",
            "table21_cross_sections_local_years": "transcribed_for_external_reference_context_only",
        },
        "remaining_limitations": [
            "local files are merged and do not carry exact paper period labels",
            "published hadronic background fractions with uncertainties are not activated",
            "off-peak detector-level MC or a cited acceptance-versus-energy correction is absent",
            "energy and luminosity covariance tables are not converted into a reviewed numerical fit covariance",
            "leptonic local inputs remain blocked",
        ],
    }

    lineshape_requirements = [
        ("published luminosity", "partial", "ALEPH Table 4 transcribed; exact local period assignment still preparation-only"),
        ("published beam energy", "partial", "ALEPH Tables 2 and 4 transcribed; covariance convention unresolved"),
        ("luminosity covariance", "partial", "ALEPH Tables 5-7 transcribed; active covariance not yet built"),
        ("exact local period mapping", "blocked", "local files are merged and lack paper period labels"),
        ("hadronic backgrounds", "blocked", "no source-specific published/control uncertainties activated"),
        ("hadronic efficiency and acceptance", "partial", "near-peak local MC conditional efficiency exists; off-peak acceptance absent"),
        ("off-peak detector modelling", "blocked", comparison["efficiency_acceptance_options"][0]["limitation"]),
        ("ISR-convoluted fit model", "blocked", "not implemented until non-circular corrected cross-section inputs exist"),
        ("full fit covariance", "blocked", "Ref. 41 or equivalent covariance package not recovered and activated"),
    ]
    lineshape_status = {
        "created_utc": created_utc(),
        "scope": "hadronic lineshape preparation/readiness only",
        "fit_quoted": False,
        "physics_results": {"M_Z": None, "Gamma_Z": None, "sigma0_had": None},
        "anti_tautology_guard": "No luminosity is derived from local event counts and no local absolute cross-section is quoted.",
        "requirements": [
            {"item": item, "status": status, "evidence": evidence}
            for item, status, evidence in lineshape_requirements
        ],
        "aleph_source_recovery": source_recovery,
        "aleph_mapping": aleph_mapping,
        "phase3_hadronic_yield_summary": {
            "totals": hadronic_yields["totals"],
            "scan_groups": hadronic_yields["local_scan_group_rows"],
            "provenance": hadronic_yields["provenance"],
        },
        "phase3_efficiency_options": efficiency_inputs["efficiency_options"],
    }

    published_reference = {
        "created_utc": created_utc(),
        "scope": "published-input-derived reference quantities only; not local Phase 4a expected results",
        "R_l": {
            "status": "external_reference_rows_available_from_ALEPH_Table_21",
            "rows": derive_published_cross_section_ratios(),
            "local_independent_measurement": False,
        },
        "N_nu": {
            "status": "not_computed_in_phase4a",
            "reason": "invisible-width inputs and their covariance are not activated; local leptonic widths are blocked",
            "local_independent_measurement": False,
        },
        "R_l_based_alpha_s": {
            "status": "blocked",
            "reason": "local R_l is blocked; published R_l references may not be relabelled as local alpha_s measurements",
        },
        "blocked_local_branch_evidence": blocked_leptons,
    }

    provenance = {
        "created_utc": created_utc(),
        "inputs": [
            {"name": "hadronic selected yields", "path": str(PHASE3_OUT / "hadronic_yields_corrected_scope.json"), "provenance": "measured_from_archived_data"},
            {"name": "hadronic efficiency candidates", "path": str(PHASE3_OUT / "hadronic_efficiency_inputs_corrected_scope.json"), "provenance": "measured_from_MC"},
            {"name": "thrust response and correction", "path": str(RESULTS / "thrust_expected_result.json"), "provenance": "measured_from_MC"},
            {"name": "ALEPH luminosity and beam-energy tables", "path": str(OUT / "aleph_ep_99_104_inputs.json"), "provenance": "published_external_input"},
            {"name": "published cross-section ratio references", "path": str(RESULTS / "published_reference_quantities.json"), "provenance": "published_external_input_derived_reference"},
        ],
    }

    commitment_status = {
        "created_utc": created_utc(),
        "downstream_d19_downscope": downstream_d19_downscope_status(),
        **commitment_status_entries(),
    }

    write_json(OUT / "aleph_ep_99_104_inputs.json", ALEPH_EP_99_104_INPUTS)
    write_json(OUT / "aleph_ep_99_104_mapping.json", aleph_mapping)
    write_json(RESULTS / "hadronic_lineshape_status.json", lineshape_status)
    write_json(RESULTS / "published_reference_quantities.json", published_reference)
    write_json(RESULTS / "input_provenance.json", provenance)
    write_json(RESULTS / "commitment_status_phase4a.json", commitment_status)
    write_json(RESULTS / "published_thrust_reference_recovery.json", thrust_reference_recovery_record())


if __name__ == "__main__":
    main()
