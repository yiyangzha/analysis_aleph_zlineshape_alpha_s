from __future__ import annotations

import json
import logging
import math
import shutil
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
P4A_OUT = PHASE4 / "4a_expected" / "outputs"


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text())


def arr(payload: dict[str, Any], key: str) -> np.ndarray:
    return np.asarray(payload[key], dtype=np.float64)


def save(fig: plt.Figure, name: str) -> None:
    FIG.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG / f"{name}.pdf", bbox_inches="tight", dpi=200, transparent=True)
    fig.savefig(FIG / f"{name}.png", bbox_inches="tight", dpi=200, transparent=True)
    plt.close(fig)
    log.info("Wrote %s", FIG / f"{name}.pdf")


def label(ax: plt.Axes, kind: str = "Open Data", loc: int = 0) -> None:
    mh.label.exp_label(
        exp="ALEPH",
        data=True,
        llabel=kind,
        rlabel=r"$\sqrt{s} \approx 91.2$ GeV",
        loc=loc,
        ax=ax,
    )


def finite_limits(values: np.ndarray, pad: float = 0.2) -> tuple[float, float]:
    finite = values[np.isfinite(values)]
    if len(finite) == 0:
        return 0.0, 1.0
    low = float(np.min(finite))
    high = float(np.max(finite))
    span = high - low if high > low else max(abs(high), 1.0)
    return low - pad * span, high + pad * span


def plot_split_fraction(yields: dict[str, Any]) -> None:
    rows = yields["file_rows"]
    x = np.arange(len(rows))
    frac = np.array([row["partial_entry_fraction"] for row in rows], dtype=np.float64)
    entries = np.array([row["entries"] for row in rows], dtype=np.float64)
    yerr = np.sqrt(0.10 * 0.90 / entries)
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.errorbar(x, frac, yerr=yerr, fmt="o", color="black", label="Fixed-seed data split")
    ax.axhline(0.10, color="tab:orange", linestyle="--", label="Target 10 percent")
    ax.set_xticks(x)
    ax.set_xticklabels([row["file"].replace("_recons_aftercut-MERGED.root", "") for row in rows], rotation=35, ha="right")
    ax.set_ylabel("Partial entry fraction")
    ax.set_xlabel("Archived data file")
    ax.set_ylim(*finite_limits(frac, pad=0.6))
    ax.legend(fontsize="x-small")
    label(ax)
    save(fig, "partial_split_fraction_by_file")


def plot_hadronic_yields(yields: dict[str, Any]) -> None:
    rows = yields["scan_group_rows"]
    x = np.arange(len(rows))
    observed = np.array([row["partial_selected_count"] for row in rows], dtype=np.float64)
    expected = np.array([row["expected_partial_selected_from_phase3"] for row in rows], dtype=np.float64)
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.errorbar(x - 0.06, observed, yerr=np.sqrt(np.maximum(observed, 1.0)), fmt="o", label="10 percent data")
    ax.errorbar(x + 0.06, expected, yerr=np.sqrt(np.maximum(expected * 0.90, 1.0)), fmt="s", label="Phase 3 scaled expectation")
    ax.set_xticks(x)
    ax.set_xticklabels([row["local_scan_group"].replace("_", " ") for row in rows], rotation=25, ha="right")
    ax.set_ylabel("Selected events")
    ax.set_xlabel("Local scan group")
    ax.set_yscale("log")
    ax.legend(fontsize="x-small")
    label(ax)
    save(fig, "partial_hadronic_yields_by_scan_group")


