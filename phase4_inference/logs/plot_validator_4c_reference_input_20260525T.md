# Plot Validator Session Log: Phase 4c Reference-Input

Session: `20260525T`

- Read `agents/plot_validator.md` in full and used it as the validation template.
- Read `methodology/appendix-plotting.md` in full for plotting standards.
- Read `phase4_inference/src/plot_p4c_reference_input_observed.py` in full.
- Enumerated Phase 4c figure outputs:
  - `full_hadronic_yields_by_scan_group.pdf`
  - `full_hadronic_yields_by_scan_group.png`
  - `full_vs_partial_hadronic_yield_ratio.pdf`
  - `full_vs_partial_hadronic_yield_ratio.png`
  - `reference_input_hadronic_lineshape_fit_full.pdf`
  - `reference_input_hadronic_lineshape_fit_full.png`
- Ran `pixi run lint-plots`: PASS, no plotting violations found in 57 files.
- Checked PNG dimensions with `file`/`identify` and visually inspected all rendered PNG files.
- Checked PDF siblings with `file`; ImageMagick PDF inspection is blocked by local security policy, so visual inspection used the PNG siblings written by the same plotting function.
- Checked artifact/note figure references with recursive grep; all referenced Phase 4c figure PDFs exist.
- Checked SHA-256 hashes; no duplicate file-content collision was found.
- Wrote validation report to `phase4_inference/4c_observed/review/validation/phase4c_reference_input_plot_validation_20260525T.md`.

Outcome: NOT PASS because two yield-accounting plots have local error-bar issues, and the full-yields plot shows raw Matplotlib `1e6` y-axis offset notation.
