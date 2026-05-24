# Phase 4a v5 Provenance-Label Fixer

Date: 2026-05-24 UTC

Role: fixer

## Start

- Finding: Phase 4a v5 physics review Category A A1 says the v5 analysis
  note provenance ledgers still use stale prose labels in the markdown, TeX,
  and PDF while the status JSON already uses the binding labels from the
  2026-05-24 Phase 1 scope-reopen addendum.
- Fixed state: every analysis-note provenance ledger/table row uses exactly
  one of `measured_from_archived_data`, `measured_from_MC`,
  `published_external_input`, or `theory_input`; the v5 TeX/PDF are rebuilt
  from the fixed markdown.
- Process limitation: repository instructions require subagents with
  `model: "opus"`, but this execution interface exposes no opus/model
  override. This fixer proceeds with the inherited available model, as
  requested.
- Tooling limitation: no dedicated Read tool is exposed in this interface,
  and `rg` is not installed locally. I used non-mutating full-file shell
  reads/searches as the safe fallback.

## Fix

- Updated `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v5.md`.
- Replaced stale provenance label cells in the data inventory, input
  provenance contract, scan-group provenance table, and published-input
  reference rows.
- Updated the adjacent provenance-policy prose to quote only the binding
  underscore labels.
- No physics numbers, conclusions, authorizations, or status JSON values were
  changed.

## Neighborhood Check

- Searched the v5 markdown for the stale provenance strings listed in A1 and
  for related ledger wording.
- Confirmed the status JSON already uses the allowed labels and required no
  change.

## Rebuild

- Rebuilt `ANALYSIS_NOTE_4a_v5.tex` from
  `ANALYSIS_NOTE_4a_v5.md` with pixi-managed pandoc, `pandoc-crossref`,
  citeproc, and `../../conventions/preamble.tex`.
- Ran the phase-local `postprocess_tex.py` through `pixi run py`.
- Applied the same deterministic TeX-only table-caption repair required by
  the prior v5 typesetting path, then wrapped table tabular blocks and inserted
  targeted breakpoints so the longer underscore labels did not create overfull
  boxes.
- Recompiled with `pixi run tectonic --keep-logs ANALYSIS_NOTE_4a_v5.tex`.

## Verification

- Provenance label check passed for the v5 markdown and normalized TeX: the
  allowed labels are present, and stale prose labels do not occur as
  provenance table cells.
- `pixi run p4a-scope-reopen-check`: passed.
- `pixi run p4a-check`: passed.
- `pixi run lint-plots`: passed with no plotting violations in 48 files.
- TeX/PDF log check: no unresolved references or citations, no literal `??`,
  no overfull hboxes, and no fatal/error lines found in
  `ANALYSIS_NOTE_4a_v5.log`.
- PDF header check: `ANALYSIS_NOTE_4a_v5.pdf` begins with `%PDF-1.5`.
- `git diff --check`: passed.
- `git diff --cached --check`: passed before staging.

## Resolution

- RESOLVED A1: the v5 analysis-note provenance ledgers now use only the
  binding labels from the 2026-05-24 Phase 1 scope-reopen addendum, and the
  v5 TeX/PDF package was rebuilt from the fixed markdown.
