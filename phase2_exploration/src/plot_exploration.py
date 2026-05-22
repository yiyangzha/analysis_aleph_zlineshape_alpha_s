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
logging.getLogger("mplhep").setLevel(logging.WARNING)

HERE = Path(__file__).resolve().parent
PHASE = HERE.parent
OUT = PHASE / "outputs"
FIG = OUT / "figures"

FIGURES = {
    "energy": {
        "filename": "energy_coverage",
        "xlabel": r"$\sqrt{s}$ [GeV]",
        "caption_key": "energy_coverage",
    },
    "n_charged": {
        "filename": "charged_multiplicity",
        "xlabel": "Charged hadron multiplicity",
        "caption_key": "charged_multiplicity",
    },
    "n_particle": {
        "filename": "particle_multiplicity",
        "xlabel": "Particle multiplicity",
        "caption_key": "particle_multiplicity",
    },
    "visible_p": {
        "filename": "visible_momentum",
        "xlabel": "Scalar visible momentum [GeV]",
        "caption_key": "visible_momentum",
    },
    "miss_p": {
        "filename": "missing_momentum",
        "xlabel": "Missing momentum [GeV]",
        "caption_key": "missing_momentum",
    },
    "miss_pt": {
        "filename": "missing_transverse_momentum",
        "xlabel": "Missing transverse momentum [GeV]",
        "caption_key": "missing_transverse_momentum",
    },
    "thrust": {
        "filename": "thrust",
        "xlabel": "Thrust",
        "caption_key": "thrust",
    },
    "sphericity": {
        "filename": "sphericity",
        "xlabel": "Sphericity",
        "caption_key": "sphericity",
    },
    "aplanarity": {
        "filename": "aplanarity",
        "xlabel": "Aplanarity",
        "caption_key": "aplanarity",
    },
}


def add_open_data_label(ax: plt.Axes) -> None:
    mh.label.exp_label(
        exp="ALEPH",
        data=True,
        llabel="Open Data",
        rlabel="1992-1995 data; 1994 MC",
        loc=2,
        ax=ax,
    )


