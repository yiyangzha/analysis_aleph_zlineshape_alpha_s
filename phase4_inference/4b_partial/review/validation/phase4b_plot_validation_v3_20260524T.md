# Phase 4b v3 Plot Validation

Validator: Phase 4b v3 plot validator  
Session: `phase4b_plot_validation_v3_20260524T`  
Date: 2026-05-24T07:20:25Z  
Target: `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v3.md`

## Process Note

The analysis process requires subagents to use `model: opus`, but this tool invocation does not expose a model override. I performed the validation directly under the requested plot-validator role and record that limitation here.

I read `/sandbox/work/jfc/src/agents/plot_validator.md` and `/sandbox/work/jfc/src/methodology/appendix-plotting.md`, extracted every PDF figure reference from the v3 note, checked the referenced Phase 3 and Phase 4b plotting scripts, ran `pixi run lint-plots`, and visually inspected the rendered PNGs. I did not edit analysis artifacts.

## Verdict

**ITERATE. Category A plot-label issues remain in external Phase 3 regression figures referenced by the v3 note.**

All 12 v3 figure references resolve to existing one-page PDFs with PNG partners, and the retained Phase 4b figures are visually readable with no overlap or raw code labels. The repaired Phase 3 regression figures no longer show the earlier tail-ratio layout failures, but three referenced Phase 3 diagnostics still display code/archive-style categorical labels such as `NeuNch`, `ThrustCorrInv`, `WithMissP`, `ThrustMissP`, and `nCh > 0.4T`. The plotting standard classifies visible code variable names as Category A.

## Programmatic Checks

- `pixi run lint-plots`: PASS, `No plotting violations found in 27 file(s).`
- Referenced figures: 12 PDF references found in `ANALYSIS_NOTE_4b_v3.md`.
- Existence check: every referenced PDF exists and every referenced PDF has a same-stem PNG partner.
- PDF sanity check: every referenced PDF is a PDF 1.4, one-page document according to `file`.
- Phase 3 plot script: `phase3_selection/src/plot_phase3_regression_from_4a.py`.
  - CMS style applied in `main()` at line 328.
  - Save helper writes PDF and PNG with `bbox_inches="tight"`, `dpi=200`, `transparent=True`, and closes figures at lines 69-73.
  - Referenced regression plots use `figsize=(10, 10)`.
  - Explicit `yerr` is used for the tail-ratio derived quantities.
  - No `set_title`, forbidden colorbar pattern, `tight_layout`, `data=False`, `ax.text`, or `.view()[:]`/`histtype="errorbar"` trap was found in the referenced script.
- Phase 4b plot script: `phase4_inference/src/plot_p4b_partial.py`.
  - CMS style applied at line 22.
  - Save helper writes PDF and PNG with `bbox_inches="tight"`, `dpi=200`, `transparent=True`, and closes figures at lines 40-44.
  - Ratio plots use `sharex=True` and `fig.subplots_adjust(hspace=0)` at lines 129-136 and 173-180.
  - Experiment labels are applied to the main panel only for ratio plots through `label(ax)`.
  - The covariance colorbar helper uses `mh.utils.make_square_add_cbar(ax)` and `fig.colorbar(mesh, cax=cax)`.
  - No `set_title`, forbidden colorbar pattern, `tight_layout`, `data=False`, `ax.text`, or `.view()[:]`/`histtype="errorbar"` trap was found.

## Category A Findings

### A1. `phase3_regression_selection_tail_ratios` exposes code/archive selection labels

- Figure: `phase3_selection/outputs/figures/phase3_regression_selection_tail_ratios.png`
- Source: `phase3_selection/src/plot_phase3_regression_from_4a.py:26-31`, rendered at line 189.
- Failed check: visible text must use publication-quality names, not code variable names or archive tokens. The rendered x-axis labels include `Components excl. NeuNch` and `Components incl. NeuNch`.
- Additional standards issue: the categorical x-axis has tick labels but no `ax.set_xlabel(...)`; see lines 189-190.
- Category: A.
- Suggested fix: replace the visible `NeuNch` token with a physics-readable label such as `Excluding neutral-multiplicity requirement` / `Including neutral-multiplicity requirement`, and add an x-axis label such as `Selection definition`. If the exact archive token must be preserved, put it in the caption or a table, not as the only visible plot label.

