# Constructive Reviewer Log: Hadronic Correction-Candidate Addendum

## Session

- Role: constructive reviewer, using the prompt template in `agents/constructive_reviewer.md`.
- Scope: targeted Phase 4a hadronic lineshape correction-candidate addendum from commit `e216f4b feat(phase4): add hadronic correction source candidates`.
- Corrected scope honored: hadronic lineshape preparation only; no requirement imposed on local lepton, local `R_l`, or D19 paths.
- Model limitation: repository instructions require subagents to use `model: "opus"`, but the available execution tool exposes no opus override. This review proceeded under the inherited model and records the limitation here.
- Tooling limitation: `rg` and `jq` are not installed in this environment. File discovery and inspection used shell fallbacks plus `pixi run py` for JSON parsing. One initial JSON summary query failed because the luminosity status field was not nested as first assumed; it was rerun with a schema-tolerant expression.

## Files Read

- `agents/constructive_reviewer.md`
- `phase4_inference/4a_expected/outputs/HADRONIC_CONTINUATION.md`
- `phase4_inference/input_recovery/outputs/hadronic_correction_candidates_ep_99_104.md`
- `phase4_inference/input_recovery/outputs/hadronic_correction_candidates_ep_99_104.json`
- `phase4_inference/4a_expected/outputs/hadronic_lineshape_input_table.json`
- `phase4_inference/4a_expected/outputs/results/hadronic_lineshape_status.json`
- `COMMITMENTS.md`
- `experiment_log.md`
- `methodology/06-review.md`
- `methodology/03-phases.md`
- `conventions/extraction.md`

## Checks Performed

- Verified the addendum states the corrected branch split and does not treat D19 as blocking the hadronic preparation branch.
- Verified the addendum does not quote `M_Z`, `Gamma_Z`, `sigma0_had`, local `R_l`, local `N_nu`, local `Gamma_l`, local `R_l` alpha_s, or full-data results.
- Verified the ALEPH correction candidates include source locations, recovered values, and local status labels.
- Parsed `hadronic_lineshape_input_table.json` and checked row-level statuses:
  - 27 rows total.
  - 27 rows with `fit_input_status = blocked_for_final_fit`.
  - 27 rows with `cross_section.status = not_quoted`.
  - 0 non-null cross-section values.
  - 12 rows with archived selected-yield assignments.
  - 27 rows with published correction candidates marked `published_candidates_not_activated_for_local_aftercut_selection`.
  - 27 rows with backgrounds marked `published_candidates_available_not_activated`.
  - 27 rows with acceptance marked `published_offpeak_evidence_available_not_local_correction`.
  - 27 rows with MC efficiency marked `candidate_only_not_full_generated_to_selected_efficiency`.
  - Luminosity statuses: 25 `measured`, 2 `indicative_from_selected_hadrons`.
- Checked `hadronic_lineshape_status.json` for `fit_quoted: false`, null `M_Z`/`Gamma_Z`/`sigma0_had`, Phase 4b not ready for human gate, and Phase 4c hadronic not authorized.
- Checked `COMMITMENTS.md` for D1/D8/D14/D16 and the corrected Phase 4 branch split.
- Applied the regression checklist from the repository instructions; no regression trigger was raised.

## Output

- Wrote `phase4_inference/4a_expected/review/constructive/hadronic_corrections_constructive_review_20260524T.md`.
- Verdict: PASS for this hadronic correction-candidate addendum only. Phase 4b and Phase 4c are not approved.
