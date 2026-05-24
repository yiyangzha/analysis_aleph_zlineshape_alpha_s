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
mh.style.use("CMS")

HERE = Path(__file__).resolve().parent
PHASE4 = HERE.parent
OUT = PHASE4 / "4b_partial" / "outputs"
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


def update_captions(new_captions: dict[str, str]) -> None:
    captions = read_json(CAPTIONS) if CAPTIONS.exists() else {}
    captions.update(new_captions)
    CAPTIONS.write_text(json.dumps(captions, indent=2, sort_keys=True) + "\n")
    log.info("Updated %s", CAPTIONS)


def plot_cross_sections(inputs: dict[str, Any]) -> None:
    fig, ax = plt.subplots(figsize=(10, 10))
    scenario_order = [
        "raw_selected_rate",
        "published_charged_track_candidate",
        "published_calorimeter_candidate",
        "local_aftercut_retention_candidate",
        "generated_before_to_reconstructed_selected_efficiency_candidate",
    ]
    markers = ["o", "s", "^", "D", "P"]
    x = np.asarray([row["published_scan_point"]["sqrt_s_gev"] for row in inputs["rows"]], dtype=np.float64)
    for index, scenario_id in enumerate(scenario_order):
        y = np.asarray([row["cross_section_candidates"][scenario_id]["sigma_nb"] for row in inputs["rows"]])
        yerr = np.asarray(
            [row["cross_section_candidates"][scenario_id]["total_candidate_uncertainty_nb"] for row in inputs["rows"]]
        )
        label = inputs["correction_scenarios"][scenario_id]["label"]
        ax.errorbar(x, y, yerr=yerr, marker=markers[index], linestyle="none", label=label, capsize=3)
    ax.set_xlabel(r"$\sqrt{s}$ [GeV]")
    ax.set_ylabel("Candidate hadronic cross section [nb]")
    ax.legend(loc="best", fontsize="x-small")
    mh.label.exp_label(exp="ALEPH", data=True, llabel="Open Data", rlabel=r"$\sqrt{s} = 89$-93 GeV", loc=0, ax=ax)
    save_figure(fig, "candidate_hadronic_cross_sections")


def plot_scan_group_cross_sections(scan_inputs: dict[str, Any]) -> None:
    fig, ax = plt.subplots(figsize=(10, 10))
    scenario_id = scan_inputs["primary_diagnostic_scenario"]
    rows = scan_inputs["rows"]
    x = np.asarray([row["sqrt_s_luminosity_weighted_gev"] for row in rows], dtype=np.float64)
    y = np.asarray([row["cross_section_candidates"][scenario_id]["sigma_nb"] for row in rows], dtype=np.float64)
    yerr = np.asarray(
        [row["cross_section_candidates"][scenario_id]["total_candidate_uncertainty_nb"] for row in rows],
        dtype=np.float64,
    )
    yref = np.asarray(
        [row["table21_validation_reference"]["luminosity_weighted_sigma_had_nb"] for row in rows],
        dtype=np.float64,
    )
    yreferr = np.asarray(
        [row["table21_validation_reference"]["luminosity_weighted_uncertainty_nb"] for row in rows],
        dtype=np.float64,
    )
    ax.errorbar(x, y, yerr=yerr, marker="P", linestyle="none", capsize=3, label="Generated-before candidate")
    ax.errorbar(x, yref, yerr=yreferr, marker="o", linestyle="none", capsize=3, label="Table 21 validation only")
    ax.set_xlabel(r"Luminosity-weighted $\sqrt{s}$ [GeV]")
    ax.set_ylabel("Hadronic cross section [nb]")
    ax.legend(loc="best", fontsize="x-small")
    mh.label.exp_label(exp="ALEPH", data=True, llabel="Open Data", rlabel=r"$\sqrt{s} = 89$-93 GeV", loc=0, ax=ax)
    save_figure(fig, "candidate_hadronic_scan_group_cross_sections")


