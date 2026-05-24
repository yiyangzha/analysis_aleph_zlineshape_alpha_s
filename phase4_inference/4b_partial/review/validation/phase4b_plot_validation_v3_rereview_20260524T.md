# Phase 4b v3 Plot Validation Rereview

Validator: Phase 4b v3 plot validator rereviewer  
Session: `phase4b_plot_validation_v3_rereview_20260524T`  
Date: 2026-05-24T07:43:49Z  
Target: `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v3.md`  
Fix under rereview: `47d9f49 fix(phase3): polish regression figure labels`

## Process Note

The analysis process requires subagents to use `model: "opus"`, but this
spawn interface exposes no model override. I therefore proceeded under the
inherited model and record that tooling limitation here.

The requested dedicated Read tool is also not exposed in this session. I read
the required files with complete-file, non-mutating local reads while avoiding
`cat`, `sed`, `head`, and `tail`.

This rereview applies the plot-validator two-part protocol: programmatic
plotting-code checks plus visual inspection of every rendered PNG referenced
by the Phase 4b v3 note. I did not edit analysis artifacts.

## Verdict

**PASS for plot validation rereview.**

The three prior Category A label-quality findings are resolved. The formerly
failing Phase 3 regression figures now use publication-quality categorical
x-axis labels, include categorical x-axis titles, and no longer expose the
prior visible code/archive tokens in the plotted labels. I found no new
Category A or Category B plot issues in the Phase 4b v3 figure package.

This is a plot-validation pass only. The v3 package remains a blocked/downscope
package; this verdict does not approve the Phase 4b human gate and does not
authorize Phase 4c.

## Inputs Read

