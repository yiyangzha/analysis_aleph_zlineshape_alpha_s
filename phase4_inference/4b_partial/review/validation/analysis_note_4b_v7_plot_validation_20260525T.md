# Phase 4b v7 Plot Validation

Session: `20260525T`
Role: plot validator
Role definition: `/sandbox/work/jfc/src/agents/plot_validator.md`

Repository instructions request `model: "opus"` for review agents. This API does
not expose opus; standards were not softened.

## Scope

Validated requested plotting scripts:

- `phase4_inference/src/plot_p4b_partial.py`
- `phase4_inference/src/plot_p4b_hadronic_lineshape_gate.py`
- `phase4_inference/src/plot_p4b_reference_input_lineshape.py`

Validated v7 note/PDF:

- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v7.md`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v7.tex`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v7.log`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v7.pdf`

The v7 note references exactly three figures:

- `figures/partial_split_fraction_by_file.pdf`
- `figures/partial_hadronic_yields_by_scan_group.pdf`
- `figures/reference_input_hadronic_lineshape_fit.pdf`

I also visually inspected every PNG produced by the three requested plotting
scripts and present in `outputs/figures/`.

## Verdict

**FAIL for plot/rendering validation.**

This is not a revival of the old strict-independent-reproduction blockers. The
reference-input hadronic analysis path is not blocked by the old missing local
denominator/off-peak/lepton inputs. The failures here are local plot/PDF
rendering and lint findings in the v7 package.

## Category A / Red Flags

1. `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v7.log:881`
   reports:
   `Overfull \vbox (224.44981pt too high) has occurred while \output is active`.

   Category: **RED FLAG / A**.

   Check failed: compiled-PDF rendering must not overflow page layout. A
   224 pt vertical overflow is large enough that the compiled note cannot be
   treated as render-clean for the human gate or review panel.

   Suggested fix: reduce the v7 figure/table vertical pressure around the
   reference-input section, force float/page separation if needed, or apply the
   documented figure height cap consistently before recompiling. Re-run the PDF
   build and require no overfull vbox warnings.

## Category B

1. `pixi run lint-plots` exits nonzero:

   - `phase4_inference/src/p4b_reference_input_lineshape.py:188`
   - `phase4_inference/src/p4b_reference_input_lineshape.py:196`

   Both use bare-underscore labels:
   `local_generated_before_candidate_isr_template_fit` and
   `published_reference_corrected_isr_template_fit`.

   Category: **B**.

   Check failed: plot lint forbids publication-facing labels with raw
   identifiers. These labels are not visibly rendered in the inspected PNGs, but
   the repository plot lint task fails, so the v7 package is not lint-clean.

   Suggested fix: replace with human-readable labels, or narrow the lint rule if
   these are guaranteed internal machine keys and not figure labels.

2. `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v7.log:861`
   reports:
   `Overfull \hbox (24.3043pt too wide) in paragraph at lines 374--374`.
   The corresponding TeX line is the table entry `near_peak_side`.

   Category: **B**.

   Check failed: compiled-PDF text should not protrude out of the table cell.

   Suggested fix: display the row label as `near peak side`, shorten the label,
   or use a wider/wrapping first column.

## Category C / Warnings

1. Several legends rely on Matplotlib's automatic placement rather than
   `mpl_magic(ax)` or an explicitly chosen empty `loc=`:

   - `plot_p4b_partial.py:83`
   - `plot_p4b_partial.py:101`
   - `plot_p4b_partial.py:153`
   - `plot_p4b_partial.py:197`
   - `plot_p4b_partial.py:278`
   - `plot_p4b_partial.py:317`
   - `plot_p4b_hadronic_lineshape_gate.py:68`
   - `plot_p4b_hadronic_lineshape_gate.py:95`
   - `plot_p4b_hadronic_lineshape_gate.py:112`
   - `plot_p4b_reference_input_lineshape.py:73`

   Category: **C**.

   The inspected PNGs do not show legend-data overlap, so I am not escalating
   this to A/B. Suggested fix: use `mpl_magic(ax)` where appropriate or set
   explicit `loc=` values backed by visual inspection.

