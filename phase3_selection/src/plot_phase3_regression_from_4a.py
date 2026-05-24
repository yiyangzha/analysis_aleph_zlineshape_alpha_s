from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Any

import matplotlib.pyplot as plt
import mplhep as mh
import numpy as np
from rich.logging import RichHandler

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    handlers=[RichHandler(rich_tracebacks=True)],
)
log = logging.getLogger(__name__)
logging.getLogger("mplhep").setLevel(logging.WARNING)

HERE = Path(__file__).resolve().parent
PHASE = HERE.parent
OUT = PHASE / "outputs"
FIG = OUT / "figures"

SELECTION_LABELS = {
    "archive_passes_all": "Stored archive selection",
    "components_excluding_neu_nch": "Excluding neutral-multiplicity requirement",
    "components_including_neu_nch": "Including neutral-multiplicity requirement",
    "explicit_loose": "Explicit loose selection",
    "explicit_tight": "Explicit tight selection",
}
BRANCH_LABELS = {
    "Thrust": "Nominal thrust",
    "ThrustCorr": "Corrected thrust",
    "ThrustCorrInverse": "Inverse-corrected thrust",
    "ThrustWithMissP": "Thrust with missing momentum",
    "Thrust_charged": "Charged component",
    "Thrust_neutral": "Neutral component",
    "nChargedHadrons_GT0p4Thrust": "Charged multiplicity threshold",
}
TAIL_RATIO_BIN_INDICES = {
    "0.16-0.20": 7,
    "0.20-0.30": 8,
}
SCAN_GROUP_LABELS = {
    "high_scan": "high scan",
    "low_scan": "low scan",
    "near_peak_side": "near-peak side",
    "peak": "peak",
}


def read_json(name: str) -> dict[str, Any]:
    return json.loads((OUT / name).read_text())


def add_label(ax: plt.Axes) -> None:
    mh.label.exp_label(
        exp="ALEPH",
        data=True,
        llabel="Open Data",
        rlabel="1992-1995 data; 1994 MC",
        loc=0,
        ax=ax,
    )


def save(fig: plt.Figure, filename: str) -> dict[str, str]:
    FIG.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG / f"{filename}.pdf", bbox_inches="tight", dpi=200, transparent=True)
    fig.savefig(FIG / f"{filename}.png", bbox_inches="tight", dpi=200, transparent=True)
    plt.close(fig)
    log.info("Wrote %s", filename)
    return {"pdf": f"figures/{filename}.pdf", "png": f"figures/{filename}.png"}


def finite_range(values: list[float | None]) -> tuple[float, float]:
    finite = np.asarray([value for value in values if value is not None and np.isfinite(value)], dtype=np.float64)
    if finite.size == 0:
        return 0.8, 1.2
    low = min(float(np.min(finite)), 1.0)
    high = max(float(np.max(finite)), 1.0)
    margin = max(0.08 * (high - low), 0.02)
    return low - margin, high + margin


def tail_ratio_uncertainty(item: dict[str, Any], label: str, context: str) -> float:
    index = TAIL_RATIO_BIN_INDICES[label]
    uncertainties = item.get("data_mc_ratio_uncertainty")
    if not isinstance(uncertainties, list) or index >= len(uncertainties):
        log.warning("Missing serialized ratio uncertainty for %s %s", context, label)
        return np.nan
    uncertainty = uncertainties[index]
    if uncertainty is None:
        log.warning("Null serialized ratio uncertainty for %s %s", context, label)
        return np.nan
    value = float(uncertainty)
    if not np.isfinite(value):
        log.warning("Non-finite serialized ratio uncertainty for %s %s", context, label)
        return np.nan
    return value


def extend_with_yerr(values: list[float], errors: list[float]) -> list[float]:
    extents: list[float] = []
    for value, error in zip(values, errors, strict=True):
        if np.isfinite(value):
            extents.append(value)
            if np.isfinite(error):
                extents.extend([value - error, value + error])
    return extents


def scan_group_label(scan_group: str) -> str:
    return SCAN_GROUP_LABELS.get(scan_group, scan_group.replace("_", " "))


