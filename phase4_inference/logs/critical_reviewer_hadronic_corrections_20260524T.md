# Critical Reviewer Log: Hadronic Correction Candidates

Session: `hadronic_corrections_critical_review_20260524T`  
Date: 2026-05-24  
Role: critical reviewer

## Start

- Reviewed commit `e216f4b` for the targeted Phase 4a hadronic lineshape correction-candidate addendum.
- Repository instructions require analysis subagents to use `model: "opus"`, but this tool interface exposes no opus override. I proceeded under the inherited model and record the limitation here.
- No dedicated Read tool is exposed. I used complete-file local reads via `perl -0777 -pe ''` and structured JSON parsing through `pixi run py`; I did not use `cat`, `sed`, `head`, or `tail` to inspect the requested files.
- `rg` is unavailable, so discovery/search used `find` and `grep`.
- RAG/LEP corpus tools are not exposed; source checks are against existing cited recovery artifacts.

## Files Read / Checked

- Read role definition: `agents/critical_reviewer.md` and `agents/README.md`.
- Read requested context/artifacts: `prompt.md`, `COMMITMENTS.md`, `experiment_log.md`, `retrieval_log.md`, `phase4_inference/CLAUDE.md`, `methodology/06-review.md`, `methodology/03-phases.md`, `methodology/05-artifacts.md`, `conventions/extraction.md`, `phase4_inference/4a_expected/outputs/HADRONIC_CONTINUATION.md`, `phase4_inference/input_recovery/outputs/hadronic_correction_candidates_ep_99_104.md`, `phase4_inference/input_recovery/outputs/hadronic_correction_candidates_ep_99_104.json`, `phase4_inference/4a_expected/outputs/hadronic_lineshape_input_table.json`, `phase4_inference/4a_expected/outputs/results/hadronic_lineshape_status.json`, `phase4_inference/src/aleph_ep_99_104_inputs.py`, `phase4_inference/src/p4a_hadronic_continuation.py`, and `phase4_inference/src/write_hadronic_continuation.py`.
- Checked commit diff and targeted grep/structured JSON outputs for candidate activation, blocked local lepton/R_l/N_nu paths, fit quotation, anti-tautology, and prose/JSON agreement.

## Structured Checks

- `hadronic_correction_candidates_ep_99_104.json`: 6 candidate groups; all numerical groups have source locations and non-activated `local_use` labels.
- `hadronic_lineshape_input_table.json`: 27 rows; 12 rows with archived selected-yield assignments; 25 rows with measured published luminosity; 27/27 rows have `cross_section.status = not_quoted`, `cross_section.value_nb = null`, `fit_input_status = blocked_for_final_fit`, and `published_candidates_not_activated_for_local_aftercut_selection`.
- `hadronic_lineshape_status.json`: `fit_quoted = false`; `M_Z`, `Gamma_Z`, and `sigma0_had` are null; Phase 4b status remains `requires_reviewed_non_circular_inputs_before_human_gate`.
- Found one provenance inconsistency: row-level `acceptance` blocks cite ALEPH Sections 6.2/8.1 and status them as published off-peak evidence, but mark provenance as `measured_from_MC` in all rows. This conflicts with the prose/status contract that ALEPH published correction candidates are `published_external_input`.

## Verification

- `pixi run p4a-check` passed.
- `pixi run p4b-check` passed.
- `git diff --check` passed.

## Output

- Wrote review to `phase4_inference/4a_expected/review/critical/hadronic_corrections_critical_review_20260524T.md`.
- Verdict: ITERATE for this addendum due to one Category B finding. No Category A findings. Phase 4b/4c are not approved.