def plot_fit_residuals(fit: dict[str, Any]) -> None:
    fig, ax = plt.subplots(figsize=(10, 10))
    rows = fit["row_residuals"]
    x = np.asarray([row["sqrt_s_gev"] for row in rows], dtype=np.float64)
    residual = np.asarray([row["residual_nb"] for row in rows], dtype=np.float64)
    residual_unc = np.asarray([row["diagonal_uncertainty_nb"] for row in rows], dtype=np.float64)
    pulls = np.asarray([row["pull_diagonal"] for row in rows], dtype=np.float64)
    ax.axhline(0.0, color="black", linewidth=1)
    ax.errorbar(x, residual, yerr=residual_unc, marker="o", linestyle="none", capsize=3, label="Residual")
    ax.scatter(x, pulls, marker="s", label="Diagonal pull")
    ax.set_xlabel(r"$\sqrt{s}$ [GeV]")
    ax.set_ylabel("Underconstrained diagnostic residual [nb] or pull")
    ax.legend(loc="best", fontsize="x-small")
    mh.label.exp_label(exp="ALEPH", data=True, llabel="Open Data", rlabel=r"$\sqrt{s} = 89$-93 GeV", loc=0, ax=ax)
    save_figure(fig, "candidate_hadronic_fit_residuals")


def plot_covariance(covariance: dict[str, Any]) -> None:
    corr = np.asarray(covariance["total_candidate_correlation"], dtype=np.float64)
    labels = covariance["row_labels"]
    display_labels = {"low_scan": "Low scan", "peak": "Peak", "high_scan": "High scan"}
    tick_labels = [display_labels.get(label, label.replace("_", " ").capitalize()) for label in labels]
    fig, ax = plt.subplots(figsize=(10, 10))
    im = ax.imshow(corr, vmin=-1.0, vmax=1.0, cmap="RdBu_r")
    ax.set_xticks(np.arange(len(labels)))
    ax.set_yticks(np.arange(len(labels)))
    ax.set_xticklabels(tick_labels, rotation=90)
    ax.set_yticklabels(tick_labels)
    ax.set_xlabel("Scan-group aggregate")
    ax.set_ylabel("Scan-group aggregate")
    cax = mh.utils.make_square_add_cbar(ax)
    fig.colorbar(im, cax=cax)
    mh.label.exp_label(exp="ALEPH", data=True, llabel="Open Data", rlabel=r"$\sqrt{s} = 89$-93 GeV", loc=0, ax=ax)
    save_figure(fig, "candidate_hadronic_covariance_correlation")


def main() -> None:
    inputs = read_json(RESULTS / "hadronic_lineshape_gate_inputs.json")
    scan_inputs = read_json(RESULTS / "hadronic_lineshape_scan_group_inputs.json")
    covariance = read_json(RESULTS / "hadronic_lineshape_gate_covariance.json")
    fit = read_json(RESULTS / "hadronic_lineshape_fit_diagnostic.json")
    plot_cross_sections(inputs)
    plot_scan_group_cross_sections(scan_inputs)
    plot_fit_residuals(fit)
    plot_covariance(covariance)
    update_captions(
        {
            "candidate_hadronic_cross_sections": (
                "Candidate hadronic cross sections. The points show fixed-seed 10 percent selected archived hadronic "
                "yields divided by published ALEPH luminosities under explicitly labelled correction scenarios, "
                "including the generated-before MC candidate. These are candidate diagnostics, not final corrected "
                "cross sections, because correction/background applicability and full covariance remain incomplete."
            ),
            "candidate_hadronic_scan_group_cross_sections": (
                "Scan-aggregate generated-before hadronic cross sections. The markers show the three scan-group "
                "candidate inputs built from summed fixed-seed selected yields and summed scaled published ALEPH "
                "Table 4 luminosities. Published Table 21 hadronic cross sections are overlaid only as validation "
                "references and are not used to choose, tune, or calibrate the generated-before efficiency."
            ),
            "candidate_hadronic_fit_residuals": (
                "Candidate fit residuals. The residuals compare candidate cross-section inputs to the non-final toy "
                "diagnostic fit and are shown only to test plumbing and identify scale problems. The three-point "
                "scan-aggregate fit is underconstrained by construction and does not authorize final resonance-parameter results."
            ),
            "candidate_hadronic_covariance_correlation": (
                "Candidate covariance correlation. The matrix visualizes the current scan-aggregate candidate covariance for the "
                "generated-before scenario, including the common candidate-efficiency component. The matrix is "
                "a diagnostic covariance only and is not the final hadronic lineshape fit covariance."
            ),
        }
    )


if __name__ == "__main__":
    main()
