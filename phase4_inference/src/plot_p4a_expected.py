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
np.random.seed(42)

HERE = Path(__file__).resolve().parent
PHASE4 = HERE.parent
ROOT = PHASE4.parent
OUT = PHASE4 / "4a_expected" / "outputs"
RESULTS = OUT / "results"
FIG = OUT / "figures"
UPSTREAM_DIAGNOSTIC_FIGURES = {
    ROOT / "phase2_exploration" / "outputs" / "figures": [
        "aplanarity",
        "charged_multiplicity",
        "particle_multiplicity",
    ],
    ROOT / "phase3_selection" / "outputs" / "figures": [
        "archive_cutflow",
        "nminus1_charged_multiplicity",
        "nminus1_visible_momentum",
        "selected_charged_multiplicity",
    ],
}


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text())


def array(payload: dict[str, Any], key: str) -> np.ndarray:
    return np.asarray(payload[key], dtype=np.float64)


def save(fig: plt.Figure, name: str) -> None:
    FIG.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG / f"{name}.pdf", bbox_inches="tight", dpi=200, transparent=True)
    fig.savefig(FIG / f"{name}.png", bbox_inches="tight", dpi=200, transparent=True)
    plt.close(fig)
    log.info("Wrote %s", FIG / f"{name}.pdf")


def copy_upstream_diagnostic_figures() -> None:
    for source_dir, names in UPSTREAM_DIAGNOSTIC_FIGURES.items():
        for name in names:
            for suffix in ("pdf", "png"):
                source = source_dir / f"{name}.{suffix}"
                destination = FIG / f"{name}.{suffix}"
                if not source.exists():
                    raise FileNotFoundError(source)
                shutil.copy2(source, destination)
                log.info("Copied %s", destination)


def label(ax: plt.Axes, kind: str = "Open Simulation", loc: int = 2) -> None:
    mh.label.exp_label(
        exp="ALEPH",
        text="",
        loc=loc,
        data=True,
        llabel=kind,
        rlabel="Phase 4a",
        ax=ax,
    )


def plot_response(result: dict[str, Any]) -> None:
    edges = array(result, "bin_edges_tau")
    matrix = array(result, "response_matrix_reco_rows_truth_columns")
    truth = matrix.sum(axis=0)
    response = np.divide(matrix, truth[np.newaxis, :], out=np.zeros_like(matrix), where=truth[np.newaxis, :] > 0)
    fig, ax = plt.subplots(figsize=(10, 10))
    mesh = ax.pcolormesh(edges, edges, response, cmap="viridis", vmin=0.0)
    cax = mh.utils.make_square_add_cbar(ax)
    cbar = fig.colorbar(mesh, cax=cax)
    cbar.set_label(r"$P(\tau_{det}|\tau_{particle})$")
    ax.set_xlabel(r"Particle-level $\tau = 1 - T$")
    ax.set_ylabel(r"Detector-level $\tau = 1 - T$")
    ax.set_aspect("equal")
    label(ax, loc=0)
    save(fig, "thrust_response_matrix")


def plot_correction(result: dict[str, Any]) -> None:
    centers = array(result, "bin_centers_tau")
    factors = array(result, "correction_factors")
    uncert = array(result, "correction_factor_uncertainties")
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.errorbar(centers, factors, yerr=uncert, fmt="o", label="Bin-by-bin correction")
    ax.set_xlabel(r"$\tau = 1 - T$")
    ax.set_ylabel("Particle / detector correction factor")
    ax.set_xlim(float(np.min(array(result, "bin_edges_tau"))), float(np.max(array(result, "bin_edges_tau"))))
    ax.legend(fontsize="x-small", loc="upper right")
    mh.mpl_magic(ax)
    label(ax)
    save(fig, "thrust_correction_factors")


def plot_expected_distribution(result: dict[str, Any]) -> None:
    centers = array(result, "bin_centers_tau")
    density = array(result, "corrected_expected_density")
    truth = array(result, "validation_truth_density")
    cov = array(result, "total_covariance_density")
    sigma = np.sqrt(np.clip(np.diag(cov), 0.0, None))
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.errorbar(centers, density, yerr=sigma, fmt="o", label="Corrected MC pseudo-data")
    ax.plot(centers, truth, marker="s", linestyle="none", label="Validation truth")
    ax.set_xlabel(r"$\tau = 1 - T$")
    ax.set_ylabel(r"Normalized density $1/N\,dN/d\tau$")
    ax.set_xlim(float(np.min(array(result, "bin_edges_tau"))), float(np.max(array(result, "bin_edges_tau"))))
    ax.legend(fontsize="x-small", loc="upper right")
    mh.mpl_magic(ax)
    label(ax)
    save(fig, "thrust_expected_distribution")


