# Phase 4b v6 Review-Iteration Fixer

Started: 2026-05-24T17:54:53Z

## Process Limitations

- Repository instructions require subagents to run with `model: "opus"`, but
  this tool exposes no opus model override. This fixer is using the inherited
  model available in the current interface.
- This interface exposes no dedicated Read tool. Required context was read
  with Pixi-managed complete-file reads as the fallback, avoiding `cat`,
  `sed`, `head`, and `tail` chunk reads.

## Approved Plan

1. Resolve A1 by mapping v6 blocker IDs to explicit display labels and moving
   the status key outside the heatmap content.
2. Resolve B1 with version-aware v6 status wording/fields so the reduced toy
   diagnostic is distinguished from a final fit and v6 blocker control is not
   delegated to stale v5 scope status.
3. Resolve B2 by adding citations with existing BibTeX keys only.
4. Regenerate affected v6 figures/status, rebuild the v6 PDF, run requested
   Pixi checks and citation sanity, then commit.

## Edits

- A1: Updated `plot_p4b_hadronic_lineshape_gate_v6.py` so blocker criteria use
  explicit display labels and the status legend is anchored outside the
  heatmap content.
- B1: Added v6-specific commitment-status serialization in
  `p4b_hadronic_lineshape_gate_v6.py` and checker coverage in
  `check_partial_artifact.py`. The inherited scope JSON remains a scope/split
  guard source, not the v6 blocker-status authority.
- B2: Added direct citations in `ANALYSIS_NOTE_4b_v6.md` using only existing
  bibliography keys. No separate BibTeX key exists for ALEPH Ref. 41, so the
  note cites the ALEPH zedometry source/upstream artifact trail instead of
  fabricating a key.

## Verification

- `pixi run p4b-hadronic-lineshape-gate-v6`: PASS. Regenerated v6 JSON/CSV,
  including `partial_commitment_status_v6.json`.
- `pixi run p4b-hadronic-lineshape-plots-v6`: PASS. Regenerated v6 figure
  pairs; visual inspection of `hadronic_lineshape_v6_blocker_matrix.png`
  confirms the legend is outside the heatmap and labels are publication text.
- Rebuilt `ANALYSIS_NOTE_4b_v6.{tex,pdf,log}` with Pixi-managed pandoc,
  postprocess, deterministic TeX table repairs, and Tectonic. Final compile:
  PASS with no log warnings found by the final log grep.
- `pixi run p4b-check`: PASS.
- `pixi run p4a-check`: PASS.
- `pixi run lint-plots`: PASS.
- Citation sanity check: PASS for `ALEPHZedometry1999` and `LEPEWWG2006`.
  An initial naive parser also matched pandoc-crossref labels inside figure
  captions; the corrected sanity check ignores `fig:`, `tbl:`, `sec:`, and
  `eq:` labels.
- PDF/PNG smoke check: PASS.

## Neighborhood Checks

- A1 neighborhood: checked the regenerated blocker matrix PNG directly; the
  legend no longer overlaps cells, and all v6 criterion labels are explicit
  display strings rather than JSON ID replacements.
- B1 neighborhood: `p4b-check` now requires the v6 commitment overlay and D8
  final-result guards; the v6 gate status still carries all six required
  blocker criteria.
- B2 neighborhood: every bibliography citation used in the v6 markdown matches
  an existing entry in `references.bib`; no new BibTeX entries or keys were
  invented.

Human gate and Phase 4c remain unauthorized.
