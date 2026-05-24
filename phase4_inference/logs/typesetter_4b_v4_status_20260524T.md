# Phase 4b v4 Status Typesetter Session

Date: 2026-05-24

Role: typesetter for `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v4.md`.

Process limitation: repository instructions require subagents to use `model: "opus"`, but this spawn interface exposes no model override. This limitation is recorded here as requested.

Scope:
- Compile the v4 status-only markdown note to TeX and PDF.
- Preserve physics content, numbers, conclusions, scope, and bibliography.
- Do not add human-gate approval, unblinding, final-result, or Phase 4c authorization language.
- Keep the two referenced figures as standalone figures; no figure compositing was needed for readability.

Inputs checked:
- Markdown input: `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v4.md`.
- Bibliography: `phase4_inference/4b_partial/outputs/references.bib`.
- Preamble from output directory: `../../conventions/preamble.tex`.
- Postprocessor from repository root through pixi: `phase4_inference/conventions/postprocess_tex.py`.
- Referenced figure PDFs existed:
  - `figures/partial_split_fraction_by_file.pdf`
  - `figures/partial_hadronic_yields_by_scan_group.pdf`

Commands and results:
- Initial `pixi run ...` attempt failed because `pixi` was not on PATH in this shell. All required commands were then run with `/sandbox/fake_home/.pixi/bin/pixi`.
- Ran pandoc from `phase4_inference/4b_partial/outputs/`:

  ```bash
  /sandbox/fake_home/.pixi/bin/pixi run pandoc ANALYSIS_NOTE_4b_v4.md -o ANALYSIS_NOTE_4b_v4.tex --standalone --include-in-header=../../conventions/preamble.tex --number-sections --toc --filter pandoc-crossref --citeproc
  ```

  Result: succeeded.

- Ran postprocessor through pixi:

  ```bash
  /sandbox/fake_home/.pixi/bin/pixi run py phase4_inference/conventions/postprocess_tex.py phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v4.tex
  ```

  Result: `postprocess_tex: 7 fixes applied (margins, 4 crossref-prefixes, 9 table-spacings, 9 longtable-conversions, 5 figure-placements, 8 FloatBarriers, 10 needspace)`.

- First Tectonic compile found the known short-table caption placement problem after postprocessing:

  ```text
  You can't use `\hrule' here except with leaders
  ```

  Applied TeX-only layout repair by moving generated table captions and labels outside the `tabular` environments, matching the established Phase 4b v3 repair. Table entries, numbers, labels, and prose content were not changed.

- Recompiled from `phase4_inference/4b_partial/outputs/`:

  ```bash
  /sandbox/fake_home/.pixi/bin/pixi run tectonic --keep-logs ANALYSIS_NOTE_4b_v4.tex
  ```

  Result: succeeded and wrote `ANALYSIS_NOTE_4b_v4.pdf` and `ANALYSIS_NOTE_4b_v4.log`. The TeX log reports `Output written on ANALYSIS_NOTE_4b_v4.xdv (9 pages, 182968 bytes)`.

Verification:
- Formatting checks passed: abstract not numbered; references not numbered; `\subfloat` count = 0; figure environments = 2; composite markers = 0; sections = 8; `\FloatBarrier` count = 8.
- Log checks passed: literal `??` count = 0; `[?]` citation marker count = 0; undefined reference/citation warning lines = 0; overfull hbox warnings = 0.
- Generated TeX includes two figure paths, and both referenced PDFs exist.
- `pixi run p4b-check`: passed.
- `pixi run lint-plots`: passed with no plotting violations in 39 files.
- `git diff --check`: passed before commit.

Tooling notes:
- `pdfinfo`, `pdftotext`, and other PDF rendering utilities were not available on PATH in this shell. Page count is therefore taken from the successful Tectonic log.
- One exploratory figure-aspect command accidentally used bare `python` and failed because bare `python` was unavailable; it did not modify files. The check was not needed because the v4 note retains standalone figures.

No typesetting issue required `TYPESETTING_ISSUES.md`.
