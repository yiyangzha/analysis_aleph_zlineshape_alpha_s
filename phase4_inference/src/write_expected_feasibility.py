from __future__ import annotations

import json
import logging
import re
from pathlib import Path
from textwrap import dedent

from rich.logging import RichHandler

from aleph_ep_99_104_inputs import ALEPH_EP_99_104_INPUTS


logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    handlers=[RichHandler(rich_tracebacks=True)],
)
log = logging.getLogger(__name__)

ROOT = Path(__file__).resolve().parents[2]
PHASE4 = Path(__file__).resolve().parents[1]
OUT = PHASE4 / "4a_expected" / "outputs"
ALEPH_INPUTS = OUT / "aleph_ep_99_104_inputs.json"
ALEPH_MAPPING = OUT / "aleph_ep_99_104_mapping.json"

STRATEGY = ROOT / "phase1_strategy" / "outputs" / "STRATEGY.md"
EXPLORATION = ROOT / "phase2_exploration" / "outputs" / "EXPLORATION.md"
SELECTION = ROOT / "phase3_selection" / "outputs" / "SELECTION.md"
BLOCKERS_JSON = ROOT / "phase3_selection" / "outputs" / "strategy_blockers.json"
RECOVERY_JSON = ROOT / "phase3_selection" / "outputs" / "recovery_status.json"
RETRIEVAL_LOG = ROOT / "retrieval_log.md"
CONVENTIONS = ROOT / "conventions" / "extraction.md"
COMMITMENTS = ROOT / "COMMITMENTS.md"


def read_json(path: Path) -> dict:
    return json.loads(path.read_text())


def write_json(path: Path, payload: object) -> None:
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")


def md_table(headers: list[str], rows: list[list[str]]) -> str:
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join(["---"] * len(headers)) + " |",
    ]
    lines.extend("| " + " | ".join(row) + " |" for row in rows)
    return "\n".join(lines)


def table4_rows_by_year() -> dict[int, list[dict[str, object]]]:
    rows = ALEPH_EP_99_104_INPUTS["tables"]["table4_data_sample"]
    by_year: dict[int, list[dict[str, object]]] = {}
    for row in rows:
        year = int(row["year"])
        by_year.setdefault(year, []).append(row)
    return by_year


def build_aleph_mapping(recovery: dict) -> dict[str, object]:
    by_year = table4_rows_by_year()
    file_mappings: list[dict[str, object]] = []
    for file_name, summary in recovery["local_value_summary"].items():
        if not file_name.startswith("LEP1Data"):
            continue
        match = re.search(r"Data(\d{4})", file_name)
        if match is None:
            continue
        year = int(match.group(1))
        paper_rows = by_year.get(year, [])
        energy_summary = summary["t"]["energy_summary"]
        energy_counts = {
            float(energy): int(count)
            for energy, count in energy_summary["counts"].items()
        }
        assigned_counts = {str(row["name"]): 0 for row in paper_rows}
        residual_examples: list[dict[str, object]] = []
        weighted_residuals: list[tuple[float, int]] = []
        max_residual = 0.0
        for energy, count in energy_counts.items():
            nearest = min(
                paper_rows,
                key=lambda row: abs(energy - float(row["sqrt_s_gev"])),
            )
            residual = abs(energy - float(nearest["sqrt_s_gev"]))
            max_residual = max(max_residual, residual)
            assigned_counts[str(nearest["name"])] += count
            weighted_residuals.append((residual, count))
            residual_examples.append(
                {
                    "energy_gev": energy,
                    "entries": count,
                    "nearest_table4_name": nearest["name"],
                    "nearest_table4_sqrt_s_gev": nearest["sqrt_s_gev"],
                    "residual_gev": residual,
                }
            )
        total_entries = sum(energy_counts.values())
        assigned_entries = sum(assigned_counts.values())
        sorted_residuals = sorted(weighted_residuals)
        cumulative = 0
        residual_p95 = 0.0
        target = 0.95 * total_entries
        for residual, count in sorted_residuals:
            cumulative += count
            if cumulative >= target:
                residual_p95 = residual
                break
        file_mappings.append(
            {
                "file": file_name,
                "year": year,
                "local_energy_min_gev": energy_summary["min_energy"],
                "local_energy_max_gev": energy_summary["max_energy"],
                "local_unique_energy_values": energy_summary["unique_energy_values"],
                "local_entries_with_energy": total_entries,
                "nearest_table4_assignment_event_counts": assigned_counts,
                "entries_assigned_to_nearest_table4_point": assigned_entries,
                "assigned_fraction": assigned_entries / total_entries if total_entries else 0.0,
                "residual_p95_gev": residual_p95,
                "max_residual_gev": max_residual,
                "largest_residual_examples": sorted(
                    residual_examples,
                    key=lambda item: float(item["residual_gev"]),
                    reverse=True,
                )[:5],
                "table4_rows_same_year": [
                    {
                        "name": row["name"],
                        "sqrt_s_gev": row["sqrt_s_gev"],
                        "luminosity_nb_inv": row["luminosity_nb_inv"],
                        "luminosity_status": row["luminosity_status"],
                    }
                    for row in paper_rows
                ],
            }
        )

    return {
        "source": "ALEPH CERN-EP-99-104 Table 4 mapped to local Phase 3 Energy metadata by year and nearest centre-of-mass energy.",
        "no_luminosity_fit_or_event_count_luminosity_derivation": True,
        "file_mappings": file_mappings,
        "conclusion": (
            "Published ALEPH luminosity and beam-energy inputs are recovered from the PDF and can be nearest-assigned by year/energy to the local Energy metadata, "
            "but the mapping is not yet a complete measurement input. Residuals in merged 1994 and 1995 files show that exact period labels are still needed, "
            "1994 and 1995 include indicative luminosity rows, the Ref. 41 full covariance material was not recovered, lepton-channel inputs are still absent, "
            "and off-peak detector-level modelling remains blocked."
        ),
    }


