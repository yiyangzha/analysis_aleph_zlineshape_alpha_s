# Phase 3 Plot Validation: Regression From Phase 4a

Validator: Phase 3 regression plot validator  
Artifact: `phase3_selection/outputs/SELECTION_PHASE3_REGRESSION_FROM_4A.md`  
Plot script: `phase3_selection/src/plot_phase3_regression_from_4a.py`  
Session: `phase3_plot_validation_regression_from_4a_20260524T`

## Process Notes

- Compatibility limitation: the analysis process requires subagents to run with `model: "opus"`, but this interface exposes no model override. This review used the inherited model.
- No analysis artifacts, source scripts, or figures were edited. This review wrote only the requested validation review and log files.
- `rg` and a dedicated full-file Read tool were not available in this environment, so complete-file shell reads and direct image inspection were used for the required inputs.

## Inputs Checked

- `/sandbox/work/jfc/src/agents/plot_validator.md`
- `/sandbox/work/jfc/src/methodology/appendix-plotting.md`
- `phase3_selection/src/plot_phase3_regression_from_4a.py`
- `phase3_selection/outputs/SELECTION_PHASE3_REGRESSION_FROM_4A.md`
- five requested PNGs under `phase3_selection/outputs/figures/`

## Lint And Inventory

- `pixi run lint-plots`: PASS.
  - Output: `No plotting violations found in 27 file(s).`
- Artifact references: PASS.
  - The artifact references the five requested regression figures as PDFs.
- PDF/PNG pairs: PASS.
  - All five requested figures have both `.pdf` and `.png` files in `phase3_selection/outputs/figures/`.

## Script Checks

Mechanical checks passed for CMS style, `figsize=(10, 10)`, PDF+PNG saving with `bbox_inches="tight"`, `dpi=200`, `transparent=True`, `plt.close(fig)`, and ALEPH Open Data experiment labels. No `set_title`, numeric `fontsize=`, `tight_layout`, `constrained_layout`, forbidden colorbar pattern, `data=False`, or manual histogram `.view()` errorbar trap was found.

Manual script review found Category A issues missed by `lint-plots`:

1. `phase3_selection/src/plot_phase3_regression_from_4a.py:126` and `:134`
   - Check failed: derived Data/MC tail ratios are plotted with `ax.errorbar(...)` but no `yerr=`.
   - Category: VIOLATION (A).
   - Affected figure: `phase3_regression_selection_tail_ratios.png`.
   - Suggested fix: propagate tail-bin ratio uncertainties from the binned ratio uncertainties or from the underlying data/MC counts, and pass them explicitly via `yerr=`.

2. `phase3_selection/src/plot_phase3_regression_from_4a.py:164` and `:172`
   - Check failed: derived Data/MC tail ratios are plotted with `ax.errorbar(...)` but no `yerr=`.
   - Category: VIOLATION (A).
   - Affected figure: `phase3_regression_branch_tail_ratios.png`.
   - Suggested fix: compute branch-specific tail-ratio uncertainties and pass them explicitly via `yerr=`.

3. `phase3_selection/src/plot_phase3_regression_from_4a.py:205`
   - Check failed: derived Data/MC tail ratios are plotted with `ax.errorbar(...)` but no `yerr=`.
   - Category: VIOLATION (A).
   - Affected figure: `phase3_regression_composition_tail_ratios.png`.
   - Suggested fix: compute file-year/scan-group tail-ratio uncertainties and pass them explicitly via `yerr=`.

4. `phase3_selection/src/plot_phase3_regression_from_4a.py:198`
   - Check failed: visible x tick labels contain raw code identifiers with underscores, such as `high_scan`, `low_scan`, and `near_peak_side`.
   - Category: VIOLATION (A).
   - Affected figure: `phase3_regression_composition_tail_ratios.png`.
   - Suggested fix: map scan-group identifiers to publication-quality labels such as `high scan`, `low scan`, and `near-peak side`.

Warning:

- `phase3_selection/src/plot_phase3_regression_from_4a.py:111-112`, `:148-149`, `:187-188`, and `:212-213` call `mh.mpl_magic(...)` before resetting `ylim`. The current rendered plots do not show legend overlap, so this is not a blocking finding, but future data changes could undo legend padding. Prefer setting explicit y limits before `mh.mpl_magic(...)` or rechecking legend clearance after final limits.

## Rendered PNG Verdicts

- `phase3_regression_nominal_tau_ratio.png` - PASS. Experiment label, axes, legend, ratio points, and explicit uncertainty bars are readable; no overlap, clipping, missing PDF/PNG pair, or misleading layout observed.
- `phase3_regression_selection_tail_ratios.png` - VIOLATION (A). The figure shows derived Data/MC tail ratios without uncertainty bars. Visual readability, experiment label, and legend placement otherwise pass.
- `phase3_regression_branch_tail_ratios.png` - VIOLATION (A). The figure shows derived Data/MC tail ratios without uncertainty bars. Visual readability, experiment label, and external legend placement otherwise pass.
- `phase3_regression_composition_tail_ratios.png` - VIOLATION (A). The figure shows derived Data/MC tail ratios without uncertainty bars and the x tick labels expose raw scan-group identifiers with underscores. Visual readability and experiment label otherwise pass.
- `phase3_regression_variable_quality.png` - PASS. Experiment label, alarm-line legend, axes, and variable labels are readable; no overlap or misleading layout observed. The plotted quantity is a chi2/ndf diagnostic, so ratio-style error bars are not required.

## Verdict

FAIL. Category A plot issues remain in three of the five regression PNGs. The figures should be regenerated after adding explicit tail-ratio uncertainties and replacing raw composition scan-group tick labels, then revalidated.
