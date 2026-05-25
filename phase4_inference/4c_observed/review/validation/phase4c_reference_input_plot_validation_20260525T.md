# Phase 4c Reference-Input Plot Validation

Session: `20260525T`

Scope: Phase 4c figures for the corrected reference-input hadronic path only. This review does not assess the retired row-level period/luminosity mapping and does not evaluate strict independent ALEPH reproduction.

Inputs read:

- `agents/plot_validator.md`
- `methodology/appendix-plotting.md`
- `phase4_inference/src/plot_p4c_reference_input_observed.py`
- All files in `phase4_inference/4c_observed/outputs/figures/`

Checks run:

- `pixi run lint-plots`: PASS, no plotting violations found in 57 files.
- Rendered PNGs were visually inspected.
- PDF siblings were checked as present PDF documents produced by the same `save_figure` calls as the inspected PNGs.
- Figure references in `INFERENCE_OBSERVED.md` and `ANALYSIS_NOTE_4c_v1.md` resolve to existing files.
- SHA-256 hashes are unique across the figure files; no duplicate figure filenames with different content were found.

## Verdict

NOT PASS. The Phase 4c figure set has local plot issues that should be fixed before plot-validation PASS. These are not blockers to the corrected reference-input contract, but they are Phase 4c plot-quality findings.

## Code Linter Findings

- `phase4_inference/src/plot_p4c_reference_input_observed.py:71`
  - Check failed: derived/count-scaled uncertainty propagation.
  - Category: VIOLATION (A).
  - Evidence: the 10 percent selected count is scaled by the split fraction, but the plotted uncertainty is computed as `sqrt(partial_scaled) / 0.1`. For a scaled Poisson count `n/f`, the uncertainty should be `sqrt(n) / f` using the original partial count and the actual `partial_fraction`.
  - Suggested fix: compute `partial_count = ...`, `fraction = ...`, `partial_scaled = partial_count / fraction`, and `partial_scaled_yerr = sqrt(partial_count) / fraction`.

- `phase4_inference/src/plot_p4c_reference_input_observed.py:100`
  - Check failed: derived-quantity error bars are explicitly zero.
  - Category: VIOLATION (A).
  - Evidence: the full/scaled-partial ratio is a derived quantity from event counts, but the plot uses `yerr=np.zeros_like(ratio)`, making the data-point uncertainty invisible.
  - Suggested fix: propagate the count uncertainties for `R = full / (partial/fraction)` and pass that nonzero `yerr`; if the intent is a purely deterministic bookkeeping marker, use `ax.scatter` and describe it as such rather than an error-bar data point.

## Figure-by-Figure Validation

- `full_hadronic_yields_by_scan_group.png`: VIOLATIONS.
  - Inherits the scaled-partial uncertainty propagation issue from `plot_p4c_reference_input_observed.py:71` (VIOLATION A).
  - Visual check: raw Matplotlib axis offset text `1e6` is visible on the y axis, which violates the appendix rule to suppress offset notation (WARNING B).
  - Suggested fix: after correcting the partial uncertainty, either plot selected yields in millions with a y-axis label such as `Selected hadronic events [10^6]` or use a plain/custom formatter that removes the raw `1e6` offset.

- `full_hadronic_yields_by_scan_group.pdf`: VIOLATIONS.
  - Same plotted content as the PNG sibling and therefore inherits the `plot_p4c_reference_input_observed.py:71` uncertainty issue and the y-axis `1e6` offset notation finding.

- `full_vs_partial_hadronic_yield_ratio.png`: VIOLATIONS.
  - Inherits the zero uncertainty issue from `plot_p4c_reference_input_observed.py:100` (VIOLATION A).
  - Visual check: experiment label, axis labels, tick labels, and legend are readable; no legend-data overlap or text collision observed.
  - Suggested fix: show propagated ratio uncertainties or switch to non-errorbar markers with explicit note text/caption language that no uncertainty bars are intended.

- `full_vs_partial_hadronic_yield_ratio.pdf`: VIOLATIONS.
  - Same plotted content as the PNG sibling and therefore inherits the zero-uncertainty ratio finding.

- `reference_input_hadronic_lineshape_fit_full.png`: PASS.
  - Visual check: readable labels and legend, ALEPH Open Data label present, units shown on both axes, no title, no text collision, no visible legend-data overlap, and error bars are present and plausible for the plotted cross-section points.

- `reference_input_hadronic_lineshape_fit_full.pdf`: PASS.
  - Same plotted content as the PNG sibling; PDF file is present and recognized as a PDF document.

## Evidence Summary

Mechanical plotting checks are mostly satisfied: CMS style is applied, each figure uses `figsize=(10, 10)`, no `set_title`/raw colorbar/tight-layout patterns were found, each figure is saved as PDF and PNG with `bbox_inches="tight"`, and `plt.close(fig)` is called. The remaining blockers are local error-bar/formatting issues in the Phase 4c yield-accounting plots.