def plot_nominal_tau_ratio(detector_tau: dict[str, Any]) -> dict[str, str]:
    bins = np.asarray(detector_tau["tau_bins"], dtype=np.float64)
    centers = 0.5 * (bins[:-1] + bins[1:])
    xerr = 0.5 * np.diff(bins)
    fig, ax = plt.subplots(figsize=(10, 10))
    plotted_values: list[float | None] = []
    styles = {
        "peak": ("o", "black", "Peak data"),
        "1994_near_peak": ("s", "#1f77b4", "1994 peak data"),
    }
    for partition, (marker, color, label) in styles.items():
        item = detector_tau["comparisons"]["archive_passes_all"]["Thrust"][partition]
        ratios = np.asarray(item["data_mc_ratio"], dtype=np.float64)
        errors = np.asarray(item["data_mc_ratio_uncertainty"], dtype=np.float64)
        mask = np.isfinite(ratios) & np.isfinite(errors)
        plotted_values.extend(ratios[mask].tolist())
        ax.errorbar(
            centers[mask],
            ratios[mask],
            xerr=xerr[mask],
            yerr=errors[mask],
            marker=marker,
            linestyle="none",
            color=color,
            label=f"{label}; chi2/ndf {item['chi2_ndf']:.2f}",
        )
    ax.axhline(1.0, color="#d62728", linestyle="--", linewidth=1.5)
    ax.set_xlabel(r"$\tau = 1 - T$")
    ax.set_ylabel("Detector-level Data/MC")
    ax.set_xlim(float(bins[0]), float(bins[-1]))
    y_limits = finite_range(plotted_values)
    ax.legend(loc="upper right", fontsize="x-small")
    add_label(ax)
    mh.mpl_magic(ax, soft_fail=True)
    ax.set_ylim(*y_limits)
    return save(fig, "phase3_regression_nominal_tau_ratio")


def plot_selection_tail_ratios(detector_tau: dict[str, Any]) -> dict[str, str]:
    selections = list(SELECTION_LABELS)
    x = np.arange(len(selections), dtype=np.float64)
    width = 0.36
    fig, ax = plt.subplots(figsize=(10, 10))
    values_by_tail: dict[str, list[float]] = {"0.16-0.20": [], "0.20-0.30": []}
    errors_by_tail: dict[str, list[float]] = {"0.16-0.20": [], "0.20-0.30": []}
    for selection in selections:
        item = detector_tau["comparisons"][selection]["Thrust"]["peak"]
        tails = item["tail_0p16_0p30_ratios"]
        for label in values_by_tail:
            values_by_tail[label].append(float(tails[label]))
            errors_by_tail[label].append(tail_ratio_uncertainty(item, label, f"selection {selection}"))
    ax.errorbar(
        x - width / 2.0,
        values_by_tail["0.16-0.20"],
        yerr=errors_by_tail["0.16-0.20"],
        marker="o",
        linestyle="none",
        label=r"$0.16 < \tau < 0.20$",
        color="black",
    )
    ax.errorbar(
        x + width / 2.0,
        values_by_tail["0.20-0.30"],
        yerr=errors_by_tail["0.20-0.30"],
        marker="s",
        linestyle="none",
        label=r"$0.20 < \tau < 0.30$",
        color="#1f77b4",
    )
    ax.axhline(1.0, color="#d62728", linestyle="--", linewidth=1.5)
    ax.set_xticks(x, [SELECTION_LABELS[item] for item in selections], rotation=30, ha="right")
    ax.set_xlabel("Selection definition")
    ax.set_ylabel("Peak detector-level Data/MC")
    y_limits = finite_range(
        extend_with_yerr(values_by_tail["0.16-0.20"], errors_by_tail["0.16-0.20"])
        + extend_with_yerr(values_by_tail["0.20-0.30"], errors_by_tail["0.20-0.30"])
    )
    ax.legend(loc="upper right", fontsize="x-small")
    add_label(ax)
    mh.mpl_magic(ax, soft_fail=True)
    ax.set_ylim(*y_limits)
    return save(fig, "phase3_regression_selection_tail_ratios")


