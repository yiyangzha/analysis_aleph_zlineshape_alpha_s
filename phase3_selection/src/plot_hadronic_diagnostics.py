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

APPROACH_LABELS = {
    "archive_passes_all": "Archive flag",
    "explicit_loose": "Explicit loose",
    "explicit_tight": "Explicit tight",
}
VARIABLE_PLOTS = {
    "n_charged": {
        "filename": "selected_charged_multiplicity",
        "xlabel": "Charged hadron multiplicity",
    },
    "visible_p": {
        "filename": "selected_visible_momentum",
        "xlabel": "Scalar visible momentum [GeV]",
    },
    "miss_p": {
        "filename": "selected_missing_momentum",
        "xlabel": "Missing momentum [GeV]",
    },
    "thrust": {
        "filename": "selected_thrust",
        "xlabel": "Thrust",
    },
    "sphericity": {
        "filename": "selected_sphericity",
        "xlabel": "Sphericity",
    },
}
NMINUS1_PLOTS = {
    "n_charged": {
        "filename": "nminus1_charged_multiplicity",
        "xlabel": "Charged hadron multiplicity",
        "threshold_key": "n_charged_min",
        "threshold_side": "minimum",
    },
    "visible_p": {
        "filename": "nminus1_visible_momentum",
        "xlabel": "Scalar visible momentum [GeV]",
        "threshold_key": "visible_p_min",
        "threshold_side": "minimum",
    },
    "miss_p": {
        "filename": "nminus1_missing_momentum",
        "xlabel": "Missing momentum [GeV]",
        "threshold_key": "miss_p_max",
        "threshold_side": "maximum",
    },
    "miss_pt": {
        "filename": "nminus1_missing_transverse_momentum",
        "xlabel": "Missing transverse momentum [GeV]",
        "threshold_key": "miss_pt_max",
        "threshold_side": "maximum",
    },
}
RATIO_MIN_RAW_BIN_COUNT = 25.0
RATIO_MAX_RELATIVE_UNCERTAINTY = 1.0
RATIO_POLICY_SENTENCE = (
    "The ratio panel omits sparse bins with fewer than 25 data or MC events, "
    "or with relative ratio uncertainty above 100%; those bins remain included in the normalized spectra."
)


def read_json(name: str) -> dict[str, Any]:
    return json.loads((OUT / name).read_text())


def add_open_data_label(ax: plt.Axes) -> None:
    mh.label.exp_label(
        exp="ALEPH",
        data=True,
        llabel="Open Data",
        rlabel="1992-1995 data; 1994 MC",
        loc=2,
        ax=ax,
    )


def save_figure(fig: plt.Figure, filename: str) -> None:
    fig.savefig(FIG / f"{filename}.pdf", bbox_inches="tight", dpi=200, transparent=True)
    fig.savefig(FIG / f"{filename}.png", bbox_inches="tight", dpi=200, transparent=True)
    plt.close(fig)
    log.info("Wrote %s", filename)


