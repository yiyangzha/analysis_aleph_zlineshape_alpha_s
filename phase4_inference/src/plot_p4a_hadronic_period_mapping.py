from __future__ import annotations

import json
import logging
from pathlib import Path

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

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "4a_expected" / "outputs"
FIGURES = OUT / "figures"
DIAGNOSTICS = OUT / "hadronic_period_mapping_diagnostics.json"

COLORS = {
    "low_scan": "tab:blue",
    "peak": "tab:green",
    "high_scan": "tab:red",
}
LABELS = {
    "low_scan": "low scan",
    "peak": "peak",
    "high_scan": "high scan",
}


def main() -> None:
    payload = json.loads(DIAGNOSTICS.read_text())
    rows = [
        row
        for row in payload["denominator_semantics"]["diagnostic_archive_fraction_rows"]
        if row["validation_category"] in {
            "independent_absolute_validation",
            "diagnostic_only_table21_ratio_only_due_luminosity",
            "diagnostic_only_table4_indicative_from_selected_hadrons",
        }
    ]
    rows = sorted(rows, key=lambda row: (row["year"], row["sqrt_s_gev"], row["row_id"]))
    if not rows:
        raise RuntimeError("No rows available for hadronic period mapping plot")

    FIGURES.mkdir(parents=True, exist_ok=True)
    mh.style.use("CMS")
    fig, ax = plt.subplots(figsize=(10, 10))

    x_positions = np.arange(len(rows), dtype=float)
    for group in ("low_scan", "peak", "high_scan"):
        mask = np.array([row["scan_group"] == group for row in rows], dtype=bool)
        if not np.any(mask):
            continue
        y = np.array(
            [
                float(row["diagnostic_implied_archive_fraction_from_external_reference"])
                for row in rows
            ],
            dtype=float,
        )[mask]
        yerr = np.array(
            [float(row["stat_uncertainty_from_selected_count_only"]) for row in rows],
            dtype=float,
        )[mask]
        ax.errorbar(
            x_positions[mask],
            y,
            yerr=yerr,
            marker="o",
            linestyle="none",
            color=COLORS[group],
            label=LABELS[group],
        )

    labels = [f"{row['year']} {row['table4_name']}" for row in rows]
    ax.set_xticks(x_positions, labels=labels, rotation=90)
    ax.set_ylabel(r"Selected / ($L_{\mathrm{Table\ 4}}\sigma_{\mathrm{Table\ 21}}$)")
    ax.set_xlabel("ALEPH Table 4 row")
    ax.set_ylim(bottom=0.0)
    ax.legend(loc="upper right", fontsize="x-small")
    mh.label.exp_label(
        exp="ALEPH",
        data=True,
        llabel="Open Data",
        rlabel=r"$\sqrt{s} \approx 89$-$93$ GeV",
        loc=0,
        ax=ax,
    )
    mh.mpl_magic(ax)

    pdf = FIGURES / "hadronic_period_mapping_archive_fraction.pdf"
    png = FIGURES / "hadronic_period_mapping_archive_fraction.png"
    fig.savefig(FIGURES / "hadronic_period_mapping_archive_fraction.pdf", bbox_inches="tight", dpi=200, transparent=True)
    fig.savefig(FIGURES / "hadronic_period_mapping_archive_fraction.png", bbox_inches="tight", dpi=200, transparent=True)
    plt.close(fig)
    log.info("Wrote %s and %s", pdf, png)


if __name__ == "__main__":
    main()