def plot_branch_tail_ratios(detector_tau: dict[str, Any]) -> dict[str, str]:
    branch_items = list(BRANCH_LABELS)
    x = np.arange(len(branch_items), dtype=np.float64)
    width = 0.36
    fig, ax = plt.subplots(figsize=(10, 10))
    values_by_tail: dict[str, list[float]] = {"0.16-0.20": [], "0.20-0.30": []}
    errors_by_tail: dict[str, list[float]] = {"0.16-0.20": [], "0.20-0.30": []}
    for branch in branch_items:
        item = detector_tau["comparisons"]["archive_passes_all"][branch]["peak"]
        tails = item.get("tail_0p16_0p30_ratios", {})
        for label in values_by_tail:
            value = tails.get(label)
            values_by_tail[label].append(float(value) if value is not None else np.nan)
            errors_by_tail[label].append(
                tail_ratio_uncertainty(item, label, f"branch {branch}") if value is not None else np.nan
            )
    ax.errorbar(
        x - width / 2.0,
        values_by_tail["0.16-0.20"],
        yerr=errors_by_tail["0.16-0.20"],
        marker="o",
        linestyle="none",
        label=r"$0.16 < \tau < 0.20$",
        color="black",
    )
    ax.errorbar(
        x + width / 2.0,
        values_by_tail["0.20-0.30"],
        yerr=errors_by_tail["0.20-0.30"],
        marker="s",
        linestyle="none",
        label=r"$0.20 < \tau < 0.30$",
        color="#1f77b4",
    )
    ax.axhline(1.0, color="#d62728", linestyle="--", linewidth=1.5)
    ax.set_xticks(x, [BRANCH_LABELS[item] for item in branch_items], rotation=35, ha="right")
    ax.set_xlabel("Reconstructed thrust branch")
    ax.set_ylabel("Peak detector-level Data/MC")
    finite_values = [
        extent
        for label in values_by_tail
        for extent in extend_with_yerr(values_by_tail[label], errors_by_tail[label])
        if np.isfinite(extent)
    ]
    y_limits = finite_range(finite_values)
    ax.legend(loc="center left", bbox_to_anchor=(1.02, 0.50), fontsize="x-small")
    add_label(ax)
    mh.mpl_magic(ax, soft_fail=True)
    ax.set_ylim(*y_limits)
    return save(fig, "phase3_regression_branch_tail_ratios")


def plot_composition_tail_ratios(composition: dict[str, Any]) -> dict[str, str]:
    rows = [
        row
        for row in composition["file_rows"]
        if row["comparison_to_mc_reference"].get("tail_0p16_0p30_ratios", {}).get("0.16-0.20") is not None
    ]
    labels = [f"{row['year']} {scan_group_label(row['local_scan_group'])}" for row in rows]
    values = [
        float(row["comparison_to_mc_reference"]["tail_0p16_0p30_ratios"]["0.16-0.20"])
        for row in rows
    ]
    errors = [
        tail_ratio_uncertainty(
            row["comparison_to_mc_reference"],
            "0.16-0.20",
            f"composition {row['year']} {row['local_scan_group']}",
        )
        for row in rows
    ]
    x = np.arange(len(rows), dtype=np.float64)
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.errorbar(x, values, yerr=errors, marker="o", linestyle="none", color="black")
    ax.axhline(1.0, color="#d62728", linestyle="--", linewidth=1.5)
    ax.set_xticks(x, labels, rotation=40, ha="right")
    ax.set_ylabel(r"Data/MC in $0.16 < \tau < 0.20$")
    ax.set_xlabel("File-year scan group")
    y_limits = finite_range(extend_with_yerr(values, errors))
    add_label(ax)
    mh.mpl_magic(ax, soft_fail=True)
    ax.set_ylim(*y_limits)
    return save(fig, "phase3_regression_composition_tail_ratios")


