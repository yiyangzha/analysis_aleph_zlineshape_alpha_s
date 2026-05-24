# Phase 4b v5 Hadronic Gate Typesetter Session

Date: 2026-05-24

Role: typesetter for `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v5.md`.

Process limitation: repository instructions require subagents to use
`model: "opus"`, but this spawn interface exposes no model override. This
limitation is recorded here as requested.

Scope:
- Compile the v5 status/diagnostic markdown note to TeX and PDF.
- Preserve physics content, numbers, conclusions, scope, and bibliography.
- Do not add human-gate approval, full-unblinding, final-result, or Phase 4c
  authorization language.
- Keep figure compositing optional; this status/diagnostic note should prefer
  readable standalone figures unless a composite is clearly beneficial.

Inputs checked:
- Governing prompt template: `/sandbox/work/jfc/src/agents/typesetter.md`.
- Phase instructions: `phase4_inference/CLAUDE.md`.
- Markdown input: `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v5.md`.
- Bibliography: `phase4_inference/4b_partial/outputs/references.bib`.
- Preamble/postprocessor: `phase4_inference/conventions/preamble.tex` and
  `phase4_inference/conventions/postprocess_tex.py` as reachable from the
  output directory via `../../conventions/`.

Commands and results:
- Initial bare `pixi` attempt from the output directory failed because `pixi`
  was not consistently on PATH in this shell. Subsequent commands used the
  project pixi binary at `/sandbox/fake_home/.pixi/bin/pixi`.
- Ran pandoc from `phase4_inference/4b_partial/outputs/`:

  ```bash
  /sandbox/fake_home/.pixi/bin/pixi run pandoc ANALYSIS_NOTE_4b_v5.md -o ANALYSIS_NOTE_4b_v5.tex --standalone --include-in-header=../../conventions/preamble.tex --number-sections --toc --filter pandoc-crossref --citeproc
  ```

  Result: succeeded.

- Ran postprocessor through pixi:

  ```bash
  /sandbox/fake_home/.pixi/bin/pixi run py phase4_inference/conventions/postprocess_tex.py phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v5.tex
  ```

  Result: `postprocess_tex: 8 fixes applied (margins, 3 crossref-prefixes,
  9 table-spacings, 7 longtable-conversions, 11 figure-placements,
  8 FloatBarriers, 10 needspace, 1 dup-headers)`.

- First Tectonic compile found the known short-table caption placement problem
  after postprocessing:

  ```text
  You can't use `\hrule' here except with leaders
  ```

  Applied TeX-only layout repair by moving generated table captions and labels
  outside the `tabular` environments. Table entries, numbers, labels, and prose
  content were not changed.

- Recompiled from `phase4_inference/4b_partial/outputs/`:

  ```bash
  /sandbox/fake_home/.pixi/bin/pixi run tectonic --keep-logs ANALYSIS_NOTE_4b_v5.tex
  ```

  Result: succeeded and wrote `ANALYSIS_NOTE_4b_v5.pdf` and
  `ANALYSIS_NOTE_4b_v5.log`. The first successful compile reported three
  overfull hboxes in the generated-before scan-aggregate table; these were
  resolved with TeX-only spacing/font tightening for that wide diagnostic
  table, without changing content. The final log reports
  `Output written on ANALYSIS_NOTE_4b_v5.xdv (10 pages, 198972 bytes)`.

Verification:
- Formatting checks passed: abstract not numbered; references not numbered;
  `\subfloat` count = 0; figure environments = 5; composite markers = 0;
  sections = 8; `\FloatBarrier` count = 8.
- Log checks passed: literal `??` count = 0; `[?]` citation marker count = 0;
  undefined reference/citation warning lines = 0; overfull hbox warnings = 0.
- Generated TeX includes five standalone figure paths, and all five referenced
  PDFs exist.
- `pixi run p4b-check`: passed.
- `pixi run lint-plots`: passed with no plotting violations in 41 files.
- `git diff --check`: passed before commit.

Tooling notes:
- `pdfinfo`, `pdftotext`, `mutool`, `qpdf`, and `exiftool` were not available
  on PATH in this shell. Page count is therefore taken from the successful
  Tectonic log.
- No figure compositing was applied. For this status/diagnostic note, the
  standalone figure layout is clearer and avoids shrinking dense diagnostic
  figures.

No typesetting issue required `TYPESETTING_ISSUES.md`.