### A2. `phase3_regression_branch_tail_ratios` exposes code/archive branch labels

- Figure: `phase3_selection/outputs/figures/phase3_regression_branch_tail_ratios.png`
- Source: `phase3_selection/src/plot_phase3_regression_from_4a.py:33-40`, rendered at line 237.
- Failed check: visible categorical labels include raw or compressed branch names: `ThrustCorr`, `ThrustCorrInv`, `WithMissP`, and `nCh > 0.4T`.
- Additional standards issue: the categorical x-axis has tick labels but no `ax.set_xlabel(...)`; see lines 237-238.
- Category: A.
- Suggested fix: use publication labels such as `Corrected thrust`, `Inverse-corrected thrust`, `Thrust with missing momentum`, `Charged component`, `Neutral component`, and `Charged multiplicity threshold`, and add an x-axis label such as `Reconstructed thrust branch`.

### A3. `phase3_regression_variable_quality` exposes code/archive observable labels

- Figure: `phase3_selection/outputs/figures/phase3_regression_variable_quality.png`
- Source: `phase3_selection/src/plot_phase3_regression_from_4a.py:291-303`, rendered at line 318.
- Failed check: visible categorical labels include raw or compressed names: `ThrustCorr`, `ThrustCorrInv`, `ThrustMissP`, and `nCh > 0.4T`.
- Additional standards issue: the categorical x-axis has tick labels but no `ax.set_xlabel(...)`; see lines 318-319.
- Category: A.
- Suggested fix: use publication labels such as `Corrected thrust`, `Inverse-corrected thrust`, `Thrust with missing momentum`, and `Charged multiplicity threshold`, and add an x-axis label such as `Diagnostic observable`.

## Figure Enumeration

| Figure reference in v3 | PDF/PNG | Visual status | Issues |
| --- | --- | --- | --- |
| `figures/partial_split_fraction_by_file.pdf` | PASS | PASS | None. Text is readable, labels are publication quality, no overlap. |
| `figures/partial_hadronic_yields_by_scan_group.pdf` | PASS | PASS | None. Log-scale yield comparison is readable, no overlap. |
| `figures/partial_lineshape_readiness.pdf` | PASS | PASS | None. Long requirement labels are readable and not clipped. |
| `../../../phase3_selection/outputs/figures/phase3_regression_nominal_tau_ratio.pdf` | PASS | PASS | None. Error bars and legend are readable, no visible overlap. |
| `../../../phase3_selection/outputs/figures/phase3_regression_selection_tail_ratios.pdf` | PASS | FAIL | A1: visible `NeuNch` code/archive token and missing categorical x-axis label. |
| `../../../phase3_selection/outputs/figures/phase3_regression_branch_tail_ratios.pdf` | PASS | FAIL | A2: visible branch/code tokens and missing categorical x-axis label. |
| `../../../phase3_selection/outputs/figures/phase3_regression_composition_tail_ratios.pdf` | PASS | PASS | None. File-year labels are readable, no overlap. |
| `../../../phase3_selection/outputs/figures/phase3_regression_variable_quality.pdf` | PASS | FAIL | A3: visible code/archive observable labels and missing categorical x-axis label. |
| `figures/partial_partition_chi2_summary.pdf` | PASS | PASS | None. Legend does not obscure markers; labels are readable. |
| `figures/partial_detector_thrust_data_mc_ratio.pdf` | PASS | PASS | None. Ratio plot has no visible panel gap, duplicate label, or `Axis 0` artifact. |
| `figures/partial_corrected_thrust_vs_expected.pdf` | PASS | PASS | None. Ratio plot has no visible panel gap, duplicate label, or `Axis 0` artifact. |
| `figures/partial_corrected_thrust_pulls.pdf` | PASS | PASS | None. Prior pull-plot overlap is fixed; top legend does not overlap plotted thresholds or experiment labels. |

## Scope Notes

- The v2 failing `partial_whitened_residuals_peak` and `partial_whitened_residuals_all_scan` figures are not referenced in `ANALYSIS_NOTE_4b_v3.md`. I did not count them as retained v3 note figures.
- The Phase 4b retained figures referenced by v3 pass the visual checks for readability, experiment labeling, ratio-panel layout, and overlap.

## Finding Counts

- Category A: 3
- Category B: 0
- Category C: 0