def plot_detector_ratio(thrust: dict[str, Any]) -> None:
    centers = arr(thrust, "bin_centers_tau")
    widths = arr(thrust, "bin_widths_tau")
    data_density = arr(thrust, "detector_selected_tau_density")
    mc_density = arr(thrust, "phase4a_detector_mc_density")
    counts = arr(thrust, "raw_detector_selected_tau_counts")
    ratio = arr(thrust, "detector_selected_data_over_phase4a_mc_ratio")
    sigma_density = np.divide(data_density, np.sqrt(np.maximum(counts, 1.0)), out=np.zeros_like(data_density), where=counts > 0)
    sigma_ratio = np.divide(sigma_density, mc_density, out=np.zeros_like(sigma_density), where=mc_density > 0)

    fig, (ax, rax) = plt.subplots(
        2,
        1,
        figsize=(10, 10),
        gridspec_kw={"height_ratios": [3, 1]},
        sharex=True,
    )
    fig.subplots_adjust(hspace=0)
    ax.errorbar(centers, data_density, xerr=widths / 2, yerr=sigma_density, fmt="o", color="black", label="10 percent data")
    ax.errorbar(centers, mc_density, xerr=widths / 2, fmt="s", color="tab:orange", label="Phase 4a reco MC")
    rax.errorbar(centers, ratio, xerr=widths / 2, yerr=sigma_ratio, fmt="o", color="black")
    rax.axhline(1.0, color="tab:orange", linestyle="--")
    ax.set_ylabel("Detector density")
    rax.set_ylabel("Data/MC")
    rax.set_xlabel(r"$\tau = 1 - T$")
    ax.legend(fontsize="x-small")
    label(ax)
    save(fig, "partial_detector_thrust_data_mc_ratio")


def plot_corrected_vs_expected(thrust: dict[str, Any], comparisons: dict[str, Any]) -> None:
    centers = arr(thrust, "bin_centers_tau")
    widths = arr(thrust, "bin_widths_tau")
    corrected = arr(thrust, "corrected_partial_density")
    covariance = np.asarray(thrust["total_diagnostic_covariance_density"], dtype=np.float64)
    expected = corrected - arr(comparisons, "corrected_minus_phase4a_truth_density")
    sigma = np.sqrt(np.clip(np.diag(covariance), 0.0, np.inf))
    with np.errstate(divide="ignore", invalid="ignore"):
        ratio = corrected / expected
        ratio_sigma = sigma / expected
    ratio[~np.isfinite(ratio)] = np.nan
    ratio_sigma[~np.isfinite(ratio_sigma)] = np.nan

    fig, (ax, rax) = plt.subplots(
        2,
        1,
        figsize=(10, 10),
        gridspec_kw={"height_ratios": [3, 1]},
        sharex=True,
    )
    fig.subplots_adjust(hspace=0)
    ax.errorbar(centers, corrected, xerr=widths / 2, yerr=sigma, fmt="o", color="black", label="Corrected 10 percent data")
    ax.errorbar(centers, expected, xerr=widths / 2, fmt="s", color="tab:orange", label="Phase 4a expected truth")
    rax.errorbar(centers, ratio, xerr=widths / 2, yerr=ratio_sigma, fmt="o", color="black")
    rax.axhline(1.0, color="tab:orange", linestyle="--")
    ax.set_ylabel("Corrected density")
    rax.set_ylabel("Data/exp.")
    rax.set_xlabel(r"$\tau = 1 - T$")
    ax.legend(fontsize="x-small")
    label(ax)
    save(fig, "partial_corrected_thrust_vs_expected")


def plot_pulls(thrust: dict[str, Any], comparisons: dict[str, Any]) -> None:
    centers = arr(thrust, "bin_centers_tau")
    widths = arr(thrust, "bin_widths_tau")
    pulls = np.asarray([np.nan if value is None else value for value in comparisons["pulls_vs_phase4a_truth"]], dtype=np.float64)
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.errorbar(centers, pulls, xerr=widths / 2, fmt="o", color="black", label="10 percent data pulls")
    ax.axhline(0.0, color="tab:orange", linestyle="--")
    ax.axhline(3.0, color="tab:red", linestyle=":")
    ax.axhline(-3.0, color="tab:red", linestyle=":")
    ax.set_ylabel("Pull vs Phase 4a expected")
    ax.set_xlabel(r"$\tau = 1 - T$")
    ax.legend(fontsize="x-small")
    label(ax)
    save(fig, "partial_corrected_thrust_pulls")


def plot_correlation(covariance: dict[str, Any]) -> None:
    corr = np.asarray(covariance["total_diagnostic_correlation_density"], dtype=np.float64)
    fig, ax = plt.subplots(figsize=(10, 10))
    mesh = ax.pcolormesh(np.arange(corr.shape[1] + 1), np.arange(corr.shape[0] + 1), corr, vmin=-1.0, vmax=1.0, cmap="coolwarm")
    cax = mh.utils.make_square_add_cbar(ax)
    fig.colorbar(mesh, cax=cax)
    ax.set_xlabel("Tau bin")
    ax.set_ylabel("Tau bin")
    label(ax)
    save(fig, "partial_covariance_correlation")