def plot_closure(result: dict[str, Any], validation: dict[str, Any]) -> None:
    centers = array(result, "bin_centers_tau")
    pulls = np.asarray(validation["split_closure"]["pulls"], dtype=np.float64)
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.errorbar(centers, pulls, yerr=np.ones_like(pulls), fmt="o", label="Closure pull")
    ax.axhline(0.0, color="black", linestyle="-", linewidth=1)
    ax.axhline(2.0, color="tab:gray", linestyle="--", linewidth=1)
    ax.axhline(-2.0, color="tab:gray", linestyle="--", linewidth=1)
    ax.set_xlabel(r"$\tau = 1 - T$")
    ax.set_ylabel("Corrected minus truth pull")
    ax.set_xlim(float(np.min(array(result, "bin_edges_tau"))), float(np.max(array(result, "bin_edges_tau"))))
    ax.legend(fontsize="x-small", loc="upper right")
    mh.mpl_magic(ax)
    label(ax)
    save(fig, "thrust_closure_pulls")


def plot_stress(validation: dict[str, Any]) -> None:
    tests = validation["stress_tests"]
    amplitudes = np.asarray([100.0 * float(test["amplitude"]) for test in tests], dtype=np.float64)
    max_pulls = np.asarray([float(test["max_abs_pull"]) for test in tests], dtype=np.float64)
    p_values = np.asarray([float(test["full_covariance_chi2"]["p_value"]) for test in tests], dtype=np.float64)
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.plot(amplitudes, max_pulls, marker="o", label="Maximum absolute pull")
    ax.plot(amplitudes, -np.log10(np.clip(p_values, 1.0e-12, 1.0)), marker="s", label=r"Full-cov. $-\log_{10}(p)$")
    ax.axhline(5.0, color="tab:gray", linestyle="--", linewidth=1)
    ax.set_xlabel("Truth-shape deformation [%]")
    ax.set_ylabel("Stress-test diagnostic")
    ax.set_ylim(bottom=0.0)
    ax.legend(fontsize="x-small", loc="center right")
    mh.mpl_magic(ax)
    label(ax)
    save(fig, "thrust_stress_tests")


def plot_correlation(result: dict[str, Any]) -> None:
    edges = np.arange(len(result["bin_centers_tau"]) + 1, dtype=np.float64)
    corr = array(result, "total_correlation_density")
    fig, ax = plt.subplots(figsize=(10, 10))
    mesh = ax.pcolormesh(edges, edges, corr, cmap="RdBu_r", vmin=-1.0, vmax=1.0)
    cax = mh.utils.make_square_add_cbar(ax)
    cbar = fig.colorbar(mesh, cax=cax)
    cbar.set_label("Correlation coefficient")
    ax.set_xlabel(r"$\tau$ bin index")
    ax.set_ylabel(r"$\tau$ bin index")
    ax.set_aspect("equal")
    label(ax)
    save(fig, "thrust_covariance_correlation")


def plot_systematics(result: dict[str, Any], systematics: dict[str, Any]) -> None:
    centers = array(result, "bin_centers_tau")
    fig, ax = plt.subplots(figsize=(10, 10))
    for source in systematics["sources"]:
        name = source["name"]
        if source["name"] == "MC statistical uncertainty":
            values = np.asarray(source["impact_density"], dtype=np.float64)
        else:
            values = np.abs(np.asarray(source["impact_density"], dtype=np.float64))
        ax.plot(centers, values, marker="o", label=name)
    ax.set_xlabel(r"$\tau = 1 - T$")
    ax.set_ylabel(r"Absolute density impact")
    ax.set_xlim(float(np.min(array(result, "bin_edges_tau"))), float(np.max(array(result, "bin_edges_tau"))))
    ax.legend(fontsize="x-small", loc="upper right", frameon=True)
    mh.mpl_magic(ax)
    label(ax, loc=0)
    save(fig, "thrust_systematic_impacts")


