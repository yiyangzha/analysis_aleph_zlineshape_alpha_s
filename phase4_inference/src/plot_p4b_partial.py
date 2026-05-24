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


def partition_label(partition: str) -> str:
    return partition.replace("_", " ")


def partition_thrust(thrust: dict[str, Any], partition: str) -> dict[str, Any]:
    return thrust["partitions"][partition]


def partition_comparison(comparisons: dict[str, Any], partition: str) -> dict[str, Any]:
    return comparisons["partition_comparisons"][partition]


def plot_detector_ratio(thrust: dict[str, Any], partition: str, name: str) -> None:
    centers = arr(thrust, "bin_centers_tau")
    widths = arr(thrust, "bin_widths_tau")
    payload = partition_thrust(thrust, partition)
    data_density = arr(payload, "detector_selected_tau_density")
    mc_density = arr(payload, "phase4a_detector_mc_density")
    counts = arr(payload, "raw_detector_selected_tau_counts")
    ratio = arr(payload, "detector_selected_data_over_phase4a_mc_ratio")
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
    data_label = "10 percent " + partition_label(partition) + " data"
    ax.errorbar(
        centers,
        data_density,
        xerr=widths / 2,
        yerr=sigma_density,
        fmt="o",
        color="black",
        label=data_label,
    )
    ax.errorbar(centers, mc_density, xerr=widths / 2, fmt="s", color="tab:orange", label="Phase 4a reco MC")
    rax.errorbar(centers, ratio, xerr=widths / 2, yerr=sigma_ratio, fmt="o", color="black")
    rax.axhline(1.0, color="tab:orange", linestyle="--")
    ax.set_ylabel("Detector density")
    rax.set_ylabel("Data/MC")
    rax.set_xlabel(r"$\tau = 1 - T$")
    ax.legend(fontsize="x-small")
    label(ax)
    save(fig, name)


def plot_corrected_vs_expected(thrust: dict[str, Any], comparisons: dict[str, Any], partition: str, name: str) -> None:
    centers = arr(thrust, "bin_centers_tau")
    widths = arr(thrust, "bin_widths_tau")
    thrust_payload = partition_thrust(thrust, partition)
    comparison_payload = partition_comparison(comparisons, partition)
    corrected = arr(thrust_payload, "corrected_partial_density")
    covariance = np.asarray(thrust_payload["total_diagnostic_covariance_density"], dtype=np.float64)
    expected = corrected - arr(comparison_payload, "corrected_minus_phase4a_truth_density")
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
    corrected_label = "Corrected 10 percent " + partition_label(partition) + " data"
    ax.errorbar(
        centers,
        corrected,
        xerr=widths / 2,
        yerr=sigma,
        fmt="o",
        color="black",
        label=corrected_label,
    )
    ax.errorbar(centers, expected, xerr=widths / 2, fmt="s", color="tab:orange", label="Phase 4a expected truth")
    rax.errorbar(centers, ratio, xerr=widths / 2, yerr=ratio_sigma, fmt="o", color="black")
    rax.axhline(1.0, color="tab:orange", linestyle="--")
    ax.set_ylabel("Corrected density")
    rax.set_ylabel("Data/exp.")
    rax.set_xlabel(r"$\tau = 1 - T$")
    ax.legend(fontsize="x-small")
    label(ax)
    save(fig, name)


def plot_pulls(thrust: dict[str, Any], comparisons: dict[str, Any], partition: str, name: str) -> None:
    centers = arr(thrust, "bin_centers_tau")
    widths = arr(thrust, "bin_widths_tau")
    comparison_payload = partition_comparison(comparisons, partition)
    pulls = np.asarray([np.nan if value is None else value for value in comparison_payload["pulls_vs_phase4a_truth"]], dtype=np.float64)
    finite = pulls[np.isfinite(pulls)]
    y_limit = max(4.5, float(np.max(np.abs(finite))) + 0.8) if len(finite) else 4.5
    fig, ax = plt.subplots(figsize=(10, 10))
    pulls_label = partition_label(partition) + " pulls"
    ax.errorbar(centers, pulls, xerr=widths / 2, fmt="o", color="black", label=pulls_label)
    ax.axhline(0.0, color="tab:orange", linestyle="--")
    ax.axhline(3.0, color="tab:red", linestyle=":")
    ax.axhline(-3.0, color="tab:red", linestyle=":")
    ax.set_ylim(-y_limit, y_limit)
    ax.set_ylabel("Pull vs Phase 4a expected")
    ax.set_xlabel(r"$\tau = 1 - T$")
    ax.legend(fontsize="x-small", loc="upper center", bbox_to_anchor=(0.5, 1.10))
    label(ax)
    save(fig, name)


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


