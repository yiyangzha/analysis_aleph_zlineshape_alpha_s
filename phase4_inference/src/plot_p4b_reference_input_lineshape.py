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


def main() -> None:
    payload = read_json(RESULTS / "reference_input_hadronic_lineshape_fit.json")
    fit = payload["fit"]["published_reference_corrected"]
    local_fit = payload["fit"]["local_generated_before_candidate"]
    params = fit["fitted_parameters"]
    rows = fit["row_residuals"]
    local_rows = local_fit["row_residuals"]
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
    ax.errorbar(
        x,
        y,
        yerr=yerr,
        marker="o",
        linestyle="none",
        capsize=3,
        label="Published-reference fit input",
    )
    ax.errorbar(
        x,
        ylocal,
        yerr=ylocal_err,
        marker="s",
        linestyle="none",
        capsize=3,
        fillstyle="none",
        label="Local generated-before cross-check",
    )
    ax.set_xlabel(r"Luminosity-weighted $\sqrt{s}$ [GeV]")
    ax.set_ylabel("Hadronic cross section [nb]")
    ax.legend(loc="best", fontsize="x-small")
    mh.label.exp_label(exp="ALEPH", data=True, llabel="Open Data", rlabel=r"$\sqrt{s} = 89$-93 GeV", loc=0, ax=ax)
    save_figure(fig, "reference_input_hadronic_lineshape_fit")
    update_captions(
        {
            "reference_input_hadronic_lineshape_fit": (
                "Reference-input hadronic lineshape closure. The fitted points are the three published "
                "Table-21/reference hadronic cross sections associated with the fixed-seed 10 percent "
                "selected-yield rows, and the curve is the leading-log ISR-convolved Breit-Wigner shape "
                "with published ALEPH M_Z and Gamma_Z fixed. The open squares show the local "
                "generated-before candidate as a cross-check only; the fitted normalization is not the "
                "deconvolved LEP sigma0_had pseudo-observable and not an independent ALEPH official reproduction."
            )
        }
    )


if __name__ == "__main__":
    main()
