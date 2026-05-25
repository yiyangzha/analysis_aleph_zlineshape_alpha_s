# Critical Reviewer Log: Phase 4b v7

Session: `analysis_note_4b_v7_critical_review_20260525T`

Role definition read:

- `/sandbox/work/jfc/src/agents/critical_reviewer.md`

Model limitation:

- Repository instructions require `model: "opus"` for analysis subagents.
  This API does not expose opus. I recorded the limitation and applied the
  normal critical-review standard.

Work performed:

1. Checked repository status with `git status --short`; no pre-existing dirty
   output was shown.
2. Read the critical-review role definition and reviewed the v7 source
   artifacts:
   - `ANALYSIS_NOTE_4b_v7.md`
   - `INFERENCE_PARTIAL.md`
   - `REFERENCE_INPUT_HADRONIC_LINESHAPE_4B.md`
   - `reference_input_hadronic_lineshape_fit.json`
   - `p4b_reference_input_lineshape.py`
   - `reference_input_contract_20260525Trefinput.md`
3. Checked the generated PDF presence and build products:
   - `ANALYSIS_NOTE_4b_v7.pdf` exists and is a PDF 1.5 file.
   - `ANALYSIS_NOTE_4b_v7.log` reports output written, plus overfull hbox/vbox
     warnings.
   - The environment lacks `pdftotext`, `pdfinfo`, `mutool`, and Python PDF
     readers, so PDF text extraction was not available. I reviewed the
     generated TeX/log and key rendered PNG figures.
4. Reviewed the active reference-input script and found the nominal fit uses
   `vectors["table21_reference_nb"]` as `y`, with correction factors computed
   as `table21_reference_nb / sigma_nb`.
5. Checked numerical consistency:
   - v7 fit numbers match JSON after rounding.
   - 10 percent split numbers match `partial_split_manifest.json` and
     `partial_hadronic_yields.json`.
6. Checked active tasks:
   - v6 standalone tasks remain in `pixi.toml`.
   - `pixi run p4b` does not call the v6 scripts.
7. Ran checks:
   - `pixi run p4b-check` passed.
   - `pixi run lint-plots` failed on two bare-underscore label findings in
     `p4b_reference_input_lineshape.py`.
8. Opened and visually inspected key PNG renderings:
   - `reference_input_hadronic_lineshape_fit.png`
   - `partial_split_fraction_by_file.png`
   - `partial_hadronic_yields_by_scan_group.png`

Review output:

- `phase4_inference/4b_partial/review/critical/analysis_note_4b_v7_critical_review_20260525T.md`

Final verdict:

- FAIL for Phase 4b v7 as a human-gate package.
- The failure is not due to strict independent-reproduction blockers.
- The blocking issue is that the active reference-input fit is tautological:
  it uses the published reference cross sections both to derive the effective
  corrections and as the nominal fitted vector.

No commit was made.
