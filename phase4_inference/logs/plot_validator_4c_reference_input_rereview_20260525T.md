# Plot Validator Session Log: Phase 4c Reference-Input Re-Review

Session: `20260525T`

HEAD reviewed: `8cf95f5`

Scope: Fresh Phase 4c plot re-review after commit `8cf95f5`, limited to the corrected reference-input hadronic path.

## Actions

- Read `agents/plot_validator.md` in full.
- Read `methodology/appendix-plotting.md` in full.
- Read `phase4_inference/src/plot_p4c_reference_input_observed.py`.
- Read the initial failed validation at `phase4_inference/4c_observed/review/validation/phase4c_reference_input_plot_validation_20260525T.md`.
- Listed current Phase 4c PNG/PDF figures under `phase4_inference/4c_observed/outputs/figures/`.
- Ran `pixi run lint-plots`; result was PASS with no plotting violations in 57 files.
- Grepped the Phase 4c plotting script for common forbidden patterns and derived-errorbar traps; no blocking patterns were found.
- Visually inspected the three rendered PNG figures:
  - `full_hadronic_yields_by_scan_group.png`
  - `full_vs_partial_hadronic_yield_ratio.png`
  - `reference_input_hadronic_lineshape_fit_full.png`
- Checked PDF siblings with `file`; each is a one-page PDF document and is emitted by the same `save_figure` helper that writes the inspected PNG.
- Attempted ImageMagick PDF rasterization for direct PDF rendering; local security policy blocks PDF decoding, so PDF assessment used file/type checks plus the shared plotting-code production path.
- Checked figure references in `INFERENCE_OBSERVED.md`, `ANALYSIS_NOTE_4c_v1.md`, and `figure_captions.json`.
- Checked SHA-256 hashes for uniqueness across figure files.

## Evidence

- The scaled-partial yield uncertainty now uses `sqrt(partial_count) / fraction / scale`.
- The yield plot now uses an explicit `1.0e6` scale and the y-axis label `Selected hadronic events [10^6]`; no raw `1e6` offset text is visible.
- The ratio plot now computes nonzero propagated uncertainties and passes them through `ax.errorbar`.
- Computed ratio uncertainties: low scan `0.008421`, peak `0.001868`, high scan `0.006866`.
- Visual inspection found readable labels, ALEPH Open Data branding, no titles, no text collisions, no legend-data overlap, and plausible visible error bars.

## Outcome

Wrote `phase4_inference/4c_observed/review/validation/phase4c_reference_input_plot_rereview_20260525T.md`.

Verdict: PASS. No remaining Category A or Category B Phase 4c plot issues were found for the corrected reference-input hadronic path.
