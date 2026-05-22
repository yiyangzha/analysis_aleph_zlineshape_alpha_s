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
PHASE2_OUT = ROOT / "phase2_exploration" / "outputs"

APPROACH_LABELS = {
    "archive_passes_all": "Archive `passesAll`",
    "explicit_loose": "Explicit loose",
    "explicit_tight": "Explicit tight",
}
VARIABLE_ORDER = [
    "n_charged",
    "n_particle",
    "visible_p",
    "miss_p",
    "miss_pt",
    "thrust",
    "sphericity",
    "aplanarity",
]


def read_json(path: Path) -> Any:
    return json.loads(path.read_text())


def fmt_number(value: Any, digits: int = 3) -> str:
    if value is None:
        return "n/a"
    if isinstance(value, int):
        return f"{value:,}"
    if isinstance(value, float):
        if abs(value) >= 1000:
            return f"{value:,.0f}"
        return f"{value:.{digits}g}"
    return str(value)


def fmt_fraction(value: Any) -> str:
    if not isinstance(value, (int, float)):
        return "n/a"
    return f"{100.0 * value:.2f}%"


def table(headers: list[str], rows: list[list[Any]]) -> str:
    output = ["| " + " | ".join(headers) + " |", "| " + " | ".join(["---"] * len(headers)) + " |"]
    for row in rows:
        output.append("| " + " | ".join(str(item) for item in row) + " |")
    return "\n".join(output)


def recovery_rows(recovery: dict[str, Any]) -> list[list[Any]]:
    rows = []
    for check in recovery["checks"]:
        rows.append([check["name"].replace("_", " "), check["status"], "<br>".join(check["evidence"])])
    return rows


def blocker_rows(blockers: dict[str, Any]) -> list[list[Any]]:
    return [
        [item["input"], item["status"], item["needed_for"]]
        for item in blockers["blocking_inputs"]
    ]


def threshold_rows(cutflows: dict[str, Any]) -> list[list[Any]]:
    thresholds = cutflows["thresholds"]
    rows = []
    for level in ("loose", "tight"):
        config = thresholds[level]
        rows.append(
            [
                level,
                fmt_number(config["n_charged_min"]),
                fmt_number(config["visible_p_min"]),
                fmt_number(config["miss_p_max"]),
                fmt_number(config["miss_pt_max"]),
                thresholds["source"],
            ]
        )
    return rows


def comparison_rows(comparison: dict[str, Any]) -> list[list[Any]]:
    rows = []
    for approach, item in comparison["selection_comparison"].items():
        rows.append(
            [
                APPROACH_LABELS[approach],
                fmt_number(item["data_selected"]),
                fmt_fraction(item["data_retention"]),
                fmt_number(item["mc_selected"]),
                fmt_fraction(item["mc_retention"]),
                fmt_number(item["median_diagnostic_chi2_ndf"]),
                item["decision"],
            ]
        )
    return rows


def cutflow_rows(cutflows: dict[str, Any], approach: str) -> list[list[Any]]:
    data_rows = [row for row in cutflows["cutflows"][approach] if row["sample"] == "data"]
    mc_rows = [row for row in cutflows["cutflows"][approach] if row["sample"] == "mc"]
    rows = []
    for data_row, mc_row in zip(data_rows, mc_rows, strict=True):
        rows.append([data_row["label"], fmt_number(data_row["count"]), fmt_number(mc_row["count"])])
    return rows


def monotonic_status(cutflows: dict[str, Any], approach: str, sample: str) -> str:
    counts = [row["count"] for row in cutflows["cutflows"][approach] if row["sample"] == sample]
    return "PASS" if all(b <= a for a, b in zip(counts, counts[1:], strict=False)) else "FAIL"


def variable_rows(variable_quality: dict[str, Any]) -> list[list[Any]]:
    quality = variable_quality["variable_quality"]
    rows = []
    for key in VARIABLE_ORDER:
        item = quality[key]
        rows.append(
            [
                item["label"],
                fmt_number(item["data_entries"]),
                fmt_number(item["mc_entries"]),
                fmt_number(item["chi2_ndf"]),
                item["quality"],
                item["decision"],
            ]
        )
    return rows


