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
        "D1": "resolved_guard_no_count_derived_luminosity",
        "D2": "downscoped_independent_N_nu_blocked_published_reference_only",
        "D3": "downscoped_R_l_alpha_s_blocked_thrust_alpha_s_readiness_only",
        "D8": "downscoped_lineshape_fit_blocked_preparation_active",
        "D10": "addressed_thrust_correction_expected_result_produced_alpha_s_not_quoted",
        "D13": "partially_resolved_thrust_MC_correction_active_lineshape_acceptance_partial",
        "D14": "downscoped_machine_readable_inputs_partial_fit_covariance_not_active",
        "D16": "resolved_input_provenance_table_written",
        "D17": "partially_resolved_thrust_correction_validation_written_alpha_s_blocked",
        "D18": "resolved_published_reference_quantities_labelled_external",
        "D20": "resolved_bin_by_bin_primary_and_NNLS_alternative_cross_check_written",
    }

    write_json(OUT / "aleph_ep_99_104_inputs.json", ALEPH_EP_99_104_INPUTS)
    write_json(OUT / "aleph_ep_99_104_mapping.json", aleph_mapping)
    write_json(RESULTS / "hadronic_lineshape_status.json", lineshape_status)
    write_json(RESULTS / "published_reference_quantities.json", published_reference)
    write_json(RESULTS / "input_provenance.json", provenance)
    write_json(RESULTS / "commitment_status_phase4a.json", commitment_status)


if __name__ == "__main__":
    main()