def plot_covariance_sources(decomposition: dict[str, Any]) -> None:
    source_labels = {
        "mc_statistical_correction_uncertainty": "MC stat.",
        "correction_method_migration_uncertainty": "Method",
        "truth_branch_semantics_uncertainty": "Truth sem.",
        "stress_nonclosure_shape_dependence": "Stress diag.",
    }
    sources = decomposition["sources"]
    x = np.arange(len(sources), dtype=np.float64)
    fractions = np.asarray(
        [
            100.0 * float(source["fraction_of_total_reduced_trace"])
            if source["fraction_of_total_reduced_trace"] is not None
            else np.nan
            for source in sources
        ],
        dtype=np.float64,
    )
    included = [bool(source["included_in_total_covariance"]) for source in sources]
    fig, ax = plt.subplots(figsize=(10, 10))
    for index, source in enumerate(sources):
        marker = "o" if included[index] else "s"
        linestyle = "none" if included[index] else "--"
        ax.plot(
            [x[index]],
            [fractions[index]],
            marker=marker,
            linestyle=linestyle,
            label=source_labels.get(source["name"], source["name"]),
        )
    ax.axhline(80.0, color="tab:gray", linestyle="--", linewidth=1, label="80% audit threshold")
    ax.set_xticks(x)
    ax.set_xticklabels([source_labels.get(source["name"], source["name"]) for source in sources])
    ax.set_ylabel("Reduced trace fraction [%]")
    ax.set_xlabel("Covariance source")
    ax.set_ylim(0.0, 105.0)
    ax.legend(fontsize="x-small", loc="upper right", frameon=True, framealpha=1.0)
    mh.mpl_magic(ax)
    label(ax)
    save(fig, "thrust_covariance_source_trace")


def plot_response_semantics(response: dict[str, Any], result: dict[str, Any]) -> None:
    centers = array(result, "bin_centers_tau")
    nominal = np.asarray(response["nominal_t_to_tgen_response"]["column_normalized_response"], dtype=np.float64)
    before = np.asarray(response["tgenBefore_matched_response"]["column_normalized_response"], dtype=np.float64)
    nominal_diag = np.diag(nominal)
    before_diag = np.diag(before)
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.plot(centers, nominal_diag, marker="o", linestyle="none", label="Nominal truth response")
    ax.plot(centers, before_diag, marker="s", linestyle="none", label="Matched alternate truth response")
    ax.set_xlabel(r"Particle-level $\tau = 1 - T$")
    ax.set_ylabel("Same-bin response probability")
    ax.set_xlim(float(np.min(array(result, "bin_edges_tau"))), float(np.max(array(result, "bin_edges_tau"))))
    ax.set_ylim(0.0, 1.05)
    ax.legend(fontsize="x-small", loc="center left", bbox_to_anchor=(1.02, 0.5), borderaxespad=0.0)
    mh.mpl_magic(ax)
    label(ax)
    save(fig, "thrust_response_semantics")


def plot_method_comparison(result: dict[str, Any], validation: dict[str, Any]) -> None:
    centers = array(result, "bin_centers_tau")
    bin_by_bin = array(result, "corrected_expected_density")
    nnls = np.asarray(validation["alternative_method_cross_check"]["unfolded_density"], dtype=np.float64)
    sigma = np.sqrt(np.clip(np.diag(array(result, "stat_covariance_density")), 0.0, None))
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.errorbar(centers, bin_by_bin, yerr=sigma, fmt="o", label="Bin-by-bin")
    ax.errorbar(centers, nnls, yerr=sigma, fmt="s", label="NNLS response")
    ax.set_xlabel(r"$\tau = 1 - T$")
    ax.set_ylabel(r"Normalized density $1/N\,dN/d\tau$")
    ax.set_xlim(float(np.min(array(result, "bin_edges_tau"))), float(np.max(array(result, "bin_edges_tau"))))
    ax.legend(fontsize="x-small", loc="upper right")
    mh.mpl_magic(ax)
    label(ax)
    save(fig, "thrust_method_comparison")