def source_recovery_summary(mapping: dict[str, object]) -> dict[str, object]:
    file_mappings = mapping["file_mappings"]
    assigned = sum(int(item["entries_assigned_to_nearest_table4_point"]) for item in file_mappings)
    total = sum(int(item["local_entries_with_energy"]) for item in file_mappings)
    max_residual = max(float(item["max_residual_gev"]) for item in file_mappings)
    return {
        "status": "published_pdf_inputs_transcribed_mapping_partial",
        "source_tables": {
            "table2_energy_covariance": "transcribed",
            "table4_energies_luminosities": "transcribed",
            "table5_luminosity_systematics": "transcribed",
            "table6_correlated_luminosity_systematics": "transcribed",
            "table7_luminosity_correlation_coefficients": "transcribed",
            "table21_cross_sections_local_years": "transcribed_for_context_not_used_in_fit",
        },
        "mapping_test": {
            "method": "nearest same-year Table 4 scan point assigned to each local Energy metadata value",
            "assigned_entries": assigned,
            "total_entries": total,
            "assigned_fraction": assigned / total if total else 0.0,
            "files_tested": len(file_mappings),
            "max_residual_gev": max_residual,
        },
        "remaining_limitations": [
            "local files are merged and do not carry the full paper period labels needed for an unambiguous luminosity assignment",
            "Ref. 41 complementary full covariance material was pursued but not recovered",
            "Table 2 covariance content is transcribed but not converted into an active numerical covariance",
            "lepton-channel samples, labels, and published per-channel counts remain missing",
            "off-peak detector-level MC or a validated acceptance-versus-energy correction remains missing",
        ],
    }


