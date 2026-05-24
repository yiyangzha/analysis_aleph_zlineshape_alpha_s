from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Any

import matplotlib.pyplot as plt
import mplhep as mh
import numpy as np
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch
from rich.logging import RichHandler

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    handlers=[RichHandler(rich_tracebacks=True)],
)
log = logging.getLogger(__name__)
mh.style.use("CMS")

HERE = Path(__file__).resolve().parent
PHASE4 = HERE.parent
OUT = PHASE4 / "4b_partial" / "outputs"
RESULTS = OUT / "results"
FIG = OUT / "figures"
CAPTIONS = OUT / "figure_captions.json"

BLOCKER_LABELS = {
    "exact_local_period_and_luminosity_denominator_mapping": "Exact local period and luminosity denominator mapping",
    "correction_background_applicability": "Correction/background applicability",
    "full_generated_to_selected_efficiency": "Full generated-to-selected efficiency",
    "offpeak_acceptance_or_detector_mc": "Off-peak acceptance or detector MC",
    "full_fit_covariance": "Full fit covariance",
    "isr_convoluted_fit_implementation": "ISR-convoluted fit implementation",
    "fit_triviality_alarm_for_diagnostic": "Diagnostic fit-triviality alarm",
}


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text())


def save_figure(fig: plt.Figure, name: str) -> None:
    FIG.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG / f"{name}.pdf", bbox_inches="tight", dpi=200, transparent=True)
    fig.savefig(FIG / f"{name}.png", bbox_inches="tight", dpi=200, transparent=True)
    plt.close(fig)
    log.info("Wrote %s", FIG / f"{name}.pdf")


def update_captions(new_captions: dict[str, str]) -> None:
    captions = read_json(CAPTIONS) if CAPTIONS.exists() else {}
    captions.update(new_captions)
    CAPTIONS.write_text(json.dumps(captions, indent=2, sort_keys=True) + "\n")
    log.info("Updated %s", CAPTIONS)


def row_display_label(row_id: str) -> str:
    return row_id.replace(":", " ").replace("-", " ")


def plot_row_cross_sections(row_inputs: dict[str, Any]) -> None:
    rows = row_inputs["rows"]
    x = np.asarray([row["published_scan_point"]["sqrt_s_gev"] for row in rows], dtype=np.float64)
    y = np.asarray([row["cross_section_candidate"]["sigma_nb"] for row in rows], dtype=np.float64)
    yerr = np.asarray(
        [row["cross_section_candidate"]["total_candidate_uncertainty_nb"] for row in rows],
        dtype=np.float64,
    )
    ref_y = np.asarray([row["table21_validation"]["table21_sigma_had_nb"] for row in rows], dtype=np.float64)
    ref_yerr = np.asarray([row["table21_validation"]["table21_uncertainty_nb"] for row in rows], dtype=np.float64)

    fig, ax = plt.subplots(figsize=(10, 10))
    ax.errorbar(x, y, yerr=yerr, marker="o", linestyle="none", capsize=3, label="V6 candidate")
    ax.errorbar(
        x,
        ref_y,
        yerr=ref_yerr,
        marker="s",
        linestyle="none",
        capsize=3,
        label="Table 21 validation only",
    )
    ax.set_xlabel(r"$\sqrt{s}$ [GeV]")
    ax.set_ylabel("Hadronic cross section [nb]")
    ax.legend(loc="best", fontsize="x-small")
    mh.label.exp_label(exp="ALEPH", data=True, llabel="Open Data", rlabel=r"$\sqrt{s} = 89$-93 GeV", loc=0, ax=ax)
    save_figure(fig, "hadronic_lineshape_v6_row_cross_sections")


