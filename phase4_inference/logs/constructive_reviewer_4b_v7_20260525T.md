# Constructive Reviewer Log: Phase 4b v7

Session: `constructive_reviewer_4b_v7_20260525T`  
Date: 2026-05-25 UTC  
Role definition: `/sandbox/work/jfc/src/agents/constructive_reviewer.md`

## Process Notes

- Repository instruction requires reviewer subagents to run with
  `model: "opus"`, but this API exposes no opus/model selector. I recorded the
  limitation and did not lower review standards.
- No dedicated Read tool is available in this interface. I used non-mutating
  shell reads and pixi-managed checks.
- `pdftotext`, `pdfinfo`, `mutool`, `qpdf`, and Ghostscript were unavailable,
  so PDF review was limited to file existence, TeX/log inspection, and the
  markdown/source artifacts.
- No focused investigation subagent was spawned. The main substantive question
  required tracing three local files, which I did directly:
  `phase4_inference/src/p4b_reference_input_lineshape.py`,
  `phase4_inference/src/plot_p4b_reference_input_lineshape.py`, and
  `phase4_inference/src/check_partial_artifact.py`.

## Artifact Reads

- Read constructive reviewer role definition.
- Read `ANALYSIS_NOTE_4b_v7.md`.
- Read `INFERENCE_PARTIAL.md`.
- Read `REFERENCE_INPUT_HADRONIC_LINESHAPE_4B.md`.
- Read `reference_input_hadronic_lineshape_fit.json`.
- Read relevant review-methodology and phase-methodology excerpts.
- Read `conventions/extraction.md` for applicable extraction/correction
  caveats, while noting the current lineshape fit is not a double-tag
  extraction.
- Read `experiment_log.md` beginning entries for current process limitations.
- Inspected the v7 LaTeX log for compile/rendering diagnostics.

## Checks Run

```bash
pixi run p4b-check
```

Result: PASS. The checker reported `Phase 4b partial artifact checks passed`.

```bash
pixi run lint-plots
```

Result: FAIL. The linter reported two bare-underscore label violations in
`phase4_inference/src/p4b_reference_input_lineshape.py:188` and `:196`.

```bash
pixi run py - <<'PY'
import json
from pathlib import Path
p = Path('phase4_inference/4b_partial/outputs/results/reference_input_hadronic_lineshape_fit.json')
d = json.loads(p.read_text())
rows = d['fit']['published_reference_corrected']['row_residuals']
for r in rows:
    print(r['scan_group'], r['candidate_sigma_nb'], r['table21_reference_sigma_nb'], r['candidate_sigma_nb'] - r['table21_reference_sigma_nb'])
print('p', d['fit']['published_reference_corrected']['p_value'])
print('local p', d['fit']['local_generated_before_candidate']['p_value'])
PY
```

Result: the nominal reference-corrected `candidate_sigma_nb` is exactly equal
to `table21_reference_sigma_nb` for all three scan groups. The nominal p-value
is `0.13208293919277272`; the local generated-before candidate p-value is
`7.552055528678908e-13`.

## Review Output

Wrote
`phase4_inference/4b_partial/review/constructive/analysis_note_4b_v7_constructive_review_20260525T.md`.

Verdict: **NEEDS ITERATION before constructive PASS**.

Key blockers are current-package issues, not strict-independent-reproduction
blockers:
- plot lint failure;
- stale machine-readable human-gate/blocker ledger;
- missing specific citations for ISR constants;
- insufficiently sharp framing of the published-reference-corrected nominal
  fit and its limited resolving power.

No commit was made.