def strategy_decisions() -> list[dict[str, str]]:
    return [
        {
            "id": "D1",
            "commitment": "Do not derive luminosity from the same event counts and theory cross sections.",
            "status": "implemented",
            "phase4a_status": "Implemented as a hard guard: no luminosity is derived and no absolute result is quoted.",
            "evidence": "STRATEGY.md [D1]; strategy_blockers.json blocks absolute measurements without independent luminosity and beam energy.",
        },
        {
            "id": "D2",
            "commitment": "Extract N_nu through the invisible-width method.",
            "status": "blocked",
            "phase4a_status": "Blocked because sigma0_had and R_l inputs cannot be measured from available files.",
            "evidence": "strategy_blockers.json has can_quote_M_Z_Gamma_Z_sigma0_had=false and can_quote_R_l_N_nu_alpha_s=false.",
        },
        {
            "id": "D3",
            "commitment": "Extract alpha_s(M_Z) through N4LO QCD corrections to R_l.",
            "status": "blocked",
            "phase4a_status": "Blocked because R_l is not recoverable and exact QCD/EW inputs remain downstream retrieval requirements.",
            "evidence": "STRATEGY.md [D3], [D10]; strategy_blockers.json blocks R_l, N_nu, alpha_s(M_Z).",
        },
        {
            "id": "D4",
            "commitment": "Use ALEPH 1999 and LEP EWWG 2006 as binding validation targets.",
            "status": "implemented",
            "phase4a_status": "Implemented by preserving those references as validation targets, without quoting local expected results.",
            "evidence": "STRATEGY.md reference table; retrieval_log.md Phase 1 source checks.",
        },
        {
            "id": "D5",
            "commitment": "Do not proceed as if four physics channels are selectable from local aftercut files alone.",
            "status": "implemented",
            "phase4a_status": "Implemented as a hard guard: four-channel extraction is not attempted.",
            "evidence": "EXPLORATION.md lepton-channel recoverability failure; SELECTION.md original-measurement decision.",
        },
        {
            "id": "D6",
            "commitment": "Treat MVA-based four-channel classification as infeasible unless external labels or samples are recovered.",
            "status": "implemented",
            "phase4a_status": "Implemented: no MVA, migration matrix, or four-channel classifier is built.",
            "evidence": "SELECTION.md targeted recovery checks and method-health assessment.",
        },
        {
            "id": "D7",
            "commitment": "Treat R_l as the nominal counting-ratio extraction only if missing channel inputs are recovered.",
            "status": "blocked",
            "phase4a_status": "Blocked because inclusive/leptonic samples or published per-channel counts remain missing.",
            "evidence": "strategy_blockers.json first blocking input; recovery_status.json inclusive_or_leptonic_sample_availability.",
        },
        {
            "id": "D8",
            "commitment": "Attempt lineshape fitting only after multiple scan points and independent luminosities and beam energies are recovered.",
            "status": "blocked",
            "phase4a_status": "Partially recovered: ALEPH CERN-EP-99-104 Tables 2, 4, 5-7, and local-year Table 21 rows are transcribed and mapping-tested, but the mapping/covariance package is not measurement-ready and off-peak detector modelling remains absent.",
            "evidence": "aleph_ep_99_104_inputs.json; aleph_ep_99_104_mapping.json; strategy_blockers.json fourth blocking input.",
        },
        {
            "id": "D9",
            "commitment": "Do not use direct missing-energy counting as the nominal N_nu path.",
            "status": "implemented",
            "phase4a_status": "Implemented: no missing-energy N_nu result or proxy is quoted.",
            "evidence": "STRATEGY.md [D9]; Phase 4a expected diagnostics contain no N_nu result.",
        },
        {
            "id": "D10",
            "commitment": "Do not substitute event-shape alpha_s for the requested R_l-based extraction.",
            "status": "implemented",
            "phase4a_status": "Implemented: no event-shape alpha_s calculation or result is produced.",
            "evidence": "STRATEGY.md [D10]; Phase 4a expected diagnostics contain no alpha_s result.",
        },
        {
            "id": "D11",
            "commitment": "Size systematic variations from measured or cited uncertainties, not arbitrary inflations.",
            "status": "implemented",
            "phase4a_status": "Implemented as a guard: no systematic variation is invented while the measurement model is blocked.",
            "evidence": "AGENTS.md and methodology/03-phases.md systematic variation sizing rule.",
        },
        {
            "id": "D12",
            "commitment": "Use the electron channel in nominal R_l only if Bhabha and s/t-interference correction and covariance are implemented.",
            "status": "blocked",
            "phase4a_status": "Blocked with the rest of the lepton-channel extraction.",
            "evidence": "STRATEGY.md [D12]; strategy_blockers.json missing lepton samples and labels.",
        },
        {
            "id": "D13",
            "commitment": "Use archived ALEPH MC as detector-level correction source and independent generators only for model comparison.",
            "status": "blocked",
            "phase4a_status": "Downscoped for Phase 4a because no detector-level correction chain or corrected observable can be activated.",
            "evidence": "SELECTION.md says correction factors are not built; strategy_blockers.json blocks off-peak detector modelling.",
        },
        {
            "id": "D14",
            "commitment": "Require a machine-readable luminosity and beam-energy table before quoting absolute cross sections or lineshape parameters.",
            "status": "blocked",
            "phase4a_status": "Partially satisfied by the new machine-readable PDF transcription, but still blocked for quoting absolute results because mapping, covariance completeness, channel inputs, and off-peak detector modelling are incomplete.",
            "evidence": "aleph_ep_99_104_inputs.json; aleph_ep_99_104_mapping.json; expected_diagnostics.json can_quote.M_Z_Gamma_Z_sigma0_had=false.",
        },
        {
            "id": "D15",
            "commitment": "Preserve the original measurement goal if inputs are recovered; do not redefine success around hadronic-only diagnostics.",
            "status": "implemented",
            "phase4a_status": "Implemented: Phase 4a labels the original measurement blocked instead of replacing it.",
            "evidence": "SELECTION.md summary and open issues; this INFERENCE_EXPECTED.md blocker matrix.",
        },
    ]


def extraction_commitments() -> list[dict[str, str]]:
    blocked = "Blocked because the nominal four-channel/counting or lineshape model cannot be constructed from current inputs."
    return [
        ("MC pseudo-data for Phase 4a", "blocked", blocked),
        ("Fixed random seed", "not_applicable", "Not used in Phase 4a because no pseudo-data generation or subsampling is performed."),
        ("Per-subperiod granularity", "blocked", "Published ALEPH period/scan-point luminosity and energy rows are now transcribed, but local merged files do not carry enough period labels for a complete per-period extraction."),
        ("Counting vs likelihood extraction", "blocked", blocked),
        ("Uncertainty propagation", "blocked", "No result, covariance, or transformed quantity exists to propagate."),
        ("Efficiency binning", "blocked", "No four-channel efficiency or acceptance model can be defined."),
        ("Data-derived calibration or scale factors", "blocked", "No independent control sample or PID mapping exists for the missing lepton channels."),
        ("Calibration independence", "implemented", "Implemented as a guard: no back-substitution or circular calibration is used."),
        ("Tag/selection efficiency", "blocked", blocked),
        ("Efficiency correlation", "blocked", blocked),
        ("MC efficiency model", "blocked", "Single-energy local MC cannot support scan-dependent detector corrections."),
        ("Non-signal contamination", "blocked", "No signal-region category model or background-control model can be built."),
        ("Background composition", "blocked", "No category background mixture exists without lepton samples and labels."),
        ("Hadronization model", "blocked", "No corrected hadronic or R_l observable exists for generator comparison."),
        ("Physics parameters", "blocked", "External parameter variations are not meaningful without an active extraction formula."),
        ("Flavour composition", "blocked", "No hadronic/leptonic migration model exists."),
        ("Production fractions", "blocked", "No external production fractions enter an active model."),
        ("Independent closure test", "blocked", "A closure test would be tautological or impossible without labels and independent inputs."),
        ("Parameter sensitivity table", "blocked", "No model parameters enter an active extraction."),
        ("Operating point stability", "not_applicable", "Phase 3 operating points were diagnostic only; Phase 4a has no measurement operating point."),
        ("Per-subperiod consistency", "blocked", "No extracted result exists to compare across periods."),
        ("10% diagnostic sensitivity", "blocked", "Deferred until a valid expected model exists; Phase 4b cannot proceed while Phase 4a is blocked."),
    ]


