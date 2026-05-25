from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Any

import matplotlib.pyplot as plt
import mplhep as mh
import numpy as np
from rich.logging import RichHandler

from p4b_reference_input_lineshape import isr_convolved_shape

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    handlers=[RichHandler(rich_tracebacks=True)],
)
log = logging.getLogger(__name__)
mh.style.use("CMS")

HERE = Path(__file__).resolve().parent
PHASE4 = HERE.parent
OUT = PHASE4 / "4c_observed" / "outputs"
RESULTS = OUT / "results"
FIG = OUT / "figures"
CAPTIONS = OUT / "figure_captions.json"


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text())


def save_figure(fig: plt.Figure, name: str) -> None:
    FIG.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG / f"{name}.pdf", bbox_inches="tight", dpi=200, transparent=True)
    fig.savefig(FIG / f"{name}.png", bbox_inches="tight", dpi=200, transparent=True)
    plt.close(fig)
    log.info("Wrote %s", FIG / f"{name}.pdf")


def update_captions(captions: dict[str, str]) -> None:
    CAPTIONS.write_text(json.dumps(captions, indent=2, sort_keys=True) + "\n")
    log.info("Wrote %s", CAPTIONS)


def display_labels(rows: list[dict[str, Any]]) -> list[str]:
    labels = {"low_scan": "Low scan", "peak": "Peak", "high_scan": "High scan"}
    return [labels.get(row["scan_group"], row["scan_group"].replace("_", " ")) for row in rows]


def plot_full_yields(payload: dict[str, Any]) -> None:
    rows = payload["scan_inputs"]["rows"]
    labels = display_labels(rows)
    x = np.arange(len(rows), dtype=np.float64)
    full = np.asarray([row["fixed_seed_selected_yields"]["full_selected_count"] for row in rows], dtype=np.float64)
    partial_count = np.asarray(
        [row["fixed_seed_selected_yields"]["partial_selected_count"] for row in rows],
        dtype=np.float64,
    )
    fraction = np.asarray(
        [row["fixed_seed_selected_yields"]["partial_fraction"] for row in rows],
        dtype=np.float64,
    )
    scale = 1.0e6
    partial_scaled = np.asarray(
        partial_count / fraction,
        dtype=np.float64,
    )
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.errorbar(
        x - 0.04,
        full / scale,
        yerr=np.sqrt(full) / scale,
        marker="o",
        linestyle="none",
        capsize=3,
        label="Full selected",
    )
    ax.errorbar(
        x + 0.04,
        partial_scaled / scale,
        yerr=np.sqrt(partial_count) / fraction / scale,
        marker="s",
        linestyle="none",
        capsize=3,
        label="10 percent scaled",
    )
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.set_xlabel("Scan aggregate")
    ax.set_ylabel(r"Selected hadronic events [$10^6$]")
    ax.legend(loc="best", fontsize="x-small")
    mh.label.exp_label(exp="ALEPH", data=True, llabel="Open Data", rlabel=r"$\sqrt{s} = 89$-93 GeV", loc=0, ax=ax)
    save_figure(fig, "full_hadronic_yields_by_scan_group")


def plot_partial_ratio(payload: dict[str, Any]) -> None:
    rows = payload["scan_inputs"]["rows"]
    labels = display_labels(rows)
    x = np.arange(len(rows), dtype=np.float64)
    ratio = np.asarray(
        [row["fixed_seed_selected_yields"]["full_over_partial_scaled_ratio"] for row in rows],
        dtype=np.float64,
    )
    full = np.asarray([row["fixed_seed_selected_yields"]["full_selected_count"] for row in rows], dtype=np.float64)
    partial_count = np.asarray(
        [row["fixed_seed_selected_yields"]["partial_selected_count"] for row in rows],
        dtype=np.float64,
    )
    fraction = np.asarray(
        [row["fixed_seed_selected_yields"]["partial_fraction"] for row in rows],
        dtype=np.float64,
    )
    partial_fraction_observed = partial_count / full
    ratio_yerr = (
        fraction
        / np.square(partial_fraction_observed)
        * np.sqrt(fraction * (1.0 - fraction) / full)
    )
    pulls = np.asarray(
        [row["fixed_seed_selected_yields"]["partial_selected_pull_vs_full"] for row in rows],
        dtype=np.float64,
    )
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.axhline(1.0, color="black", linewidth=1)
    ax.errorbar(x, ratio, yerr=ratio_yerr, marker="o", linestyle="none", capsize=3, label="Full / scaled partial")
    ax.scatter(x, 1.0 + 0.03 * pulls, marker="s", label="Split pull mapped near 1")
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.set_xlabel("Scan aggregate")
    ax.set_ylabel("Full-data yield ratio")
    ax.legend(loc="best", fontsize="x-small")
    mh.label.exp_label(exp="ALEPH", data=True, llabel="Open Data", rlabel=r"$\sqrt{s} = 89$-93 GeV", loc=0, ax=ax)
    save_figure(fig, "full_vs_partial_hadronic_yield_ratio")


