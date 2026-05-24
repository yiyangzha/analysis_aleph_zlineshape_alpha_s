# Phase 4a v5 Scope-Reopen Note Plan

Session: `note_writer_4a_v5_scope_reopen_20260524T`

## Process Constraints

- Role: Phase 4a note writer. I will read artifacts and write prose only; I will not read data files or write analysis code.
- Model limitation: the local orchestrator requires subagents with `model: "opus"`, but this environment exposes no opus/model override. I will record this and proceed with the inherited model.
- Read-tool limitation: the requested Read tool is unavailable here. I will record this and use full-file Pixi-managed Python reads plus targeted inspections as the safest available fallback.
- Versioning: write a new non-destructive note at `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v5.md`, using v4 as the base where appropriate.

## AN Section Structure

The v5 note will preserve the existing v4 structure:

1. Abstract
2. Change Log
3. Introduction
4. Data Samples
5. Event Selection
6. Corrections and Unfolding
7. Systematic Uncertainties
8. Statistical Method and Validation
9. Results
10. Comparisons
11. Cross-Checks
12. Limitations and Open Issues
13. Reproducibility and Code
14. Conclusions and Next Stage
15. Appendices

This extension is status-only, so I will not restructure stable physics-method sections except where a local status/readiness statement needs updating.

## Figure Plan

- No new figures will be added because the new Phase 4a scope-reopen package is a status/blocker authorization artifact and produced no figure outputs.
- Existing v4 figure references will be preserved and verified for existence.
- The session log will explicitly record the no-new-figure reason.

## Tables And Results

- Add a new Phase 4a v5 Change Log entry at the top.
- Add or update a status/readiness subsection in the Results or blocker/readiness area summarizing:
  - the new status JSON path,
  - all authorization flags as `false`,
  - all six hadronic-lineshape blockers as non-passing,
  - D19 remaining `unsupported_downscope_required`,
  - D22 remaining support-only and not approved for Phase 4a,
  - local lepton, local `R_l`, local `Gamma_l`, local `N_nu`, alpha-s, Phase 4b human gate, Phase 4c, full unblinding, and final result paths remaining unauthorized.
- Quote numerical values only from machine-readable JSON. For this status-only update, use counts and flags only when they come from the listed JSON inputs.

## Systematic Subsections

- Preserve existing systematic subsections from v4.
- Do not introduce new systematic sources because the scope-reopen package does not evaluate a new uncertainty or result.

## Citations And Bibliography

- Preserve existing citations and bibliography references.
- Add no new citation unless the key already exists in `phase4_inference/4a_expected/outputs/references.bib` and directly supports the added status text.

## Verification

- Check that all markdown figure references in v5 point to existing files.
- Check that all citation keys in v5 exist in `phase4_inference/4a_expected/outputs/references.bib`.
- Check that v5 contains `phase4_inference/4a_expected/outputs/results/phase4a_scope_reopen_status_20260524T.json`.
- Check that required authorization flags appear as `false`: `human_gate_package_ready`, `phase4b_human_gate_authorized`, `phase4c_authorized`, `final_results_authorized`, and `full_unblinding_performed`.
- Run lightweight Pixi-managed checks only; avoid broad tasks that rewrite historical outputs.