2. `partial_lineshape_readiness.png` is not referenced by v7, but if it is ever
   reintroduced its y-axis top tick label is crowded against the ALEPH label and
   the long x-axis labels make the layout fragile. Keep it out of the v7
   reference-input note or redesign it before reuse.

## Code Linter Checklist

- `mh.style.use("CMS")`: PASS in all requested plotting scripts.
- Figure size `figsize=(10, 10)`: PASS in all requested plotting scripts.
- No `ax.set_title()`: PASS.
- Axis labels present with units where applicable: PASS.
- No numeric hardcoded font sizes: PASS.
- PDF and PNG saved with `bbox_inches="tight"`, `dpi=200`,
  `transparent=True`: PASS.
- `plt.close(fig)` after save: PASS.
- Experiment label present: PASS in all generated figures.
- Open-data label uses `data=True, llabel="Open Data"`: PASS.
- No `data=False` plus `llabel`: PASS.
- Ratio plots use `sharex=True` and `fig.subplots_adjust(hspace=0)`: PASS.
- Ratio plots place experiment label on main panel only: PASS.
- Colorbars use `mh.utils.make_square_add_cbar` and `fig.colorbar(..., cax=...)`:
  PASS.
- No `.view()[:]` derived-quantity error-bar trap in requested plotting scripts:
  PASS.
- Figure references in v7 markdown exist as PDF and PNG: PASS.
- Duplicate figure filenames with conflicting content: PASS within the inspected
  output set.

## Visual Inspection By Figure

### Figures Referenced By v7

- `partial_split_fraction_by_file.png`: PASS. Text is readable; ALEPH/Open Data
  label is present; axis labels are publication quality; no title; no visible
  legend-data overlap; error bars are reasonable for binomial split fractions.
- `partial_hadronic_yields_by_scan_group.png`: PASS. Text is readable; label is
  present; the log axis is appropriate for the yield range; no visible overlap
  or clipping.
- `reference_input_hadronic_lineshape_fit.png`: PASS. Text is readable; label is
  present; legend is in an empty region; fit curve and points are visible; axis
  units are present.

### Additional Figures Produced By Requested Scripts

- `partial_detector_thrust_data_mc_ratio.png`: PASS. Ratio panel uses shared
  x-axis with no visible gap; experiment label is main-panel only; no `Axis 0`
  artifact visible.
- `partial_corrected_thrust_vs_expected.png`: PASS. Ratio panel layout is clean;
  error bars are plausible; no visible label collision.
- `partial_corrected_thrust_pulls.png`: PASS. Pull thresholds and points are
  readable; legend/top label do not overlap data.
- `partial_all_scan_detector_thrust_data_mc_ratio.png`: PASS. Ratio layout and
  labels are readable; no lower-panel experiment-label artifact.
- `partial_all_scan_corrected_thrust_vs_expected.png`: PASS. Ratio layout is
  clean and readable.
- `partial_all_scan_corrected_thrust_pulls.png`: PASS. Text and thresholds are
  readable; no visible data clipping.
- `partial_covariance_correlation.png`: PASS. Colorbar is readable; matrix cells
  are visible; labels are publication quality.
- `partial_partition_chi2_summary.png`: PASS. Long partition tick labels are
  readable in the rendered PNG; no visible legend overlap.
- `partial_whitened_residuals_peak.png`: PASS. Threshold lines and residuals are
  readable; no clipping.
- `partial_whitened_residuals_all_scan.png`: PASS. Threshold lines and residuals
  are readable; no clipping.
- `partial_lineshape_readiness.png`: PASS for current visual content, with the
  Category C reuse warning above.
- `candidate_hadronic_cross_sections.png`: PASS. Marker series and legend are
  readable; no visible overlap.
- `candidate_hadronic_scan_group_cross_sections.png`: PASS. Points and legend
  are readable; axis units are present.
- `candidate_hadronic_fit_residuals.png`: PASS. Residual/pull display is
  visually readable; no clipping.
- `candidate_hadronic_covariance_correlation.png`: PASS. Colorbar and scan-group
  labels are readable; matrix is not distorted.

## Required Recheck

After fixes, re-run:

```bash
pixi run lint-plots
```

Then recompile `ANALYSIS_NOTE_4b_v7.pdf` or produce a v8 PDF and verify the
LaTeX log has no overfull vbox and no material overfull hbox warnings.