def density(counts: np.ndarray, edges: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    total = np.sum(counts)
    widths = np.diff(edges)
    if total <= 0:
        zeros = np.zeros_like(counts, dtype=np.float64)
        return zeros, zeros
    values = counts / (total * widths)
    errors = np.sqrt(counts) / (total * widths)
    return values, errors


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


def density_ylabel(unit: object) -> str:
    if unit == "GeV":
        return r"Unit-area density [GeV$^{-1}$]"
    if isinstance(unit, str) and unit:
        return rf"Unit-area density [{unit}$^{{-1}}$]"
    return "Unit-area density"


def ratio_ylim(values: np.ndarray, errors: np.ndarray, mask: np.ndarray) -> tuple[float, float]:
    plotted = mask & np.isfinite(values) & np.isfinite(errors)
    if not np.any(plotted):
        return 0.5, 1.5
    interval_low = values[plotted] - errors[plotted]
    interval_high = values[plotted] + errors[plotted]
    low = min(float(np.min(interval_low)), 1.0)
    high = max(float(np.max(interval_high)), 1.0)
    if not np.isfinite(low) or not np.isfinite(high):
        return 0.5, 1.5
    span = high - low
    margin = max(0.05 * span, 0.05)
    return low - margin, high + margin


def plot_comparison(key: str, cfg: dict[str, str], survey: dict[str, object], arrays: np.lib.npyio.NpzFile) -> None:
    edges = arrays[f"{key}_edges"]
    data_counts = arrays[f"{key}_data"]
    mc_counts = arrays[f"{key}_mc"]
    centers = 0.5 * (edges[:-1] + edges[1:])
    xerr = 0.5 * np.diff(edges)
    data_density, data_err = density(data_counts, edges)
    mc_density, mc_err = density(mc_counts, edges)
    ratio_values, ratio_err, ratio_mask = ratio(data_density, data_err, mc_density, mc_err)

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
    ax.set_ylabel(density_ylabel(survey.get("unit", "")))
    ax.tick_params(labelbottom=False)
    ax.legend(loc="upper right", fontsize="x-small")
    chi2_ndf = survey.get("chi2_ndf")
    quality = survey.get("quality", "not evaluated")
    if isinstance(chi2_ndf, (int, float)):
        legend_title = f"chi2/ndf = {chi2_ndf:.2f}; {quality}"
        ax.legend(loc="upper right", fontsize="x-small", title=legend_title)
    add_open_data_label(ax)
    mh.mpl_magic(ax)

    rax.errorbar(
        centers[ratio_mask],
        ratio_values[ratio_mask],
        xerr=xerr[ratio_mask],
        yerr=ratio_err[ratio_mask],
        marker="o",
        linestyle="none",
        color="black",
    )
    rax.axhline(1.0, color="#1f77b4", linestyle="--", linewidth=1.5)
    rax.set_ylabel("Data / MC")
    rax.set_xlabel(cfg["xlabel"])
    rax.set_xlim(edges[0], edges[-1])
    rax.set_ylim(*ratio_ylim(ratio_values, ratio_err, ratio_mask))

    fig.savefig(FIG / f"{cfg['filename']}.pdf", bbox_inches="tight", dpi=200, transparent=True)
    fig.savefig(FIG / f"{cfg['filename']}.png", bbox_inches="tight", dpi=200, transparent=True)
    plt.close(fig)
    log.info("Wrote %s", cfg["filename"])


def plot_energy(cfg: dict[str, str], arrays: np.lib.npyio.NpzFile) -> None:
    key = "energy"
    edges = arrays[f"{key}_edges"]
    data_counts = arrays[f"{key}_data"]
    mc_counts = arrays[f"{key}_mc"]
    fig, ax = plt.subplots(figsize=(10, 10))
    mh.histplot(data_counts, edges, yerr=np.sqrt(data_counts), histtype="errorbar", color="black", label="Data")
    mh.histplot(mc_counts, edges, yerr=np.sqrt(mc_counts), histtype="errorbar", color="#1f77b4", label="MC")
    ax.set_xlabel(cfg["xlabel"])
    ax.set_ylabel("Events")
    ax.set_yscale("log")
    ax.set_xlim(edges[0], edges[-1])
    ax.legend(loc="upper right", fontsize="x-small")
    add_open_data_label(ax)
    mh.mpl_magic(ax)
    fig.savefig(FIG / f"{cfg['filename']}.pdf", bbox_inches="tight", dpi=200, transparent=True)
    fig.savefig(FIG / f"{cfg['filename']}.png", bbox_inches="tight", dpi=200, transparent=True)
    plt.close(fig)
    log.info("Wrote %s", cfg["filename"])


def write_caption_index(survey: dict[str, dict[str, object]]) -> None:
    captions = {
        "energy_coverage": (
            "Energy coverage of the archived ALEPH reconstructed data and 1994 MC, shown as raw event counts. "
            "The plot shows that the data contain off-peak scan points while the local MC is concentrated at one near-peak energy, so Phase 3 and Phase 4 cannot assume full scan MC coverage."
        ),
        "charged_multiplicity": (
            "Charged hadron multiplicity in the `aftercut` reconstructed `t` trees, normalized to unit area. "
            "The absence of strict two-prong data events and the poor normalized data/MC chi2 support the Phase 2 conclusion that these ntuples are hadronic-preselected rather than inclusive lepton-pair samples."
        ),
        "particle_multiplicity": (
            "Total reconstructed particle multiplicity in the `aftercut` reconstructed `t` trees, normalized to unit area. "
            "The multiplicity scale is characteristic of hadronic Z decays, and the low-multiplicity region is too sparse to support independent e+e-, mu+mu-, or tau+tau- event-count measurements."
        ),
        "visible_momentum": (
            "Scalar visible momentum from the sum of reconstructed particle momentum magnitudes, normalized to unit area. "
            "The broad data/MC difference is a Phase 3 input-variable warning and should not be corrected by an ad hoc scale factor without an independent calibration."
        ),
        "missing_momentum": (
            "Missing momentum in the reconstructed `aftercut` trees, normalized to unit area. "
            "This variable has acceptable normalized data/MC agreement in the exploratory chi2 test, but it cannot by itself provide tau-pair purity without a channel label or sideband closure."
        ),
        "missing_transverse_momentum": (
            "Missing transverse momentum in the reconstructed `aftercut` trees, normalized to unit area. "
            "The modelling quality is acceptable for exploratory use, making it a plausible Phase 3 diagnostic variable for two-photon and tau-like sidebands."
        ),
        "thrust": (
            "Thrust in the reconstructed `aftercut` trees, normalized to unit area. "
            "The observed shape difference is too large for direct MVA input use without calibration or rejection under the Phase 3 data/MC agreement gate."
        ),
        "sphericity": (
            "Sphericity in the reconstructed `aftercut` trees, normalized to unit area. "
            "The data/MC discrepancy is a modelling warning for event-shape based selections and must be revisited if this variable enters a Phase 3 classifier."
        ),
        "aplanarity": (
            "Aplanarity in the reconstructed `aftercut` trees, normalized to unit area. "
            "The comparison is useful as an event-shape diagnostic, but the exploratory chi2 classifies it as poorly modelled for precision selection inputs."
        ),
    }
    index = {
        key: {
            "pdf": f"figures/{FIGURES[key]['filename']}.pdf",
            "png": f"figures/{FIGURES[key]['filename']}.png",
            "caption": captions[FIGURES[key]["caption_key"]],
            "survey": survey.get(key, {}),
        }
        for key in FIGURES
    }
    (OUT / "figure_captions.json").write_text(json.dumps(index, indent=2, sort_keys=True) + "\n")


def main() -> None:
    mh.style.use("CMS")
    FIG.mkdir(parents=True, exist_ok=True)
    arrays = np.load(OUT / "histograms.npz")
    survey = json.loads((OUT / "variable_survey.json").read_text())
    for key, cfg in FIGURES.items():
        if key == "energy":
            plot_energy(cfg, arrays)
        else:
            plot_comparison(key, cfg, survey.get(key, {}), arrays)
    write_caption_index(survey)
    log.info("Wrote figure caption index")


if __name__ == "__main__":
    main()
