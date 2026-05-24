from __future__ import annotations

import csv
import json
import logging
import math
from collections import Counter
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import awkward as ak
import numpy as np
import uproot
from rich.logging import RichHandler
from scipy.optimize import curve_fit
from scipy.stats import chi2 as chi2_dist

from aleph_ep_99_104_inputs import ALEPH_EP_99_104_INPUTS
from p4b_partial_data import (
    PARTIAL_DATA_SEED,
    PARTIAL_FRACTION,
    SELECTION_DESCRIPTION,
    data_records,
    deterministic_mask,
    parse_year,
    scalar_array,
    selected_mask,
)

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
PHASE3_OUT = ROOT / "phase3_selection" / "outputs"
ARTIFACT = OUT / "HADRONIC_LINESHAPE_GATE.md"
PRIMARY_SCAN_GROUPS = ("low_scan", "peak", "high_scan")
PRIMARY_DIAGNOSTIC_SCENARIO = "generated_before_to_reconstructed_selected_efficiency_candidate"

PROVENANCE_CLASSES = [
    "measured_from_archived_data",
    "measured_from_MC",
    "published_external_input",
    "theory_input",
]


def created_utc() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat()


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text())


def clean_json(value: Any) -> Any:
    if isinstance(value, dict):
        return {str(key): clean_json(val) for key, val in value.items()}
    if isinstance(value, list | tuple):
        return [clean_json(val) for val in value]
    if isinstance(value, np.ndarray):
        return clean_json(value.tolist())
    if isinstance(value, np.integer):
        return int(value)
    if isinstance(value, np.floating):
        number = float(value)
        return number if math.isfinite(number) else None
    return value


def write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(clean_json(payload), indent=2, sort_keys=True) + "\n")
    log.info("Wrote %s", path)


def md_table(headers: list[str], rows: list[list[Any]]) -> str:
    def fmt(value: Any) -> str:
        if value is None:
            return "missing"
        if isinstance(value, float):
            if not math.isfinite(value):
                return "missing"
            if abs(value) >= 1000 or (abs(value) < 0.001 and value != 0):
                return f"{value:.3e}"
            return f"{value:.5g}"
        return str(value)

    lines = ["| " + " | ".join(headers) + " |", "| " + " | ".join(["---"] * len(headers)) + " |"]
    lines.extend("| " + " | ".join(fmt(value) for value in row) + " |" for row in rows)
    return "\n".join(lines)


def assigned_rows(input_table: dict[str, Any]) -> list[dict[str, Any]]:
    rows = []
    for row in input_table["rows"]:
        selected = int(row["archived_data_assignment"]["selected_count"])
        if selected > 0:
            rows.append(row)
    return rows


def three_scan_group(sqrt_s_gev: float) -> str:
    if not math.isfinite(sqrt_s_gev):
        return "missing_energy"
    if sqrt_s_gev < 90.3:
        return "low_scan"
    if sqrt_s_gev > 92.1:
        return "high_scan"
    return "peak"


def efficiency_option(efficiency_inputs: dict[str, Any], name: str) -> dict[str, Any]:
    for option in efficiency_inputs["efficiency_options"]:
        if option["name"] == name:
            return option
    raise KeyError(f"Missing efficiency option {name}")


def row_assignment_lookup(rows: list[dict[str, Any]]) -> dict[int, dict[str, np.ndarray]]:
    by_year: dict[int, list[dict[str, Any]]] = {}
    for row in rows:
        point = row["published_scan_point"]
        by_year.setdefault(int(point["year"]), []).append(row)

    lookup: dict[int, dict[str, np.ndarray]] = {}
    for year, year_rows in by_year.items():
        lookup[year] = {
            "row_ids": np.asarray([row["row_id"] for row in year_rows], dtype=object),
            "sqrt_s": np.asarray([float(row["published_scan_point"]["sqrt_s_gev"]) for row in year_rows], dtype=np.float64),
        }
    return lookup


def nearest_row_ids(years: np.ndarray, energies: np.ndarray, lookup: dict[int, dict[str, np.ndarray]]) -> np.ndarray:
    assigned = np.full(len(energies), "", dtype=object)
    for year in sorted(set(int(value) for value in years.tolist())):
        if year not in lookup:
            continue
        mask = years == year
        if not np.any(mask):
            continue
        sqrt_s = lookup[year]["sqrt_s"]
        row_ids = lookup[year]["row_ids"]
        distances = np.abs(energies[mask, None] - sqrt_s[None, :])
        assigned[mask] = row_ids[np.argmin(distances, axis=1)]
    return assigned


def scan_partial_row_counts(rows: list[dict[str, Any]]) -> dict[str, Any]:
    lookup = row_assignment_lookup(rows)
    partial_total_counter: Counter[str] = Counter()
    partial_selected_counter: Counter[str] = Counter()
    full_selected_counter: Counter[str] = Counter()

    for record in data_records():
        file_name = str(record["name"])
        log.info("Scanning %s for row-level fixed-seed 10 percent yields", file_name)
        offset = 0
        with uproot.open(record["path"]) as root_file:
            tree = root_file["t"]
            branches = [
                branch
                for branch in ("RunNo", "EventNo", "Energy", "year", "Thrust", "passesAll", "nParticle", "nChargedHadrons")
                if branch in tree.keys()
            ]
            for batch in tree.iterate(branches, step_size="100 MB", library="ak"):
                n_batch = len(batch)
                entry_indices = offset + np.arange(n_batch, dtype=np.int64)
                offset += n_batch

                run_no = scalar_array(batch, "RunNo", default=-1).astype(np.int64)
                event_no = scalar_array(batch, "EventNo", default=-1).astype(np.int64)
                keep = deterministic_mask(file_name, entry_indices, run_no, event_no)
                selected = selected_mask(batch)
                finite_energy = np.isfinite(scalar_array(batch, "Energy"))
                years = parse_year(record, scalar_array(batch, "year", default=-1))
                energies = np.round(scalar_array(batch, "Energy"), 6)
                row_ids = nearest_row_ids(years, energies, lookup)

                valid_row = row_ids != ""
                for row_id in sorted(set(row_ids[keep & finite_energy & valid_row].tolist())):
                    row_mask = row_ids == row_id
                    partial_total_counter[row_id] += int(np.count_nonzero(keep & finite_energy & row_mask))
                    partial_selected_counter[row_id] += int(np.count_nonzero(keep & selected & row_mask))
                    full_selected_counter[row_id] += int(np.count_nonzero(selected & row_mask))

    row_counts = {}
    for row in rows:
        row_id = row["row_id"]
        row_counts[row_id] = {
            "partial_total_count": int(partial_total_counter[row_id]),
            "partial_selected_count": int(partial_selected_counter[row_id]),
            "full_selected_count_from_rescan": int(full_selected_counter[row_id]),
            "phase4a_assigned_selected_count": int(row["archived_data_assignment"]["selected_count"]),
        }
    return row_counts


