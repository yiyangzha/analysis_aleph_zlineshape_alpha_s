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
OUT = PHASE4 / "4c_observed" / "outputs"
RESULTS = OUT / "results"
FIG = OUT / "figures"
CAPTIONS = OUT / "figure_captions.json"


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text())


def array(payload: dict[str, Any], key: str) -> np.ndarray:
    return np.asarray(payload[key], dtype=np.float64)


def bin_edges(centers: np.ndarray, widths: np.ndarray) -> np.ndarray:
    return np.concatenate(([centers[0] - 0.5 * widths[0]], centers + 0.5 * widths))


def save(fig: plt.Figure, name: str) -> None:
    FIG.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG / f"{name}.pdf", bbox_inches="tight", dpi=200, transparent=True)
    fig.savefig(FIG / f"{name}.png", bbox_inches="tight", dpi=200, transparent=True)
    plt.close(fig)
    log.info("Wrote %s", FIG / f"{name}.pdf")


def label(ax: plt.Axes, rlabel: str = r"$\sqrt{s}\approx91.2$ GeV") -> None:
    mh.label.exp_label(exp="ALEPH", data=True, llabel="Open Data", rlabel=rlabel, loc=0, ax=ax)


def primary(payload: dict[str, Any]) -> dict[str, Any]:
    return payload["partitions"][payload["primary_partition"]]


def plot_unfolded_distribution(payload: dict[str, Any]) -> None:
    part = primary(payload)
    centers = array(payload, "bin_centers_tau")
    widths = array(payload, "bin_widths_tau")
    unfolded = array(part, "ibu_unfolded_density")
    detector = array(part, "detector_selected_tau_density")
    bbb = array(part, "bin_by_bin_corrected_density")
    cov = array(part, "total_covariance_density")
    sigma = np.sqrt(np.clip(np.diag(cov), 0.0, np.inf))
    edges = bin_edges(centers, widths)

    fig, (ax, rax) = plt.subplots(
        2,
        1,
        figsize=(10, 10),
        sharex=True,
        gridspec_kw={"height_ratios": [3, 1]},
    )
    fig.subplots_adjust(hspace=0)
    ax.errorbar(centers, unfolded, xerr=0.5 * widths, yerr=sigma, marker="o", linestyle="none", capsize=2, label="IBU unfolded")
    mh.histplot(detector, edges, histtype="step", color="0.55", label="Detector level", ax=ax)
    mh.histplot(bbb, edges, histtype="step", color="#d28e00", label="Bin-by-bin corrected", ax=ax)
    ax.set_ylabel(r"Normalized density $1/N\,dN/d\tau$")
    ax.legend(fontsize="x-small", loc="upper right")
    label(ax)

    with np.errstate(divide="ignore", invalid="ignore"):
        ratio = unfolded / bbb
        ratio_unc = sigma / bbb
    ratio[~np.isfinite(ratio)] = np.nan
    ratio_unc[~np.isfinite(ratio_unc)] = np.nan
    rax.errorbar(centers, ratio, xerr=0.5 * widths, yerr=ratio_unc, marker="o", linestyle="none", capsize=2)
    rax.axhline(1.0, color="black", linewidth=1)
    rax.set_ylabel("IBU / bbb")
    rax.set_xlabel(r"$\tau = 1 - T$")
    rax.set_ylim(0.8, 1.2)
    save(fig, "observed_thrust_unfolded_distribution")


def plot_method_shift(payload: dict[str, Any]) -> None:
    part = primary(payload)
    centers = array(payload, "bin_centers_tau")
    widths = array(payload, "bin_widths_tau")
    shift = array(part, "ibu_minus_bin_by_bin_density")
    sigma = np.sqrt(np.clip(np.diag(array(part, "total_covariance_density")), 0.0, np.inf))

    fig, ax = plt.subplots(figsize=(10, 10))
    ax.errorbar(centers, shift, xerr=0.5 * widths, yerr=sigma, marker="o", linestyle="none", capsize=2)
    ax.axhline(0.0, color="black", linewidth=1)
    ax.set_xlabel(r"$\tau = 1 - T$")
    ax.set_ylabel("IBU minus bin-by-bin density")
    label(ax)
    save(fig, "observed_thrust_unfolding_method_shift")


def plot_alpha_s(payload: dict[str, Any]) -> None:
    result = payload["alpha_s_M_Z_from_thrust"]
    value = result["value"]
    total = result["total_uncertainty"]
    components = result["uncertainty_components"]
    rows = [
        ("Codex\nthrust template", value, total, "#4c5be8"),
        ("OPAL 2005\nshape fits", 0.1191, 0.0048, "0.45"),
        ("OPAL 2011\nNNLO+NLLA", 0.1189, 0.0041, "0.55"),
        ("PDG 2024", 0.1180, 0.0009, "#2ca02c"),
    ]
    fig, ax = plt.subplots(figsize=(10, 10))
    y = np.arange(len(rows), dtype=np.float64)
    ax.axvline(0.1180, color="#2ca02c", linestyle=":", linewidth=0.9)
    for index, (_, central, unc, color) in enumerate(rows):
        ax.errorbar(central, index, xerr=unc, marker="o", linestyle="none", color=color, capsize=3)
    ax.set_yticks(y)
    ax.set_yticklabels([row[0] for row in rows])
    ax.set_xlabel(r"$\alpha_s(M_Z)$")
    ax.set_xlim(0.10, 0.15)
    label(ax)
    text = "\n".join(
        [
            f"stat {components['data_stat_from_unfolding_toys']:.4f}",
            f"method {components['unfolding_method_shift_ibu_minus_bin_by_bin']:.4f}",
            f"template {components['pythia6_effective_alpha_s_input']:.4f}",
        ]
    )
    mh.label.add_text(text, x=0.03, y=0.18, fontsize="x-small", ax=ax)
    save(fig, "observed_thrust_alpha_s_context")


def update_captions() -> None:
    captions = read_json(CAPTIONS) if CAPTIONS.exists() else {}
    captions.update(
        {
            "observed_thrust_unfolded_distribution": (
                "Full-data observed thrust unfolding. The detector-level peak-partition "
                "distribution from archived ALEPH data is unfolded with the Phase 4a MC "
                "response using four iterations of iterative Bayesian unfolding. The "
                "bin-by-bin corrected curve is shown as a method cross-check, and the "
                "ratio panel displays the IBU-to-bin-by-bin comparison."
            ),
            "observed_thrust_unfolding_method_shift": (
                "Observed thrust unfolding method shift. Points show the difference "
                "between the IBU unfolded density and the OPAL-style bin-by-bin corrected "
                "density in each tau bin. The uncertainties are the total covariance "
                "diagonal from data unfolding toys plus the carried Phase 4a MC model "
                "covariance."
            ),
            "observed_thrust_alpha_s_context": (
                "Thrust-template alpha-s context. The first row is Codex's linearized "
                "template estimate from the unfolded mean tau using local archived data "
                "and local MC. The remaining rows are published external comparison "
                "values and are not used as Codex fitted inputs."
            ),
        }
    )
    CAPTIONS.write_text(json.dumps(captions, indent=2, sort_keys=True) + "\n")
    log.info("Wrote %s", CAPTIONS)


def main() -> None:
    payload = read_json(RESULTS / "observed_thrust_result.json")
    plot_unfolded_distribution(payload)
    plot_method_shift(payload)
    plot_alpha_s(payload)
    update_captions()


if __name__ == "__main__":
    main()