def plot_reduced_covariance_basis(result: dict[str, Any], reduced: dict[str, Any]) -> None:
    centers = array(result, "bin_centers_tau")
    closure_rows = reduced["split_closure_stat_covariance"]["drop_each_bin_scan"]["rows"]
    method_rows = reduced["alternative_method_shift_stat_covariance"]["drop_each_bin_scan"]["rows"]
    closure_chi2 = np.asarray([float(row["chi2"]) for row in closure_rows], dtype=np.float64)
    method_chi2 = np.asarray([float(row["chi2"]) for row in method_rows], dtype=np.float64)
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.plot(centers, closure_chi2, marker="o", linestyle="none", label="Split closure")
    ax.plot(centers, method_chi2, marker="s", linestyle="none", label="NNLS shift")
    ax.set_xlabel(r"Dropped $\tau$ bin center")
    ax.set_ylabel(r"Reduced-covariance $\chi^2$")
    ax.set_xlim(float(np.min(array(result, "bin_edges_tau"))), float(np.max(array(result, "bin_edges_tau"))))
    ax.legend(fontsize="x-small", loc="upper right")
    mh.mpl_magic(ax)
    label(ax)
    save(fig, "thrust_reduced_covariance_basis")


def plot_detector_cascade(regression_audit: dict[str, Any], result: dict[str, Any]) -> None:
    if regression_audit.get("status") == "phase4b_evidence_not_available":
        return
    centers = array(result, "bin_centers_tau")
    fig, ax = plt.subplots(figsize=(10, 10))
    partition_labels = {
        "peak": "Peak",
        "1994_near_peak": "1994 near-peak",
    }
    for row in regression_audit["rows"]:
        ratio = np.asarray(row["detector_data_mc_ratio"], dtype=np.float64)
        ax.plot(
            centers,
            ratio,
            marker="o",
            linestyle="none",
            label=partition_labels.get(row["partition"], row["partition"]),
        )
    ax.axhline(1.0, color="black", linestyle="-", linewidth=1)
    ax.axhline(0.95, color="tab:gray", linestyle="--", linewidth=1)
    ax.set_xlabel(r"Detector-level $\tau = 1 - T$")
    ax.set_ylabel("10% data / Phase 4a MC density")
    ax.set_xlim(float(np.min(array(result, "bin_edges_tau"))), float(np.max(array(result, "bin_edges_tau"))))
    ax.legend(fontsize="x-small", loc="upper right")
    mh.mpl_magic(ax)
    label(ax, kind="Open Data")
    save(fig, "thrust_detector_cascade_diagnostic")


def plot_lineshape_readiness(status: dict[str, Any]) -> None:
    requirements = status["requirements"]
    labels = [item["item"].replace(" and ", " + ") for item in requirements]
    code = {"blocked": 0.0, "partial": 0.5, "active": 1.0, "ready": 1.0}
    values = np.asarray([code.get(item["status"], 0.0) for item in requirements], dtype=np.float64)
    y = np.arange(len(labels), dtype=np.float64)
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.scatter(values, y, s=80, label="Readiness status")
    ax.set_yticks(y)
    ax.set_yticklabels(labels)
    ax.set_xlabel("Readiness score")
    ax.set_ylabel("Hadronic lineshape input")
    ax.set_xlim(-0.1, 1.1)
    ax.legend(fontsize="x-small", loc="upper right")
    mh.mpl_magic(ax)
    label(ax, kind="Open Data", loc=0)
    save(fig, "hadronic_lineshape_readiness")