def correction_scenarios(input_table: dict[str, Any], efficiency_inputs: dict[str, Any]) -> dict[str, dict[str, Any]]:
    table9 = ALEPH_EP_99_104_INPUTS["tables"]["table9_hadronic_selection_correction_candidates"]
    charged = table9["charged_track_selection"]
    calorimeter = table9["calorimeter_selection"]
    efficiency_options = input_table["rows"][0]["mc_efficiency"]
    aftercut = efficiency_option(efficiency_inputs, "archive_selection_retention_conditional_on_reconstructed_t")
    generated_before = efficiency_option(efficiency_inputs, PRIMARY_DIAGNOSTIC_SCENARIO)
    local_eff = float(aftercut["efficiency"])
    local_eff_unc = float(aftercut["stat_uncertainty_binomial"])
    generated_eff = float(generated_before["efficiency"])
    generated_eff_unc = float(generated_before["stat_uncertainty_binomial"])

    return {
        "raw_selected_rate": {
            "label": "Raw selected rate",
            "status": "diagnostic_only_no_efficiency_or_background_correction",
            "efficiency": 1.0,
            "efficiency_uncertainty": 0.0,
            "background_fraction": 0.0,
            "candidate_relative_systematic": 0.0,
            "provenance": "measured_from_archived_data",
            "source": "fixed-seed selected archived data divided by published ALEPH Table 4 luminosity",
            "denominator_semantics": "selected archived aftercut events per published luminosity; not a corrected hadronic cross section",
        },
        "published_charged_track_candidate": {
            "label": "Published charged-track candidate",
            "status": "candidate_only_not_activated_for_final_cross_sections",
            "efficiency": float(charged["efficiency_percent"]) / 100.0,
            "efficiency_uncertainty": 0.0,
            "background_fraction": (
                float(charged["backgrounds"]["tau_pair_percent"])
                + float(charged["backgrounds"]["two_photon_percent_of_peak"])
            )
            / 100.0,
            "candidate_relative_systematic": float(charged["systematic_uncertainties_percent"]["total"]) / 100.0,
            "provenance": "published_external_input",
            "source": "ALEPH CERN-EP-99-104 Table 9 charged-track selection",
            "denominator_semantics": "official ALEPH charged-track selection, candidate-only for the local compact aftercut archive",
        },
        "published_calorimeter_candidate": {
            "label": "Published calorimeter candidate",
            "status": "candidate_only_not_activated_for_final_cross_sections",
            "efficiency": float(calorimeter["efficiency_percent"]) / 100.0,
            "efficiency_uncertainty": 0.0,
            "background_fraction": (
                float(calorimeter["backgrounds"]["tau_pair_percent"])
                + float(calorimeter["backgrounds"]["two_photon_percent_of_peak"])
                + float(calorimeter["backgrounds"]["bhabha_percent_of_peak"])
            )
            / 100.0,
            "candidate_relative_systematic": float(calorimeter["systematic_uncertainties_percent"]["total"]) / 100.0,
            "provenance": "published_external_input",
            "source": "ALEPH CERN-EP-99-104 Table 9 calorimeter selection",
            "denominator_semantics": "official ALEPH calorimeter selection, candidate-only for the local compact aftercut archive",
        },
        "local_aftercut_retention_candidate": {
            "label": "Local aftercut-retention candidate",
            "status": "candidate_only_not_full_generated_to_selected_efficiency",
            "efficiency": local_eff,
            "efficiency_uncertainty": local_eff_unc,
            "background_fraction": 0.0,
            "candidate_relative_systematic": local_eff_unc / local_eff,
            "provenance": "measured_from_MC",
            "source": "phase3_selection/outputs/hadronic_efficiency_inputs_corrected_scope.json",
            "denominator_semantics": efficiency_options["limitation"],
        },
        PRIMARY_DIAGNOSTIC_SCENARIO: {
            "label": "Generated-before MC candidate",
            "status": "candidate_only_semantics_require_review_not_final",
            "efficiency": generated_eff,
            "efficiency_uncertainty": generated_eff_unc,
            "background_fraction": 0.0,
            "candidate_relative_systematic": generated_eff_unc / generated_eff,
            "provenance": "measured_from_MC",
            "source": "phase3_selection/outputs/hadronic_efficiency_inputs_corrected_scope.json",
            "denominator_semantics": generated_before["limitation"],
            "candidate_limitation": (
                "Semantically candidate-only until review validates `tgenBefore` as a generated-before denominator for "
                "the local reconstructed selected numerator; not automatically final."
            ),
        },
    }


def row_cross_section(
    selected_count: int,
    luminosity_nb_inv: float,
    luminosity_stat_error_per_mil: float | None,
    scenario: dict[str, Any],
) -> dict[str, Any]:
    partial_luminosity = PARTIAL_FRACTION * luminosity_nb_inv
    efficiency = float(scenario["efficiency"])
    background_fraction = float(scenario["background_fraction"])
    sigma = selected_count * (1.0 - background_fraction) / (partial_luminosity * efficiency)
    count_rel = 1.0 / math.sqrt(selected_count) if selected_count > 0 else None
    lumi_rel = None if luminosity_stat_error_per_mil is None else float(luminosity_stat_error_per_mil) / 1000.0
    candidate_rel = float(scenario["candidate_relative_systematic"])
    rel_terms = [value for value in (count_rel, lumi_rel, candidate_rel) if value is not None]
    total_rel = math.sqrt(sum(value * value for value in rel_terms))
    return {
        "sigma_nb": sigma,
        "stat_count_uncertainty_nb": None if count_rel is None else sigma * count_rel,
        "luminosity_stat_uncertainty_nb": None if lumi_rel is None else sigma * lumi_rel,
        "candidate_correction_background_uncertainty_nb": sigma * candidate_rel,
        "total_candidate_uncertainty_nb": sigma * total_rel,
        "relative_uncertainties": {
            "selected_count_statistical": count_rel,
            "published_luminosity_statistical": lumi_rel,
            "candidate_correction_background": candidate_rel,
            "total_candidate": total_rel,
        },
    }


