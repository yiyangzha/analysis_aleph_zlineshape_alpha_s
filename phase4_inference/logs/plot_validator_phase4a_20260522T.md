# Plot Validator Phase 4a Log

Session: `phase4a_plot_validation_20260522T`  
Date: 2026-05-22  
Role: Phase 4a plot/PDF figure validator

## Log

- Loaded `agents/plot_validator.md` and followed the two-part validator workflow: mechanical code lint plus visual inspection of rendered figures.
- Read `methodology/appendix-plotting.md`, `methodology/appendix-heuristics.md`, and the prior Phase 3 revalidation artifact `phase3_selection/review/validation/phase3_plot_validation_rereview_20260522T.md`.
- Read the Phase 4a AN markdown and TeX outputs and identified 20 figure references, all pointing to Phase 2 or Phase 3 figures.
- Read the Phase 2 and Phase 3 plotting scripts:
  - `phase2_exploration/src/plot_exploration.py`
  - `phase3_selection/src/plot_hadronic_diagnostics.py`
- Ran `pixi run lint-plots`; it passed with `No plotting violations found in 11 file(s).`
- Ran Pixi Python checks to verify all markdown figure references resolve to existing PDFs and corresponding PNGs; all 20 matched.
- Ran Pixi Python checks on `ANALYSIS_NOTE_4a_v1.tex` and the LaTeX log; found 20 `includegraphics` entries, no missing TeX figure paths, no unresolved-reference warnings, no overfull boxes, and no LaTeX errors.
- Attempted extra PDF tooling checks. `pdfinfo` and `pdftotext` are not installed; Pixi Python lacks `pypdf`, `PyPDF2`, `fitz`, and `pymupdf`; ImageMagick PDF rasterization is blocked by local PDF security policy. Removed the temporary `/tmp/phase4a_pdf_validate` directory after the failed rasterization attempt.
- Opened and visually inspected every referenced PNG at original detail with `view_image`.
- Verified the Phase 3 figures remain consistent with the previous Phase 3 PASS: ALEPH Open Data labels are present, ratio panels have no visible gaps, sparse-bin masking is active, and no stale lowercase `[gev]` or spurious `Axis 0` text is visible.
- Found a repeated Category A issue in Phase 2 exploratory ratio plots referenced by the Phase 4a AN: sparse ratio bins are not masked and force large ratio-panel y-ranges.
- Wrote validation artifact `phase4_inference/4a_expected/review/validation/phase4a_plot_validation_20260522T.md`.

## Outcome

FAIL due to Category A sparse-bin ratio-panel violations in Phase 2 figures referenced by the Phase 4a AN.