def plot_table21_ratios(row_inputs: dict[str, Any]) -> None:
    rows = row_inputs["rows"]
    x = np.arange(len(rows), dtype=np.float64)
    ratios = np.asarray([row["table21_validation"]["ratio_candidate_to_table21"] for row in rows], dtype=np.float64)
    candidate_sigma = np.asarray(
        [row["table21_validation"]["candidate_sigma_nb"] for row in rows],
        dtype=np.float64,
    )
    candidate_unc = np.asarray(
        [row["table21_validation"]["candidate_uncertainty_nb"] for row in rows],
        dtype=np.float64,
    )
    table21_sigma = np.asarray(
        [row["table21_validation"]["table21_sigma_had_nb"] for row in rows],
        dtype=np.float64,
    )
    table21_unc = np.asarray(
        [row["table21_validation"]["table21_uncertainty_nb"] for row in rows],
        dtype=np.float64,
    )
    rel_unc = np.sqrt((candidate_unc / candidate_sigma) ** 2 + (table21_unc / table21_sigma) ** 2)
    ratio_unc = ratios * rel_unc
    labels = [row_display_label(row["row_id"]) for row in rows]

    fig, ax = plt.subplots(figsize=(10, 10))
    ax.axhline(1.0, color="black", linewidth=1)
    ax.errorbar(x, ratios, yerr=ratio_unc, marker="o", linestyle="none", capsize=3, label="Candidate / Table 21")
    ax.set_xticks(x)
    ax.set_xticklabels(labels, rotation=90)
    ax.set_xlabel("Row")
    ax.set_ylabel("Validation ratio")
    ax.legend(loc="best", fontsize="x-small")
    mh.label.exp_label(exp="ALEPH", data=True, llabel="Open Data", rlabel=r"$\sqrt{s} = 89$-93 GeV", loc=0, ax=ax)
    save_figure(fig, "hadronic_lineshape_v6_table21_ratios")


def plot_covariance_correlation(covariance: dict[str, Any]) -> None:
    corr = np.asarray(covariance["total_candidate_correlation"], dtype=np.float64)
    labels = [row_display_label(label) for label in covariance["row_labels"]]

    fig, ax = plt.subplots(figsize=(10, 10))
    image = ax.imshow(corr, vmin=-1.0, vmax=1.0, cmap="RdBu_r")
    ax.set_xticks(np.arange(len(labels)))
    ax.set_yticks(np.arange(len(labels)))
    ax.set_xticklabels(labels, rotation=90)
    ax.set_yticklabels(labels)
    ax.set_xlabel("Candidate input row")
    ax.set_ylabel("Candidate input row")
    cax = mh.utils.make_square_add_cbar(ax)
    fig.colorbar(image, cax=cax)
    mh.label.exp_label(exp="ALEPH", data=True, llabel="Open Data", rlabel=r"$\sqrt{s} = 89$-93 GeV", loc=0, ax=ax)
    save_figure(fig, "hadronic_lineshape_v6_covariance_correlation")


def plot_reduced_fit_residuals(fit: dict[str, Any]) -> None:
    rows = fit["row_residuals"]
    x = np.asarray([row["sqrt_s_gev"] for row in rows], dtype=np.float64)
    residual = np.asarray([row["residual_nb"] for row in rows], dtype=np.float64)
    residual_unc = np.asarray([row["diagonal_uncertainty_nb"] for row in rows], dtype=np.float64)

    fig, ax = plt.subplots(figsize=(10, 10))
    ax.axhline(0.0, color="black", linewidth=1)
    ax.errorbar(x, residual, yerr=residual_unc, marker="o", linestyle="none", capsize=3, label="Residual")
    ax.set_xlabel(r"$\sqrt{s}$ [GeV]")
    ax.set_ylabel("Candidate minus toy fit [nb]")
    ax.legend(loc="best", fontsize="x-small")
    mh.label.exp_label(exp="ALEPH", data=True, llabel="Open Data", rlabel=r"$\sqrt{s} = 89$-93 GeV", loc=0, ax=ax)
    save_figure(fig, "hadronic_lineshape_v6_reduced_fit_residuals")


