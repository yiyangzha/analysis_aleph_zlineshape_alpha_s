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

Phase 4a now has a corrected-scope expected inference product. The independent four-channel ALEPH reproduction remains blocked, so this artifact does not quote local e+e-, mu+mu-, tau+tau-, local $R_l$, local $N_\\nu$, local $R_l$-based $\\alpha_s(M_Z)$, or observed-data results. The active output is an MC-only expected thrust correction with validation, plus a hadronic-lineshape readiness assessment based on published-input availability.

All Phase 4a numerical outputs are machine-readable under `phase4_inference/4a_expected/outputs/results/`. The analysis note writer should read those JSON files directly rather than transcribing from this prose.

## Input Provenance

{md_table(["Input", "Provenance", "Path"], provenance_rows)}

The key guard is unchanged from the corrected strategy: luminosity is never derived from the same local event counts that would enter a cross-section or lineshape fit. Published ALEPH luminosity and beam-energy inputs are preparation inputs only until exact period mapping, covariance activation, background inputs, and off-peak acceptance are complete.

## Hadronic Lineshape Readiness

{md_table(["Required input", "Status", "Evidence"], lineshape_rows)}

The hadronic lineshape branch is active as preparation but blocked for fitted values. The Phase 4a result JSON keeps `M_Z`, `Gamma_Z`, and `sigma0_had` null, and `hadronic_lineshape_status.json` records `fit_quoted = false`.

## Thrust Expected Correction

The thrust observable is $\\tau = 1 - T$ using the Phase 1 D19 particle-level definition. Phase 4a uses MC-only pseudo-data: the derivation half of the local ALEPH MC supplies bin-by-bin correction factors, and the statistically independent validation half is corrected and compared to validation truth.

{md_table(["Tau bin", "Center", "Correction", "Correction unc.", "Expected density", "Total unc."], thrust_rows)}

The response diagonal fraction is {fmt(thrust["response_diagonal_fraction"], 4)}. The normalized-density covariance is singular by construction because the distribution integrates to unity; full-covariance chi2 values therefore use the reduced covariance with the final bin dropped.

## Validation

{md_table(["Test", "Chi2", "NDF", "p-value", "Verdict"], validation_rows)}

The split closure is the primary Phase 4a validation because it uses statistically independent MC halves. The stress tests apply graded truth-shape deformations of 5%, 10%, 20%, and 50% to the validation half; their pass/fail metric is the reduced full-covariance chi2, and diagonal chi2 is retained only as a diagnostic. The alternative-method cross-check uses non-negative least-squares inversion of the response matrix and is tested against the reduced statistical covariance, independent of the correction-method outer-product uncertainty. The truth-tree semantic variation compares matched `tgen` and `tgenBefore` distributions and remains a blocker for any final thrust-based $\\alpha_s(M_Z)$ quote until the archive particle-level semantics are documented.

{md_table(["Stress", "Pull RMS", "Max |pull|", "Diag. chi2", "Diag. p", "Dominant variance"], stress_detail_rows)}

The stress-test pull RMS values below 0.7 indicate overcoverage for these smooth deformations. The serialized coverage diagnostics identify the combined validation-target statistics, corrected-reco statistics, and correction-factor uncertainty as limiting the resolving power; Phase 4a can establish correction-chain readiness but cannot claim sensitivity to small smooth truth-shape tilts at the quoted uncertainty level.

## Systematics

{md_table(["Source", "Variation size source", "Status", "Max abs density impact"], systematic_rows)}

Every systematic or validation variation is measured from MC or published inputs. No arbitrary flat variation, including no placeholder ±50% background variation, is introduced.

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
- `{list_file(RESULTS / "hadronic_lineshape_status.json")}`: active vs blocked hadronic-lineshape readiness.
- `{list_file(RESULTS / "published_reference_quantities.json")}`: labelled external reference quantities.
- `{list_file(RESULTS / "input_provenance.json")}`: provenance classification for every Phase 4a input used by the corrected scope.
- `{list_file(RESULTS / "commitment_status_phase4a.json")}`: machine-readable status of key corrected commitments.

## Open Issues

- Hadronic lineshape fitted values require exact local period mapping, active luminosity and beam-energy covariance, hadronic background inputs, off-peak detector acceptance, and an ISR-convoluted fit model.
- Local independent lepton channels, local $R_l$, local $N_\\nu$, and local $R_l$-based $\\alpha_s(M_Z)$ remain blocked by Phase 2/3 evidence.
- Thrust-based $\\alpha_s(M_Z)$ remains unquoted until perturbative theory, fit range, hadronization correction, and particle-level semantic validation are implemented.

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