def plot_partition_chi2_summary(thrust: dict[str, Any], comparisons: dict[str, Any]) -> None:
    rows = thrust["partition_rows"]
    partitions = [row["partition"] for row in rows]
    x = np.arange(len(partitions))
    chi2_ndf = np.array(
        [
            comparisons["partition_comparisons"][partition]["full_covariance_chi2_vs_phase4a_truth"]["chi2_ndf"]
            for partition in partitions
        ],
        dtype=np.float64,
    )
    p_values = np.array(
        [
            comparisons["partition_comparisons"][partition]["full_covariance_chi2_vs_phase4a_truth"]["p_value"]
            for partition in partitions
        ],
        dtype=np.float64,
    )

    fig, ax = plt.subplots(figsize=(10, 10))
    used_labels: set[str] = set()
    for index, partition in enumerate(partitions):
        if partition == comparisons["primary_partition"]:
            color = "black"
            marker = "o"
            series_label = "Primary"
        elif partition == comparisons["cross_check_partition"]:
            color = "tab:blue"
            marker = "D"
            series_label = "Cross-check only"
        else:
            color = "tab:gray" if p_values[index] >= 0.05 and chi2_ndf[index] <= 3.0 else "tab:red"
            marker = "s"
            series_label = "Diagnostic partitions"
        label_text = series_label if series_label not in used_labels else None
        ax.errorbar(index, chi2_ndf[index], fmt=marker, color=color, label=label_text)
        used_labels.add(series_label)
    ax.axhline(1.0, color="tab:orange", linestyle="--", label="Unit chi2/ndf")
    ax.axhline(3.0, color="tab:red", linestyle=":", label="High-chi2 alarm")
    ax.set_xticks(x)
    ax.set_xticklabels([partition_label(partition) for partition in partitions], rotation=30, ha="right")
    ax.set_ylabel("Full-covariance chi2/ndf")
    ax.set_xlabel("Fixed 10 percent partition")
    ax.legend(fontsize="x-small")
    label(ax)
    save(fig, "partial_partition_chi2_summary")


