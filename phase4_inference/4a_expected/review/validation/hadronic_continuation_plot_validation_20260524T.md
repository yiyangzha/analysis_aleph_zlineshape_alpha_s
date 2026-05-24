# Hadronic Continuation Plot Validation

Session: 2026-05-24T
Role: plot_validator
Target: `phase4_inference/4a_expected/outputs/HADRONIC_CONTINUATION.md`
Relevant commits: `e35367e`, `fbd5b0d`

Verdict: ITERATE

## Process Notes

- Governing role definition read: `/sandbox/work/jfc/src/agents/plot_validator.md`.
- Model limitation recorded: repository instructions require analysis subagents to run with `model: "opus"`, but this interface exposes no model override. I proceeded under the inherited model as instructed.
- Read-tool limitation recorded: no dedicated Read tool was exposed in this interface. I used complete-file local reads (`perl -0pe`) plus non-chunk-limited file discovery/grep. `rg` was unavailable in this environment, so `find`/`grep` were used as fallback tools.
- I did not edit analysis artifacts. This file and the paired session log are review outputs only.

## Direct Artifact Figure References

`HADRONIC_CONTINUATION.md` contains no direct Markdown image references and no `figures/*.pdf` or `figures/*.png` references. Visual inspection therefore covered the current Phase 4 plotting outputs and affected upstream/generated figures from the requested plotting scripts.

## Automated Checks

| Check | Result |
| --- | --- |
| `pixi run lint-plots` | PASS: no plotting violations found in 29 files |
| `pixi run p4a-check` | PASS: Phase 4a forbidden-result consistency check passed |
| `pixi run p4b-check` | PASS: Phase 4b partial artifact checks passed |
| `git diff --check` | PASS: no whitespace errors reported |
| PNG/PDF partner check | PASS: inspected PNGs have matching PDF partners |

## Blocking Findings

### A1. Phase 4b whitened-residual legends collide with experiment labels

- Figures:
  - `phase4_inference/4b_partial/outputs/figures/partial_whitened_residuals_peak.png`
  - `phase4_inference/4b_partial/outputs/figures/partial_whitened_residuals_all_scan.png`
- Code: `phase4_inference/src/plot_p4b_partial.py:299`
- Failed check: text-text collision / layout readability. The legend drawn at `loc="upper center", bbox_to_anchor=(0.5, 1.10)` overlaps the `ALEPH Open Data` label and the right-side `sqrt(s) approx 91.2 GeV` label. The rendered top margin is unreadable.
- Category: RED FLAG, Category A.
- Suggested fix: move this legend away from the mplhep experiment-label band, for example to an empty in-axes region or outside the right side with `bbox_to_anchor=(1.02, 0.5)`, then rerender both PNG/PDF outputs. If the legend is redundant, remove it and describe the threshold lines in the caption instead.

### A2. Phase 4a hadronic readiness label overlaps plotted markers

- Figure: `phase4_inference/4a_expected/outputs/figures/hadronic_lineshape_readiness.png`
- Code: `phase4_inference/src/plot_p4a_expected.py:335`
- Failed check: label/content overlap. The `ALEPH Open Data` experiment label is drawn inside the upper-left plotting area and overlaps readiness markers at readiness score 0 for the upper rows, obscuring plotted status points.
- Category: VIOLATION, Category A.
- Suggested fix: place the experiment label outside the plotting area using the non-overlapping label location already used by other Phase 4b figures, or otherwise move it to a genuinely empty region. Rerender both PNG/PDF outputs.

## Visual Inspection Inventory

All figures below were inspected through temporary contact sheets in `/tmp` and, for dense/problematic layouts, individual original-resolution PNG opens.

### Phase 4a Expected Figures

| Figure | Status |
| --- | --- |
| `hadronic_lineshape_readiness.png` | ITERATE: A2 |
| `thrust_response_matrix.png` | PASS |
| `thrust_correction_factors.png` | PASS |
| `thrust_expected_distribution.png` | PASS |
| `thrust_closure_pulls.png` | PASS |
| `thrust_stress_tests.png` | PASS |
| `thrust_covariance_correlation.png` | PASS |
| `thrust_systematic_impacts.png` | PASS |
| `thrust_covariance_source_trace.png` | PASS |
| `thrust_response_semantics.png` | PASS |
| `thrust_method_comparison.png` | PASS |
| `thrust_reduced_covariance_basis.png` | PASS |
| `thrust_detector_cascade_diagnostic.png` | PASS |

### Phase 4b Partial Figures

| Figure | Status |
| --- | --- |
| `partial_split_fraction_by_file.png` | PASS |
| `partial_hadronic_yields_by_scan_group.png` | PASS |
| `partial_detector_thrust_data_mc_ratio.png` | PASS |
| `partial_corrected_thrust_vs_expected.png` | PASS |
| `partial_corrected_thrust_pulls.png` | PASS |
| `partial_all_scan_detector_thrust_data_mc_ratio.png` | PASS |
| `partial_all_scan_corrected_thrust_vs_expected.png` | PASS |
| `partial_all_scan_corrected_thrust_pulls.png` | PASS |
| `partial_covariance_correlation.png` | PASS |
| `partial_partition_chi2_summary.png` | PASS |
| `partial_whitened_residuals_peak.png` | ITERATE: A1 |
| `partial_whitened_residuals_all_scan.png` | ITERATE: A1 |
| `partial_lineshape_readiness.png` | PASS |

### Phase 2 Exploration Figures

| Figure | Status |
| --- | --- |
| `energy_coverage.png` | PASS |
| `charged_multiplicity.png` | PASS |
| `particle_multiplicity.png` | PASS |
| `visible_momentum.png` | PASS |
| `missing_momentum.png` | PASS |
| `missing_transverse_momentum.png` | PASS |
| `thrust.png` | PASS |
| `sphericity.png` | PASS |
| `aplanarity.png` | PASS |

### Phase 3 Selection Figures

| Figure | Status |
| --- | --- |
| `archive_cutflow.png` | PASS |
| `selection_approach_comparison.png` | PASS |
| `nminus1_charged_multiplicity.png` | PASS |
| `nminus1_visible_momentum.png` | PASS |
| `nminus1_missing_momentum.png` | PASS |
| `nminus1_missing_transverse_momentum.png` | PASS |
| `selected_charged_multiplicity.png` | PASS |
| `selected_visible_momentum.png` | PASS |
| `selected_missing_momentum.png` | PASS |
| `selected_thrust.png` | PASS |
| `selected_sphericity.png` | PASS |

### Phase 3 Regression Figures

| Figure | Status |
| --- | --- |
| `phase3_regression_nominal_tau_ratio.png` | PASS |
| `phase3_regression_selection_tail_ratios.png` | PASS |
| `phase3_regression_branch_tail_ratios.png` | PASS |
| `phase3_regression_composition_tail_ratios.png` | PASS |
| `phase3_regression_variable_quality.png` | PASS |

## Scope Note

D19 thrust remains downscoped. This ITERATE verdict is strictly a plot-validation result for the corrected-scope Phase 4 hadronic continuation review and must not be interpreted as Phase 4b human-gate approval or Phase 4c authorization.