def plot_blocker_matrix(unblockability: dict[str, Any]) -> None:
    criteria = unblockability["criteria"]
    labels = [BLOCKER_LABELS[item["criterion"]] for item in criteria]
    values = np.asarray(
        [[1.0 if item["passes_human_gate"] else 0.0] for item in criteria],
        dtype=np.float64,
    )
    cmap = ListedColormap(["#b2182b", "#1b7837"])

    fig, ax = plt.subplots(figsize=(10, 10))
    fig.subplots_adjust(right=0.74)
    ax.imshow(values, vmin=0.0, vmax=1.0, cmap=cmap, aspect="auto")
    ax.set_xticks([0])
    ax.set_xticklabels(["Passes?"])
    ax.set_yticks(np.arange(len(labels), dtype=np.float64))
    ax.set_yticklabels(labels)
    ax.set_xlabel("Human-gate status")
    ax.set_ylabel("Phase 4b v6 criterion")
    ax.legend(
        handles=[
            Patch(facecolor="#b2182b", label="Blocking"),
            Patch(facecolor="#1b7837", label="Diagnostic pass"),
        ],
        loc="center left",
        bbox_to_anchor=(1.02, 0.5),
        borderaxespad=0.0,
        fontsize="x-small",
    )
    mh.label.exp_label(exp="ALEPH", data=True, llabel="Open Data", rlabel=r"$\sqrt{s} = 89$-93 GeV", loc=0, ax=ax)
    save_figure(fig, "hadronic_lineshape_v6_blocker_matrix")


def main() -> None:
    row_inputs = read_json(RESULTS / "hadronic_lineshape_row_inputs_v6.json")
    covariance = read_json(RESULTS / "hadronic_lineshape_covariance_v6.json")
    fit = read_json(RESULTS / "hadronic_lineshape_reduced_fit_v6.json")
    unblockability = read_json(RESULTS / "hadronic_lineshape_unblockability_matrix_v6.json")

    plot_row_cross_sections(row_inputs)
    plot_table21_ratios(row_inputs)
    plot_covariance_correlation(covariance)
    plot_reduced_fit_residuals(fit)
    plot_blocker_matrix(unblockability)
    update_captions(
        {
            "hadronic_lineshape_v6_row_cross_sections": (
                "V6 row-level candidate hadronic cross sections. The points use fixed-seed 10 percent selected archived "
                "hadronic yields, published ALEPH Table 4 luminosities, and the generated-before MC efficiency candidate. "
                "Published Table 21 cross sections are drawn only as validation references and are not used to tune or "
                "calibrate the candidate inputs."
            ),
            "hadronic_lineshape_v6_table21_ratios": (
                "V6 Table 21 validation ratios. The ratios localize where candidate row-level inputs differ from the "
                "published ALEPH validation table. This diagnostic does not define any correction, scale factor, "
                "luminosity, efficiency, or fit target."
            ),
            "hadronic_lineshape_v6_covariance_correlation": (
                "V6 row-level candidate covariance correlation. The matrix shows correlations among the twelve "
                "row-level generated-before candidate inputs, including common candidate-efficiency and candidate "
                "luminosity systematic components. This is a diagnostic covariance only, not the final hadronic "
                "lineshape fit covariance."
            ),
            "hadronic_lineshape_v6_reduced_fit_residuals": (
                "V6 reduced fit residuals. The residuals compare row-level candidate inputs to a non-final toy "
                "Lorentzian with fixed external ALEPH reference M_Z and Gamma_Z values. This figure is a scale and "
                "residual diagnostic only and does not authorize final local resonance-parameter results."
            ),
            "hadronic_lineshape_v6_blocker_matrix": (
                "V6 blocker matrix. The matrix summarizes which human-gate criteria remain failed and which diagnostic "
                "checks are no longer trivially underconstrained. The purpose is to make the downscope or unblocking "
                "decision reviewable without quoting any final physics result."
            ),
        }
    )


if __name__ == "__main__":
    main()