def reference_systematics() -> list[dict[str, str]]:
    rows = [
        ("Luminosity", "Required", "ALEPH/LEP/OPAL/L3 method context", "Partially recovered: ALEPH PDF luminosity rows and luminosity systematic/correlation tables are machine-readable locally, but period mapping and full covariance completeness remain incomplete."),
        ("Beam energy", "Required", "ALEPH/LEP/OPAL/L3 method context", "Partially recovered: ALEPH PDF centre-of-mass energies and scan-point energy covariance content are machine-readable locally, but the full active covariance/mapping package remains incomplete."),
        ("Selection efficiency and acceptance", "Required", "ALEPH/LEP/OPAL/L3 method context", "Blocked for the full measurement; only hadronic diagnostics exist."),
        ("Lepton ID, category migration, and Bhabha treatment", "Required", "ALEPH/LEP/L3 method context", "Blocked: lepton samples, labels, PID mapping, and electron-channel corrections are missing."),
        ("Background normalization and composition", "Required", "ALEPH/LEP/OPAL/L3 method context", "Blocked: no channel model or control-region model can be built."),
        ("ISR, FSR, and electroweak radiative corrections", "Required", "LEP pseudo-observable method context", "Blocked: no corrected cross sections or R_l input exist."),
        ("Hadronization and QCD model for alpha_s", "Required", "ALEPH/PDG/QCD references", "Blocked: R_l is unavailable, so no alpha_s inversion is attempted."),
        ("MC statistics", "Required when efficiencies/backgrounds are derived", "Reference analyses propagate finite simulated samples", "Blocked: no efficiency or background estimate is derived."),
        ("Correlated covariance and fit model", "Required", "LEP EWWG and final lineshape analyses", "Blocked: no valid likelihood or chi2 model exists."),
    ]
    return [
        {
            "source": source,
            "conventions": conventions,
            "references": references,
            "this_analysis": status,
        }
        for source, conventions, references, status in rows
    ]


def build_blocker_matrix(strategy_blockers: dict, recovery: dict, aleph_recovery: dict[str, object]) -> list[dict[str, str]]:
    evidence_by_input = {
        "inclusive or leptonic event samples, or published per-channel counts": (
            "Phase 2 reports no strict two-charged data events and only diagnostic low-multiplicity seeds; "
            "Phase 3 reports no local leptonic sample filenames and no published per-channel counts recovered."
        ),
        "validated q qbar/e/mu/tau labels or authoritative PID/lepton-ID mapping": (
            "Phase 2 and Phase 3 report process=-1 in reconstructed and generator trees and no authoritative compact-pid mapping."
        ),
        "independent luminosity and beam-energy table with uncertainties/correlations": (
            "Phase 4a fixer transcribed ALEPH CERN-EP-99-104 Tables 2, 4, 5-7, and local-year Table 21 rows into "
            "aleph_ep_99_104_inputs.json and mapped Table 4 to local Energy metadata in aleph_ep_99_104_mapping.json. "
            "The source is therefore partially recovered, but the mapping/covariance package is incomplete."
        ),
        "off-peak detector-level MC or validated acceptance-versus-energy correction": (
            "Recovery JSON records data energy coverage across the scan while local detector-level MC has one reconstructed energy value."
        ),
    }
    exact_by_input = {
        "inclusive or leptonic event samples, or published per-channel counts": (
            "Inclusive or channel-specific event records, or citable per-energy/per-period counts for hadronic, e+e-, mu+mu-, and tau+tau- channels, "
            "with selection definitions, backgrounds, efficiencies, and covariance."
        ),
        "validated q qbar/e/mu/tau labels or authoritative PID/lepton-ID mapping": (
            "Authoritative ALEPH archive documentation mapping compact pid values and/or event labels to q qbar, e+e-, mu+mu-, tau+tau-, "
            "plus validation of channel purity or contamination."
        ),
        "independent luminosity and beam-energy table with uncertainties/correlations": (
            "A reviewed conversion of the transcribed ALEPH luminosity/energy/correlation material into the exact local period bins, "
            "including full covariance material from the paper's complementary Ref. 41 source or an equivalent published source."
        ),
        "off-peak detector-level MC or validated acceptance-versus-energy correction": (
            "Detector-level MC at the scan energies, or a measured/cited acceptance-versus-energy correction with uncertainty and closure evidence."
        ),
    }
    matrix = []
    for item in strategy_blockers["blocking_inputs"]:
        status = item["status"]
        if item["input"] == "independent luminosity and beam-energy table with uncertainties/correlations":
            status = str(aleph_recovery["status"])
        matrix.append(
            {
                "required_input": item["input"],
                "status": status,
                "needed_for": item["needed_for"],
                "evidence": evidence_by_input[item["input"]],
                "exact_input_required": exact_by_input[item["input"]],
            }
        )
    matrix.append(
        {
            "required_input": "Exact R_l to alpha_s(M_Z) theory contract",
            "status": "blocked_after_R_l",
            "needed_for": "alpha_s(M_Z)",
            "evidence": "STRATEGY.md lists exact N4LO coefficients, EW normalization, mass, singlet, EW-QCD, and inversion checks as Phase 4 retrieval inputs.",
            "exact_input_required": "Cited formula and coefficients, electroweak normalization, mass/singlet/mixed corrections, uncertainties, and independent numerical validation.",
        }
    )
    return matrix


