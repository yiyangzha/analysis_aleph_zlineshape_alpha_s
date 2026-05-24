# Phase 4a v5 Physics Re-Review Session Log

Date: 2026-05-24 UTC

Role: physics reviewer

## Scope

Focused re-review after fix commit
`af91517 fix(phase4a): align v5 provenance labels`.

Question reviewed: whether A1 from
`phase4_inference/4a_expected/review/physics/analysis_note_4a_v5_physics_review_20260524T.md`
was fully resolved in the v5 markdown, TeX, and compiled PDF package, and
whether the fix introduced any new physics-scope regression.

## Process Limitations

- The local orchestrator spec requires subagents to be spawned with
  `model: "opus"`, but this spawn API exposes no opus/model override. I
  proceeded with the inherited model, as instructed.
- The requested Read tool is not available in this interface. I used
  `pixi run py` full-file reads as a safe fallback.
- Direct PDF text extraction tools and Python PDF text packages are not
  available in this pixi environment. I checked the compiled package through
  the rebuilt TeX source, PDF existence/header, commit-level PDF rebuild,
  raw/inflated PDF stream stale-plaintext searches, and TeX log smoke checks.

## Files Read

- `/sandbox/work/jfc/src/agents/physics_reviewer.md`
- `phase4_inference/4a_expected/review/physics/analysis_note_4a_v5_physics_review_20260524T.md`
- `phase4_inference/logs/fixer_4a_v5_provenance_labels_20260524T.md`
- `phase1_strategy/outputs/STRATEGY_SCOPE_REOPEN_20260524T.md`
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v5.md`
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v5.tex`
- `phase4_inference/4a_expected/outputs/results/phase4a_scope_reopen_status_20260524T.json`
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v5.log`
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v5.pdf`

## Commands Run

- `pixi task list`
- `pixi run py - <<'PY' ... PY` full-file role/review/log/strategy reads
- `pixi run py - <<'PY' ... PY` markdown, TeX, JSON, PDF, and TeX-log checks
- `pixi run p4a-scope-reopen-check`
- `pixi run p4a-check`
- `pixi run lint-plots`
- `pixi run py - <<'PY' ... PY` normalized TeX and scope-guard checks
- `pixi run py - <<'PY' ... PY` PDF stream/tool availability checks
- `pixi run git show --stat --oneline af91517 --`
- `pixi run git status --short`

## Observations

- The fixed markdown provenance tables use only the binding exact labels in
  provenance-label cells.
- The normalized TeX source uses the same binding exact labels after
  generated breakpoints and escaped underscores are normalized.
- No markdown or normalized-TeX table/ledger cells use the stale labels
  `archived data`, `MC`, `published input`, `published ref`, or
  `theory input` as provenance labels.
- Remaining prose occurrences of words like `MC`, `data/MC`,
  `published inputs`, and `archived data` are not provenance labels.
- Status JSON guards remain closed for final results, full unblinding, human
  gate, and Phase 4c.
- Table 21 remains validation-only.
- D19 remains `unsupported_downscope_required` and not approved for Phase 4a.
- D22 remains support-only and not approved for Phase 4a.

## Outcome

Verdict: **PASS**.

A1 is resolved. No new Category A or Category B physics-scope findings were
identified in this focused re-review.