def aggregate_cross_section(
    selected_count: int,
    partial_luminosity_nb_inv: float,
    luminosity_stat_error_per_mil: float | None,
    scenario: dict[str, Any],
) -> dict[str, Any]:
    efficiency = float(scenario["efficiency"])
    background_fraction = float(scenario["background_fraction"])
    sigma = selected_count * (1.0 - background_fraction) / (partial_luminosity_nb_inv * efficiency)
    count_rel = 1.0 / math.sqrt(selected_count) if selected_count > 0 else None
    lumi_rel = None if luminosity_stat_error_per_mil is None else float(luminosity_stat_error_per_mil) / 1000.0
    candidate_rel = float(scenario["candidate_relative_systematic"])
    rel_terms = [value for value in (count_rel, lumi_rel, candidate_rel) if value is not None]
    total_rel = math.sqrt(sum(value * value for value in rel_terms))
    return {
        "sigma_nb": sigma,
        "stat_count_uncertainty_nb": None if count_rel is None else sigma * count_rel,
        "luminosity_stat_uncertainty_nb": None if lumi_rel is None else sigma * lumi_rel,
        "candidate_correction_background_uncertainty_nb": sigma * candidate_rel,
        "total_candidate_uncertainty_nb": sigma * total_rel,
        "relative_uncertainties": {
            "selected_count_statistical": count_rel,
            "published_luminosity_statistical": lumi_rel,
            "candidate_correction_background": candidate_rel,
            "total_candidate": total_rel,
        },
    }


def build_candidate_inputs(
    rows: list[dict[str, Any]],
    row_counts: dict[str, Any],
    scenarios: dict[str, dict[str, Any]],
) -> dict[str, Any]:
    candidate_rows: list[dict[str, Any]] = []
    row_labels: list[str] = []
    for row in rows:
        row_id = row["row_id"]
        point = row["published_scan_point"]
        counts = row_counts[row_id]
        selected_count = int(counts["partial_selected_count"])
        row_labels.append(row_id)
        scenario_values = {
            scenario_id: row_cross_section(
                selected_count=selected_count,
                luminosity_nb_inv=float(point["luminosity_nb_inv"]),
                luminosity_stat_error_per_mil=point["stat_error_per_mil"],
                scenario=scenario,
            )
            for scenario_id, scenario in scenarios.items()
        }
        candidate_rows.append(
            {
                "row_id": row_id,
                "published_scan_point": {
                    "year": int(point["year"]),
                    "name": point["name"],
                    "sqrt_s_gev": float(point["sqrt_s_gev"]),
                    "luminosity_nb_inv_full": float(point["luminosity_nb_inv"]),
                    "luminosity_nb_inv_partial": PARTIAL_FRACTION * float(point["luminosity_nb_inv"]),
                    "stat_error_per_mil": point["stat_error_per_mil"],
                    "luminosity_status": point["luminosity_status"],
                    "provenance": "published_external_input",
                    "source": point["source"],
                },
                "fixed_seed_selected_yields": {
                    "partial_data_seed": PARTIAL_DATA_SEED,
                    "partial_fraction": PARTIAL_FRACTION,
                    "partial_total_count": counts["partial_total_count"],
                    "partial_selected_count": selected_count,
                    "full_selected_count_from_rescan": counts["full_selected_count_from_rescan"],
                    "phase4a_assigned_selected_count": counts["phase4a_assigned_selected_count"],
                    "expected_partial_selected_from_phase4a": PARTIAL_FRACTION
                    * counts["phase4a_assigned_selected_count"],
                    "selection": SELECTION_DESCRIPTION,
                    "provenance": "measured_from_archived_data",
                },
                "cross_section_candidates": scenario_values,
                "row_status": "candidate_input_not_final_measurement",
                "missing_for_final": [
                    "official local period/run-boundary denominator mapping",
                    "activated local correction/background applicability",
                    "off-peak detector acceptance correction with covariance",
                    "full luminosity/correction/background/beam-energy covariance",
                    "ZFITTER-equivalent ISR-convoluted fit implementation",
                ],
            }
        )

    return {
        "created_utc": created_utc(),
        "description": "Candidate fixed-seed 10 percent hadronic cross-section inputs for Phase 4b gate diagnostics.",
        "provenance_classes": PROVENANCE_CLASSES,
        "anti_tautology_guards": {
            "derive_luminosity_from_counts": False,
            "derive_correction_from_table21_agreement": False,
            "derive_correction_from_archive_fraction": False,
            "fit_or_quote_final_mz_gamma_sigma0_had": False,
            "fabricate_local_leptonic_channels": False,
            "fabricate_local_r_l_n_nu_alpha_s": False,
        },
        "input_sources": {
            "archived_selected_yields": "fixed-seed 10 percent rescan of local archived data using p4b_partial_data split contract",
            "published_luminosities": "ALEPH CERN-EP-99-104 Table 4, transcribed in phase4_inference/src/aleph_ep_99_104_inputs.py",
            "correction_candidates": "ALEPH CERN-EP-99-104 Table 9 and phase3 local MC efficiency candidates",
        },
        "correction_scenarios": scenarios,
        "row_labels": row_labels,
        "rows": candidate_rows,
    }


def combined_luminosity_stat_per_mil(rows: list[dict[str, Any]]) -> float | None:
    terms = []
    total_lumi = 0.0
    for row in rows:
        point = row["published_scan_point"]
        lumi = PARTIAL_FRACTION * float(point["luminosity_nb_inv"])
        total_lumi += lumi
        per_mil = point["stat_error_per_mil"]
        if per_mil is None:
            return None
        terms.append(lumi * float(per_mil) / 1000.0)
    if total_lumi <= 0:
        return None
    return 1000.0 * math.sqrt(sum(value * value for value in terms)) / total_lumi


def nearest_table21_row(year: int, sqrt_s_gev: float) -> dict[str, Any] | None:
    rows = ALEPH_EP_99_104_INPUTS["tables"]["table21_cross_sections_local_years"]["rows"]
    candidates = [row for row in rows if int(row["year"]) == int(year)]
    if not candidates:
        return None
    return min(candidates, key=lambda row: abs(float(row["sqrt_s_gev"]) - sqrt_s_gev))


def table21_uncertainty(row: dict[str, Any]) -> float:
    return math.sqrt(float(row["sigma_had_stat_nb"]) ** 2 + float(row["sigma_had_syst_nb"]) ** 2)