def plot_lineshape_readiness() -> None:
    status = read_json(P4A_OUT / "results" / "hadronic_lineshape_status.json")
    requirements = status["requirements"]
    order = {"ready": 2.0, "partial": 1.0, "blocked": 0.0}
    x = np.arange(len(requirements))
    y = np.array([order.get(item["status"], 0.0) for item in requirements], dtype=np.float64)
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.errorbar(x, y, fmt="o", color="black", label="Phase 4b readiness")
    ax.set_xticks(x)
    ax.set_xticklabels([item["item"].replace("-", " ") for item in requirements], rotation=35, ha="right")
    ax.set_yticks([0.0, 1.0, 2.0])
    ax.set_yticklabels(["Blocked", "Partial", "Ready"])
    ax.set_ylabel("Input status")
    ax.set_xlabel("Hadronic lineshape requirement")
    ax.legend(fontsize="x-small")
    label(ax)
    save(fig, "partial_lineshape_readiness")


def main() -> None:
    yields = read_json(RESULTS / "partial_hadronic_yields.json")
    thrust = read_json(RESULTS / "partial_thrust_data_result.json")
    comparisons = read_json(RESULTS / "partial_validation_comparisons.json")
    covariance = read_json(RESULTS / "partial_covariance_diagnostics.json")

    plot_split_fraction(yields)
    plot_hadronic_yields(yields)
    plot_detector_ratio(thrust)
    plot_corrected_vs_expected(thrust, comparisons)
    plot_pulls(thrust, comparisons)
    plot_correlation(covariance)
    plot_lineshape_readiness()

    captions = {
        "partial_split_fraction_by_file": "Partial split fraction by file. The points show the deterministic fixed-seed 10 percent data fraction in each archived data file, with binomial uncertainties around the target fraction. Agreement with the target verifies the split mechanics and is not a physics result.",
        "partial_hadronic_yields_by_scan_group": "Partial hadronic yields by scan group. The 10 percent selected yields are compared with the Phase 3 full-data selected-yield handoff scaled by the predeclared split fraction. These points validate the partial-unblinding split and do not form absolute cross sections or luminosities.",
        "partial_detector_thrust_data_mc_ratio": "Detector-level thrust data and MC comparison. The upper panel compares the 10 percent selected data tau distribution with the Phase 4a validation-half reconstructed MC shape, and the lower panel shows the data-to-MC ratio. The MC is single-energy near-peak simulation, so off-peak interpretation remains limited.",
        "partial_corrected_thrust_vs_expected": "Corrected 10 percent thrust diagnostic. The corrected partial-data normalized tau distribution is compared with the Phase 4a expected particle-level truth reference using the carried diagnostic covariance. This is a data-readiness check, not a final observed thrust result.",
        "partial_corrected_thrust_pulls": "Corrected 10 percent thrust pulls. Pulls compare the corrected partial-data density with the Phase 4a expected truth reference using the total diagnostic covariance. Threshold lines mark the predeclared 3 sigma diagnostic warning level without implying any retuning of the correction.",
        "partial_covariance_correlation": "Partial thrust covariance correlation. The matrix shows the total diagnostic correlation used for the 10 percent corrected-thrust comparison after adding data statistics and Phase 4a expected-model covariance. The unit-area normalization constraint is handled by dropping the final bin for chi2 calculations.",
        "partial_lineshape_readiness": "Hadronic lineshape readiness at Phase 4b. The statuses carry forward the Phase 4a readiness assessment after adding 10 percent split diagnostics. Exact period mapping, backgrounds, off-peak acceptance, ISR modelling, and active covariance remain insufficient for a non-circular lineshape fit.",
    }
    (OUT / "figure_captions.json").write_text(json.dumps(captions, indent=2, sort_keys=True) + "\n")
    log.info("Wrote %s", OUT / "figure_captions.json")

    source_bib = P4A_OUT / "references.bib"
    target_bib = OUT / "references.bib"
    if source_bib.exists():
        shutil.copyfile(source_bib, target_bib)
        log.info("Copied %s", target_bib)


if __name__ == "__main__":
    main()