def figure_markdown(captions: dict[str, Any]) -> str:
    blocks = []
    for key, info in captions.items():
        label = key.replace("_", "-")
        blocks.append(f"![{info['caption']}]({info['pdf']}){{#fig:phase3-{label}}}")
    return "\n\n".join(blocks)


def convention_rows() -> list[list[str]]:
    return [
        [
            "MC pseudo-data for Phase 4a",
            "Blocked for full measurement",
            "No four-channel efficiencies, labels, or luminosity inputs are available yet.",
        ],
        [
            "Fixed random seed",
            "Not used in Phase 3",
            "No random subsampling or pseudo-data generation is performed.",
        ],
        [
            "Per-subperiod granularity",
            "Partially prepared",
            "Year and energy metadata are retained, but no per-period luminosity table is recovered.",
        ],
        [
            "Counting vs likelihood extraction",
            "Blocked",
            "No extraction is performed because the required channel counts and luminosity inputs are missing.",
        ],
        [
            "Efficiency binning and calibration",
            "Blocked",
            "Hadronic-only diagnostics do not define measurement efficiencies or scale factors.",
        ],
        [
            "Independent closure test",
            "Not applicable to diagnostic scope",
            "A closure test for the requested extraction would be tautological or impossible without labels and independent inputs.",
        ],
        [
            "Operating point stability",
            "Diagnostic only",
            "Loose and tight explicit selections test stability qualitatively, not as a measurement operating point.",
        ],
        [
            "Per-subperiod consistency",
            "Diagnostic only",
            "Data years are retained in JSON outputs; no extracted result exists to compare by subperiod.",
        ],
    ]