def plot_whitened_residuals(comparisons: dict[str, Any], partition: str, name: str) -> None:
    payload = partition_comparison(comparisons, partition)["eigenmode_diagnostics_vs_phase4a_truth"]
    residuals = np.asarray(payload["whitened_residuals"], dtype=np.float64)
    x = np.arange(len(residuals))
    finite = residuals[np.isfinite(residuals)]
    y_limit = max(4.5, float(np.max(np.abs(finite))) + 0.8) if len(finite) else 4.5
    fig, ax = plt.subplots(figsize=(10, 10))
    residual_label = partition_label(partition) + " eigenmode residuals"
    ax.vlines(x, 0.0, residuals, color="black")
    ax.errorbar(x, residuals, fmt="o", color="black", label=residual_label)
    ax.axhline(0.0, color="tab:orange", linestyle="--")
    ax.axhline(3.0, color="tab:red", linestyle=":", label="3 sigma threshold")
    ax.axhline(-3.0, color="tab:red", linestyle=":")
    ax.set_ylim(-y_limit, y_limit)
    ax.set_ylabel("Whitened residual")
    ax.set_xlabel("Reduced-covariance eigenmode")
    ax.legend(fontsize="x-small", loc="upper center", bbox_to_anchor=(0.5, 1.10))
    label(ax)
    save(fig, name)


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
    plot_detector_ratio(thrust, "peak", "partial_detector_thrust_data_mc_ratio")
    plot_corrected_vs_expected(thrust, comparisons, "peak", "partial_corrected_thrust_vs_expected")
    plot_pulls(thrust, comparisons, "peak", "partial_corrected_thrust_pulls")
    plot_detector_ratio(thrust, "all_scan", "partial_all_scan_detector_thrust_data_mc_ratio")
    plot_corrected_vs_expected(thrust, comparisons, "all_scan", "partial_all_scan_corrected_thrust_vs_expected")
    plot_pulls(thrust, comparisons, "all_scan", "partial_all_scan_corrected_thrust_pulls")
    plot_correlation(covariance)
    plot_partition_chi2_summary(thrust, comparisons)
    plot_whitened_residuals(comparisons, "peak", "partial_whitened_residuals_peak")
    plot_whitened_residuals(comparisons, "all_scan", "partial_whitened_residuals_all_scan")
    plot_lineshape_readiness()

    captions = {
        "partial_split_fraction_by_file": "Partial split fraction by file. The points show the deterministic fixed-seed 10 percent data fraction in each archived data file, with binomial uncertainties around the target fraction. Agreement with the target verifies the split mechanics and is not a physics result.",
        "partial_hadronic_yields_by_scan_group": "Partial hadronic yields by scan group. The 10 percent selected yields are compared with the Phase 3 full-data selected-yield handoff scaled by the predeclared split fraction. These points validate the partial-unblinding split and do not form absolute cross sections or luminosities.",
        "partial_detector_thrust_data_mc_ratio": "Primary peak detector-level thrust data and MC comparison. The upper panel compares the fixed-seed 10 percent peak-partition data tau distribution with the Phase 4a validation-half reconstructed MC shape, and the lower panel shows the data-to-MC ratio. This was the pre-downscope D19-aligned detector diagnostic and is now retained as audit history only.",
        "partial_corrected_thrust_vs_expected": "Primary peak corrected 10 percent thrust diagnostic. The corrected peak-partition normalized tau distribution is compared with the Phase 4a expected particle-level truth reference using the carried diagnostic covariance. This is a data-readiness check, not a final observed thrust result.",
        "partial_corrected_thrust_pulls": "Primary peak corrected 10 percent thrust pulls. Pulls compare the corrected peak-partition density with the Phase 4a expected truth reference using the total diagnostic covariance. Threshold lines mark the predeclared 3 sigma diagnostic warning level without implying any retuning of the correction.",
        "partial_all_scan_detector_thrust_data_mc_ratio": "All-scan detector-level thrust cross-check. The upper panel compares the fixed-seed 10 percent scan-inclusive data tau distribution with the Phase 4a validation-half reconstructed MC shape, and the lower panel shows the data-to-MC ratio. This figure is labelled cross-check only because D19 does not permit scan-inclusive nominal thrust use without scan-dependent response closure.",
        "partial_all_scan_corrected_thrust_vs_expected": "All-scan corrected 10 percent thrust cross-check. The corrected scan-inclusive normalized tau distribution is compared with the Phase 4a expected particle-level truth reference using the same frozen correction and covariance inputs. It is diagnostic only and is not promoted to the nominal Phase 4b validation.",
        "partial_all_scan_corrected_thrust_pulls": "All-scan corrected 10 percent thrust pulls. Pulls compare the corrected scan-inclusive density with the Phase 4a expected truth reference using the total diagnostic covariance. Threshold lines mark the same predeclared warning level used for the primary peak partition.",
        "partial_covariance_correlation": "Primary peak partial thrust covariance correlation. The matrix shows the total diagnostic correlation used for the peak corrected-thrust comparison after adding data statistics and Phase 4a expected-model covariance. The unit-area normalization constraint is handled by dropping the final bin for chi2 calculations.",
        "partial_partition_chi2_summary": "Partitioned thrust chi2 summary. The markers show full-covariance chi2/ndf for the fixed-seed 10 percent peak, 1994 near-peak, off-peak, and all-scan partitions. The primary peak and all-scan cross-check are distinguished so the pre-downscope D19 scope and the post-review D19 block remain visible.",
        "partial_whitened_residuals_peak": "Primary peak whitened residuals. The bars show the reduced-covariance eigenmode residuals for the peak corrected-thrust comparison with the Phase 4a expected truth reference. This decomposes the failing chi2 without changing correction factors, binning, or covariance sizes.",
        "partial_whitened_residuals_all_scan": "All-scan whitened residuals. The bars show the reduced-covariance eigenmode residuals for the scan-inclusive cross-check against the Phase 4a expected truth reference. This is audit-only and remains separate from the pre-downscope peak validation.",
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
