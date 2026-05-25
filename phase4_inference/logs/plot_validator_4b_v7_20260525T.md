# Plot Validator Log: Phase 4b v7

Session: `20260525T`
Role definition read: `/sandbox/work/jfc/src/agents/plot_validator.md`

Repository instructions require `model: "opus"` for subagents. This API does
not expose opus; I recorded the limitation and applied the role standards
without relaxing them.

## Actions

1. Checked repository status: clean at start of validation.
2. Read the plot-validator role definition and `methodology/appendix-plotting.md`.
3. Read the requested plotting scripts:
   - `phase4_inference/src/plot_p4b_partial.py`
   - `phase4_inference/src/plot_p4b_hadronic_lineshape_gate.py`
   - `phase4_inference/src/plot_p4b_reference_input_lineshape.py`
4. Extracted v7 note figure references. The v7 note references exactly:
   - `partial_split_fraction_by_file`
   - `partial_hadronic_yields_by_scan_group`
   - `reference_input_hadronic_lineshape_fit`
5. Confirmed the corresponding PDF/PNG assets exist.
6. Inspected 18 PNGs produced by the requested plotting scripts using a contact
   sheet and individual high-resolution views for the three v7 figures.
7. Checked the compiled v7 TeX/log/PDF artifacts. The PDF file exists, but
   `pdfinfo`/`pdftoppm`/`mutool`/`gs` were not available in the shell, so page
   rendering was assessed through the PNG assets and LaTeX log diagnostics.
8. Ran `pixi run lint-plots`; it failed with two bare-underscore label findings
   in `phase4_inference/src/p4b_reference_input_lineshape.py`.

## Findings Summary

- Category A: `ANALYSIS_NOTE_4b_v7.log` contains a 224.44981 pt overfull vbox.
- Category B: `pixi run lint-plots` fails on two bare-underscore labels in
  `p4b_reference_input_lineshape.py`.
- Category B: `ANALYSIS_NOTE_4b_v7.log` contains a 24.3043 pt overfull hbox for
  the `near_peak_side` table entry.
- Category C: Several legend calls should be made more explicit with
  `mpl_magic(ax)` or fixed `loc=` values, although the inspected rendered PNGs
  do not show legend-data overlap.

Full report:
`phase4_inference/4b_partial/review/validation/analysis_note_4b_v7_plot_validation_20260525T.md`

No commit was made.