def density(counts: np.ndarray, edges: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    total = float(np.sum(counts))
    widths = np.diff(edges)
    if total <= 0:
        zeros = np.zeros_like(counts, dtype=np.float64)
        return zeros, zeros
    values = counts / (total * widths)
    errors = np.sqrt(counts) / (total * widths)
    return values, errors


def density_ylabel(unit: str) -> str:
    if unit == "GeV":
        return r"Unit-area density [GeV$^{-1}$]"
    if unit:
        return rf"Unit-area density [{unit}$^{{-1}}$]"
    return "Unit-area density"


def ratio(
    data: np.ndarray,
    data_err: np.ndarray,
    mc: np.ndarray,
    mc_err: np.ndarray,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    valid = (mc > 0) & (data > 0)
    values = np.full_like(data, np.nan, dtype=np.float64)
    errors = np.full_like(data, np.nan, dtype=np.float64)
    values[valid] = data[valid] / mc[valid]
    rel_data = np.zeros_like(data, dtype=np.float64)
    rel_mc = np.zeros_like(data, dtype=np.float64)
    rel_data[valid] = data_err[valid] / data[valid]
    rel_mc[valid] = mc_err[valid] / mc[valid]
    errors[valid] = values[valid] * np.sqrt(rel_data[valid] ** 2 + rel_mc[valid] ** 2)
    return values, errors, valid


def ratio_ylim(values: np.ndarray, errors: np.ndarray, mask: np.ndarray) -> tuple[float, float]:
    plotted = mask & np.isfinite(values) & np.isfinite(errors)
    if not np.any(plotted):
        return 0.5, 1.5
    low = min(float(np.min(values[plotted] - errors[plotted])), 1.0)
    high = max(float(np.max(values[plotted] + errors[plotted])), 1.0)
    span = high - low
    margin = max(0.05 * span, 0.05)
    return low - margin, high + margin


def ratio_display_mask(
    data_counts: np.ndarray,
    mc_counts: np.ndarray,
    values: np.ndarray,
    errors: np.ndarray,
    valid: np.ndarray,
) -> np.ndarray:
    finite = valid & np.isfinite(values) & np.isfinite(errors) & (values > 0.0)
    relative_uncertainty = np.full_like(values, np.inf, dtype=np.float64)
    relative_uncertainty[finite] = errors[finite] / values[finite]
    return (
        finite
        & (data_counts >= RATIO_MIN_RAW_BIN_COUNT)
        & (mc_counts >= RATIO_MIN_RAW_BIN_COUNT)
        & (relative_uncertainty <= RATIO_MAX_RELATIVE_UNCERTAINTY)
    )


def y_max_with_margin(*arrays: np.ndarray) -> float:
    maxima = [float(np.nanmax(array)) for array in arrays if array.size and np.any(np.isfinite(array))]
    if not maxima:
        return 1.0
    return max(maxima) * 1.35


def remove_lower_boundary_ytick(ax: plt.Axes) -> None:
    ymin, _ = ax.get_ylim()
    ticks = [tick for tick in ax.get_yticks() if not np.isclose(tick, ymin)]
    ax.set_yticks(ticks)


def plot_ratio_distribution(
    data_counts: np.ndarray,
    mc_counts: np.ndarray,
    edges: np.ndarray,
    xlabel: str,
    ylabel_unit: str,
    filename: str,
    legend_title: str | None = None,
    threshold: float | None = None,
    threshold_label: str | None = None,
) -> dict[str, int]:
    centers = 0.5 * (edges[:-1] + edges[1:])
    xerr = 0.5 * np.diff(edges)
    data_density, data_err = density(data_counts, edges)
    mc_density, mc_err = density(mc_counts, edges)
    ratio_values, ratio_err, ratio_mask = ratio(data_density, data_err, mc_density, mc_err)
    display_mask = ratio_display_mask(data_counts, mc_counts, ratio_values, ratio_err, ratio_mask)

    fig, (ax, rax) = plt.subplots(
        2,
        1,
        figsize=(10, 10),
        gridspec_kw={"height_ratios": [3, 1]},
        sharex=True,
    )
    fig.subplots_adjust(hspace=0)

    ax.errorbar(
        centers,
        data_density,
        xerr=xerr,
        yerr=data_err,
        marker="o",
        linestyle="none",
        color="black",
        label="Data",
    )
    ax.errorbar(
        centers,
        mc_density,
        xerr=xerr,
        yerr=mc_err,
        marker="s",
        linestyle="none",
        color="#1f77b4",
        label="MC",
    )
    main_ymax = y_max_with_margin(data_density + data_err, mc_density + mc_err)
    if threshold is not None:
        ax.vlines(
            threshold,
            0.0,
            0.62 * main_ymax,
            color="#d62728",
            linestyle="--",
            linewidth=1.5,
            label=threshold_label,
        )
    ax.set_ylabel(density_ylabel(ylabel_unit))
    ax.set_ylim(0.0, main_ymax)
    ax.tick_params(labelbottom=False)
    ax.legend(loc="upper right", fontsize="x-small", title=legend_title)
    add_open_data_label(ax)
    mh.mpl_magic(ax, soft_fail=True)
    remove_lower_boundary_ytick(ax)

    rax.errorbar(
        centers[display_mask],
        ratio_values[display_mask],
        xerr=xerr[display_mask],
        yerr=ratio_err[display_mask],
        marker="o",
        linestyle="none",
        color="black",
    )
    rax.axhline(1.0, color="#1f77b4", linestyle="--", linewidth=1.5)
    rax.set_ylabel("Data/MC", labelpad=12)
    rax.set_xlabel(xlabel)
    rax.set_xlim(edges[0], edges[-1])
    rax.set_ylim(*ratio_ylim(ratio_values, ratio_err, display_mask))
    save_figure(fig, filename)
    return {
        "displayed_ratio_bins": int(np.count_nonzero(display_mask)),
        "masked_ratio_bins": int(np.count_nonzero(ratio_mask & ~display_mask)),
    }


def cutflow_rows(cutflows: dict[str, Any], approach: str, sample: str) -> list[dict[str, Any]]:
    rows = [row for row in cutflows["cutflows"][approach] if row["sample"] == sample]
    order = {row["step"]: index for index, row in enumerate(rows)}
    return sorted(rows, key=lambda row: order[row["step"]])


def plot_cutflow(cutflows: dict[str, Any]) -> dict[str, Any]:
    approach = "archive_passes_all"
    data_rows = cutflow_rows(cutflows, approach, "data")
    mc_rows = cutflow_rows(cutflows, approach, "mc")
    label_map = {
        "stored passesAll + finite diagnostics": "Stored archive flag + finite diagnostics",
        "passesAll": "Stored archive flag",
    }
    labels = [label_map.get(row["label"], row["label"].replace("passesAll", "stored archive flag")) for row in data_rows]
    x = np.arange(len(labels), dtype=np.float64)
    data_counts = np.asarray([row["count"] for row in data_rows], dtype=np.float64)
    mc_counts = np.asarray([row["count"] for row in mc_rows], dtype=np.float64)
    data_total = max(data_counts[0], 1.0)
    mc_total = max(mc_counts[0], 1.0)
    data_retention = data_counts / data_total
    mc_retention = mc_counts / mc_total
    data_err = np.sqrt(data_counts) / data_total
    mc_err = np.sqrt(mc_counts) / mc_total

    fig, ax = plt.subplots(figsize=(10, 10))
    ax.errorbar(x, data_retention, yerr=data_err, marker="o", linestyle="-", color="black", label="Data")
    ax.errorbar(x, mc_retention, yerr=mc_err, marker="s", linestyle="-", color="#1f77b4", label="MC")
    ax.set_xticks(x, labels, rotation=40, ha="right")
    ax.set_ylabel("Retention relative to all events")
    ax.set_xlabel("Archive cutflow step")
    low = float(np.nanmin([data_retention - data_err, mc_retention - mc_err]))
    high = float(np.nanmax([data_retention + data_err, mc_retention + mc_err]))
    margin = max(0.02 * (high - low), 0.01)
    top_headroom = max(0.12, 0.25 * (high - low))
    ax.set_ylim(max(0.0, low - margin), high + top_headroom)
    ax.legend(loc="upper right", fontsize="x-small")
    add_open_data_label(ax)
    mh.mpl_magic(ax, soft_fail=True)
    save_figure(fig, "archive_cutflow")
    return {
        "pdf": "figures/archive_cutflow.pdf",
        "png": "figures/archive_cutflow.png",
        "caption": (
            "Archive hadronic cutflow for the stored `passesAll` diagnostic mask. "
            "The sequence applies the component flags that remain cumulative with the stored final mask, then applies the exact `passesAll` plus finite-diagnostics mask used in the approach comparison and histograms. "
            "The available `passesNeuNch` component flag is not included in this final-mask cutflow because it defines a stricter component-flag intersection rather than the stored archive sample."
        ),
    }


def plot_approach_comparison(comparison: dict[str, Any], cutflows: dict[str, Any]) -> dict[str, Any]:
    data_entries = float(cutflows["totals"]["data"]["entries"])
    fig, ax = plt.subplots(figsize=(10, 10))
    colors = {
        "archive_passes_all": "black",
        "explicit_loose": "#1f77b4",
        "explicit_tight": "#d62728",
    }
    markers = {
        "archive_passes_all": "o",
        "explicit_loose": "s",
        "explicit_tight": "^",
    }
    for approach, label in APPROACH_LABELS.items():
        item = comparison["selection_comparison"][approach]
        retention = float(item["data_retention"])
        selected = float(item["data_selected"])
        retention_err = np.sqrt(selected) / data_entries if data_entries > 0 else 0.0
        chi2 = float(item["median_diagnostic_chi2_ndf"])
        ax.errorbar(
            [retention],
            [chi2],
            xerr=[retention_err],
            yerr=[0.0],
            marker=markers[approach],
            linestyle="none",
            color=colors[approach],
            label=label,
        )
    ax.set_xlabel("Data retention")
    ax.set_ylabel("Median diagnostic chi2 / ndf")
    ax.set_ylim(bottom=0.0)
    ax.legend(loc="upper right", fontsize="x-small")
    add_open_data_label(ax)
    mh.mpl_magic(ax, soft_fail=True)
    save_figure(fig, "selection_approach_comparison")
    return {
        "pdf": "figures/selection_approach_comparison.pdf",
        "png": "figures/selection_approach_comparison.png",
        "caption": (
            "Hadronic diagnostic approach comparison using the same event-level variables for each approach. "
            "The vertical axis is the median normalized-shape chi2/ndf across the diagnostic variables, and the horizontal axis is the retained fraction of data events. "
            "The stored archive flag is kept as the final diagnostic selection because it reflects the ntuple production semantics, while the explicit selections are retained as feasibility cross-checks."
        ),
    }


def plot_selected_variables(arrays: np.lib.npyio.NpzFile, variable_quality: dict[str, Any]) -> dict[str, Any]:
    captions: dict[str, Any] = {}
    approach = "archive_passes_all"
    quality = variable_quality["variable_quality"]
    for key, cfg in VARIABLE_PLOTS.items():
        edges = arrays[f"{key}_edges"]
        data_counts = arrays[f"data_{approach}_{key}"]
        mc_counts = arrays[f"mc_{approach}_{key}"]
        item = quality[key]
        legend_title = f"chi2/ndf = {item['chi2_ndf']:.2f}"
        ratio_summary = plot_ratio_distribution(
            data_counts,
            mc_counts,
            edges,
            cfg["xlabel"],
            str(item.get("unit", "")),
            cfg["filename"],
            legend_title=legend_title,
        )
        captions[cfg["filename"]] = {
            "pdf": f"figures/{cfg['filename']}.pdf",
            "png": f"figures/{cfg['filename']}.png",
            "caption": selected_caption(key, item),
            "ratio_display": ratio_summary,
        }
    return captions


def selected_caption(key: str, item: dict[str, Any]) -> str:
    label = str(item["label"])
    decision = str(item["decision"])
    chi2 = float(item["chi2_ndf"])
    return (
        f"{label} after the stored hadronic archive selection, normalized to unit area. "
        "The comparison is an archival data/MC diagnostic, not a correction or validation of the full Z-lineshape measurement. "
        f"The normalized-shape chi2/ndf is {chi2:.2f}, so the Phase 3 variable-quality decision is: {decision}. "
        f"{RATIO_POLICY_SENTENCE}"
    )


def caption_observable(label: str) -> str:
    if " [" not in label:
        return label.lower()
    name, unit = label.split(" [", maxsplit=1)
    return f"{name.lower()} [{unit}"


def plot_nminus1(arrays: np.lib.npyio.NpzFile, cutflows: dict[str, Any]) -> dict[str, Any]:
    captions: dict[str, Any] = {}
    thresholds = cutflows["thresholds"]["loose"]
    for key, cfg in NMINUS1_PLOTS.items():
        edges = arrays[f"{key}_edges"]
        data_counts = arrays[f"data_explicit_loose_nminus1_{key}"]
        mc_counts = arrays[f"mc_explicit_loose_nminus1_{key}"]
        threshold = float(thresholds[cfg["threshold_key"]])
        label = "Loose threshold"
        ratio_summary = plot_ratio_distribution(
            data_counts,
            mc_counts,
            edges,
            cfg["xlabel"],
            "GeV" if key in {"visible_p", "miss_p", "miss_pt"} else "",
            cfg["filename"],
            legend_title=None,
            threshold=threshold,
            threshold_label=label,
        )
        side = cfg["threshold_side"]
        captions[cfg["filename"]] = {
            "pdf": f"figures/{cfg['filename']}.pdf",
            "png": f"figures/{cfg['filename']}.png",
            "caption": (
                f"N-1 distribution for the explicit loose diagnostic {caption_observable(cfg['xlabel'])} cut. "
                f"All other explicit loose cuts are applied, and the plotted red line shows the {side} threshold derived from data events passing the archive flag. "
                "The plot motivates the cross-check selection only; it is not used to tune a precision measurement or assign a correction. "
                f"{RATIO_POLICY_SENTENCE}"
            ),
            "ratio_display": ratio_summary,
        }
    return captions


def main() -> None:
    mh.style.use("CMS")
    FIG.mkdir(parents=True, exist_ok=True)
    arrays = np.load(OUT / "hadronic_histograms.npz")
    cutflows = read_json("hadronic_cutflows.json")
    comparison = read_json("selection_comparison.json")
    variable_quality = read_json("variable_quality.json")

    captions = {
        "archive_cutflow": plot_cutflow(cutflows),
        "selection_approach_comparison": plot_approach_comparison(comparison, cutflows),
    }
    captions.update(plot_nminus1(arrays, cutflows))
    captions.update(plot_selected_variables(arrays, variable_quality))
    (OUT / "figure_captions.json").write_text(json.dumps(captions, indent=2, sort_keys=True) + "\n")
    log.info("Wrote figure caption index")


if __name__ == "__main__":
    main()