def build_expected_diagnostics(strategy_blockers: dict, recovery: dict, aleph_recovery: dict[str, object]) -> dict:
    recovery_checks = []
    for check in strategy_blockers["recovery_checks"]:
        item = dict(check)
        if item["name"] == "independent_luminosity_and_beam_energy_table":
            item["status"] = "partially_recovered_but_blocked"
            item["evidence"] = "ALEPH CERN-EP-99-104 PDF tables transcribed and mapped; full period/covariance package incomplete."
        recovery_checks.append(item)
    return {
        "scope": "Phase 4a expected-results feasibility, not a physics-result extraction.",
        "can_quote": {
            "M_Z_Gamma_Z_sigma0_had": strategy_blockers["can_quote_M_Z_Gamma_Z_sigma0_had"],
            "R_l_N_nu_alpha_s": strategy_blockers["can_quote_R_l_N_nu_alpha_s"],
        },
        "physics_results": {
            "M_Z": None,
            "Gamma_Z": None,
            "sigma0_had": None,
            "R_l": None,
            "N_nu": None,
            "alpha_s_M_Z": None,
        },
        "reason_no_expected_results": (
            "The inputs required to construct the nominal Asimov model are absent; producing expected values would require circular luminosity, "
            "unvalidated channel categories, or invented correction factors."
        ),
        "recovery_checks": recovery_checks,
        "aleph_source_recovery": aleph_recovery,
        "local_diagnostics_from_prior_phases": {
            "data_energy_min": recovery["data_energy_status"]["min_energy"],
            "data_energy_max": recovery["data_energy_status"]["max_energy"],
            "data_unique_energy_values": recovery["data_energy_status"]["unique_energy_values"],
            "mc_energy_min": recovery["mc_energy_status"]["min_energy"],
            "mc_energy_max": recovery["mc_energy_status"]["max_energy"],
            "mc_unique_energy_values": recovery["mc_energy_status"]["unique_energy_values"],
            "local_auxiliary_candidates": len(recovery["local_auxiliary_candidates"]),
        },
        "systematics_propagated": [],
        "closure_tests": [],
        "figures_produced": [],
    }


def write_commitments_file(decisions: list[dict[str, str]], conventions: list[dict[str, str]]) -> None:
    if COMMITMENTS.exists():
        log.info("Preserving existing %s", COMMITMENTS)
        return
    lines = [
        "# Commitments Tracking",
        "",
        "Created at Phase 4a because the root `COMMITMENTS.md` file was absent at Phase 4a start.",
        "",
        "Status codes: `[x]` means resolved or enforced in the current blocked scope; `[D]` means formally downscoped or blocked with documented evidence. These entries must be revisited if the missing inputs are recovered.",
        "",
        "## Strategy Decisions",
        "",
    ]
    for decision in decisions:
        box = "[x]" if decision["status"] == "implemented" else "[D]"
        lines.append(f"- {box} {decision['id']}: {decision['commitment']} -- {decision['phase4a_status']} Evidence: {decision['evidence']}")
    lines.extend(["", "## Extraction Convention and Strategy Will-Implement Items", ""])
    for item in conventions:
        status = item["status"]
        box = "[x]" if status == "implemented" or status == "not_applicable" else "[D]"
        lines.append(f"- {box} Extraction: {item['source']} -- {item['phase4a_status']} Evidence: {item['evidence']}")
    COMMITMENTS.write_text("\n".join(lines) + "\n")