def main() -> None:
    result = read_json(RESULTS / "thrust_expected_result.json")
    validation = read_json(RESULTS / "thrust_validation.json")
    systematics = read_json(RESULTS / "thrust_systematics.json")
    response = read_json(RESULTS / "thrust_response_diagnostics.json")
    decomposition = read_json(RESULTS / "thrust_covariance_decomposition.json")
    reduced = read_json(RESULTS / "thrust_reduced_covariance_diagnostics.json")
    regression_audit = read_json(RESULTS / "thrust_regression_audit_from_4b.json")
    status = read_json(RESULTS / "hadronic_lineshape_status.json")
    plot_response(result)
    plot_correction(result)
    plot_expected_distribution(result)
    plot_closure(result, validation)
    plot_stress(validation)
    plot_correlation(result)
    plot_systematics(result, systematics)
    plot_covariance_sources(decomposition)
    plot_response_semantics(response, result)
    plot_method_comparison(result, validation)
    plot_reduced_covariance_basis(result, reduced)
    plot_detector_cascade(regression_audit, result)
    plot_lineshape_readiness(status)
    copy_upstream_diagnostic_figures()
    captions = {
        "thrust_response_matrix": "Thrust response matrix. The matrix is derived from the MC-only Phase 4a split using reconstructed detector-level thrust and matched `tgen` particle-level thrust, and each particle-level column is normalized to unit probability. After the reviewed Phase 3 D19 downscope, the response-matrix cross-check and covariance diagnostics are retained as audit history only.",
        "thrust_correction_factors": "Thrust correction factors. The bin-by-bin factors use the derivation half of the MC sample and are shown with finite-MC uncertainties propagated from detector and particle counts. These factors are applied only to MC pseudo-data in Phase 4a.",
        "thrust_expected_distribution": "Corrected expected thrust distribution. The corrected validation-half MC pseudo-data are compared with the statistically independent validation truth distribution using the total preparation covariance. Agreement here is a closure diagnostic, not an observed ALEPH data result.",
        "thrust_closure_pulls": "Split-sample thrust closure pulls. Pulls compare the corrected validation-half pseudo-data with validation truth using the normalized-density statistical covariance. The final bin is omitted from the full-covariance chi2 because the normalized covariance has a unit-area constraint.",
        "thrust_stress_tests": "Thrust stress-test diagnostics. The points summarize graded 5%, 10%, 20%, and 50% truth-shape deformations applied to the validation half before correction, using the reduced full-covariance p-value as the primary statistic. The test checks whether the nominal correction can recover shapes that differ from the derivation prior and exposes the limited resolving power when all validation uncertainties are included.",
        "thrust_covariance_correlation": "Thrust total covariance correlation. The matrix visualizes the normalized-density covariance after adding measured correction-method and truth-semantics outer-product components. The normalization constraint produces strong bin-to-bin correlations that are handled by the reduced-covariance chi2.",
        "thrust_systematic_impacts": "Thrust systematic impact summary. The curves show measured per-bin impacts from MC statistics, correction-method comparison, truth-tree semantics, and stress non-closure diagnostics. The truth-tree semantic curve is exactly zero for the current binned matched comparison, but it remains an unresolved semantic blocker for final thrust alpha-s rather than evidence that the archive truth definition is fully documented.",
        "thrust_covariance_source_trace": "Thrust covariance source decomposition. The points show the reduced trace fraction for each named Phase 4a covariance or validation source, with filled circles indicating components included in the total covariance and the square indicating a validation-only stress source. The correction-method/migration component is the largest included source, while no included source exceeds the 80% reduced-trace audit threshold.",
        "thrust_response_semantics": "Thrust response semantics comparison. The same-bin response probabilities are shown for the nominal `t` to `tgen` response and the event-key matched `t` to `tgenBefore` response. The agreement is a numerical cross-check only; it does not prove the particle-level semantics needed for a final alpha-s extraction.",
        "thrust_method_comparison": "Thrust correction-method comparison. The bin-by-bin corrected validation density is compared with the NNLS response-matrix density using the same statistical uncertainty scale for display. The method difference is serialized as a named covariance component rather than hidden in an aggregate model uncertainty.",
        "thrust_reduced_covariance_basis": "Reduced-covariance basis audit. The points show the chi2 obtained when each normalized-density bin is dropped in turn for the split-closure and NNLS-shift diagnostics. The flatness of the scan verifies that the final-bin drop convention is equivalent to other valid reduced bases for these diagnostics.",
        "thrust_detector_cascade_diagnostic": "Detector-level cascade diagnostic from the frozen 10% validation sample. The ratios compare the Phase 4b peak and 1994 near-peak detector-level data densities with the Phase 4a validation-half reconstructed MC density before correction. This figure is diagnostic-only and is not used to tune the Phase 4a correction or covariance.",
        "hadronic_lineshape_readiness": "Hadronic lineshape readiness. Each point marks whether a required input is blocked, partial, or ready for a non-circular hadronic lineshape fit. The branch remains preparation-only because exact period mapping, background inputs, off-peak acceptance, and active covariance are not complete.",
    }
    write_path = OUT / "figure_captions.json"
    write_path.write_text(json.dumps(captions, indent=2, sort_keys=True) + "\n")
    log.info("Wrote %s", write_path)


if __name__ == "__main__":
    main()
