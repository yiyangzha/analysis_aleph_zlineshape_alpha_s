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
OUT = PHASE4 / "4b_partial" / "outputs"
RESULTS = OUT / "results"
ARTIFACT = OUT / "INFERENCE_PARTIAL.md"
P4A_RESULTS = PHASE4 / "4a_expected" / "outputs" / "results"


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text())


def fmt(value: Any, digits: int = 4) -> str:
    if value is None:
        return "n/a"
    if isinstance(value, str):
        return value
    if isinstance(value, (int, np.integer)):
        return f"{int(value):,}"
    if isinstance(value, (float, np.floating)):
        number = float(value)
        if not math.isfinite(number):
            return "n/a"
        return f"{number:.{digits}g}"
    return str(value)


def md_table(headers: list[str], rows: list[list[Any]]) -> str:
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join(["---"] * len(headers)) + " |",
    ]
    lines.extend("| " + " | ".join(fmt(item) for item in row) + " |" for row in rows)
    return "\n".join(lines)


def list_file(path: Path) -> str:
    return f"`{path.relative_to(ROOT)}`"


def figure_markdown(captions: dict[str, str], name: str) -> str:
    return f"![{captions[name]}](figures/{name}.pdf)\n"


def main() -> None:
    split = read_json(RESULTS / "partial_split_manifest.json")
    yields = read_json(RESULTS / "partial_hadronic_yields.json")
    thrust = read_json(RESULTS / "partial_thrust_data_result.json")
    comparisons = read_json(RESULTS / "partial_validation_comparisons.json")
    covariance = read_json(RESULTS / "partial_covariance_diagnostics.json")
    partitions = read_json(RESULTS / "partial_thrust_partition_diagnostics.json")
    provenance = read_json(RESULTS / "partial_input_provenance.json")
    commitments = read_json(RESULTS / "partial_commitment_status.json")
    blinding = read_json(RESULTS / "blinding_guard.json")
    lineshape = read_json(P4A_RESULTS / "hadronic_lineshape_status.json")
    captions = read_json(OUT / "figure_captions.json")

    totals = yields["totals"]
    primary_chi2 = comparisons["full_covariance_chi2_vs_phase4a_truth"]
    closure_chi2 = comparisons["full_covariance_chi2_vs_phase4a_corrected_expected"]
    primary_partition = comparisons["primary_partition"]
    cross_check_partition = comparisons["cross_check_partition"]
    primary_summary = comparisons["pull_summary_vs_phase4a_truth"]

    file_rows = [
        [
            row["file"].replace("_recons_aftercut-MERGED.root", ""),
            row["entries"],
            row["partial_entries"],
            row["partial_entry_fraction"],
            row["partial_selected_count"],
            row["entry_split_pull"],
            row["selected_split_pull"],
        ]
        for row in yields["file_rows"]
    ]
    scan_rows = [
        [
            row["local_scan_group"],
            row["partial_total_count"],
            row["partial_selected_count"],
            row["expected_partial_selected_from_phase3"],
            row["selected_split_pull"],
        ]
        for row in yields["scan_group_rows"]
    ]
    bin_rows = [
        [
            i,
            thrust["bin_edges_tau"][i],
            thrust["bin_edges_tau"][i + 1],
            thrust["raw_detector_selected_tau_counts"][i],
            thrust["corrected_partial_density"][i],
            comparisons["corrected_minus_phase4a_truth_density"][i],
            comparisons["pulls_vs_phase4a_truth"][i],
        ]
        for i in range(len(thrust["bin_centers_tau"]))
    ]
    partition_rows = [
        [
            row["partition"],
            row["role"],
            row["partial_selected_count"],
            row["partial_selected_tau_in_bins"],
            row["primary_for_phase4b_validation"],
            row["cross_check_only"],
        ]
        for row in thrust["partition_rows"]
    ]
    partition_comparison_rows = []
    for row in thrust["partition_rows"]:
        partition = row["partition"]
        comparison = comparisons["partition_comparisons"][partition]
        chi2 = comparison["full_covariance_chi2_vs_phase4a_truth"]
        summary = comparison["pull_summary_vs_phase4a_truth"]
        partition_comparison_rows.append(
            [
                partition,
                chi2["chi2"],
                chi2["ndf"],
                chi2["chi2_ndf"],
                chi2["p_value"],
                summary["pull_rms"],
                summary["n_abs_pull_gt_2"],
                summary["n_abs_pull_gt_3"],
                comparison["status"],
            ]
        )
    component_rows = []
    for name, diagnostic in comparisons["covariance_component_diagnostics_vs_phase4a_truth"].items():
        chi2 = diagnostic["full_covariance_chi2"]
        component_rows.append(
            [
                name,
                chi2["chi2"],
                chi2["ndf"],
                chi2["chi2_ndf"],
                chi2["p_value"],
                diagnostic["fraction_of_total_reduced_trace"],
            ]
        )
    eigen_rows = [
        [
            mode["mode_index"],
            mode["eigenvalue"],
            mode["whitened_residual"],
            mode["chi2_contribution"],
        ]
        for mode in comparisons["eigenmode_diagnostics_vs_phase4a_truth"]["dominant_modes"]
    ]
    no_tuning_rows = [[key, value] for key, value in partitions["no_tuning_contract"].items()]
    provenance_rows = [[item["name"], item["provenance"], item["role"], item["path"]] for item in provenance["inputs"]]
    requirement_rows = [[item["item"], item["status"], item["evidence"]] for item in lineshape["requirements"]]
    covariance_rows = [
        [
            name,
            diag["rank"],
            diag["min_eigenvalue"],
            diag["max_eigenvalue"],
            diag["condition_number_positive_eigenvalues"],
            diag["is_psd_with_tolerance"],
        ]
        for name, diag in covariance["diagnostics"].items()
    ]
    commitment_rows = []
    for key, value in commitments.items():
        if key == "created_utc":
            continue
        if key == "downstream_d19_downscope":
            commitment_rows.append(
                [
                    key,
                    (
                        f"d19_status={value['d19_status']}; "
                        f"phase4b_human_gate_status={value['phase4b_human_gate_status']}; "
                        f"phase4c_hadronic_status={value['phase4c_hadronic_status']}; "
                        f"phase4c_thrust_status={value['phase4c_thrust_status']}"
                    ),
                ]
            )
            continue
        commitment_rows.append([key, value])

    artifact = f"""# Phase 4b Inference: 10 Percent Data Validation

## Executive Summary

This Phase 4b artifact records the fixed-seed 10 percent archived-data validation for the corrected hadronic/thrust scope. The partial unblinding uses seed `{split["partial_data_seed"]}`, fraction `{split["partial_fraction"]}`, and hash method `{split["hash_method"]}`. It is a data-readiness diagnostic only and not a final observed result: no Phase 4c observed result, full-data corrected thrust distribution, local lepton-channel measurement, local `R_l`, local `N_nu`, local `R_l`-based alpha_s, or count-derived luminosity is produced.

**Supersession status after reviewed Phase 3 regression:** this Phase 4b artifact is retained as fixed-seed 10 percent D19/thrust audit history only. The reviewed Phase 3 regression sets D19 to `unsupported_downscope_required` in `phase3_selection/outputs/phase3_regression_d19_status_from_4a.json`: nominal peak detector-level `Thrust` fails with chi2/ndf = 23.2301 and p = 4.14e-40, and `1994_near_peak` fails with chi2/ndf = 22.4517 and p = 1.22e-38. Therefore this artifact is superseded for thrust alpha_s, observed thrust results, D19-based Phase 4b human-gate approval, and Phase 4c thrust use. This D19 downscope does not block the hadronic lineshape continuation branch; hadronic Phase 4c is not authorized until a hadronic Phase 4b gate exists.

The deterministic split scanned {fmt(totals["entries_scanned"])} entries and retained {fmt(totals["partial_entries"])} entries, giving a fraction of {fmt(totals["partial_entry_fraction"], 6)}. The 10 percent selected hadronic diagnostic contains {fmt(totals["partial_selected_count"])} selected events, with {fmt(totals["partial_selected_tau_in_bins"])} selected events inside the tau binning used by the Phase 4a correction. The selected-key digest is `{split["selected_key_digest_blake2b16"]}`, which is the reproducibility fingerprint for this partial-unblinding sample.

The pre-downscope D19-aligned corrected thrust diagnostic used the `{primary_partition}` partition, while `{cross_check_partition}` was serialized only as a cross-check. The primary comparison with the Phase 4a expected particle-level truth reference gives full-covariance chi2/ndf = {fmt(primary_chi2["chi2"], 5)}/{primary_chi2["ndf"]} = {fmt(primary_chi2["chi2_ndf"], 4)} with p = {fmt(primary_chi2["p_value"], 4)}. The maximum absolute pull is {fmt(comparisons["max_abs_pull_vs_phase4a_truth"], 4)}, the pull RMS is {fmt(primary_summary["pull_rms"], 4)}, and the counts of bins with |pull| > 2 and |pull| > 3 are {primary_summary["n_abs_pull_gt_2"]} and {primary_summary["n_abs_pull_gt_3"]}. The comparison status is `{comparisons["status"]}`. This validation finding is superseded for gate purposes by the reviewed Phase 3 D19 downscope, not tuned or bypassed.

## Inputs And Provenance

The Phase 4b executor reads the Phase 4a expected correction and covariance as frozen upstream inputs. The 10 percent data are used only for validation diagnostics and are not used to retune correction factors or systematic sizes.

{md_table(["Input", "Provenance", "Role", "Path"], provenance_rows)}

## Blinding Protocol

The split is deterministic and event-key based. Each event is keyed by the fixed seed, file name, entry index, `RunNo`, and `EventNo`, then selected if the 64-bit BLAKE2b hash fraction is below 0.10. This makes the split reproducible without relying on mutable RNG state or batch ordering.

Blinding guard status:

{md_table(["Guard", "Value"], [
    ["Fixed-seed 10 percent only", blinding["fixed_seed_10_percent_only"]],
    ["Full unblinding performed", blinding["full_unblinding_performed"]],
    ["Phase 4c approval required", blinding["phase4c_approval_required"]],
    ["Seed", blinding["partial_data_seed"]],
    ["Fraction", blinding["partial_fraction"]],
])}

The forbidden outputs absent list is: {", ".join(blinding["forbidden_outputs_absent"])}. The guard is also serialized in {list_file(RESULTS / "blinding_guard.json")}.

## Split And Yield Diagnostics

The file-level split fractions are checked against the predeclared 10 percent target with binomial uncertainties. These are split mechanics checks, not cross-section measurements.

{md_table(["File", "Entries", "Partial entries", "Partial fraction", "Partial selected", "Entry pull", "Selected pull"], file_rows)}

{figure_markdown(captions, "partial_split_fraction_by_file")}

The scan-group rows compare the partial selected yields with the Phase 3 corrected-scope selected-yield handoff scaled by 0.10. This verifies that the partial sample covers the local scan groups as expected, while preserving the Phase 4a conclusion that a hadronic lineshape fit remains preparation-only.

{md_table(["Scan group", "Partial total", "Partial selected", "Expected selected", "Selected pull"], scan_rows)}

{figure_markdown(captions, "partial_hadronic_yields_by_scan_group")}

## Thrust 10 Percent Data Diagnostic

The thrust observable is the same tau = 1 - T binning used in Phase 4a. The Phase 4a bin-by-bin correction factors were applied to the fixed-seed 10 percent detector-level distribution without retuning. The pre-downscope D19-aligned primary validation was the `{primary_partition}` partition; `{cross_check_partition}` remained cross-check only until scan-dependent response closure exists. After the reviewed Phase 3 regression, the result is a normalized audit diagnostic only, not a final observed particle-level measurement, not an alpha_s extraction, and not a human-gate package.

{md_table(["Partition", "Role", "Selected", "Tau in bins", "Primary", "Cross-check only"], partition_rows)}

The partition table is serialized in {list_file(RESULTS / "partial_thrust_partition_diagnostics.json")}. It uses the same selected event keys as the original fixed-seed 10 percent split; no new random split and no full-data access are introduced.

{md_table(["No-tuning contract item", "Value"], no_tuning_rows)}

{md_table(["Bin", "Tau low", "Tau high", "Reco count", "Corrected density", "Data minus expected", "Pull"], bin_rows)}

{figure_markdown(captions, "partial_detector_thrust_data_mc_ratio")}

{figure_markdown(captions, "partial_corrected_thrust_vs_expected")}

{figure_markdown(captions, "partial_corrected_thrust_pulls")}

{md_table(["Partition", "Chi2", "NDF", "Chi2/NDF", "p-value", "Pull RMS", "|pull| > 2", "|pull| > 3", "Status"], partition_comparison_rows)}

{figure_markdown(captions, "partial_partition_chi2_summary")}

{figure_markdown(captions, "partial_all_scan_detector_thrust_data_mc_ratio")}

{figure_markdown(captions, "partial_all_scan_corrected_thrust_vs_expected")}

{figure_markdown(captions, "partial_all_scan_corrected_thrust_pulls")}

The primary comparison uses the Phase 4a validation truth density as the expected reference and the reduced full covariance with the final bin dropped because normalized densities have a unit-area constraint. The secondary comparison to the Phase 4a corrected expected density gives chi2/ndf = {fmt(closure_chi2["chi2"], 5)}/{closure_chi2["ndf"]} = {fmt(closure_chi2["chi2_ndf"], 4)} with p = {fmt(closure_chi2["p_value"], 4)}. The peak and 1994 near-peak partitions still fail the predeclared chi2/p-value checks, so the regression is not cleared by demoting scan-inclusive aggregation alone.

## Covariance Diagnostics

The total diagnostic covariance is the sum of the 10 percent data statistical covariance after applying the Phase 4a correction factors and the Phase 4a expected-model covariance. This carries the approved Phase 4a uncertainty model into the partial data validation without resizing any systematic after seeing data.

{md_table(["Matrix", "Rank", "Min eig.", "Max eig.", "Cond.", "PSD"], covariance_rows)}

{figure_markdown(captions, "partial_covariance_correlation")}

The covariance-component diagnostics below are diagnostics only. They decompose the primary peak residual with data-stat-only, Phase 4a-model-only, and total covariance choices; they do not redefine the pass/fail statistic.

{md_table(["Component", "Chi2", "NDF", "Chi2/NDF", "p-value", "Trace fraction"], component_rows)}

The leading reduced-covariance eigenmodes localize which whitened residuals dominate the primary peak chi2. These values are serialized in {list_file(RESULTS / "partial_validation_comparisons.json")} and plotted for the primary and cross-check partitions.

{md_table(["Mode", "Eigenvalue", "Whitened residual", "Chi2 contribution"], eigen_rows)}

{figure_markdown(captions, "partial_whitened_residuals_peak")}

{figure_markdown(captions, "partial_whitened_residuals_all_scan")}

## Hadronic Lineshape Readiness

Phase 4b adds split and yield diagnostics but does not resolve the input blockers for a non-circular hadronic lineshape fit. Exact local period mapping, source-specific background inputs, off-peak acceptance, ISR-convoluted fit model, and active covariance remain required before any hadronic lineshape parameter can be quoted.

{md_table(["Requirement", "Status", "Evidence"], requirement_rows)}

{figure_markdown(captions, "partial_lineshape_readiness")}

No luminosity is derived from selected counts. Published ALEPH luminosity and beam-energy inputs remain preparation inputs only until their covariance and local-period mapping are reviewed.

## Blocked And External-Reference Quantities

The independent local e+e-, mu+mu-, and tau+tau- paths remain blocked by the archived aftercut ntuple organization. Consequently, local `R_l`, local `N_nu`, local `R_l`-based alpha_s, and local lepton-channel covariance are not computed in Phase 4b.

Published-input-derived `R_l`, `N_nu`, and width quantities remain external references only. They can be cited for context in the analysis note, but this Phase 4b artifact does not turn them into archive-derived measurements.

## Commitment Status

{md_table(["Commitment", "Phase 4b status"], commitment_rows)}

## Machine-Readable Outputs

- {list_file(RESULTS / "partial_split_manifest.json")}: deterministic split configuration, file counts, and selected-key digest.
- {list_file(RESULTS / "partial_hadronic_yields.json")}: 10 percent selected yields by file, year, and scan group.
- {list_file(RESULTS / "partial_thrust_data_result.json")}: corrected 10 percent thrust diagnostic and covariance arrays.
- {list_file(RESULTS / "partial_validation_comparisons.json")}: pulls and full-covariance chi2 comparisons to Phase 4a expected references.
- {list_file(RESULTS / "partial_covariance_diagnostics.json")}: covariance matrices, correlations, eigenvalues, rank, and PSD checks.
- {list_file(RESULTS / "partial_thrust_partition_diagnostics.json")}: D19-relevant partition diagnostics, covariance decompositions, eigenmode residuals, and no-tuning metadata.
- {list_file(RESULTS / "partial_input_provenance.json")}: provenance labels for the inputs used here.
- {list_file(RESULTS / "partial_commitment_status.json")}: commitment status and D19 downscope block for Phase 4b.
- {list_file(RESULTS / "blinding_guard.json")}: fixed-seed partial-unblinding guard and forbidden-output checklist.
- {list_file(OUT / "arrays" / "partial_thrust_arrays.npz")}: compact numerical arrays for the note writer and reviewers.

Reproduction commands:

```bash
pixi run p4b-partial
pixi run p4b-plots
pixi run p4b-artifact
pixi run p4b-check
```

The combined task is:

```bash
pixi run p4b
```

## Human Gate Status

This artifact is **not** ready for D19-based Phase 4b human-gate approval. It is superseded for gate purposes by the reviewed Phase 3 D19 downscope: `phase3_regression_d19_status_from_4a.json` records `unsupported_downscope_required`, with nominal peak chi2/ndf = 23.2301 and p = 4.14e-40 and `1994_near_peak` chi2/ndf = 22.4517 and p = 1.22e-38. Phase 4c thrust remains blocked. The hadronic lineshape branch remains active as preparation and needs its own non-circular input completion and Phase 4b gate before any hadronic Phase 4c result.
"""

    ARTIFACT.write_text(artifact)
    log.info("Wrote %s", ARTIFACT)


if __name__ == "__main__":
    main()