def build_document() -> str:
    recovery = read_json(OUT / "recovery_status.json")
    blockers = read_json(OUT / "strategy_blockers.json")
    cutflows = read_json(OUT / "hadronic_cutflows.json")
    comparison = read_json(OUT / "selection_comparison.json")
    variable_quality = read_json(OUT / "variable_quality.json")
    captions = read_json(OUT / "figure_captions.json")
    phase2_yields = read_json(PHASE2_OUT / "yields.json")

    data_entries = phase2_yields["data"]["entries"]
    mc_entries = phase2_yields["mc"]["entries"]
    can_resume = recovery["original_measurement_can_resume_from_available_inputs"]
    resume_text = "yes" if can_resume else "no"

    lines = [
        "# Phase 3 Selection/Processing: Revised ALEPH Z Lineshape Scope",
        "",
        "## Summary",
        "",
        f"Phase 3 follows the revised strategy after Phase 2: the local `aftercut` files are not treated as a four-channel event-count sample. The phase processed {fmt_number(data_entries)} data events and {fmt_number(mc_entries)} reconstructed MC events only for targeted recovery checks and hadronic-only archival diagnostics. The original measurement can resume from the currently available inputs: **{resume_text}**.",
        "",
        "The central decision is conservative. The local files still do not provide inclusive or leptonic samples, validated q qbar/e/mu/tau labels, an authoritative PID/lepton-ID mapping, an independent luminosity and beam-energy table, or off-peak detector-level MC. Therefore Phase 3 does not quote or prepare a claimed independent archive-only measurement of $R_l$, $N_nu$, or $alpha_s(M_Z)$, and it does not quote absolute $M_Z$, $Gamma_Z$, or $sigma^0_had$ measurements.",
        "",
        "## Revised Scope and Blockers",
        "",
        "The Phase 1 strategy revision after Phase 2 is binding for this phase. The original objective remains the desired measurement if the missing inputs are recovered, but success is not redefined around a smaller hadronic-only result.",
        "",
        table(["Required input", "Status", "Needed for"], blocker_rows(blockers)),
        "",
        "If any missing input is recovered later, the strategy must be updated and re-reviewed before the full four-channel selection, correction, and inference path is activated.",
        "",
        "## Targeted Recovery Checks",
        "",
        "The recovery script inspected local files, ROOT tree and branch metadata, local auxiliary-file candidates, branch-value summaries for channel labels and energies, and the Phase 3 public-search audit recorded in `retrieval_log.md`. The RAG corpus tools requested in the analysis methodology remain unavailable in this executor session, so the external component is recorded as public web-search status rather than a corpus query result.",
        "",
        table(["Check", "Status", "Evidence"], recovery_rows(recovery)),
        "",
        "External recovery status: the ALEPH final Zedometry paper at https://cds.cern.ch/record/396345/files/ep-99-104.pdf is available as a reference. The Phase 3 public-source audit in `retrieval_log.md` did not recover a machine-readable per-energy/period luminosity and beam-energy table matching the local files, and HEPData/CERN public searches did not recover an authoritative PID/lepton-ID mapping for the compact archive `pid` values.",
        "",
        "## Original-Measurement Decision",
        "",
        "**Decision: the original measurement cannot proceed from the currently available local inputs.** The local event counts cannot support an independent $R_l$, $N_nu$, or $alpha_s(M_Z)$ extraction because the lepton channels and migration labels are unavailable. The local data energy scan cannot support quoted $M_Z$, $Gamma_Z$, or $sigma^0_had$ measurements because luminosity/beam-energy inputs and off-peak detector modelling remain missing.",
        "",
        "This is not a closure-test failure of a built method; the required method inputs are absent. Phase 4 extraction, correction factors, response matrices, and extraction closure tests are therefore blocked rather than silently omitted.",
        "",
        "## Hadronic Diagnostic Object Definitions",
        "",
        "The diagnostic event record is the reconstructed `t` tree event. The scalar visible-momentum proxy is the event-level sum of reconstructed particle `pmag` values. The other diagnostic variables are `nChargedHadrons`, `nParticle`, `missP`, `missPt`, `Thrust`, `Sphericity`, and `Aplanarity`.",
        "",
        "Three hadronic diagnostic approaches were evaluated on the same data and MC samples. The final diagnostic selection is the stored archive `passesAll` flag because it preserves the ntuple production semantics. The explicit loose and tight selections are cross-checks whose thresholds are derived from quantiles of data events passing `passesAll`; they are not optimized to improve agreement with MC and are not measurement operating points.",
        "",
        table(
            [
                "Selection",
                "n charged min",
                "visible momentum min [GeV]",
                "missing momentum max [GeV]",
                "missing transverse momentum max [GeV]",
                "Threshold source",
            ],
            threshold_rows(cutflows),
        ),
        "",
        "## Approach Comparison",
        "",
        table(
            [
                "Approach",
                "Data selected",
                "Data retention",
                "MC selected",
                "MC retention",
                "Median chi2/ndf",
                "Decision",
            ],
            comparison_rows(comparison),
        ),
        "",
        "The comparison is meaningful only as a diagnostic selection study. The median chi2/ndf values summarize normalized data/MC shape differences across the diagnostic variables; they are not a goodness-of-fit for a physics measurement model.",
        "",
        "## Cutflows",
        "",
        "The archive cutflow is final-mask accounting, not a cumulative intersection of every available archive component flag. It ends with the exact stored `passesAll` plus finite-diagnostics mask used in the approach-comparison table, histograms, and variable-quality table. The available `passesNeuNch` flag is intentionally excluded from this final-mask cutflow because including it would define a stricter component-flag intersection rather than the stored archive sample used elsewhere.",
        "",
        f"Archive cutflow monotonicity: data **{monotonic_status(cutflows, 'archive_passes_all', 'data')}**, MC **{monotonic_status(cutflows, 'archive_passes_all', 'mc')}**.",
        "",
        table(["Archive step", "Data", "MC"], cutflow_rows(cutflows, "archive_passes_all")),
        "",
        f"Explicit loose cutflow monotonicity: data **{monotonic_status(cutflows, 'explicit_loose', 'data')}**, MC **{monotonic_status(cutflows, 'explicit_loose', 'mc')}**.",
        "",
        table(["Explicit loose step", "Data", "MC"], cutflow_rows(cutflows, "explicit_loose")),
        "",
        f"Explicit tight cutflow monotonicity: data **{monotonic_status(cutflows, 'explicit_tight', 'data')}**, MC **{monotonic_status(cutflows, 'explicit_tight', 'mc')}**.",
        "",
        table(["Explicit tight step", "Data", "MC"], cutflow_rows(cutflows, "explicit_tight")),
        "",
        "## Variable-Quality Decisions",
        "",
        "The table below uses the final diagnostic archive selection. Variables with poor normalized data/MC agreement are rejected as precision inputs and retained only as diagnostic plots. This prevents the hadronic diagnostic study from being mistaken for a validated correction chain.",
        "",
        table(
            ["Variable", "Data entries", "MC entries", "chi2/ndf", "Quality", "Decision"],
            variable_rows(variable_quality),
        ),
        "",
        "## Figures",
        "",
        "All Phase 3 data/MC ratio panels use a display-only sparse-bin policy: ratio points are omitted when either raw bin count is below 25 events or the relative ratio uncertainty exceeds 100%. The omitted bins remain included in the normalized spectra, chi2/ndf values, and machine-readable histogram outputs.",
        "",
        figure_markdown(captions),
        "",
        "## Method Health Assessment",
        "",
        "- Full four-channel extraction closure: **not applicable and blocked**. Required channel labels, lepton samples, and migration inputs are absent.",
        "- Response matrix or correction factors: **not built**. Building them for the requested measurement would be unsupported by the available inputs.",
        "- Hadronic diagnostic closure: **not claimed**. Data/MC shape plots and loose/tight comparisons are archival diagnostics only.",
        "- Tautology check: **PASS for scope**. No luminosity, cross section, or lineshape parameter is derived from the same event counts being tested.",
        "- Cutflow monotonicity: **PASS** for all reported archive and explicit diagnostic cutflows.",
        "- Extraction convention requirements: blocked items are explicitly listed below instead of omitted.",
        "",
        table(["Convention requirement", "Phase 3 status", "Reason"], convention_rows()),
        "",
        "## Machine-Readable Outputs",
        "",
        "- `phase3_selection/outputs/recovery_status.json`: local recovery checks, external-search status, candidate branches, and energy coverage summaries.",
        "- `phase3_selection/outputs/strategy_blockers.json`: blocker status for the original measurement.",
        "- `phase3_selection/outputs/hadronic_cutflows.json`: thresholds, selections, totals, and monotonic cutflow inputs.",
        "- `phase3_selection/outputs/selection_comparison.json`: common figure-of-merit comparison for the diagnostic approaches.",
        "- `phase3_selection/outputs/variable_quality.json`: final diagnostic variable-quality table.",
        "- `phase3_selection/outputs/hadronic_histograms.npz`: histogram arrays used by the plotting script.",
        "- `phase3_selection/outputs/figure_captions.json`: figure paths and draft captions.",
        "",
        "## Code Reference",
        "",
        "- `pixi run p3-recovery` writes recovery and blocker JSON outputs.",
        "- `pixi run p3-diagnostics` writes hadronic diagnostic cutflows, comparison tables, variable quality, and histogram arrays.",
        "- `pixi run p3-plots` writes Phase 3 figures and `figure_captions.json`.",
        "- `pixi run p3-artifact` regenerates this artifact.",
        "- `pixi run p3` runs the complete Phase 3 chain.",
        "- `pixi run all` runs the reproducibility chain through Phase 3.",
        "",
        "## Open Issues",
        "",
        "- Recover inclusive/leptonic event samples or published per-channel counts by energy and period.",
        "- Recover validated q qbar/e/mu/tau labels or an authoritative ALEPH archive PID/lepton-ID mapping.",
        "- Recover an independent machine-readable luminosity and beam-energy table with uncertainties and correlations.",
        "- Recover off-peak detector-level MC or a cited, validated acceptance-versus-energy correction before using the off-peak scan for measurements.",
        "- If any of these inputs are recovered, revise and re-review the strategy before resuming the original full measurement.",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    output = OUT / "SELECTION.md"
    output.write_text(build_document())
    log.info("Wrote %s", output)


if __name__ == "__main__":
    main()
