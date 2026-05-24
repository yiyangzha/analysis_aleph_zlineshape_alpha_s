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
OUT = PHASE / "outputs"


def read_json(name: str) -> dict[str, Any]:
    return json.loads((OUT / name).read_text())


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


def comparison_row(label: str, item: dict[str, Any]) -> list[Any]:
    tail = item.get("tail_0p16_0p30_ratios", {})
    return [
        label,
        item.get("status", "n/a"),
        fmt(item.get("chi2"), 4),
        fmt(item.get("ndf")),
        fmt(item.get("chi2_ndf"), 4),
        fmt(item.get("p_value"), 3),
        fmt(tail.get("0.16-0.20"), 4),
        fmt(tail.get("0.20-0.30"), 4),
    ]


def selection_rows(detector_tau: dict[str, Any]) -> list[list[Any]]:
    labels = {
        "archive_passes_all": "stored `passesAll`",
        "components_excluding_neu_nch": "component intersection excluding `passesNeuNch`",
        "components_including_neu_nch": "component intersection including `passesNeuNch`",
        "explicit_loose": "explicit loose diagnostic",
        "explicit_tight": "explicit tight diagnostic",
    }
    return [
        comparison_row(label, detector_tau["comparisons"][key]["Thrust"]["peak"])
        for key, label in labels.items()
    ]


def branch_rows(branch_semantics: dict[str, Any], detector_tau: dict[str, Any]) -> list[list[Any]]:
    rows = []
    stats = branch_semantics["branch_stats_after_archive_passes_all"]
    for branch, data_stats in stats["data"].items():
        mc_stats = stats["mc"][branch]
        peak = detector_tau["comparisons"]["archive_passes_all"][branch]["peak"]
        rows.append(
            [
                branch,
                pct(data_stats.get("fraction_in_unit_interval")),
                pct(mc_stats.get("fraction_in_unit_interval")),
                peak.get("status", "n/a"),
                fmt(peak.get("chi2_ndf"), 4),
                fmt(peak.get("tail_0p16_0p30_ratios", {}).get("0.16-0.20"), 4),
            ]
        )
    return rows


def recompute_rows(branch_semantics: dict[str, Any]) -> list[list[Any]]:
    rows = []
    for row in branch_semantics["stratified_recompute"]["rows"]:
        rows.append(
            [
                row["sample_type"],
                row["file"],
                row["local_scan_group"],
                fmt(row["entries_compared"]),
                fmt(row["median_abs_delta"], 3),
                fmt(row["max_abs_delta"], 3),
                pct(row["fraction_abs_delta_lt_1e_minus_3"]),
            ]
        )
    return rows[:16]


def composition_rows(composition: dict[str, Any]) -> list[list[Any]]:
    rows = []
    for row in composition["partition_rows"]:
        comp = row["comparison_to_mc_reference"]
        tail = comp.get("tail_0p16_0p30_ratios", {})
        rows.append(
            [
                row["partition"],
                fmt(row["selected_count"]),
                comp.get("status", "n/a"),
                fmt(comp.get("chi2_ndf"), 4),
                fmt(tail.get("0.16-0.20"), 4),
                fmt(tail.get("0.20-0.30"), 4),
            ]
        )
    return rows


def variable_rows(event_shape: dict[str, Any]) -> list[list[Any]]:
    rows = []
    for name, item in event_shape["partitions"]["peak"]["variables"].items():
        comparison = item["comparison"]
        rows.append(
            [
                name,
                item["label"],
                item["quality"],
                item["decision"],
                fmt(comparison.get("chi2_ndf"), 4),
                fmt(comparison.get("p_value"), 3),
            ]
        )
    return rows


def figure_markdown(captions: dict[str, Any]) -> list[str]:
    blocks = []
    order = [
        "phase3_regression_nominal_tau_ratio",
        "phase3_regression_selection_tail_ratios",
        "phase3_regression_branch_tail_ratios",
        "phase3_regression_composition_tail_ratios",
        "phase3_regression_variable_quality",
    ]
    for key in order:
        item = captions[key]
        blocks.extend([f"![{item['caption']}]({item['pdf']}){{#fig:{key.replace('_', '-')}}}", ""])
    return blocks