def plot_lineshape(payload: dict[str, Any]) -> None:
    fit = payload["fit"]["published_reference_corrected"]
    local_fit = payload["fit"]["local_generated_before_candidate"]
    rows = fit["row_residuals"]
    local_rows = local_fit["row_residuals"]
    params = fit["fitted_parameters"]
    x = np.asarray([row["sqrt_s_gev"] for row in rows], dtype=np.float64)
    y = np.asarray([row["fit_input_sigma_nb"] for row in rows], dtype=np.float64)
    yerr = np.asarray([row["diagonal_uncertainty_nb"] for row in rows], dtype=np.float64)
    ylocal = np.asarray([row["fit_input_sigma_nb"] for row in local_rows], dtype=np.float64)
    ylocal_err = np.asarray([row["diagonal_uncertainty_nb"] for row in local_rows], dtype=np.float64)
    grid = np.linspace(float(np.min(x)) - 0.15, float(np.max(x)) + 0.15, 300)
    model = isr_convolved_shape(
        grid,
        float(params["m_z_fixed_published_external_input_gev"]),
        float(params["gamma_z_fixed_published_external_input_gev"]),
        float(params["isr_template_amplitude_nb"]),
    )
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.plot(grid, model, color="black", linewidth=1.5, label="ISR-convolved BW fit")
    ax.errorbar(x, y, yerr=yerr, marker="o", linestyle="none", capsize=3, label="Published-reference fit input")
    ax.errorbar(
        x,
        ylocal,
        yerr=ylocal_err,
        marker="s",
        linestyle="none",
        capsize=3,
        fillstyle="none",
        label="Full-data local cross-check",
    )
    ax.set_xlabel(r"Luminosity-weighted $\sqrt{s}$ [GeV]")
    ax.set_ylabel("Hadronic cross section [nb]")
    ax.legend(loc="best", fontsize="x-small")
    mh.label.exp_label(exp="ALEPH", data=True, llabel="Open Data", rlabel=r"$\sqrt{s} = 89$-93 GeV", loc=0, ax=ax)
    save_figure(fig, "reference_input_hadronic_lineshape_fit_full")


def main() -> None:
    payload = read_json(RESULTS / "reference_input_observed_hadronic.json")
    plot_full_yields(payload)
    plot_partial_ratio(payload)
    plot_lineshape(payload)
    update_captions(
        {
            "full_hadronic_yields_by_scan_group": (
                "Full selected hadronic yields by scan group. The full archived-data selected counts are compared with "
                "the fixed-seed 10 percent selected counts scaled by the split fraction. The comparison verifies that "
                "the Phase 4c full-data accounting is the expected continuation of the approved Phase 4b partial sample."
            ),
            "full_vs_partial_hadronic_yield_ratio": (
                "Full over scaled-partial selected-yield ratio. Ratios near one show that the fixed-seed 10 percent "
                "sample scaled to full data is consistent with the full selected-yield accounting. The square markers "
                "show the same split pulls mapped onto the ratio scale for compact display."
            ),
            "reference_input_hadronic_lineshape_fit_full": (
                "Full-data reference-input hadronic lineshape closure. The fitted points remain the published "
                "Table-21/reference cross sections, while the open squares show the full-data local generated-before "
                "candidate as a cross-check only. The fit is a published-reference model-plumbing closure, not an "
                "independent archived-data cross-section validation or final ALEPH reproduction."
            ),
        }
    )


if __name__ == "__main__":
    main()
