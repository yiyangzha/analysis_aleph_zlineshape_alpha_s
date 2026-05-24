from __future__ import annotations

import json
import logging
import math
from pathlib import Path
from typing import Any

import numpy as np
from rich.logging import RichHandler

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    handlers=[RichHandler(rich_tracebacks=True)],
)
log = logging.getLogger(__name__)

HERE = Path(__file__).resolve().parent
PHASE4 = HERE.parent
ROOT = PHASE4.parent
OUT = PHASE4 / "4a_expected" / "outputs"
RESULTS = OUT / "results"
ARTIFACT = OUT / "INFERENCE_EXPECTED.md"


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text())


def md_table(headers: list[str], rows: list[list[str]]) -> str:
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join(["---"] * len(headers)) + " |",
    ]
    lines.extend("| " + " | ".join(row) + " |" for row in rows)
    return "\n".join(lines)


def fmt(value: Any, digits: int = 4) -> str:
    if value is None:
        return "n/a"
    try:
        number = float(value)
    except (TypeError, ValueError):
        return str(value)
    if not math.isfinite(number):
        return "n/a"
    return f"{number:.{digits}g}"


def list_file(path: Path) -> str:
    return str(path.relative_to(ROOT))


def main() -> None:
    thrust = read_json(RESULTS / "thrust_expected_result.json")
    validation = read_json(RESULTS / "thrust_validation.json")
    systematics = read_json(RESULTS / "thrust_systematics.json")
    response = read_json(RESULTS / "thrust_response_diagnostics.json")
    covariance_decomposition = read_json(RESULTS / "thrust_covariance_decomposition.json")
    reduced_covariance = read_json(RESULTS / "thrust_reduced_covariance_diagnostics.json")
    regression_audit = read_json(RESULTS / "thrust_regression_audit_from_4b.json")
    lineshape = read_json(RESULTS / "hadronic_lineshape_status.json")
    references = read_json(RESULTS / "published_reference_quantities.json")
    provenance = read_json(RESULTS / "input_provenance.json")
    commitments = read_json(RESULTS / "commitment_status_phase4a.json")
    thrust_recovery = read_json(RESULTS / "published_thrust_reference_recovery.json")
    captions = read_json(OUT / "figure_captions.json")

    bins = np.asarray(thrust["bin_edges_tau"], dtype=np.float64)
    centers = np.asarray(thrust["bin_centers_tau"], dtype=np.float64)
    density = np.asarray(thrust["corrected_expected_density"], dtype=np.float64)
    cov = np.asarray(thrust["total_covariance_density"], dtype=np.float64)
    sigma = np.sqrt(np.clip(np.diag(cov), 0.0, None))
    factors = np.asarray(thrust["correction_factors"], dtype=np.float64)
    factor_unc = np.asarray(thrust["correction_factor_uncertainties"], dtype=np.float64)

    thrust_rows = [
        [
            f"{bins[i]:.2f}-{bins[i + 1]:.2f}",
            fmt(centers[i], 3),
            fmt(factors[i], 4),
            fmt(factor_unc[i], 2),
            fmt(density[i], 4),
            fmt(sigma[i], 2),
        ]
        for i in range(len(centers))
    ]
    validation_rows = [
        ["Split closure full covariance", fmt(validation["split_closure"]["full_covariance_chi2"]["chi2"], 4), str(validation["split_closure"]["full_covariance_chi2"]["ndf"]), fmt(validation["split_closure"]["full_covariance_chi2"]["p_value"], 3), str(validation["split_closure"]["passes"])],
        ["Split closure diagonal", fmt(validation["split_closure"]["diagonal_chi2"]["chi2"], 4), str(validation["split_closure"]["diagonal_chi2"]["ndf"]), fmt(validation["split_closure"]["diagonal_chi2"]["p_value"], 3), "diagnostic"],
        ["Alternative NNLS cross-check (stat cov.)", fmt(validation["alternative_method_cross_check"]["primary_chi2"]["chi2"], 4), str(validation["alternative_method_cross_check"]["primary_chi2"]["ndf"]), fmt(validation["alternative_method_cross_check"]["primary_chi2"]["p_value"], 3), str(validation["alternative_method_cross_check"]["passes"])],
    ]
    for test in validation["stress_tests"]:
        validation_rows.append(
            [
                f"Stress {100 * float(test['amplitude']):.0f}%",
                fmt(test["full_covariance_chi2"]["chi2"], 4),
                str(test["full_covariance_chi2"]["ndf"]),
                fmt(test["full_covariance_chi2"]["p_value"], 3),
                str(test["passes"]),
            ]
        )
    stress_detail_rows = [
        [
            f"{100 * float(test['amplitude']):.0f}%",
            fmt(test["pull_rms_reduced"], 3),
            fmt(test["max_abs_pull"], 3),
            fmt(test["diagonal_chi2"]["chi2"], 4),
            fmt(test["diagonal_chi2"]["p_value"], 3),
            test["coverage_diagnostics"]["dominant_variance_component_reduced"],
        ]
        for test in validation["stress_tests"]
    ]

    systematic_rows = [
        [
            source["name"],
            source["variation_size_source"],
            source["status"],
            fmt(np.nanmax(np.abs(np.asarray(source["impact_density"], dtype=np.float64))), 3),
        ]
        for source in systematics["sources"]
    ]
    covariance_rows = [
        [
            source["name"].replace("_", " "),
            "yes" if source["included_in_total_covariance"] else "validation only",
            fmt(100.0 * float(source["fraction_of_total_reduced_trace"]), 3)
            if source["fraction_of_total_reduced_trace"] is not None
            else "n/a",
            fmt(source["max_abs_impact_density"], 3),
            source["status"],
        ]
        for source in covariance_decomposition["sources"]
    ]
    response_rows = [
        [
            "Nominal t to tgen response diagonal fraction",
            fmt(response["nominal_t_to_tgen_response"]["diagonal_fraction"], 4),
            "entry-aligned selected MC response",
        ],
        [
            "Nominal response condition number",
            fmt(response["nominal_t_to_tgen_response"]["condition_number_positive_singular_values"], 4),
            "positive singular values of column-normalized response",
        ],
        [
            "Matched tgenBefore pairs",
            str(response["tgenBefore_semantics"]["matched_selected_pairs"]),
            response["tgenBefore_semantics"]["nominal_use_status"],
        ],
        [
            "Max tgenBefore minus tgen density shift",
            fmt(response["tgenBefore_semantics"]["max_abs_density_shift"], 3),
            "semantic cross-check only",
        ],
    ]
    reduced_rows = [
        [
            "Split closure stat covariance",
            fmt(reduced_covariance["split_closure_stat_covariance"]["drop_final_bin"]["chi2"], 4),
            fmt(reduced_covariance["split_closure_stat_covariance"]["sum_zero_projection"]["chi2"], 4),
            fmt(reduced_covariance["split_closure_stat_covariance"]["drop_each_bin_scan"]["chi2_relative_spread"], 3),
        ],
        [
            "NNLS shift stat covariance",
            fmt(reduced_covariance["alternative_method_shift_stat_covariance"]["drop_final_bin"]["chi2"], 4),
            fmt(reduced_covariance["alternative_method_shift_stat_covariance"]["sum_zero_projection"]["chi2"], 4),
            fmt(reduced_covariance["alternative_method_shift_stat_covariance"]["drop_each_bin_scan"]["chi2_relative_spread"], 3),
        ],
    ]
    detector_rows = []
    if regression_audit.get("rows"):
        for row in regression_audit["rows"]:
            chi2 = row["corrected_chi2_vs_phase4a_truth"]
            detector_rows.append(
                [
                    row["partition"],
                    fmt(row["tail_0p16_0p30_ratios"]["0.16-0.20"], 3),
                    fmt(row["tail_0p16_0p30_ratios"]["0.20-0.30"], 3),
                    f"{fmt(chi2['chi2'], 4)}/{chi2['ndf']}",
                    fmt(chi2["p_value"], 3),
                    row["corrected_validation_status"],
                ]
            )
    lineshape_rows = [
        [item["item"], item["status"], item["evidence"]]
        for item in lineshape["requirements"]
    ]
    provenance_rows = [
        [item["name"], item["provenance"], item["path"]]
        for item in provenance["inputs"]
    ]
    commitment_rows = []
    for key in sorted(
        [name for name in commitments if name.startswith("D")],
        key=lambda name: int(name[1:]),
    ):
        entry = commitments[key]
        commitment_rows.append(
            [
                key,
                entry["resolution_class"],
                entry["status_label"],
                entry["evidence_path"],
            ]
        )

    figure_block = "\n\n".join(
        [
            f"![{caption}](figures/{name}.pdf){{#fig:{name}}}"
            for name, caption in captions.items()
        ]
    )

    r_l_rows = references["R_l"]["rows"][:6]
    reference_rows = [
        [
            str(row["year"]),
            fmt(row["sqrt_s_gev"], 4),
            fmt(row["R_l_row_ratio_sigma_had_over_mean_leptonic_sigma"], 5),
            row["independence_classification_D21"],
        ]
        for row in r_l_rows
    ]

    artifact = f"""# Phase 4a Expected Inference: Corrected Scope

## Summary

Phase 4a now has a corrected-scope expected inference product. The independent four-channel ALEPH reproduction remains blocked, so this artifact does not quote local e+e-, mu+mu-, tau+tau-, local $R_l$, local $N_\\nu$, local $R_l$-based $\\alpha_s(M_Z)$, or observed-data results. The originally active output was an MC-only expected thrust correction with validation, plus a hadronic-lineshape readiness assessment based on published-input availability.

**Supersession status after reviewed Phase 3 regression:** the thrust-correction portion of this artifact is retained as audit history only. The reviewed Phase 3 regression sets D19 to `unsupported_downscope_required` in `phase3_selection/outputs/phase3_regression_d19_status_from_4a.json`: nominal peak detector-level `Thrust` fails with chi2/ndf = 23.2301 and p = 4.14e-40, and `1994_near_peak` fails with chi2/ndf = 22.4517 and p = 1.22e-38. Therefore this Phase 4a artifact is superseded for thrust $\\alpha_s$, observed thrust results, D19-based Phase 4b human-gate approval, and Phase 4c thrust use. The D19 downscope does not block the hadronic lineshape continuation branch.

All Phase 4a numerical outputs are machine-readable under `phase4_inference/4a_expected/outputs/results/`. The analysis note writer should read those JSON files directly rather than transcribing from this prose.

## Input Provenance

{md_table(["Input", "Provenance", "Path"], provenance_rows)}

The key guard is unchanged from the corrected strategy: luminosity is never derived from the same local event counts that would enter a cross-section or lineshape fit. Published ALEPH luminosity and beam-energy inputs are preparation inputs only until exact period mapping, covariance activation, background inputs, and off-peak acceptance are complete.

## Hadronic Lineshape Readiness

{md_table(["Required input", "Status", "Evidence"], lineshape_rows)}

The hadronic lineshape branch is active as preparation but blocked for fitted values. The Phase 4a result JSON keeps `M_Z`, `Gamma_Z`, and `sigma0_had` null, and `hadronic_lineshape_status.json` records `fit_quoted = false`.

## Thrust Expected Correction

The thrust observable is $\\tau = 1 - T$ using the Phase 1 D19 particle-level definition. Phase 4a used MC-only pseudo-data: the derivation half of the local ALEPH MC supplied bin-by-bin correction factors, and the statistically independent validation half was corrected and compared to validation truth. After the reviewed Phase 3 regression, these products are audit-only because selected detector-level D19 thrust support is not validated for the current local archive.

{md_table(["Tau bin", "Center", "Correction", "Correction unc.", "Expected density", "Total unc."], thrust_rows)}

The response diagonal fraction is {fmt(thrust["response_diagonal_fraction"], 4)}. The normalized-density covariance is singular by construction because the distribution integrates to unity; full-covariance chi2 values therefore use the reduced covariance with the final bin dropped.

### Regression Audit: Response Semantics and Method Adequacy

The Phase 4a regression audit does not tune the correction using 10% data. It records response, semantic, and covariance diagnostics needed to decide whether Phase 4a can validly absorb the Phase 4b validation failure.

{md_table(["Diagnostic", "Value", "Interpretation"], response_rows)}

The nominal `t` to `tgen` response remains the frozen Phase 4a correction input because `t` and `tgen` have matched entry counts. The `tgenBefore` tree has more entries and is only event-key matched for selected reconstructed events; it is not promoted to nominal without external archive documentation of the particle-level semantics.

## Validation

{md_table(["Test", "Chi2", "NDF", "p-value", "Verdict"], validation_rows)}

The split closure is the primary Phase 4a validation because it uses statistically independent MC halves. The stress tests apply graded truth-shape deformations of 5%, 10%, 20%, and 50% to the validation half; their pass/fail metric is the reduced full-covariance chi2, and diagonal chi2 is retained only as a diagnostic. The alternative-method cross-check uses non-negative least-squares inversion of the response matrix and is tested against the reduced statistical covariance, independent of the correction-method outer-product uncertainty. The truth-tree semantic variation compares matched `tgen` and `tgenBefore` distributions and remains a blocker for any final thrust-based $\\alpha_s(M_Z)$ quote until the archive particle-level semantics are documented.

{md_table(["Stress", "Pull RMS", "Max |pull|", "Diag. chi2", "Diag. p", "Dominant variance"], stress_detail_rows)}

The stress-test pull RMS values below 0.7 indicate overcoverage for these smooth deformations. The serialized coverage diagnostics identify the combined validation-target statistics, corrected-reco statistics, and correction-factor uncertainty as limiting the resolving power; Phase 4a can establish correction-chain readiness but cannot claim sensitivity to small smooth truth-shape tilts at the quoted uncertainty level.

## Systematics

{md_table(["Source", "Variation size source", "Status", "Max abs density impact"], systematic_rows)}

Every systematic or validation variation is measured from MC or published inputs. No arbitrary flat variation, including no placeholder ±50% background variation, is introduced.

### Named Covariance Decomposition

The former aggregate Phase 4a model covariance is now decomposed into named machine-readable sources. The included covariance sources reconstruct the total covariance with maximum absolute matrix difference {fmt(covariance_decomposition["sum_reconstructs_total_max_abs_delta"], 3)}.

{md_table(["Source", "Included", "Reduced trace [%]", "Max impact", "Status"], covariance_rows)}

The reduced-trace dominance audit status is `{covariance_decomposition["dominance_audit"]["status"]}`. The correction-method/migration source is the largest included source but remains below the 80% reduced-trace threshold; any bin-local diagonal dominance is serialized for reviewer inspection in `thrust_covariance_decomposition.json`.

### Reduced-Covariance Basis Audit

{md_table(["Diagnostic", "Drop-final chi2", "Projection chi2", "Drop-bin spread"], reduced_rows)}

The drop-final-bin convention is numerically equivalent to the sum-zero projection for the split closure and NNLS-shift diagnostics. This check verifies the normalization-constraint treatment and is independent of the 10% data.

### Detector-Level Cascade Diagnostic

The Phase 4b 10% sample is used here only to diagnose origin, not to change Phase 4a correction factors, covariance sizes, systematic magnitudes, binning, fit ranges, or method choice.

{md_table(["Partition", "Ratio 0.16-0.20", "Ratio 0.20-0.30", "Corrected chi2/NDF", "p-value", "Status"], detector_rows) if detector_rows else "Phase 4b diagnostic evidence was not available when this artifact was written."}

Regression audit status: `{regression_audit["status"]}`. Recommendation: {regression_audit.get("recommendation", "No cascade recommendation available.")}

## Figures

{figure_block}

## Published-Input Reference Quantities

Published-input-derived quantities are allowed only as external references with D21 independence labels. The rows below are examples from ALEPH Table 21, derived from published cross sections and not from local archived event counts.

{md_table(["Year", "sqrt(s) [GeV]", "Reference R_l row ratio", "D21 classification"], reference_rows)}

`published_reference_quantities.json` keeps local independent $N_\\nu$ and $R_l$-based $\\alpha_s(M_Z)$ blocked. The reference rows are context for future note prose, not Phase 4a expected results.

## Published Thrust Reference Recovery

The Phase 4a expected thrust distribution still lacks a numerical published-data overlay. `{list_file(RESULTS / "published_thrust_reference_recovery.json")}` documents the recovery attempt: status `{thrust_recovery["status"]}`. The failure mode is: {thrust_recovery["failure_mode"]} Same-MC validation truth is not an independent published comparison because it tests only the correction-chain closure on the local MC validation half.

## Commitment Status

{md_table(["Commitment", "Class", "Status", "Evidence"], commitment_rows)}

## Machine-Readable Outputs

- `{list_file(RESULTS / "thrust_expected_result.json")}`: corrected MC-only expected thrust density, correction factors, covariance matrices, and response matrix.
- `{list_file(RESULTS / "thrust_validation.json")}`: split closure, stress tests, alternative-method cross-check, truth-semantics comparison, and covariance diagnostics.
- `{list_file(RESULTS / "thrust_systematics.json")}`: per-source systematic and validation impacts.
- `{list_file(RESULTS / "thrust_response_diagnostics.json")}`: response semantics, particle-level definition audit, and bin-by-bin adequacy diagnostics.
- `{list_file(RESULTS / "thrust_covariance_decomposition.json")}`: named covariance-source matrices, trace fractions, eigenmodes, and dominance audit.
- `{list_file(RESULTS / "thrust_reduced_covariance_diagnostics.json")}`: drop-bin and sum-zero projection reduced-covariance checks.
- `{list_file(RESULTS / "thrust_regression_audit_from_4b.json")}`: diagnostic-only 10% detector-level cascade assessment and no-tuning guard.
- `{list_file(RESULTS / "hadronic_lineshape_status.json")}`: active vs blocked hadronic-lineshape readiness.
- `{list_file(RESULTS / "published_reference_quantities.json")}`: labelled external reference quantities.
- `{list_file(RESULTS / "input_provenance.json")}`: provenance classification for every Phase 4a input used by the corrected scope.
- `{list_file(RESULTS / "commitment_status_phase4a.json")}`: machine-readable status of key corrected commitments.

## Open Issues

- Hadronic lineshape fitted values require exact local period mapping, active luminosity and beam-energy covariance, hadronic background inputs, off-peak detector acceptance, and an ISR-convoluted fit model.
- Local independent lepton channels, local $R_l$, local $N_\\nu$, and local $R_l$-based $\\alpha_s(M_Z)$ remain blocked by Phase 2/3 evidence.
- Thrust-based $\\alpha_s(M_Z)$ is formally downscoped for the current local D19 path after the reviewed Phase 3 regression. The earlier Phase 4a correction, covariance, and method-parity outputs are audit history only.
- The Phase 3 cascade recommended by the Phase 4a regression audit has completed and been reviewed. Its machine-readable D19 status is `unsupported_downscope_required`, so D19-based Phase 4b human-gate approval and Phase 4c thrust remain blocked. Hadronic lineshape continuation remains active as preparation and needs non-circular input completion before any hadronic Phase 4b gate or Phase 4c result.

## Code Reference

- `pixi run p4a-thrust` writes the thrust expected JSON files.
- `pixi run p4a-status` writes lineshape/reference/provenance JSON files.
- `pixi run p4a-plots` writes Phase 4a figures and captions.
- `pixi run p4a-artifact` writes this artifact.
- `pixi run p4a` runs the corrected Phase 4a executor chain.
"""

    ARTIFACT.write_text(artifact)
    log.info("Wrote %s", ARTIFACT)


if __name__ == "__main__":
    main()
