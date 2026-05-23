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
ROOT = PHASE.parent
OUT = PHASE / "outputs"


def read_json(path: Path) -> Any:
    return json.loads(path.read_text())


def fmt(value: Any, digits: int = 4) -> str:
    if value is None:
        return "n/a"
    if isinstance(value, int):
        return f"{value:,}"
    if isinstance(value, float):
        if abs(value) >= 1000:
            return f"{value:,.0f}"
        return f"{value:.{digits}g}"
    return str(value)


def pct(value: Any) -> str:
    if not isinstance(value, (int, float)):
        return "n/a"
    return f"{100.0 * value:.3f}%"


def table(headers: list[str], rows: list[list[Any]]) -> str:
    lines = ["| " + " | ".join(headers) + " |", "| " + " | ".join(["---"] * len(headers)) + " |"]
    for row in rows:
        lines.append("| " + " | ".join(str(item) for item in row) + " |")
    return "\n".join(lines)


def file_yield_rows(yields: dict[str, Any]) -> list[list[Any]]:
    return [
        [
            row["file"],
            fmt(row["entries"]),
            fmt(row["selected_count"]),
            fmt(row["unselected_count"]),
            row["provenance"],
        ]
        for row in yields["file_rows"]
    ]


def scan_group_rows(yields: dict[str, Any]) -> list[list[Any]]:
    return [
        [
            row["local_scan_group"],
            fmt(row["selected_count"]),
            fmt(row["unselected_count"]),
            fmt(row["total_count"]),
            row["provenance"],
        ]
        for row in yields["local_scan_group_rows"]
    ]


def efficiency_rows(efficiency: dict[str, Any]) -> list[list[Any]]:
    return [
        [
            item["name"],
            item["numerator_definition"],
            item["denominator_definition"],
            fmt(item["numerator"]),
            fmt(item["denominator"]),
            pct(item["efficiency"]),
            fmt(item["stat_uncertainty_binomial"], 3),
            item["limitation"],
        ]
        for item in efficiency["efficiency_options"]
    ]


def recompute_rows(thrust: dict[str, Any]) -> list[list[Any]]:
    return [
        [
            item["sample_type"],
            item["file"],
            fmt(item["selected_valid_entries_compared"]),
            fmt(item["median_abs_delta"], 3),
            fmt(item["rms_delta"], 3),
            fmt(item["max_abs_delta"], 3),
            pct(item["fraction_abs_delta_lt_1e_minus_3"]),
            item["validation_status"],
        ]
        for item in thrust["recompute_slice"]["results"]
    ]


def scan_option_rows(comparisons: dict[str, Any]) -> list[list[Any]]:
    rows = []
    for item in comparisons["scan_grouping_options"]:
        rows.append(
            [
                item["option"],
                item["status"],
                item.get("rows", "n/a"),
                item["strength"],
                item["limitation"],
            ]
        )
    return rows


def thrust_option_rows(comparisons: dict[str, Any]) -> list[list[Any]]:
    rows = []
    for item in comparisons["thrust_correction_options"]:
        rows.append(
            [
                item["option"],
                item["status"],
                fmt(item.get("diagonal_fraction"), 3),
                item["phase4_requirement"],
            ]
        )
    return rows


def blocked_rows(blocked: dict[str, Any]) -> list[list[Any]]:
    seeds = blocked["evidence"]["phase2_seed_counts"]
    return [
        ["strict two charged", fmt(seeds["data"].get("strict_two_charged")), fmt(seeds["mc"].get("strict_two_charged"))],
        ["low multiplicity", fmt(seeds["data"].get("low_multiplicity")), fmt(seeds["mc"].get("low_multiplicity"))],
        ["electron PID diagnostic", fmt(seeds["data"].get("electron_pid_seed")), fmt(seeds["mc"].get("electron_pid_seed"))],
        ["muon PID diagnostic", fmt(seeds["data"].get("muon_pid_seed")), fmt(seeds["mc"].get("muon_pid_seed"))],
        ["tau topology diagnostic", fmt(seeds["data"].get("tau_topology_seed")), fmt(seeds["mc"].get("tau_topology_seed"))],
    ]


