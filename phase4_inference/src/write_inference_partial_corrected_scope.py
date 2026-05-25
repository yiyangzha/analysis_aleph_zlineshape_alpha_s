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
    scope_status = read_json(RESULTS / "hadronic_phase4b_scope_status.json")
    gate_inputs = read_json(RESULTS / "hadronic_lineshape_gate_inputs.json")
    scan_gate_inputs = read_json(RESULTS / "hadronic_lineshape_scan_group_inputs.json")
    gate_status = read_json(RESULTS / "hadronic_lineshape_gate_status.json")
    gate_fit = read_json(RESULTS / "hadronic_lineshape_fit_diagnostic.json")
    reference_fit = read_json(RESULTS / "reference_input_hadronic_lineshape_fit.json")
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
    scope_guard_rows = [[key, value] for key, value in scope_status["global_guards"].items()]
    branch_status_rows = [
        [
            branch,
            status.get("status"),
            status.get("final_fit_authorized", status.get("fabricated", status.get("revived", "n/a"))),
        ]
        for branch, status in scope_status["branch_status"].items()
    ]
    blocker_rows = [
        [
            row["blocker"],
            row["status"],
            row["needed_before_strict_independent_human_gate"],
            row["needed_before_reference_input_human_gate"],
            row["evidence"],
        ]
        for row in scope_status["remaining_blockers"]
    ]
    gate_input_rows = [
        [
            row["row_id"],
            row["published_scan_point"]["sqrt_s_gev"],
            row["fixed_seed_selected_yields"]["partial_selected_count"],
            row["published_scan_point"]["luminosity_nb_inv_partial"],
            row["cross_section_candidates"]["local_aftercut_retention_candidate"]["sigma_nb"],
            row["row_status"],
        ]
        for row in gate_inputs["rows"]
    ]
    scan_gate_rows = [
        [
            row["scan_group"],
            row["sqrt_s_luminosity_weighted_gev"],
            row["fixed_seed_selected_yields"]["partial_selected_count"],
            row["published_luminosity_nb_inv_partial_sum"],
            row["cross_section_candidates"]["generated_before_to_reconstructed_selected_efficiency_candidate"]["sigma_nb"],
            row["table21_validation_reference"]["luminosity_weighted_sigma_had_nb"],
            row["row_status"],
        ]
        for row in scan_gate_inputs["rows"]
    ]
    scan_gate_validation_rows = [
        [
            item["scan_group"],
            item["ratio_candidate_to_table21"],
            item["pull_diagonal_validation_only"],
            item["table21_used_for_calibration"],
        ]
        for item in scan_gate_inputs["table21_validation_comparisons"]
        if item["scenario_id"] == "generated_before_to_reconstructed_selected_efficiency_candidate"
    ]
    gate_blocker_rows = [
        [
            row["blocker"],
            row["status"],
            row["needed_before_human_gate"],
        ]
        for row in gate_status["remaining_blockers"]
    ]
    gate_fit_rows = [
        ["gate status", gate_status["phase4b_gate_attempt_status"]],
        ["human gate ready", gate_status["human_gate_package_ready"]],
        ["fit diagnostic", gate_fit["fit_status"]],
        ["fit scenario", gate_fit["scenario_id"]],
        ["fit triviality alarm", gate_fit["fit_triviality_alarm"]],
        ["reason not final", gate_fit["final_result_authorization"]["reason_not_final"]],
    ]
    reference_nominal_fit = reference_fit["fit"]["published_reference_corrected"]
    reference_local_fit = reference_fit["fit"]["local_generated_before_candidate"]
    reference_fit_rows = [
        ["nominal fit status", reference_nominal_fit["fit_status"]],
        ["nominal chi2/ndf", f"{reference_nominal_fit['chi2']:.5g}/{reference_nominal_fit['ndf']}"],
        ["nominal p-value", reference_nominal_fit["p_value"]],
        [
            "ISR-template amplitude nb",
            reference_nominal_fit["fitted_parameters"]["isr_template_amplitude_nb"],
        ],
        [
            "amplitude uncertainty nb",
            reference_nominal_fit["fitted_parameters"]["isr_template_amplitude_uncertainty_nb"],
        ],
        ["nominal covariance", reference_nominal_fit.get("covariance_label")],
        ["nominal role", reference_nominal_fit.get("fit_input_role")],
        ["local-MC-only cross-check chi2/ndf", f"{reference_local_fit['chi2']:.5g}/{reference_local_fit['ndf']}"],
        ["local-MC-only cross-check p-value", reference_local_fit["p_value"]],
    ]
    reference_correction_rows = [
        [
            row["scan_group"],
            row["factor_applied_to_local_generated_before_candidate"],
            row["uncertainty_from_published_reference_only"],
            row["local_minus_reference_pull_using_local_candidate_uncertainty"],
        ]
        for row in reference_fit["fit"]["effective_reference_corrections"]
    ]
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

    artifact = f"""# Phase 4b Inference: Hadronic Preparation Status

## Executive Summary

This Phase 4b executor artifact is now a **reference-input hadronic validation package**, not a strict independent ALEPH reproduction and not a final observed result. The fixed-seed 10 percent data check uses seed `{split["partial_data_seed"]}`, fraction `{split["partial_fraction"]}`, hash method `{split["hash_method"]}`, and selected-key digest `{split["selected_key_digest_blake2b16"]}`. It verifies partial-unblinding mechanics, selected hadronic yield coverage, and the downscoped three-energy-point reference-input hadronic lineshape path. It does not quote final local `M_Z`, `Gamma_Z`, `sigma0_had`, local lepton-channel quantities, local `R_l`, local `N_nu`, or local alpha_s.

The strict independent-reproduction ledger remains blocked, but the corrected reference-input ledger is not blocked by those strict-local criteria. The nominal lineshape fit is a **published-reference closure**: it fits the published Table-21/reference cross sections with a leading-log ISR-convolved Breit-Wigner template and fixed published ALEPH `M_Z` and `Gamma_Z`. It gives chi2/ndf = {fmt(reference_nominal_fit["chi2"], 5)}/{reference_nominal_fit["ndf"]} with p = {fmt(reference_nominal_fit["p_value"], 4)} using diagonal published-reference uncertainties. Because the effective scale factors are derived from those same reference cross sections, this fit is not an independent archived-data cross-section validation and cannot distinguish a local normalization bias absorbed by the factors. Phase 4c and final-result authorization remain false until the 4b package and review pass.

D19 thrust remains `unsupported_downscope_required`. Existing 10 percent thrust JSONs and figures are retained as pre-downscope audit history only and cannot be used for a human gate, Phase 4c, observed thrust, or thrust alpha_s. The reviewed Phase 3 regression records nominal peak detector-level `Thrust` chi2/ndf = 23.2301 with p = 4.14e-40 and `1994_near_peak` chi2/ndf = 22.4517 with p = 1.22e-38; this artifact does not tune, bypass, or revive that failed path.

The deterministic split scanned {fmt(totals["entries_scanned"])} entries and retained {fmt(totals["partial_entries"])} entries, giving a fraction of {fmt(totals["partial_entry_fraction"], 6)}. The 10 percent selected hadronic diagnostic contains {fmt(totals["partial_selected_count"])} selected events. The largest absolute file or scan-group split/yield pull is {fmt(scope_status["hadronic_10_percent_validation"]["max_abs_split_or_yield_pull"], 4)}, so the current-scope hadronic split/yield mechanics check is `{scope_status["hadronic_10_percent_validation"]["valid"]}`.

## Current Scope Guards

The machine-readable current-scope guard is serialized in {list_file(RESULTS / "hadronic_phase4b_scope_status.json")}. These booleans are the handoff to the note writer, typesetter, and reviewers.

{md_table(["Guard", "Value"], scope_guard_rows)}

Branch status summary:

{md_table(["Branch", "Status", "Authorization/fabrication guard"], branch_status_rows)}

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

## Legacy D19/Thrust Audit Diagnostic

This section is retained only because the fixed-seed 10 percent D19/thrust audit existed before the reviewed D19 downscope. It is not part of the current hadronic-preparation gate, it is not an observed thrust result, and it must not be used to revive thrust alpha_s or Phase 4c thrust processing.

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

For strict independent ALEPH reproduction, exact local period mapping, source-specific background inputs, off-peak acceptance, exact ZFITTER/TOPAZ0-style ISR implementation, and active local covariance remain blockers. For the corrected reference-input path, these are provenance limitations handled by published external inputs, not blockers to the three-energy-point Phase 4b validation.

The hadronic lineshape branch remains active as preparation, but it is not approved for Phase 4c or final local parameter extraction.

{md_table(["Requirement", "Status", "Evidence"], requirement_rows)}

The strict-local blocker table is consolidated from the reviewed Phase 4a v4 hadronic contracts. Each listed item remains required for strict independent reproduction, but the active reference-input validation handles the corresponding missing inputs with explicit `published_external_input` provenance.

{md_table(["Blocker", "Status", "Needed before strict gate", "Needed before reference-input gate", "Evidence"], blocker_rows)}

{figure_markdown(captions, "partial_lineshape_readiness")}

No luminosity is derived from selected counts. Published ALEPH luminosity and beam-energy inputs remain preparation inputs only until their covariance and local-period mapping are reviewed.

## Hadronic Lineshape Gate Attempt

This continuation adds a candidate hadronic cross-section input table, a user-requested three scan-point generated-before MC efficiency path, and the active reference-input lineshape validation under the same fixed-seed 10 percent Phase 4b boundary. The retired v6 row-level path remains excluded.

{md_table(["Row", "sqrt(s) GeV", "Selected", "10 percent lumi nb^-1", "Local-eff candidate sigma nb", "Status"], gate_input_rows)}

{figure_markdown(captions, "candidate_hadronic_cross_sections")}

The scan-aggregate path sums fixed-seed selected yields and scaled published ALEPH Table 4 luminosities into `low_scan`, `peak`, and `high_scan`. The `near_peak_side` selected-yield row is folded into the luminosity-weighted peak aggregate, giving 244,682 + 12,960 = 257,642 selected events. The generated-before MC efficiency candidate brings the three aggregate cross sections near the published hadronic scale, but it remains candidate-only because the `tgenBefore` denominator semantics, correction/background applicability, off-peak acceptance, and full covariance are not reviewed as final. Table 21 is used only as an explicit published-reference input for the downscoped closure path; `table21_used_for_calibration=false` remains serialized for the retired strict-local candidate comparisons.

{md_table(["Scan group", "sqrt(s) GeV", "Selected", "10 percent lumi nb^-1", "Generated-before sigma nb", "Table 21 reference nb", "Status"], scan_gate_rows)}

{md_table(["Scan group", "Ratio to Table 21", "Pull", "Table 21 used for calibration"], scan_gate_validation_rows)}

{figure_markdown(captions, "candidate_hadronic_scan_group_cross_sections")}

{figure_markdown(captions, "candidate_hadronic_fit_residuals")}

{figure_markdown(captions, "candidate_hadronic_covariance_correlation")}

{md_table(["Item", "Value"], gate_fit_rows)}

{md_table(["Blocker", "Status", "Needed before human gate"], gate_blocker_rows)}

## Reference-Input Hadronic Lineshape Validation

The active downscoped path records effective Table-21/reference scale factors between the local generated-before candidate and the published reference cross sections. The nominal fit then uses the three published reference cross sections for a leading-log ISR-template closure. Published ALEPH `M_Z` and `Gamma_Z` are fixed external inputs, so the fit floats only the normalization. The fitted normalization is an ISR-template amplitude, not the deconvolved LEP `sigma0_had` pseudo-observable, and the closure is not an independent local cross-section validation.

{md_table(["Item", "Value"], reference_fit_rows)}

{md_table(["Scan group", "Effective Table-21/reference scale factor", "Published-reference-only uncertainty", "Local-reference pull"], reference_correction_rows)}

{figure_markdown(captions, "reference_input_hadronic_lineshape_fit")}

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
- {list_file(RESULTS / "hadronic_phase4b_scope_status.json")}: current hadronic-preparation status guard, hadronic split/yield validation verdict, and blocker table.
- {list_file(RESULTS / "hadronic_lineshape_gate_inputs.json")}: candidate hadronic cross-section inputs, correction choices, and provenance classes.
- {list_file(RESULTS / "hadronic_lineshape_scan_group_inputs.json")}: three scan-group aggregate candidate inputs and Table 21 validation-only comparisons.
- {list_file(RESULTS / "hadronic_lineshape_gate_covariance.json")}: candidate covariance components and missing final-covariance ledger.
- {list_file(RESULTS / "hadronic_lineshape_fit_diagnostic.json")}: non-final toy fit diagnostic and residuals.
- {list_file(RESULTS / "hadronic_lineshape_gate_status.json")}: gate attempt status, blockers removed, blockers retained, and authorization guards.
- {list_file(RESULTS / "reference_input_hadronic_lineshape_fit.json")}: active three-energy-point reference-input hadronic validation fit.
- {list_file(OUT / "HADRONIC_LINESHAPE_GATE.md")}: focused hadronic-lineshape gate artifact.
- {list_file(OUT / "REFERENCE_INPUT_HADRONIC_LINESHAPE_4B.md")}: focused reference-input lineshape validation artifact.
- {list_file(OUT / "arrays" / "partial_thrust_arrays.npz")}: compact numerical arrays for the note writer and reviewers.

Reproduction commands:

```bash
pixi run p4b-partial
pixi run p4b-plots
pixi run p4b-hadronic-lineshape-gate
pixi run p4b-hadronic-lineshape-plots
pixi run p4b-reference-input-lineshape
pixi run p4b-reference-input-lineshape-plots
pixi run p4b-artifact
pixi run p4b-check
```

The combined task is:

```bash
pixi run p4b
```

## Human Gate Status

This artifact is ready for review as the **reference-input** Phase 4b human-gate package after the note writer and typesetter update the compiled PDF. It is not ready for strict independent ALEPH reproduction approval. D19 thrust remains `unsupported_downscope_required`, and Phase 4c remains unauthorized until the reference-input 4b package and review pass.

The note writer must present the two ledgers separately: strict independent reproduction remains blocked, while reference-input hadronic validation is the active 4b path. It should not ask the human to approve full unblinding from this executor output alone.
"""

    ARTIFACT.write_text(artifact)
    log.info("Wrote %s", ARTIFACT)


if __name__ == "__main__":
    main()