def build_scan_group_inputs(
    inputs: dict[str, Any],
    row_counts: dict[str, Any],
    scenarios: dict[str, dict[str, Any]],
) -> dict[str, Any]:
    rows_by_group: dict[str, list[dict[str, Any]]] = {group: [] for group in PRIMARY_SCAN_GROUPS}
    for row in inputs["rows"]:
        group = three_scan_group(float(row["published_scan_point"]["sqrt_s_gev"]))
        if group in rows_by_group:
            rows_by_group[group].append(row)

    group_rows: list[dict[str, Any]] = []
    table21_comparisons: list[dict[str, Any]] = []
    for group in PRIMARY_SCAN_GROUPS:
        members = rows_by_group[group]
        if not members:
            continue
        selected_count = sum(int(row["fixed_seed_selected_yields"]["partial_selected_count"]) for row in members)
        partial_lumi = sum(float(row["published_scan_point"]["luminosity_nb_inv_partial"]) for row in members)
        full_lumi = sum(float(row["published_scan_point"]["luminosity_nb_inv_full"]) for row in members)
        sqrt_s = (
            sum(
                float(row["published_scan_point"]["sqrt_s_gev"])
                * float(row["published_scan_point"]["luminosity_nb_inv_partial"])
                for row in members
            )
            / partial_lumi
        )
        lumi_stat = combined_luminosity_stat_per_mil(
            [
                {
                    "published_scan_point": {
                        "luminosity_nb_inv": row["published_scan_point"]["luminosity_nb_inv_full"],
                        "stat_error_per_mil": row["published_scan_point"]["stat_error_per_mil"],
                    }
                }
                for row in members
            ]
        )
        scenario_values = {
            scenario_id: aggregate_cross_section(
                selected_count=selected_count,
                partial_luminosity_nb_inv=partial_lumi,
                luminosity_stat_error_per_mil=lumi_stat,
                scenario=scenario,
            )
            for scenario_id, scenario in scenarios.items()
        }

        table21_matches = []
        for row in members:
            point = row["published_scan_point"]
            table21 = nearest_table21_row(int(point["year"]), float(point["sqrt_s_gev"]))
            if table21 is None:
                continue
            table21_matches.append(
                {
                    "row_id": row["row_id"],
                    "table21_year": int(table21["year"]),
                    "table21_sqrt_s_gev": float(table21["sqrt_s_gev"]),
                    "table21_sigma_had_nb": float(table21["sigma_had_nb"]),
                    "table21_sigma_had_uncertainty_nb": table21_uncertainty(table21),
                    "ratio_only_due_luminosity": bool(table21.get("ratio_only_due_luminosity")),
                    "weight_partial_luminosity_nb_inv": float(row["published_scan_point"]["luminosity_nb_inv_partial"]),
                }
            )
        table21_reference_sigma = None
        table21_reference_unc = None
        if table21_matches:
            table21_reference_sigma = sum(
                item["weight_partial_luminosity_nb_inv"] * item["table21_sigma_had_nb"] for item in table21_matches
            ) / partial_lumi
            table21_reference_unc = math.sqrt(
                sum(
                    (item["weight_partial_luminosity_nb_inv"] * item["table21_sigma_had_uncertainty_nb"]) ** 2
                    for item in table21_matches
                )
            ) / partial_lumi

        for scenario_id, candidate in scenario_values.items():
            candidate_sigma = float(candidate["sigma_nb"])
            candidate_unc = float(candidate["total_candidate_uncertainty_nb"])
            if table21_reference_sigma is None or table21_reference_unc is None:
                ratio = None
                pull = None
            else:
                ratio = candidate_sigma / table21_reference_sigma
                denom = math.sqrt(candidate_unc * candidate_unc + table21_reference_unc * table21_reference_unc)
                pull = (candidate_sigma - table21_reference_sigma) / denom if denom > 0 else None
            table21_comparisons.append(
                {
                    "scan_group": group,
                    "scenario_id": scenario_id,
                    "candidate_sigma_nb": candidate_sigma,
                    "candidate_uncertainty_nb": candidate_unc,
                    "table21_luminosity_weighted_sigma_had_nb": table21_reference_sigma,
                    "table21_luminosity_weighted_uncertainty_nb": table21_reference_unc,
                    "ratio_candidate_to_table21": ratio,
                    "pull_diagonal_validation_only": pull,
                    "table21_used_for_calibration": False,
                    "validation_only_not_correction": True,
                    "table21_reference_uncertainty_model": "luminosity-weighted diagonal stat+syst reference for overlay only",
                }
            )

        group_rows.append(
            {
                "scan_group": group,
                "row_ids": [row["row_id"] for row in members],
                "n_rows": len(members),
                "sqrt_s_luminosity_weighted_gev": sqrt_s,
                "published_luminosity_nb_inv_full_sum": full_lumi,
                "published_luminosity_nb_inv_partial_sum": partial_lumi,
                "luminosity_stat_error_per_mil_combined": lumi_stat,
                "fixed_seed_selected_yields": {
                    "partial_data_seed": PARTIAL_DATA_SEED,
                    "partial_fraction": PARTIAL_FRACTION,
                    "partial_total_count": sum(
                        int(row_counts[row["row_id"]]["partial_total_count"]) for row in members
                    ),
                    "partial_selected_count": selected_count,
                    "provenance": "measured_from_archived_data",
                },
                "cross_section_candidates": scenario_values,
                "table21_validation_reference": {
                    "table21_used_for_calibration": False,
                    "validation_only_not_correction": True,
                    "luminosity_weighted_sigma_had_nb": table21_reference_sigma,
                    "luminosity_weighted_uncertainty_nb": table21_reference_unc,
                    "matched_rows": table21_matches,
                },
                "row_status": "scan_aggregate_candidate_input_not_final_measurement",
                "missing_for_final": [
                    "official local period/run-boundary denominator mapping",
                    "activated local correction/background applicability",
                    "off-peak detector acceptance correction with covariance",
                    "full luminosity/correction/background/beam-energy covariance",
                    "ZFITTER-equivalent ISR-convoluted fit implementation",
                ],
            }
        )

    return {
        "created_utc": created_utc(),
        "description": "User-requested three scan-group fixed-seed 10 percent hadronic candidate inputs.",
        "primary_diagnostic_scenario": PRIMARY_DIAGNOSTIC_SCENARIO,
        "scan_group_definition": {
            "low_scan": "sqrt(s) < 90.3 GeV",
            "peak": "90.3 <= sqrt(s) <= 92.1 GeV",
            "high_scan": "sqrt(s) > 92.1 GeV",
        },
        "anti_tautology_guards": {
            "derive_luminosity_from_counts": False,
            "derive_correction_from_table21_agreement": False,
            "table21_used_for_calibration": False,
            "table21_validation_only": True,
        },
        "correction_scenarios": scenarios,
        "row_labels": [row["scan_group"] for row in group_rows],
        "rows": group_rows,
        "table21_validation_comparisons": table21_comparisons,
    }


