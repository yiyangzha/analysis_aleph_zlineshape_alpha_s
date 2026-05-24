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
    ]
    markers = ["o", "s", "^", "D"]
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
    ax.set_ylabel("Diagnostic residual [nb] or pull")
    ax.legend(loc="best", fontsize="x-small")
    mh.label.exp_label(exp="ALEPH", data=True, llabel="Open Data", rlabel=r"$\sqrt{s} = 89$-93 GeV", loc=0, ax=ax)
    save_figure(fig, "candidate_hadronic_fit_residuals")


def plot_covariance(covariance: dict[str, Any]) -> None:
    corr = np.asarray(covariance["total_candidate_correlation"], dtype=np.float64)
    labels = covariance["row_labels"]
    fig, ax = plt.subplots(figsize=(10, 10))
    im = ax.imshow(corr, vmin=-1.0, vmax=1.0, cmap="RdBu_r")
    ax.set_xticks(np.arange(len(labels)))
    ax.set_yticks(np.arange(len(labels)))
    ax.set_xticklabels(labels, rotation=90)
    ax.set_yticklabels(labels)
    ax.set_xlabel("ALEPH Table 4 row")
    ax.set_ylabel("ALEPH Table 4 row")
    cax = fig.add_axes([0.92, 0.18, 0.03, 0.64])
    fig.colorbar(im, cax=cax)
    mh.label.exp_label(exp="ALEPH", data=True, llabel="Open Data", rlabel=r"$\sqrt{s} = 89$-93 GeV", loc=0, ax=ax)
    save_figure(fig, "candidate_hadronic_covariance_correlation")


def main() -> None:
    inputs = read_json(RESULTS / "hadronic_lineshape_gate_inputs.json")
    covariance = read_json(RESULTS / "hadronic_lineshape_gate_covariance.json")
    fit = read_json(RESULTS / "hadronic_lineshape_fit_diagnostic.json")
    plot_cross_sections(inputs)
    plot_fit_residuals(fit)
    plot_covariance(covariance)
    update_captions(
        {
            "candidate_hadronic_cross_sections": (
                "Candidate hadronic cross sections. The points show fixed-seed 10 percent selected archived hadronic "
                "yields divided by published ALEPH luminosities under explicitly labelled correction scenarios. These "
                "are candidate diagnostics, not final corrected cross sections, because correction/background "
                "applicability and full covariance remain incomplete."
            ),
            "candidate_hadronic_fit_residuals": (
                "Candidate fit residuals. The residuals compare candidate cross-section inputs to the non-final toy "
                "diagnostic fit and are shown only to test plumbing and identify scale problems. This is not an "
                "ISR-convoluted Breit-Wigner validation and does not authorize final resonance-parameter results."
            ),
            "candidate_hadronic_covariance_correlation": (
                "Candidate covariance correlation. The matrix visualizes the current candidate covariance for the "
                "local aftercut-retention scenario, including the common candidate-efficiency component. The matrix is "
                "a diagnostic covariance only and is not the final hadronic lineshape fit covariance."
            ),
        }
    )


if __name__ == "__main__":
    main()
