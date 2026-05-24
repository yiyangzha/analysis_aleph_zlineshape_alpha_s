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

np.random.seed(42)
mh.style.use("CMS")

HERE = Path(__file__).resolve().parent
PHASE4 = HERE.parent
OUT = PHASE4 / "4a_expected" / "outputs"
FIGURES = OUT / "figures"
DIAGNOSTICS = OUT / "hadronic_applicability_diagnostics.json"

PLOT_MODELS = [
    ("raw_selected_rate_no_efficiency", "Raw selected rate", "tab:gray", "o"),
    (
        "archive_selection_retention_conditional_on_reconstructed_t",
        "MC archive-retention candidate",
        "tab:blue",
        "s",
    ),
    (
        "generated_before_to_reconstructed_selected_efficiency_candidate",
        "MC generated-before candidate",
        "tab:orange",
        "^",
    ),
]


def read_json(path: Path) -> Any:
    return json.loads(path.read_text())


def independent_rows(payload: dict[str, Any], model_name: str) -> list[dict[str, Any]]:
    rows = [
        row
        for row in payload["rate_rows"]
        if row["model_name"] == model_name
        and row["validation_category"] == "independent_absolute_validation"
    ]
    return sorted(rows, key=lambda row: (row["sqrt_s_gev"], row["year"], row["table4_name"]))


def plot_applicability(payload: dict[str, Any]) -> None:
    fig, (ax, rax) = plt.subplots(
        2,
        1,
        figsize=(10, 10),
        gridspec_kw={"height_ratios": [3, 1]},
        sharex=True,
    )
    fig.subplots_adjust(hspace=0)

    reference_rows = independent_rows(payload, "raw_selected_rate_no_efficiency")
    x_ref = np.array([row["sqrt_s_gev"] for row in reference_rows], dtype=float)
    y_ref = np.array([row["table21_sigma_had_nb"] for row in reference_rows], dtype=float)
    y_ref_unc = np.array([row["table21_sigma_had_uncertainty_nb"] for row in reference_rows], dtype=float)
    ax.errorbar(
        x_ref,
        y_ref,
        yerr=y_ref_unc,
        fmt="o",
        color="black",
        label="Published ALEPH Table 21",
        markersize=5,
    )
    rax.axhline(1.0, color="black", linewidth=1.0, linestyle="--")

    offsets = {
        "raw_selected_rate_no_efficiency": -0.010,
        "archive_selection_retention_conditional_on_reconstructed_t": 0.0,
        "generated_before_to_reconstructed_selected_efficiency_candidate": 0.010,
    }
    all_ratios = []
    for model_name, label, color, marker in PLOT_MODELS:
        rows = independent_rows(payload, model_name)
        if not rows:
            continue
        x = np.array([row["sqrt_s_gev"] + offsets[model_name] for row in rows], dtype=float)
        y = np.array([row["candidate_sigma_nb"] for row in rows], dtype=float)
        y_unc = np.array([row["candidate_sigma_uncertainty_nb"] for row in rows], dtype=float)
        ratio = np.array([row["ratio_to_table21"] for row in rows], dtype=float)
        ratio_unc = np.array([row["ratio_uncertainty"] for row in rows], dtype=float)
        all_ratios.extend(ratio.tolist())
        ax.errorbar(
            x,
            y,
            yerr=y_unc,
            fmt=marker,
            color=color,
            label=label,
            markersize=5,
            linestyle="none",
        )
        rax.errorbar(
            x,
            ratio,
            yerr=ratio_unc,
            fmt=marker,
            color=color,
            markersize=5,
            linestyle="none",
        )

    ax.set_ylabel(r"$\sigma_{had}$ candidate [nb]")
    rax.set_ylabel("Candidate / Table 21")
    rax.set_xlabel(r"$\sqrt{s}$ [GeV]")
    ax.tick_params(labelbottom=False)
    ax.set_xlim(89.2, 93.2)
    finite_ratios = np.array([ratio for ratio in all_ratios if np.isfinite(ratio)], dtype=float)
    if finite_ratios.size:
        span = max(0.12, float(np.nanmax(np.abs(finite_ratios - 1.0))) * 1.25)
        rax.set_ylim(max(0.0, 1.0 - span), 1.0 + span)
        if span > 0.4:
            rax.set_yticks([0.5, 1.0, 1.5])
        else:
            rax.set_yticks([0.8, 1.0, 1.2])
    ax.legend(loc="upper right", fontsize="x-small")
    mh.mpl_magic(ax)
    mh.label.exp_label(
        exp="ALEPH",
        text="",
        loc=2,
        data=True,
        llabel="Open Data",
        rlabel=r"$\sqrt{s} = 89$-93 GeV",
        ax=ax,
    )

    FIGURES.mkdir(parents=True, exist_ok=True)
    fig.savefig(str(FIGURES / "hadronic_applicability_cross_sections.pdf"), bbox_inches="tight", dpi=200, transparent=True)
    fig.savefig(str(FIGURES / "hadronic_applicability_cross_sections.png"), bbox_inches="tight", dpi=200, transparent=True)
    plt.close(fig)
    log.info("Wrote %s", FIGURES / "hadronic_applicability_cross_sections.pdf")
    log.info("Wrote %s", FIGURES / "hadronic_applicability_cross_sections.png")


def main() -> None:
    payload = read_json(DIAGNOSTICS)
    plot_applicability(payload)


if __name__ == "__main__":
    main()