def covariance_for_scenario(inputs: dict[str, Any], scenario_id: str) -> dict[str, Any]:
    rows = inputs["rows"]
    sigmas = np.asarray([row["cross_section_candidates"][scenario_id]["sigma_nb"] for row in rows], dtype=np.float64)
    count_unc = np.asarray(
        [row["cross_section_candidates"][scenario_id]["stat_count_uncertainty_nb"] for row in rows],
        dtype=np.float64,
    )
    lumi_unc = np.asarray(
        [
            0.0
            if row["cross_section_candidates"][scenario_id]["luminosity_stat_uncertainty_nb"] is None
            else row["cross_section_candidates"][scenario_id]["luminosity_stat_uncertainty_nb"]
            for row in rows
        ],
        dtype=np.float64,
    )
    candidate_rel = float(inputs["correction_scenarios"][scenario_id]["candidate_relative_systematic"])
    candidate_cov = np.outer(sigmas, sigmas) * candidate_rel * candidate_rel
    count_cov = np.diag(count_unc * count_unc)
    lumi_cov = np.diag(lumi_unc * lumi_unc)
    total = count_cov + lumi_cov + candidate_cov
    diag = np.sqrt(np.clip(np.diag(total), 0.0, None))
    with np.errstate(divide="ignore", invalid="ignore"):
        corr = np.divide(total, np.outer(diag, diag), out=np.zeros_like(total), where=np.outer(diag, diag) > 0)
    eigenvalues = np.linalg.eigvalsh(total)
    return {
        "scenario_id": scenario_id,
        "row_labels": inputs["row_labels"],
        "selected_count_statistical_covariance_nb2": count_cov,
        "published_luminosity_statistical_covariance_nb2": lumi_cov,
        "candidate_correction_background_covariance_nb2": candidate_cov,
        "total_candidate_covariance_nb2": total,
        "total_candidate_correlation": corr,
        "diagnostics": {
            "rank": int(np.linalg.matrix_rank(total)),
            "min_eigenvalue": float(np.min(eigenvalues)),
            "max_eigenvalue": float(np.max(eigenvalues)),
            "condition_number": float(np.linalg.cond(total)),
            "is_psd_with_tolerance": bool(np.min(eigenvalues) > -1e-10),
        },
        "missing_components_for_final_covariance": [
            "published luminosity correlated systematic covariance from ALEPH Tables 5-7 is not activated",
            "beam-energy covariance semantics from ALEPH Table 2 are not activated",
            "correction/background covariance for the local compact aftercut denominator is not activated",
            "off-peak acceptance covariance is not available for the local archive",
            "final corrected-cross-section covariance is not reviewed",
        ],
    }


def toy_lorentzian(sqrt_s: np.ndarray, peak_energy: float, width_scale: float, peak_cross_section: float) -> np.ndarray:
    half_width_sq = (width_scale * width_scale) / 4.0
    return peak_cross_section * half_width_sq / ((sqrt_s - peak_energy) * (sqrt_s - peak_energy) + half_width_sq)


def fit_diagnostic(inputs: dict[str, Any], covariance: dict[str, Any], scenario_id: str) -> dict[str, Any]:
    rows = inputs["rows"]
    x = np.asarray(
        [
            row.get("sqrt_s_luminosity_weighted_gev", row.get("published_scan_point", {}).get("sqrt_s_gev"))
            for row in rows
        ],
        dtype=np.float64,
    )
    y = np.asarray([row["cross_section_candidates"][scenario_id]["sigma_nb"] for row in rows], dtype=np.float64)
    cov = np.asarray(covariance["total_candidate_covariance_nb2"], dtype=np.float64)
    yerr = np.sqrt(np.clip(np.diag(cov), 1e-12, None))

    peak_index = int(np.argmax(y))
    p0 = [float(x[peak_index]), float((np.max(x) - np.min(x)) / 2.0), float(y[peak_index])]
    bounds = ([float(np.min(x)), 1e-6, 1e-6], [float(np.max(x)), float(np.max(x) - np.min(x)), float(np.max(y) * 2.0)])

    n_parameters = 3
    fit_status = "computed_diagnostic_not_final"
    failure_reason = None
    try:
        popt, pcov = curve_fit(
            toy_lorentzian,
            x,
            y,
            p0=p0,
            sigma=yerr,
            absolute_sigma=True,
            bounds=bounds,
            maxfev=20000,
        )
        yfit = toy_lorentzian(x, *popt)
        diff = y - yfit
        chi2 = float(diff.T @ np.linalg.pinv(cov) @ diff)
        ndf = int(len(y) - len(popt))
        p_value = float(chi2_dist.sf(chi2, ndf)) if ndf > 0 else None
        parameter_covariance = pcov
        diagnostic_parameters = {
            "toy_peak_energy_gev": float(popt[0]),
            "toy_width_scale_gev": float(popt[1]),
            "toy_peak_cross_section_nb": float(popt[2]),
        }
    except Exception as exc:  # noqa: BLE001
        fit_status = "failed_diagnostic_not_final"
        failure_reason = str(exc)
        yfit = np.full_like(y, np.nan)
        diff = np.full_like(y, np.nan)
        chi2 = None
        ndf = None
        p_value = None
        parameter_covariance = np.zeros((3, 3), dtype=np.float64)
        diagnostic_parameters = {
            "toy_peak_energy_gev": None,
            "toy_width_scale_gev": None,
            "toy_peak_cross_section_nb": None,
        }

    fit_triviality_alarm = bool(len(y) <= n_parameters or (chi2 is not None and abs(float(chi2)) < 1e-9))
    if fit_triviality_alarm and fit_status == "computed_diagnostic_not_final":
        failure_reason = (
            "fit_triviality_alarm: number of scan points is less than or equal to the number of toy parameters "
            "or the fitted chi2 is numerically zero; this fit is underconstrained and is not a validation."
        )

    return {
        "created_utc": created_utc(),
        "fit_status": fit_status,
        "failure_reason": failure_reason,
        "scenario_id": scenario_id,
        "input_granularity": "scan_group_aggregate" if "scan_group" in rows[0] else "row_level",
        "n_points": len(y),
        "n_parameters": n_parameters,
        "fit_triviality_alarm": fit_triviality_alarm,
        "validation_use": "not_validation_underconstrained" if fit_triviality_alarm else "diagnostic_plumbing_only_not_final",
        "model": {
            "name": "toy_lorentzian_in_sqrt_s_not_isr_convoluted_breit_wigner",
            "formula": "sigma = A * (w^2 / 4) / ((sqrt_s - e0)^2 + w^2 / 4)",
            "provenance": "theory_input",
            "source_status": "analytic diagnostic formula implemented locally; not ALEPH ZFITTER/TOPAZ0 and not ISR-convoluted",
        },
        "diagnostic_parameters_not_final_results": diagnostic_parameters,
        "parameter_covariance_diagnostic": parameter_covariance,
        "chi2": chi2,
        "ndf": ndf,
        "p_value": p_value,
        "row_residuals": [
            {
                "row_id": row.get("row_id", row.get("scan_group")),
                "scan_group": row.get("scan_group"),
                "sqrt_s_gev": float(x[index]),
                "candidate_sigma_nb": float(y[index]),
                "toy_fit_sigma_nb": None if not math.isfinite(float(yfit[index])) else float(yfit[index]),
                "residual_nb": None if not math.isfinite(float(diff[index])) else float(diff[index]),
                "diagonal_uncertainty_nb": float(yerr[index]),
                "pull_diagonal": None
                if not math.isfinite(float(diff[index]))
                else float(diff[index] / yerr[index]),
            }
            for index, row in enumerate(rows)
        ],
        "final_result_authorization": {
            "final_results_authorized": False,
            "quotes_final_mz_gamma_sigma0_had": False,
            "human_gate_package_ready": False,
            "phase4c_authorized": False,
            "reason_not_final": (
                "This is not final: the fit uses candidate cross sections, incomplete covariance, and a toy Lorentzian model rather than a "
                "ZFITTER-equivalent ISR-convoluted Breit-Wigner. Parameters are diagnostic plumbing checks only; for three scan groups "
                "and three toy parameters the fit is algebraically underconstrained and must not be treated as validation."
            ),
        },
    }


