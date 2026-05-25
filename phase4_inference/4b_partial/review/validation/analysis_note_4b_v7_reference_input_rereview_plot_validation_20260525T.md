# Phase 4b v7 Reference-Input Plot/PDF Validation Rereview

Session: `20260525T`
Role: plot validator
Role definition used: `agents/plot_validator.md`
Artifact under review: `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v7.{md,tex,pdf,log}`

## Verdict

**PASS for focused plot/PDF validation.**

No Category A or B plot/PDF rendering findings remain in the current v7 package.
The prior bare-underscore plot-label, `near_peak_side` overfull hbox, and large
overfull vbox failures are resolved in the checked artifacts.

## Checks Performed

- Read `agents/plot_validator.md` and `methodology/appendix-plotting.md`.
- Ran `pixi run lint-plots`.
- Scanned `ANALYSIS_NOTE_4b_v7.log` for Overfull boxes, undefined references,
  and citation warnings.
- Extracted the v7 figure references from `ANALYSIS_NOTE_4b_v7.md`.
- Visually inspected the rendered PNG counterparts for all figures referenced
  by v7:
  - `partial_split_fraction_by_file.png`
  - `partial_hadronic_yields_by_scan_group.png`
  - `reference_input_hadronic_lineshape_fit.png`
- Checked the plotting scripts relevant to the v7 referenced figures:
  - `phase4_inference/src/plot_p4b_partial.py`
  - `phase4_inference/src/plot_p4b_reference_input_lineshape.py`

## Programmatic Results

- `pixi run lint-plots`: **PASS**. Output reports no plotting violations in 53
  files.
- `ANALYSIS_NOTE_4b_v7.log`: **PASS** for requested checks. No `Overfull`
  entries, undefined-reference warnings, or citation warnings are present.
- The only TeX box diagnostics found are Underfull hboxes at log lines 848, 860,
  and 865. These are not the prior Overfull failures and are not blocking for
  plot/PDF validation.
- v7 references exactly three figures, and each has both PDF and PNG output.

## Prior Failure Rereview

- Bare-underscore labels: **resolved for plot validation**. The plot lint task is
  clean, and the inspected figure labels/tick labels/legends do not show raw
  code identifiers. Remaining machine-readable identifiers in body text are
  escaped/monospace note content, not visible plot labels.
- `near_peak_side` overfull hbox: **resolved**. The v7 TeX table row now renders
  as `near peak side`, and the current log has no Overfull hbox warning.
- Large overfull vbox: **resolved**. The current v7 log contains no Overfull
  vbox warning.
- Reference-input overlap/cross-check semantics: **resolved**. The
  reference-input plot includes the published-reference fit input as filled blue
  points and the local generated-before candidate as open orange squares labeled
  `Local generated-before cross-check`. The local candidate is visible as a
  separate cross-check series rather than hidden by construction.

## Visual Inspection By Figure

- `partial_split_fraction_by_file.png`: **PASS**. Text is readable at rendered
  PNG size, the ALEPH Open Data label is present, x-axis file labels are
  publication quality, the legend does not overlap plotted points, and the
  binomial split-fraction error bars look plausible.
- `partial_hadronic_yields_by_scan_group.png`: **PASS**. The log-scale yield
  display is readable, scan-group labels use spaces rather than raw underscores,
  the legend is clear, and no plotted points or error bars are clipped or hidden.
- `reference_input_hadronic_lineshape_fit.png`: **PASS**. Axis units are present,
  the ALEPH Open Data label is present, the ISR-convolved fit curve is visible,
  the legend is in an empty lower-right region, and the local generated-before
  candidate is explicitly drawn and labeled as a cross-check.

## Residual Notes

- `identify` cannot render PDFs in this shell because ImageMagick PDF handling
  is blocked by the local security policy. The PDF file exists, and PDF health
  was assessed through the LaTeX log plus direct inspection of the rendered PNG
  assets referenced by v7.
- No fix iteration or re-review is required for the focused plot/PDF scope.