def build_artifact(
    strategy_blockers: dict,
    recovery: dict,
    decisions: list[dict[str, str]],
    conventions: list[dict[str, str]],
    references: list[dict[str, str]],
    blocker_matrix: list[dict[str, str]],
    expected_diagnostics: dict,
    aleph_mapping: dict[str, object],
    aleph_recovery: dict[str, object],
) -> str:
    decision_rows = [
        [
            d["id"],
            d["commitment"],
            d["status"],
            d["phase4a_status"],
            d["evidence"],
        ]
        for d in decisions
    ]
    convention_rows = [
        [
            c["source"],
            c["status"],
            c["phase4a_status"],
            c["evidence"],
        ]
        for c in conventions
    ]
    reference_rows = [
        [
            r["source"],
            r["conventions"],
            r["references"],
            r["this_analysis"],
        ]
        for r in references
    ]
    blocker_rows = [
        [
            b["required_input"],
            b["status"],
            b["needed_for"],
            b["evidence"],
            b["exact_input_required"],
        ]
        for b in blocker_matrix
    ]
    recovery_rows = [
        [
            check["name"],
            check["status"],
        ]
        for check in strategy_blockers["recovery_checks"]
    ]
    for row in recovery_rows:
        if row[0] == "independent_luminosity_and_beam_energy_table":
            row[1] = "partially_recovered_but_blocked"
    diagnostics_rows = [
        ["Data energy range", f'{recovery["data_energy_status"]["min_energy"]} to {recovery["data_energy_status"]["max_energy"]} GeV', "Phase 3 recovery_status.json"],
        ["Data unique reconstructed-energy values", str(recovery["data_energy_status"]["unique_energy_values"]), "Phase 3 recovery_status.json"],
        ["MC energy range", f'{recovery["mc_energy_status"]["min_energy"]} to {recovery["mc_energy_status"]["max_energy"]} GeV', "Phase 3 recovery_status.json"],
        ["MC unique reconstructed-energy values", str(recovery["mc_energy_status"]["unique_energy_values"]), "Phase 3 recovery_status.json"],
        ["Local auxiliary candidates for luminosity/PID mapping", str(len(recovery["local_auxiliary_candidates"])), "Phase 3 recovery_status.json"],
        ["Can quote absolute lineshape observables", str(strategy_blockers["can_quote_M_Z_Gamma_Z_sigma0_had"]), "Phase 3 strategy_blockers.json"],
        ["Can quote R_l, N_nu, or alpha_s(M_Z)", str(strategy_blockers["can_quote_R_l_N_nu_alpha_s"]), "Phase 3 strategy_blockers.json"],
        ["ALEPH PDF luminosity/beam-energy source recovery", str(aleph_recovery["status"]), "aleph_ep_99_104_inputs.json"],
        ["ALEPH Table 4 nearest-assigned entries", f'{aleph_recovery["mapping_test"]["assigned_entries"]} / {aleph_recovery["mapping_test"]["total_entries"]}', "aleph_ep_99_104_mapping.json"],
    ]
    aleph_table_rows = [
        ["Table 2", "Energy covariance content for 1993-1995 scan points", "transcribed with printed square convention preserved", "PDF page 17"],
        ["Table 4", "Luminosity-weighted centre-of-mass energies and integrated luminosities", "transcribed for 1990-1995", "PDF page 19"],
        ["Tables 5-7", "Luminosity systematic uncertainties and correlations", "transcribed", "PDF pages 25-27"],
        ["Table 21", "Hadronic and leptonic cross sections for local 1992-1995 years", "transcribed for source context; not used in a fit", "PDF page 75"],
        ["Ref. 41 pointer", "Complementary full cross-section/covariance material", "pursued but not recovered: redirects or HTTP 403", "reference list page 95"],
    ]
    mapping_rows = [
        [
            item["file"],
            str(item["year"]),
            f'{item["local_energy_min_gev"]:.6f} to {item["local_energy_max_gev"]:.6f}',
            f'{item["entries_assigned_to_nearest_table4_point"]} / {item["local_entries_with_energy"]}',
            f'{item["residual_p95_gev"]:.3f}',
            f'{item["max_residual_gev"]:.3f}',
        ]
        for item in aleph_mapping["file_mappings"]
    ]

    artifact = dedent(
        f"""
        # Phase 4a Expected Inference: Blocked-Method Feasibility Artifact

        ## Summary

        Phase 4a does not produce expected values for $M_Z$, $\\Gamma_Z$, $\\sigma^0_{{had}}$, $R_l$, $N_\\nu$, or $\\alpha_s(M_Z)$. The full requested ALEPH Z-lineshape and $R_l$-based $\\alpha_s(M_Z)$ extraction remains blocked by missing inputs already established in Phase 2 and Phase 3. This artifact preserves the requested measurement goal, records which Phase 4a requirements are implementable, and formally carries the blocked status forward for the note writer and review panel.

        No real-data result is computed in this Phase 4a artifact. No luminosity is derived from local event counts, no event-shape $\\alpha_s$ substitute is introduced, and no correction factors, response matrices, closure tests, or likelihoods are fabricated from unavailable channel labels, lepton samples, luminosity tables, or off-peak detector simulation.

        ## Inputs And Provenance

        This artifact is generated from prior phase artifacts and machine-readable recovery outputs:

        - `phase1_strategy/outputs/STRATEGY.md`, including decisions [D1]-[D15], the Phase 4 formula contract, reference-analysis targets, and the extraction-convention enumeration.
        - `phase2_exploration/outputs/EXPLORATION.md`, which establishes the lepton-channel recoverability failure in the local `aftercut` ntuples.
        - `phase3_selection/outputs/SELECTION.md`, `strategy_blockers.json`, and `recovery_status.json`, which record the targeted recovery checks and current blocker state.
        - `phase4_inference/4a_expected/outputs/aleph_ep_99_104_inputs.json`, a Phase 4a machine-readable transcription of ALEPH CERN-EP-99-104 Tables 2, 4, 5-7, and local-year Table 21 rows.
        - `phase4_inference/4a_expected/outputs/aleph_ep_99_104_mapping.json`, which maps the transcribed Table 4 scan points to local `Energy` metadata by year and nearest centre-of-mass energy.
        - `retrieval_log.md`, which records that RAG tools were unavailable, the Phase 3 public-source search did not recover machine-readable ALEPH luminosity/beam-energy inputs, and the Phase 4a fixer subsequently transcribed the relevant ALEPH PDF tables.
        - `conventions/extraction.md`, because the requested analysis is an extraction/counting measurement.

        Public references are used only through sources already recorded in `STRATEGY.md` and `retrieval_log.md`: ALEPH final Zedometry, the LEP/SLD Electroweak Working Group final Z-resonance combination, OPAL and L3 method-context references, PDG QCD context, and the Baikov-Chetyrkin-Kuehn/Rittinger QCD papers. This artifact intentionally does not introduce new numeric constants beyond values traceable to prior machine-readable artifacts.

        ## Current Phase 4a Status

        {md_table(["Check", "Value", "Evidence"], diagnostics_rows)}

        Recovery checks from Phase 3:

        {md_table(["Recovery check", "Status"], recovery_rows)}

        These diagnostics are not expected physics results. They are feasibility diagnostics showing why the nominal expected-results model cannot be constructed honestly.

        ## ALEPH Luminosity And Beam-Energy Source Recovery

        The Phase 4a fixer recovered the relevant published ALEPH luminosity and beam-energy material from CERN-EP-99-104. The recovery changes the luminosity/beam-energy row from "not recovered" to "published PDF inputs transcribed; mapping/covariance incomplete." It does not make the full measurement viable by itself, and no luminosity is derived from local event counts.

        {md_table(["Source table", "Content", "Phase 4a status", "Source location"], aleph_table_rows)}

        The local mapping test uses only the local `Energy` metadata to check whether the transcribed Table 4 scan points align with the local files. It nearest-assigns each local energy value to a same-year Table 4 scan point and records residuals. It does not fit a lineshape, compare event counts to cross sections, or infer luminosity.

        {md_table(["Local file", "Year", "Local Energy range [GeV]", "Nearest-assigned entries", "Residual p95 [GeV]", "Max residual [GeV]"], mapping_rows)}

        The mapping supports a partial source-recovery status: the published energies and luminosities align with the local year/energy metadata for almost all local entries, but the local files are merged and do not carry the exact paper period labels. The 1994 `peak-no-sical` and 1995 `peak-pre-scan` rows are explicitly labelled as indicative luminosities in the paper, and the paper's Ref. 41 complementary covariance material was pursued but not recovered. Therefore D8 and D14 remain blocked for result quotation until the period mapping and covariance package are completed and reviewed.

        ## Blocker Matrix

        {md_table(["Required input", "Status", "Needed for", "Evidence", "Exact input required to unblock"], blocker_rows)}

        ## Strategy Decision Traceability

        {md_table(["Decision", "Commitment", "Status", "Phase 4a disposition", "Evidence"], decision_rows)}

        ## Extraction Convention And Strategy Commitment Status

        `conventions/extraction.md` applies to the requested counting and ratio extraction. The table below compares the convention and Phase 1 "Will implement" items to the current Phase 4a status.

        {md_table(["Requirement", "Status", "Phase 4a disposition", "Evidence"], convention_rows)}

        ## Systematic Completeness Relative To Conventions And References

        The requested Phase 4a systematic program cannot be propagated because the measurement model is not constructible. The completeness table therefore marks each source as blocked rather than omitted.

        {md_table(["Source", "Conventions", "Reference analyses", "This analysis"], reference_rows)}

        No systematic variation is assigned a placeholder or arbitrary uncertainty. That is a deliberate implementation of the systematic variation sizing rule: a fake systematic budget would be less honest than a blocked status.

        ## Expected-Results Diagnostics

        The only scientifically meaningful Phase 4a diagnostics are the blocker-status and recovery-status diagnostics above. The expected-results JSON file records all requested physics outputs as `null`:

        - `M_Z`: `null`
        - `Gamma_Z`: `null`
        - `sigma0_had`: `null`
        - `R_l`: `null`
        - `N_nu`: `null`
        - `alpha_s_M_Z`: `null`

        No covariance matrix, nuisance-parameter fit, toy GoF, closure pull, systematic impact table, or per-systematic impact figure is produced. Each of those objects would require an active measurement model and would be misleading with the current inputs.

        ## Formal Downscoping And Blocked-Method Record

        The full-strength approach is the Phase 1 strategy: recover or use inclusive/four-channel samples, independent luminosities and beam energies, detector-level off-peak modelling or a validated acceptance correction, then construct a counting/lineshape model with cited radiative and QCD inputs. Phase 2 and Phase 3 attempted the local recovery and public-source audit steps available in this environment. They found no usable local lepton samples, no validated q qbar/e/mu/tau labels, no authoritative compact-PID mapping, no local luminosity or beam-energy auxiliary files, and no off-peak detector-level MC in the local sample. Phase 4a then strengthened the luminosity/beam-energy source recovery by transcribing the published ALEPH PDF tables and running the mapping test above.

        The impact remains total for the requested Phase 4a physics result: the original measurement cannot produce expected central values, systematic uncertainties, closure tests, or a covariance matrix without violating [D1], [D5], [D7], [D8], [D10], or [D14]. The luminosity/beam-energy blocker is now narrower and better evidenced: published PDF inputs exist locally, but exact period mapping, complete covariance material, channel inputs, and off-peak detector modelling are still absent. The best achievable Phase 4a output is therefore this blocked-method artifact plus machine-readable blocker, commitment, source-recovery, and mapping status files.

        This downscope must be carried into the analysis note explicitly. The note should state that the local archive supports hadronic-Z diagnostics but does not yet support the requested full Z-lineshape, invisible-width, or $R_l$-based $\\alpha_s(M_Z)$ measurement. It should also list the exact missing inputs from the blocker matrix and avoid presenting prior ALEPH/LEP reference values as results of this local analysis.

        ## Machine-Readable Outputs

        - `phase4_inference/4a_expected/outputs/blocker_matrix.json`: exact blocker matrix and inputs required to resume the original measurement.
        - `phase4_inference/4a_expected/outputs/commitment_status.json`: status of strategy decisions, extraction commitments, and reference-analysis systematic categories.
        - `phase4_inference/4a_expected/outputs/expected_diagnostics.json`: explicit null physics-result fields and non-result feasibility diagnostics.
        - `phase4_inference/4a_expected/outputs/aleph_ep_99_104_inputs.json`: transcribed ALEPH PDF luminosity, beam-energy, luminosity-systematic, correlation, and context cross-section inputs.
        - `phase4_inference/4a_expected/outputs/aleph_ep_99_104_mapping.json`: documented local Energy-metadata mapping test against Table 4.
        - `COMMITMENTS.md`: root-level tracking file created because it was missing at Phase 4a start.

        ## Code Reference

        - `pixi run p4a-expected` regenerates this artifact and the support JSON files.
        - `pixi run p4a-check` verifies that forbidden local expected-result fields remain null and that the artifact does not contain common result-claim phrases.
        - `pixi run p4a` runs the Phase 4a generation and check chain.

        ## Open Issues

        - Recover inclusive/leptonic event samples or published per-channel counts by energy and period.
        - Recover validated q qbar/e/mu/tau labels or an authoritative ALEPH compact-PID/lepton-ID mapping.
        - Complete, review, and activate the transcribed ALEPH luminosity and beam-energy material: exact local period mapping, full covariance from Ref. 41 or equivalent published material, and a documented use contract.
        - Recover off-peak detector-level MC or a cited and validated acceptance-versus-energy correction.
        - Recover and validate the exact $R_l \\to \\alpha_s(M_Z)$ theory inputs only after $R_l$ itself becomes measurable.

        Until these inputs are recovered and the strategy is revised and re-reviewed, Phase 4b should not proceed as a 10% unblinding of the original measurement.
        """
    ).strip()
    return "\n".join(
        line[8:] if line.startswith("        ") else line
        for line in artifact.splitlines()
    ) + "\n"