def gate_status(
    inputs: dict[str, Any],
    scan_inputs: dict[str, Any],
    covariance: dict[str, Any],
    fit: dict[str, Any],
) -> dict[str, Any]:
    full_count_mismatches = [
        row["row_id"]
        for row in inputs["rows"]
        if row["fixed_seed_selected_yields"]["full_selected_count_from_rescan"]
        != row["fixed_seed_selected_yields"]["phase4a_assigned_selected_count"]
    ]
    return {
        "created_utc": created_utc(),
        "phase4b_gate_attempt_status": "candidate_diagnostics_human_gate_blocked",
        "moves_beyond_status_only": True,
        "human_gate_package_ready": False,
        "phase4c_authorized": False,
        "final_results_authorized": False,
        "full_unblinding_performed": False,
        "global_guards": {
            "fixed_seed_10_percent_only": True,
            "derives_luminosity_from_counts": False,
            "uses_table21_or_archive_fraction_for_correction": False,
            "quotes_final_mz_gamma_sigma0_had": False,
            "quotes_local_leptonic_results": False,
            "quotes_local_r_l": False,
            "quotes_local_n_nu": False,
            "quotes_alpha_s": False,
            "d19_thrust_revived": False,
        },
        "implemented": [
            "row-level fixed-seed 10 percent selected hadronic yields for 12 archived-data-assigned ALEPH Table 4 rows",
            "published ALEPH Table 4 luminosities scaled by the fixed split fraction",
            "candidate raw, published-correction, and local-MC correction scenarios with provenance",
            "generated-before MC efficiency candidate serialized explicitly as semantically candidate-only",
            "three scan-group aggregate candidate cross sections using summed fixed-seed yields and summed scaled published Table 4 luminosities",
            "validation-only Table 21 scan-aggregate ratios and pulls with table21_used_for_calibration=false",
            "candidate covariance with selected-count statistics, published luminosity statistical errors where available, and candidate correction/background terms",
            "non-final toy lineshape fit diagnostic with explicit no-final-result and fit-triviality guards",
        ],
        "blockers_removed": [
            "status-only package now has candidate cross-section input table",
            "status-only package now has row-level candidate covariance serialization",
            "status-only package now has a fit-plumbing diagnostic that is explicitly not a final measurement",
            "generated-before MC efficiency candidate is now serialized and scan-aggregate validated as candidate-only",
        ],
        "remaining_blockers": [
            {
                "blocker": "exact_local_period_and_luminosity_denominator_mapping",
                "status": "blocked",
                "needed_before_human_gate": True,
            },
            {
                "blocker": "correction_background_applicability",
                "status": "candidate_only_not_activated",
                "needed_before_human_gate": True,
            },
            {
                "blocker": "full_generated_to_selected_efficiency",
                "status": "candidate_serialized_generated_before_semantics_require_review",
                "needed_before_human_gate": True,
            },
            {
                "blocker": "offpeak_acceptance_or_detector_mc",
                "status": "blocked",
                "needed_before_human_gate": True,
            },
            {
                "blocker": "full_fit_covariance",
                "status": "incomplete",
                "needed_before_human_gate": True,
                "missing_components": covariance["missing_components_for_final_covariance"],
            },
            {
                "blocker": "isr_convoluted_fit_implementation",
                "status": "toy_diagnostic_only_not_zfitter_equivalent",
                "needed_before_human_gate": True,
            },
        ],
        "validation": {
            "row_level_full_rescan_matches_phase4a_assignments": len(full_count_mismatches) == 0,
            "full_count_mismatches": full_count_mismatches,
            "covariance_psd_with_tolerance": covariance["diagnostics"]["is_psd_with_tolerance"],
            "fit_diagnostic_status": fit["fit_status"],
            "fit_triviality_alarm": fit["fit_triviality_alarm"],
            "primary_diagnostic_scenario": fit["scenario_id"],
            "scan_groups_available_for_primary_scenario": all(
                PRIMARY_DIAGNOSTIC_SCENARIO in row["cross_section_candidates"] for row in scan_inputs["rows"]
            )
            and {row["scan_group"] for row in scan_inputs["rows"]} == set(PRIMARY_SCAN_GROUPS),
            "table21_used_for_calibration": False,
            "table21_validation_comparisons": scan_inputs["table21_validation_comparisons"],
        },
    }


def write_csv(inputs: dict[str, Any]) -> None:
    path = RESULTS / "hadronic_lineshape_gate_inputs.csv"
    fields = [
        "row_id",
        "sqrt_s_gev",
        "partial_selected_count",
        "partial_luminosity_nb_inv",
        "scenario_id",
        "sigma_nb",
        "total_candidate_uncertainty_nb",
        "status",
    ]
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        for row in inputs["rows"]:
            for scenario_id, values in row["cross_section_candidates"].items():
                writer.writerow(
                    {
                        "row_id": row["row_id"],
                        "sqrt_s_gev": row["published_scan_point"]["sqrt_s_gev"],
                        "partial_selected_count": row["fixed_seed_selected_yields"]["partial_selected_count"],
                        "partial_luminosity_nb_inv": row["published_scan_point"]["luminosity_nb_inv_partial"],
                        "scenario_id": scenario_id,
                        "sigma_nb": values["sigma_nb"],
                        "total_candidate_uncertainty_nb": values["total_candidate_uncertainty_nb"],
                        "status": row["row_status"],
                    }
                )
    log.info("Wrote %s", path)