- `AGENTS.md`
- `phase4_inference/CLAUDE.md`
- `/sandbox/work/jfc/src/agents/plot_validator.md`
- `/sandbox/work/jfc/src/methodology/appendix-plotting.md`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v3.md`
- `phase4_inference/4b_partial/review/validation/phase4b_plot_validation_v3_20260524T.md`
- `phase4_inference/logs/fixer_phase4b_v3_plot_labels_20260524T073224Z.md`
- `phase3_selection/src/plot_phase3_regression_from_4a.py`
- `phase4_inference/src/plot_p4b_partial.py`

## Referenced Figure Inventory

I extracted 12 PDF figure references from `ANALYSIS_NOTE_4b_v3.md`. Every
referenced PDF exists and every referenced PDF has a same-stem PNG partner.
No duplicate PNG content was found by SHA-256 digest prefix among referenced
figures.

| Figure reference in v3 | PDF | PNG | Visual status |
| --- | --- | --- | --- |
| `figures/partial_split_fraction_by_file.pdf` | PASS | PASS | PASS |
| `figures/partial_hadronic_yields_by_scan_group.pdf` | PASS | PASS | PASS |
| `figures/partial_lineshape_readiness.pdf` | PASS | PASS | PASS |
| `../../../phase3_selection/outputs/figures/phase3_regression_nominal_tau_ratio.pdf` | PASS | PASS | PASS |
| `../../../phase3_selection/outputs/figures/phase3_regression_selection_tail_ratios.pdf` | PASS | PASS | PASS |
| `../../../phase3_selection/outputs/figures/phase3_regression_branch_tail_ratios.pdf` | PASS | PASS | PASS |
| `../../../phase3_selection/outputs/figures/phase3_regression_composition_tail_ratios.pdf` | PASS | PASS | PASS |
| `../../../phase3_selection/outputs/figures/phase3_regression_variable_quality.pdf` | PASS | PASS | PASS |
| `figures/partial_partition_chi2_summary.pdf` | PASS | PASS | PASS |
| `figures/partial_detector_thrust_data_mc_ratio.pdf` | PASS | PASS | PASS |
| `figures/partial_corrected_thrust_vs_expected.pdf` | PASS | PASS | PASS |
| `figures/partial_corrected_thrust_pulls.pdf` | PASS | PASS | PASS |

## Former Category A Findings

### A1. `phase3_regression_selection_tail_ratios`

Status: **RESOLVED**.

The rendered plot now uses `Stored archive selection`, `Excluding
neutral-multiplicity requirement`, `Including neutral-multiplicity
requirement`, `Explicit loose selection`, and `Explicit tight selection` as
visible x-axis labels. The x-axis title `Selection definition` is present. The
previous visible token `NeuNch` is gone from the plotted labels.

### A2. `phase3_regression_branch_tail_ratios`

Status: **RESOLVED**.

The rendered plot now uses `Nominal thrust`, `Corrected thrust`,
`Inverse-corrected thrust`, `Thrust with missing momentum`, `Charged
component`, `Neutral component`, and `Charged multiplicity threshold` as
visible x-axis labels. The x-axis title `Reconstructed thrust branch` is
present. The previous visible tokens `ThrustCorr`, `ThrustCorrInv`,
`WithMissP`, and `nCh > 0.4T` are gone from the plotted labels.

### A3. `phase3_regression_variable_quality`

Status: **RESOLVED**.

The rendered plot now uses publication-quality diagnostic-observable labels
such as `Nominal thrust`, `Corrected thrust`, `Inverse-corrected thrust`,
`Thrust with missing momentum`, `Charged multiplicity`, and `Visible
momentum`. The x-axis title `Diagnostic observable` is present. The previous
visible tokens `ThrustCorr`, `ThrustCorrInv`, `ThrustMissP`, and
`nCh > 0.4T` are gone from the plotted labels.

## Programmatic Checks

Required command checks:

| Command | Result |
| --- | --- |
| `pixi run lint-plots` | PASS: `No plotting violations found in 27 file(s).` |
| `pixi run p3-regression-check-from-4a` | PASS: Phase 3 regression checks passed. |
| `pixi run p4b-check` | PASS: Phase 4b partial artifact checks passed. |
| `git diff --check` | PASS: no whitespace errors reported. |

Additional script inspection:

- `phase3_selection/src/plot_phase3_regression_from_4a.py`
  - CMS style is applied in `main()` at line 331.
  - The save helper writes both PDF and PNG with `bbox_inches="tight"`,
    `dpi=200`, and `transparent=True`, then closes the figure at lines 71-73.
  - The affected plots use `figsize=(10, 10)` at lines 161, 207, and 317.
  - The affected categorical axes are labeled at lines 190, 239, and 321.
  - The affected tick-label mappings at lines 26-40 and 293-307 now use
    publication-quality visible labels.
  - The tail-ratio figures use explicit `yerr` through `ax.errorbar`.
  - No `set_title`, forbidden colorbar pattern, `tight_layout`,
    `constrained_layout`, `data=False`, raw `ax.text`, raw `ax.annotate`,
    numeric `fontsize=`, or `.view()[:]` plus `histtype="errorbar"` trap was
    found.
- `phase4_inference/src/plot_p4b_partial.py`
  - CMS style is applied at line 22.
  - The save helper writes both PDF and PNG with `bbox_inches="tight"`,
    `dpi=200`, and `transparent=True`, then closes the figure at lines 42-44.
  - Ratio plots use `sharex=True` and `fig.subplots_adjust(hspace=0)` at
    lines 132-136 and 176-180.
  - The covariance colorbar uses `mh.utils.make_square_add_cbar(ax)` and
    `fig.colorbar(mesh, cax=cax)` at lines 227-228.
  - No `set_title`, forbidden colorbar pattern, `tight_layout`,
    `constrained_layout`, `data=False`, raw `ax.text`, raw `ax.annotate`,
    numeric `fontsize=`, or `.view()[:]` plus `histtype="errorbar"` trap was
    found.

## Visual Inspection

All 12 referenced PNGs were visually inspected. Text is readable, experiment
labels are present, ratio plots have no visible panel gap or duplicate
experiment label, legends do not obscure the data, and no raw code/archive
tokens are visible in plotted labels. The three formerly failing Phase 3
figures specifically show the corrected categorical labels described above.

## Finding Counts

- Category A: 0
- Category B: 0
- Category C: 0