def build_document() -> str:
    branch_semantics = read_json("phase3_regression_branch_semantics_from_4a.json")
    selection_flags = read_json("phase3_regression_selection_flags_from_4a.json")
    composition = read_json("phase3_regression_composition_from_4a.json")
    detector_tau = read_json("phase3_regression_detector_tau_ratios_from_4a.json")
    event_shape = read_json("phase3_regression_event_shape_diagnostics_from_4a.json")
    d19 = read_json("phase3_regression_d19_status_from_4a.json")
    captions = read_json("phase3_regression_figure_captions_from_4a.json")
    peak = d19["nominal_peak_status"]
    near_1994 = d19["nominal_1994_near_peak_status"]

    lines = [
        "# Phase 3 Regression From Phase 4a Audit",
        "",
        "## Summary",
        "",
        "This non-destructive Phase 3 regression artifact supersedes neither `SELECTION.md` nor `SELECTION_CORRECTED_SCOPE.md`; it adds a targeted audit package for the Phase 4a cascade. The trigger is the Phase 4a audit showing that the Phase 4b validation failure is already visible in detector-level thrust before correction. The 10 percent data are used only to diagnose the origin, not to tune Phase 3 or Phase 4 choices.",
        "",
        f"Final D19 status: **`{d19['d19_status']}`**. {d19['rationale']}",
        "",
        table(
            ["Partition", "Status", "chi2", "ndf", "chi2/ndf", "p-value", "Ratio 0.16-0.20", "Ratio 0.20-0.30"],
            [
                comparison_row("peak", peak),
                comparison_row("1994_near_peak", near_1994),
            ],
        ),
        "",
        "Because the status is `unsupported_downscope_required`, the D19/thrust portions of Phase 4a and Phase 4b must not be rerun as a narrow technical fix. This D19 finding does not block the hadronic lineshape continuation branch; it blocks thrust alpha_s, observed thrust, D19-based human-gate approval, and Phase 4c thrust use.",
        "",
        "## No-Tuning Guard",
        "",
        d19["no_tuning_guard"],
        "",
        "Allowed inputs for this decision were archive branch mechanics, stored and component-flag semantics, existing Phase 3 detector-level data/MC diagnostics, MC-only response evidence, and predeclared Phase 3 alarm criteria. The Phase 4b 10 percent ratios appear only as origin-localization context in `phase3_regression_detector_tau_ratios_from_4a.json`.",
        "",
        "## Branch Semantics",
        "",
        "The detector-level `t/Thrust` branch remains mechanically consistent with recomputation from reconstructed three-momenta in a stratified file/scan-group check. This mechanical result does not validate selected detector-level data/MC modelling or truth-tree particle-level semantics.",
        "",
        table(
            ["Sample", "File", "Scan group", "Compared", "Median abs delta", "Max abs delta", "Abs delta < 1e-3"],
            recompute_rows(branch_semantics),
        ),
        "",
        table(
            ["Branch", "Data in [0,1]", "MC in [0,1]", "Peak status", "Peak chi2/ndf", "Peak ratio 0.16-0.20"],
            branch_rows(branch_semantics, detector_tau),
        ),
        "",
        "## Selection-Flag Audit",
        "",
        "The stored `passesAll` definition and the component intersection excluding `passesNeuNch` are numerically identical for the nominal detector-level thrust gate. Adding `passesNeuNch` creates a stricter sample, and the loose/tight explicit selections remain diagnostics only. None provides a documented replacement for the archived selection contract.",
        "",
        table(
            ["Selection", "Status", "chi2", "ndf", "chi2/ndf", "p-value", "Ratio 0.16-0.20", "Ratio 0.20-0.30"],
            selection_rows(detector_tau),
        ),
        "",
        f"Selected data counts by audited definition: `{selection_flags['selected_counts']['data']}`. Selected MC counts by audited definition: `{selection_flags['selected_counts']['mc']}`.",
        "",
        "## Composition Audit",
        "",
        "The local data span 1992-1995 and scan groups beyond the available single-energy 1994 detector-level MC. The D19 nominal branch is peak-only, but the response-matched 1994 near-peak subset also fails the detector-level gate, so the failure is not cleared by file/year composition restriction.",
        "",
        table(
            ["Partition", "Selected", "Status", "chi2/ndf", "Ratio 0.16-0.20", "Ratio 0.20-0.30"],
            composition_rows(composition),
        ),
        "",
        "## Event-Shape And Selection Inputs",
        "",
        "The selected peak sample still has poor detector-level modelling in several support inputs. These inputs are not tuned here; they are carried as support/downscope evidence for the D19 decision.",
        "",
        table(
            ["Variable", "Label", "Quality", "Decision", "chi2/ndf", "p-value"],
            variable_rows(event_shape),
        ),
        "",
        "## Figures",
        "",
        *figure_markdown(captions),
        "## Machine-Readable Outputs",
        "",
        "- `phase3_regression_branch_semantics_from_4a.json`: reconstructed branch ranges, stratified thrust recomputation, and truth-branch caution.",
        "- `phase3_regression_selection_flags_from_4a.json`: `passesAll`, component-flag, `passesNeuNch`, and explicit-selection counts.",
        "- `phase3_regression_composition_from_4a.json`: file, year, scan-group, partition, and exact-energy detector-level tau composition.",
        "- `phase3_regression_detector_tau_ratios_from_4a.json`: Phase 4 tau-bin detector-level ratios for branches, selections, and partitions.",
        "- `phase3_regression_event_shape_diagnostics_from_4a.json`: selected event-shape and selection-input support diagnostics.",
        "- `phase3_regression_d19_status_from_4a.json`: final D19 support/downscope decision and no-tuning metadata.",
        "- `phase3_regression_figure_captions_from_4a.json`: Phase 3 regression figure index.",
        "",
        "## Required Cascade",
        "",
        "D19-based Phase 4b human-gate approval and Phase 4c thrust remain blocked. The hadronic lineshape branch remains active as preparation and must receive its own non-circular input completion, note-writing/typesetting path, and review before any hadronic downstream validation or full-data unblinding.",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    output = OUT / "SELECTION_PHASE3_REGRESSION_FROM_4A.md"
    output.write_text(build_document())
    log.info("Wrote %s", output)


if __name__ == "__main__":
    main()