def write_scan_group_csv(scan_inputs: dict[str, Any]) -> None:
    path = RESULTS / "hadronic_lineshape_scan_group_inputs.csv"
    fields = [
        "scan_group",
        "sqrt_s_luminosity_weighted_gev",
        "partial_selected_count",
        "partial_luminosity_nb_inv",
        "scenario_id",
        "sigma_nb",
        "total_candidate_uncertainty_nb",
        "table21_luminosity_weighted_sigma_had_nb",
        "ratio_candidate_to_table21",
        "pull_diagonal_validation_only",
        "table21_used_for_calibration",
        "status",
    ]
    comparison_by_key = {
        (item["scan_group"], item["scenario_id"]): item for item in scan_inputs["table21_validation_comparisons"]
    }
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        for row in scan_inputs["rows"]:
            for scenario_id, values in row["cross_section_candidates"].items():
                comparison = comparison_by_key[(row["scan_group"], scenario_id)]
                writer.writerow(
                    {
                        "scan_group": row["scan_group"],
                        "sqrt_s_luminosity_weighted_gev": row["sqrt_s_luminosity_weighted_gev"],
                        "partial_selected_count": row["fixed_seed_selected_yields"]["partial_selected_count"],
                        "partial_luminosity_nb_inv": row["published_luminosity_nb_inv_partial_sum"],
                        "scenario_id": scenario_id,
                        "sigma_nb": values["sigma_nb"],
                        "total_candidate_uncertainty_nb": values["total_candidate_uncertainty_nb"],
                        "table21_luminosity_weighted_sigma_had_nb": comparison[
                            "table21_luminosity_weighted_sigma_had_nb"
                        ],
                        "ratio_candidate_to_table21": comparison["ratio_candidate_to_table21"],
                        "pull_diagonal_validation_only": comparison["pull_diagonal_validation_only"],
                        "table21_used_for_calibration": comparison["table21_used_for_calibration"],
                        "status": row["row_status"],
                    }
                )
    log.info("Wrote %s", path)


