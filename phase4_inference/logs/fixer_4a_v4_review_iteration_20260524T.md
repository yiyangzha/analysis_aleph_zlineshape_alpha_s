# Phase 4a v4 Fixer Session

## 2026-05-24 UTC - Plan and Setup

- Role: fixer agent for Phase 4a v4 review iteration.
- Governing role definition read: `/sandbox/work/jfc/src/agents/fixer.md`.
- Phase context read: `phase4_inference/CLAUDE.md`, `methodology/appendix-plotting.md`, and `methodology/06-review.md`.
- Process limitation: repository instructions require subagents to use `model: "opus"`, but this spawn interface exposes no opus/model override. This session proceeds under the inherited model and records the limitation here.
- Findings to resolve:
  - Category A plot validation: move the `thrust_response_matrix` experiment label off the darkest colormap region and regenerate PDF/PNG.
  - Category B critical review: align `@tbl:lineshape-readiness` with `hadronic_lineshape_status.json`.
  - Category B critical review: replace nonexistent `hadronic_lineshape_status.json.phase3_efficiency_options` source text with the actual machine-readable sources.

## 2026-05-24 UTC - Understanding and Location

- Finding A1 fixed state: `thrust_response_matrix` must render `ALEPH Open Simulation` legibly. Located in `phase4_inference/src/plot_p4a_expected.py`, where `plot_response()` called the label helper with default inside-axes placement.
- Finding B1 fixed state: `@tbl:lineshape-readiness` must faithfully render the JSON `requirements` array, including `archived selected hadronic yields` as `active` and exact status labels such as `partial_candidate_not_activated` and `contract_recovered_not_implemented`.
- Finding B2 fixed state: `@tbl:efficiency-options` must cite `phase3_selection/outputs/hadronic_efficiency_inputs_corrected_scope.json` and, for repeated row-level use, `phase4_inference/4a_expected/outputs/hadronic_lineshape_input_table.json`.

## 2026-05-24 UTC - Fixes Applied

- B1: Updated `ANALYSIS_NOTE_4a_v4.md` so `@tbl:lineshape-readiness` renders the JSON `requirements` list faithfully. The table now includes `archived selected hadronic yields` as `active`, uses the exact JSON status strings for partial candidates and the ISR model contract, and replaces the off-peak evidence with the ALEPH Section 6.2/local single-energy-MC limitation from the JSON.
- B2: Replaced the nonexistent `hadronic_lineshape_status.json.phase3_efficiency_options` caption path with the actual sources: `phase3_selection/outputs/hadronic_efficiency_inputs_corrected_scope.json` and the row-level `mc_efficiency` blocks in `phase4_inference/4a_expected/outputs/hadronic_lineshape_input_table.json`.
- A1: Changed the response-matrix label in `plot_p4a_expected.py` to use `loc=0`, placing the mplhep experiment label in the reserved top margin instead of inside the colormap. Neighborhood check: inspected the related 2D covariance-correlation plot; its label was not part of the failing rendered figure and was left unchanged to keep the final diff scoped.

## 2026-05-24 UTC - Regeneration and Verification

- Regenerated Phase 4a figures with `pixi run p4a-plots`, then narrowed the artifact diff to the requested `thrust_response_matrix.{pdf,png}` outputs and recompiled the note against the current figure set.
- Visual check: opened `thrust_response_matrix.png`; `ALEPH Open Simulation` is readable in the white top margin, with `Phase 4a` on the right.
- Rebuilt `ANALYSIS_NOTE_4a_v4.tex`, `.pdf`, and `.log` with the v4 pandoc/postprocess/table-layout/tectonic sequence. The final tectonic run completed with no TeX warnings in stdout and wrote a non-empty PDF.
- Verification passed: `pixi run p4a-check`; `pixi run lint-plots` with no plotting violations in 38 files; scoped grep found no remaining `phase3_efficiency_options` references in the v4 note markdown or generated TeX; log grep found no overfull boxes or undefined-reference/citation diagnostics; `git diff --check`.