def main() -> None:
    for required in [STRATEGY, EXPLORATION, SELECTION, BLOCKERS_JSON, RECOVERY_JSON, RETRIEVAL_LOG, CONVENTIONS]:
        if not required.exists():
            raise FileNotFoundError(required)

    OUT.mkdir(parents=True, exist_ok=True)
    strategy_blockers = read_json(BLOCKERS_JSON)
    recovery = read_json(RECOVERY_JSON)
    aleph_mapping = build_aleph_mapping(recovery)
    aleph_recovery = source_recovery_summary(aleph_mapping)

    decisions = strategy_decisions()
    conventions = [
        {
            "source": source,
            "status": status,
            "phase4a_status": disposition,
            "evidence": "STRATEGY.md extraction convention enumeration; conventions/extraction.md; Phase 3 blocker outputs.",
        }
        for source, status, disposition in extraction_commitments()
    ]
    references = reference_systematics()
    blocker_matrix = build_blocker_matrix(strategy_blockers, recovery, aleph_recovery)
    expected_diagnostics = build_expected_diagnostics(strategy_blockers, recovery, aleph_recovery)

    commitment_status = {
        "strategy_decisions": decisions,
        "extraction_commitments": conventions,
        "reference_systematics": references,
    }

    write_json(ALEPH_INPUTS, ALEPH_EP_99_104_INPUTS)
    write_json(ALEPH_MAPPING, aleph_mapping)
    write_json(OUT / "blocker_matrix.json", blocker_matrix)
    write_json(OUT / "commitment_status.json", commitment_status)
    write_json(OUT / "expected_diagnostics.json", expected_diagnostics)
    write_commitments_file(decisions, conventions)

    artifact = build_artifact(
        strategy_blockers,
        recovery,
        decisions,
        conventions,
        references,
        blocker_matrix,
        expected_diagnostics,
        aleph_mapping,
        aleph_recovery,
    )
    (OUT / "INFERENCE_EXPECTED.md").write_text(artifact)
    log.info("Wrote Phase 4a expected feasibility artifact to %s", OUT / "INFERENCE_EXPECTED.md")


if __name__ == "__main__":
    main()