def build_document() -> str:
    yields = read_json(OUT / "hadronic_yields_corrected_scope.json")
    efficiency = read_json(OUT / "hadronic_efficiency_inputs_corrected_scope.json")
    thrust = read_json(OUT / "thrust_branch_validation_corrected_scope.json")
    comparisons = read_json(OUT / "phase3_comparison_corrected_scope.json")
    blocked = read_json(OUT / "blocked_lepton_evidence_corrected_scope.json")

    response = thrust["response_feasibility"]["t_to_tgen"]
    before = thrust["response_feasibility"]["t_to_tgenBefore"]
    totals = yields["totals"]
    mapping = yields["published_mapping_preparation"]
    branch_map = thrust["branch_map"]

    lines = [
        "# Phase 3 Selection/Processing: Corrected Hadronic and Thrust Scope",
        "",
        "## Summary",
        "",
        f"This corrected-scope Phase 3 artifact supersedes the stale Phase 3 framing that treated the local archive as diagnostics only. The independent four-channel path remains blocked, but the archived hadronic branch is active: Phase 3 now provides selected hadronic yields, near-peak MC efficiency inputs, thrust branch-validation inputs, and preparation-level comparison results for Phase 4a. No final $M_Z$, $\\Gamma_Z$, $\\sigma^0_\\mathrm{{had}}$, $R_l$, $N_\\nu$, or $\\alpha_s(M_Z)$ result is quoted here.",
        "",
        f"The archived-data selected-yield total is {fmt(totals['selected_count'])} selected events out of {fmt(totals['entries'])} reconstructed data events using the stored `passesAll` hadronic archive selection with finite event-level checks. These are counts before luminosity, beam-energy, efficiency, background, covariance, ISR, and Breit-Wigner corrections. Luminosity is not derived from these counts.",
        "",
        "## Input Provenance",
        "",
        table(
            ["Input", "Provenance class", "Phase 3 status", "Phase 4a handoff"],
            [
                ["Hadronic selected yields", "measured from archived data", "prepared", "`hadronic_yields_corrected_scope.json` gives file, year, local-energy, and scan-group counts."],
                ["Hadronic efficiency inputs", "measured from MC", "prepared near peak", "`hadronic_efficiency_inputs_corrected_scope.json` gives numerator/denominator definitions and MC limitations."],
                ["Published luminosities and beam energies", "published external input", mapping["status"], f"Nearest published mapping is preparation-only from `{mapping['source']}`; no count-derived luminosity is used."],
                ["Hadronic backgrounds", "published external input or MC/control input", "not estimated in Phase 3", "Phase 4a must use documented/published fractions or measured control inputs with uncertainties."],
                ["ISR-convoluted Breit-Wigner and thrust theory", "theory input", "not fit in Phase 3", "Phase 4a must cite and implement the theory inputs before quoting parameters."],
                ["Published-input-derived `R_l` and `N_nu`", "published external plus theory input", "allowed only as labelled reference quantities", "Use D21 independence classification; not a local independent measurement."],
            ],
        ),
        "",
        "## Hadronic Selected Yields",
        "",
        "The selected yield definition is the stored reconstructed `t/passesAll` archive flag plus finite `Energy`, `Thrust`, `nParticle`, and `nChargedHadrons` checks. This uses the existing archived hadronic ntuple semantics rather than a newly tuned cut; explicit loose and tight selections from the previous Phase 3 remain cross-check diagnostics only.",
        "",
        table(["File", "Entries", "Selected", "Unselected", "Provenance"], file_yield_rows(yields)),
        "",
        "For scan preparation, the same counts are also grouped by local energy and by a coarse local scan label. The full exact-energy table is machine-readable in `hadronic_yields_corrected_scope.json`; the coarse grouping below is only an inventory summary and is not a final lineshape binning.",
        "",
        table(["Local scan group", "Selected", "Unselected", "Total", "Provenance"], scan_group_rows(yields)),
        "",
        "## MC Hadronic Efficiency Inputs",
        "",
        f"The local detector-level MC is single-energy 1994 MC: {efficiency['mc_energy_coverage']}. The efficiency options below are preparation inputs, not final detector corrections across the off-peak scan. The nominal Phase 4 use must remain near-peak unless a published/cited acceptance-versus-energy correction, off-peak MC, or reviewed reweighting uncertainty is activated.",
        "",
        table(
            ["Option", "Numerator", "Denominator", "n", "N", "Efficiency", "Stat. unc.", "Limitation"],
            efficiency_rows(efficiency),
        ),
        "",
        "No published cross-section back-substitution is used as a nominal efficiency calibration. Comparing counts to published luminosity times a published cross section may be a diagnostic in Phase 4, but it cannot set the central correction for a quoted measurement because that would assume the target cross section.",
        "",
        "## Thrust Branch Validation",
        "",
        "Corrected Phase 1 decision [D19] defines the active event-shape observable as `tau = 1 - Thrust`. Phase 3 validates only the branch mechanics and response preparation; it does not quote unfolded thrust or thrust-based $\\alpha_s(M_Z)$.",
        "",
        table(
            ["Level", "Thrust-like branches"],
            [
                ["reconstructed data `t`", ", ".join(branch_map["reconstructed_t_data"])],
                ["reconstructed MC `t`", ", ".join(branch_map["reconstructed_t_mc"])],
                ["truth MC `tgen`", ", ".join(branch_map["truth_tgen_mc"])],
                ["truth MC `tgenBefore`", ", ".join(branch_map["truth_tgenBefore_mc"])],
            ],
        ),
        "",
        f"Detector-level thrust was recomputed on {fmt(thrust['recompute_slice']['requested_events_per_sample'])} events per documented slice using reconstructed `px`, `py`, and `pz` arrays. The iterative multi-start calculation is a branch-semantics validation, not a replacement for the archived branch.",
        "",
        table(
            ["Sample", "File", "Compared", "Median abs delta", "RMS delta", "Max abs delta", "Abs delta < 1e-3", "Status"],
            recompute_rows(thrust),
        ),
        "",
        f"The `t -> tgen` preparation uses same-file entry-order pairing because local MC `t` and `tgen` entry counts match. With the current tau binning, the selected finite-pair response has {fmt(response['response_entries_in_bins'])} in-bin entries and diagonal fraction {fmt(response['diagonal_fraction'], 3)}, giving preparation status `{response['preparation_status']}`. The `tgenBefore` tree has more entries than `t`; Phase 3 therefore keeps it as a candidate generated-before denominator or unmatched truth population, with status `{before['preparation_status']}`.",
        "",
        "Branch presence and numerical recomputation do not prove neutrino, ISR, FSR, or lifetime-threshold semantics. Phase 4a must either validate those semantics from archive documentation or carry explicit systematics/cross-checks before using a truth tree as the nominal D19 particle-level definition.",
        "",
        "## Active Phase 3 Comparisons",
        "",
        "The corrected strategy requires preparation-level comparisons rather than final inference in Phase 3. These comparisons are summarized below and fully serialized in `phase3_comparison_corrected_scope.json`.",
        "",
        table(["Scan grouping option", "Status", "Rows", "Strength", "Limitation"], scan_option_rows(comparisons)),
        "",
        table(["Thrust correction option", "Status", "Diagonal fraction", "Phase 4 requirement"], thrust_option_rows(comparisons)),
        "",
        "The efficiency and acceptance options are the MC rows in the previous section. For the hadronic lineshape branch, Phase 4a should compare at least the exact local-energy grouping, the coarse scan grouping as a stability diagnostic, and the nearest-published-point assignment after review of the published luminosity and beam-energy inputs.",
        "",
        "## Blocked Independent Lepton Branch",
        "",
        "The corrected scope does not remove the local lepton-channel blocker. It preserves the evidence so Phase 4a does not fabricate local e+e-, mu+mu-, tau+tau-, local `R_l`, local `Gamma_l`, local `N_nu`, or local `R_l`-based $\\alpha_s(M_Z)$ measurements.",
        "",
        table(["Seed or label", "Data", "MC"], blocked_rows(blocked)),
        "",
        f"Blocked quantities: {', '.join(blocked['blocked_quantities'])}. Published-input-derived `R_l` and `N_nu` may appear later only as labelled derived/reference quantities with provenance and D21 independence classification.",
        "",
        "## Method Health Assessment",
        "",
        "- Hadronic selected yields: **prepared** from archived data with explicit selected/unselected counts and provenance labels.",
        "- Hadronic efficiency: **prepared near peak** from MC with numerator/denominator definitions and statistical uncertainties; off-peak use remains limited by single-energy MC.",
        "- Thrust branch validation: **slice recomputation completed** and `t -> tgen` response preparation serialized; final unfolding, closure, stress tests, covariance, and alpha_s extraction remain Phase 4 work.",
        "- Independent local lepton/R_l/Gamma_l branch: **blocked and preserved**.",
        "- Tautology guard: **PASS for Phase 3**. No luminosity, cross section, or lineshape parameter is derived from local counts.",
        "- Figures: no new figures were produced because the requested deliverables are machine-readable preparation inputs and no new visual-only validation failure was encountered. Existing Phase 2/3 plots remain the detector-level data/MC diagnostic evidence.",
        "",
        "## Machine-Readable Outputs",
        "",
        "- `phase3_selection/outputs/hadronic_yields_corrected_scope.json`: selected and unselected hadronic counts by file, year, exact local energy, and coarse scan group, with provenance labels.",
        "- `phase3_selection/outputs/hadronic_efficiency_inputs_corrected_scope.json`: MC numerator/denominator efficiency candidates, binomial statistical uncertainties, tree summaries, and limitations.",
        "- `phase3_selection/outputs/thrust_branch_validation_corrected_scope.json`: thrust-like branch lists, detector-level recomputation slice, `t -> tgen` migration preparation, and `tgenBefore` feasibility evidence.",
        "- `phase3_selection/outputs/phase3_comparison_corrected_scope.json`: active Phase 3 comparison results for scan grouping, efficiency/acceptance, and thrust correction options.",
        "- `phase3_selection/outputs/blocked_lepton_evidence_corrected_scope.json`: preserved independent lepton-channel blocker evidence.",
        "",
        "## Code Reference",
        "",
        "- `pixi run p3-corrected-scope` writes the corrected-scope machine-readable JSON outputs.",
        "- `pixi run p3-corrected-artifact` writes this artifact.",
        "- `pixi run p3` runs the existing Phase 3 chain and then the corrected-scope extension.",
        "- `pixi run all` includes the corrected-scope Phase 3 extension before downstream Phase 4 tasks.",
        "",
        "## Open Issues For Phase 4a",
        "",
        "- Review and activate published ALEPH luminosity, beam-energy, and covariance inputs before any absolute hadronic cross section or lineshape fit.",
        "- Supply documented/published hadronic background fractions or measured control estimates with uncertainties.",
        "- Resolve whether `tgen` or `tgenBefore` best matches the D19 particle-level thrust definition, including ISR, FSR, neutrino inclusion, and stable-particle semantics.",
        "- Run split-sample closure, stress tests, covariance construction, and an alternative correction method before quoting unfolded thrust or thrust-based $\\alpha_s(M_Z)$.",
        "- Keep the independent local lepton/R_l/Gamma_l branch blocked unless new inclusive/leptonic samples, per-channel counts, or validated labels/PID mappings are supplied.",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    output = OUT / "SELECTION_CORRECTED_SCOPE.md"
    output.write_text(build_document())
    log.info("Wrote %s", output)


if __name__ == "__main__":
    main()