def plot_variable_quality(event_shape: dict[str, Any]) -> dict[str, str]:
    variables = event_shape["partitions"]["peak"]["variables"]
    labels = []
    values = []
    colors = []
    short_labels = {
        "Thrust": "Nominal thrust",
        "ThrustCorr": "Corrected thrust",
        "ThrustCorrInverse": "Inverse-corrected thrust",
        "ThrustWithMissP": "Thrust with missing momentum",
        "Thrust_charged": "Charged thrust component",
        "Thrust_neutral": "Neutral thrust component",
        "nChargedHadrons_GT0p4Thrust": "Charged multiplicity threshold",
        "n_particle": "Particle multiplicity",
        "n_charged": "Charged multiplicity",
        "visible_p": "Visible momentum",
        "miss_p": "Missing momentum",
        "miss_pt": "Missing transverse momentum",
        "sphericity": "Sphericity",
        "aplanarity": "Aplanarity",
    }
    for name, item in variables.items():
        chi2_ndf = item["comparison"].get("chi2_ndf")
        if chi2_ndf is None:
            continue
        labels.append(short_labels.get(name, item["label"]))
        values.append(float(chi2_ndf))
        colors.append("#d62728" if item["quality"].startswith("poor") else "#1f77b4")
    x = np.arange(len(values), dtype=np.float64)
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.scatter(x, values, c=colors, marker="o")
    ax.axhline(3.0, color="black", linestyle="--", linewidth=1.5, label="Phase 3 alarm")
    ax.set_xticks(x, labels, rotation=40, ha="right")
    ax.set_xlabel("Diagnostic observable")
    ax.set_ylabel("Peak normalized-shape chi2 / ndf")
    ax.set_ylim(0.0, max(values) * 1.22 if values else 1.0)
    ax.legend(loc="upper right", fontsize="x-small")
    add_label(ax)
    mh.mpl_magic(ax, soft_fail=True)
    return save(fig, "phase3_regression_variable_quality")


def main() -> None:
    mh.style.use("CMS")
    detector_tau = read_json("phase3_regression_detector_tau_ratios_from_4a.json")
    composition = read_json("phase3_regression_composition_from_4a.json")
    event_shape = read_json("phase3_regression_event_shape_diagnostics_from_4a.json")
    captions = {
        "phase3_regression_nominal_tau_ratio": {
            **plot_nominal_tau_ratio(detector_tau),
            "caption": (
                "Nominal detector-level thrust tau ratio in Phase 4 tau bins. "
                "The stored archive selection and `t/Thrust` branch fail the predeclared detector-level gate in both the full peak and 1994 near-peak partitions. "
                "The comparison is a Phase 3 modelling diagnostic and is not used to tune the Phase 4 correction."
            ),
        },
        "phase3_regression_selection_tail_ratios": {
            **plot_selection_tail_ratios(detector_tau),
            "caption": (
                "Tail-bin detector-level thrust ratios for audited selection definitions. "
                "Including `passesNeuNch` or switching to the explicit diagnostic selections does not provide a documented nominal support path. "
                "These rows audit selection semantics only and do not select a new operating point from the 10 percent validation residual."
            ),
        },
        "phase3_regression_branch_tail_ratios": {
            **plot_branch_tail_ratios(detector_tau),
            "caption": (
                "Tail-bin detector-level ratios for available reconstructed thrust-like branches. "
                "Alternative branches are shown to localize branch semantics and modelling effects, but none is promoted without archive documentation matching the D19 particle-level definition. "
                "The nominal branch remains `t/Thrust` until a formal strategy/regression revision changes it."
            ),
        },
        "phase3_regression_composition_tail_ratios": {
            **plot_composition_tail_ratios(composition),
            "caption": (
                "File-year and scan-group composition of the nominal detector-level thrust tail. "
                "The tail deficit is compared to the same local 1994 MC reference used by the corrected-scope handoff. "
                "This figure diagnoses whether the deficit is localized in period or energy composition rather than applying an off-peak response correction."
            ),
        },
        "phase3_regression_variable_quality": {
            **plot_variable_quality(event_shape),
            "caption": (
                "Selected event-shape and selection-input modelling quality for the peak partition. "
                "Variables above the chi2/ndf alarm line are poor detector-level support inputs for an unrestricted D19 thrust correction. "
                "The decisions are support/downscope diagnostics, not a retuning of the selected sample."
            ),
        },
    }
    (OUT / "phase3_regression_figure_captions_from_4a.json").write_text(
        json.dumps(captions, indent=2, sort_keys=True) + "\n"
    )
    log.info("Wrote phase3_regression_figure_captions_from_4a.json")


if __name__ == "__main__":
    main()