def write_artifact(
    inputs: dict[str, Any],
    scan_inputs: dict[str, Any],
    covariance: dict[str, Any],
    fit: dict[str, Any],
    status: dict[str, Any],
) -> None:
    scenario_rows = [
        [
            scenario_id,
            scenario["status"],
            scenario["efficiency"],
            scenario["background_fraction"],
            scenario["provenance"],
        ]
        for scenario_id, scenario in inputs["correction_scenarios"].items()
    ]
    input_rows = [
        [
            row["row_id"],
            row["published_scan_point"]["sqrt_s_gev"],
            row["published_scan_point"]["luminosity_nb_inv_partial"],
            row["fixed_seed_selected_yields"]["partial_selected_count"],
            row["cross_section_candidates"]["raw_selected_rate"]["sigma_nb"],
            row["cross_section_candidates"]["local_aftercut_retention_candidate"]["sigma_nb"],
        ]
        for row in inputs["rows"]
    ]
    scan_rows = [
        [
            row["scan_group"],
            row["sqrt_s_luminosity_weighted_gev"],
            row["published_luminosity_nb_inv_partial_sum"],
            row["fixed_seed_selected_yields"]["partial_selected_count"],
            row["cross_section_candidates"][PRIMARY_DIAGNOSTIC_SCENARIO]["sigma_nb"],
            row["table21_validation_reference"]["luminosity_weighted_sigma_had_nb"],
        ]
        for row in scan_inputs["rows"]
    ]
    table21_rows = [
        [
            item["scan_group"],
            item["scenario_id"],
            item["ratio_candidate_to_table21"],
            item["pull_diagonal_validation_only"],
            item["table21_used_for_calibration"],
        ]
        for item in scan_inputs["table21_validation_comparisons"]
        if item["scenario_id"] == PRIMARY_DIAGNOSTIC_SCENARIO
    ]
    blocker_rows = [
        [item["blocker"], item["status"], item["needed_before_human_gate"]]
        for item in status["remaining_blockers"]
    ]
    diag = covariance["diagnostics"]
    fit_auth = fit["final_result_authorization"]
    fit_rows = [
        ["fit status", fit["fit_status"]],
        ["scenario", fit["scenario_id"]],
        ["chi2/ndf", f"{fit['chi2']:.5g}/{fit['ndf']}" if fit["chi2"] is not None else "not computed"],
        ["p-value", fit["p_value"]],
        ["fit triviality alarm", fit["fit_triviality_alarm"]],
        ["final results authorized", fit_auth["final_results_authorized"]],
        ["reason not final", fit_auth["reason_not_final"]],
    ]

    text = f"""# Phase 4b Hadronic Lineshape Gate

This artifact implements a non-destructive candidate gate for the ALEPH hadronic lineshape branch. It moves beyond the previous status-only package by producing fixed-seed 10 percent candidate cross-section inputs, a generated-before MC efficiency candidate path, a three scan-point aggregate diagnostic, a candidate covariance, and a fit-plumbing diagnostic, but it is still not a Phase 4b human-gate approval package.

No final local `M_Z`, `Gamma_Z`, `sigma0_had`, local lepton-channel result, local `R_l`, local `N_nu`, alpha-s result, D19 thrust result, full-data Phase 4c result, or full unblinding is authorized here. Published-input-derived `R_l` and `N_nu` remain context only.

## Inputs And Provenance

The selected yields are measured from the fixed-seed 10 percent archived hadronic data split. Luminosities are the published ALEPH Table 4 values scaled by the fixed split fraction; no luminosity is derived from counts, Table 21 agreement, or archive fractions.

{md_table(["Scenario", "Status", "Efficiency", "Background fraction", "Provenance"], scenario_rows)}

{md_table(["Row", "sqrt(s) GeV", "10 percent lumi nb^-1", "Selected", "Raw sigma nb", "Local-eff candidate sigma nb"], input_rows)}

![Candidate hadronic cross sections. The points show fixed-seed 10 percent selected archived hadronic yields divided by published ALEPH luminosities under explicitly labelled correction scenarios. These are candidate diagnostics, not final corrected cross sections, because correction/background applicability and full covariance remain incomplete.](figures/candidate_hadronic_cross_sections.pdf){{#fig:candidate-hadronic-cross-sections}}

## Three Scan-Group Candidate Path

The user-requested scan-point path aggregates the fixed-seed 10 percent rows into `low_scan`, `peak`, and `high_scan`. It sums selected yields and scaled published ALEPH Table 4 luminosities, computes a luminosity-weighted `sqrt(s)`, and evaluates every correction scenario. The primary diagnostic scenario is `{PRIMARY_DIAGNOSTIC_SCENARIO}`, but it remains semantically candidate-only until the generated-before denominator is reviewed.

{md_table(["Scan group", "sqrt(s) GeV", "10 percent lumi nb^-1", "Selected", "Generated-before sigma nb", "Table 21 reference nb"], scan_rows)}

The Table 21 comparison is a validation-only overlay. It reports ratios and diagonal pulls against luminosity-weighted published cross sections, and `table21_used_for_calibration=false` is serialized for every comparison.

{md_table(["Scan group", "Scenario", "Ratio to Table 21", "Pull", "Table 21 used for calibration"], table21_rows)}

![Scan-aggregate generated-before hadronic cross sections. The markers show the three scan-group candidate inputs built from summed fixed-seed selected yields and summed scaled published ALEPH Table 4 luminosities. Published Table 21 hadronic cross sections are overlaid only as validation references and are not used to choose, tune, or calibrate the generated-before efficiency.](figures/candidate_hadronic_scan_group_cross_sections.pdf){{#fig:candidate-hadronic-scan-group-cross-sections}}

## Candidate Covariance

The serialized candidate covariance includes selected-count statistics, published luminosity statistical errors where ALEPH Table 4 provides them, and the candidate correction/background uncertainty for the primary generated-before diagnostic scenario. It remains incomplete for final fitting because the correlated luminosity systematics, beam-energy covariance semantics, correction/background covariance, off-peak acceptance covariance, and final corrected-cross-section covariance are not active.

{md_table(["Diagnostic", "Value"], [["rank", diag["rank"]], ["min eigenvalue", diag["min_eigenvalue"]], ["condition number", diag["condition_number"]], ["PSD", diag["is_psd_with_tolerance"]]])}

![Candidate covariance correlation. The matrix visualizes the current scan-aggregate candidate covariance for the generated-before scenario, including the common candidate-efficiency component. The matrix is a diagnostic covariance only and is not the final hadronic lineshape fit covariance.](figures/candidate_hadronic_covariance_correlation.pdf){{#fig:candidate-hadronic-covariance-correlation}}

## Fit Diagnostic

The fit diagnostic uses a toy Lorentzian in `sqrt(s)`, not the ALEPH ISR-convoluted Breit-Wigner with ZFITTER-equivalent electroweak corrections. Its parameters are plumbing diagnostics only and must not be quoted as final resonance parameters. The three scan-group toy fit has three points and three free parameters, so the `fit_triviality_alarm` is expected and prevents treating the exact fit as validation.

{md_table(["Item", "Value"], fit_rows)}

![Candidate fit residuals. The residuals compare candidate cross-section inputs to the non-final toy diagnostic fit and are shown only to test plumbing and identify scale problems. This is not an ISR-convoluted Breit-Wigner validation and does not authorize final `M_Z`, `Gamma_Z`, or `sigma0_had` results.](figures/candidate_hadronic_fit_residuals.pdf){{#fig:candidate-hadronic-fit-residuals}}

## Gate Status

The gate remains human-gate blocked. The work removed the status-only blocker for candidate cross-section inputs, but it did not remove the physics blockers needed for an approval package.

{md_table(["Blocker", "Status", "Needed before human gate"], blocker_rows)}

## Machine-Readable Outputs

- `{RESULTS.relative_to(ROOT) / "hadronic_lineshape_gate_inputs.json"}`: row-level candidate cross-section inputs and provenance.
- `{RESULTS.relative_to(ROOT) / "hadronic_lineshape_gate_inputs.csv"}`: compact tabular view of the candidate cross-section inputs.
- `{RESULTS.relative_to(ROOT) / "hadronic_lineshape_scan_group_inputs.json"}`: three scan-group aggregate candidate cross-section inputs and Table 21 validation-only comparisons.
- `{RESULTS.relative_to(ROOT) / "hadronic_lineshape_scan_group_inputs.csv"}`: compact tabular view of the scan-group candidate inputs.
- `{RESULTS.relative_to(ROOT) / "hadronic_lineshape_gate_covariance.json"}`: candidate covariance components and missing final-covariance ledger.
- `{RESULTS.relative_to(ROOT) / "hadronic_lineshape_fit_diagnostic.json"}`: non-final toy fit diagnostic and residuals.
- `{RESULTS.relative_to(ROOT) / "hadronic_lineshape_gate_status.json"}`: gate status, blockers removed, blockers retained, and authorization guards.

## Reproduction

```bash
pixi run p4b-hadronic-lineshape-gate
pixi run p4b-hadronic-lineshape-plots
pixi run p4b-check
```
"""
    ARTIFACT.write_text(text)
    log.info("Wrote %s", ARTIFACT)


def main() -> None:
    input_table = read_json(P4A_OUT / "hadronic_lineshape_input_table.json")
    efficiency_inputs = read_json(PHASE3_OUT / "hadronic_efficiency_inputs_corrected_scope.json")
    rows = assigned_rows(input_table)
    row_counts = scan_partial_row_counts(rows)
    scenarios = correction_scenarios(input_table, efficiency_inputs)
    inputs = build_candidate_inputs(rows, row_counts, scenarios)
    scan_inputs = build_scan_group_inputs(inputs, row_counts, scenarios)
    covariance = covariance_for_scenario(scan_inputs, PRIMARY_DIAGNOSTIC_SCENARIO)
    fit = fit_diagnostic(scan_inputs, covariance, PRIMARY_DIAGNOSTIC_SCENARIO)
    status = gate_status(inputs, scan_inputs, covariance, fit)

    write_json(RESULTS / "hadronic_lineshape_gate_inputs.json", inputs)
    write_csv(inputs)
    write_json(RESULTS / "hadronic_lineshape_scan_group_inputs.json", scan_inputs)
    write_scan_group_csv(scan_inputs)
    write_json(RESULTS / "hadronic_lineshape_gate_covariance.json", covariance)
    write_json(RESULTS / "hadronic_lineshape_fit_diagnostic.json", fit)
    write_json(RESULTS / "hadronic_lineshape_gate_status.json", status)
    write_artifact(inputs, scan_inputs, covariance, fit, status)


if __name__ == "__main__":
    main()
