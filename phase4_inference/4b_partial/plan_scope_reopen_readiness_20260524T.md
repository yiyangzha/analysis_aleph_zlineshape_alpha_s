# Phase 4b Scope-Reopen Readiness Plan

Date: 2026-05-24 UTC

## Scope

This pass is a tightly scoped Phase 4b planning/readiness step under the
Phase 4a v5 arbiter boundary. It translates the reviewed Phase 4a
scope-reopen status and Phase 4b v6 status/downscope package into concrete
acceptance criteria for a future Phase 4b human-gate package.

This pass is not authorized to run 10% data validation, produce a human-gate
package, proceed to Phase 4c, perform full unblinding, quote final local
hadronic lineshape parameters, quote local lepton-channel quantities, quote
local `R_l`, `Gamma_l`, `N_nu`, or alpha-s, revive D19, approve D22 for Phase
4, or produce any final/full-data result.

Phase 4b execution and human-gate validation are not authorized unless every
open blocker listed below is resolved by reviewed evidence and the required
Phase 4b review panel passes the compiled PDF package.

## Inputs To Read

- Root and phase instructions: `AGENTS.md`, `phase4_inference/CLAUDE.md`,
  `prompt.md`, `COMMITMENTS.md`, and `experiment_log.md`.
- Executor role definition:
  `/sandbox/work/jfc/src/agents/executor.md`.
- Required methodology and conventions:
  `/sandbox/work/jfc/src/methodology/03-phases.md`,
  `/sandbox/work/jfc/src/methodology/03a-orchestration.md`,
  `/sandbox/work/jfc/src/methodology/04-blinding.md`,
  `/sandbox/work/jfc/src/methodology/05-artifacts.md`,
  `/sandbox/work/jfc/src/methodology/06-review.md`,
  `/sandbox/work/jfc/src/methodology/11-coding.md`,
  `/sandbox/work/jfc/src/methodology/analysis-note.md`,
  `/sandbox/work/jfc/src/methodology/appendix-checklist.md`,
  `/sandbox/work/jfc/src/conventions/extraction.md`, and
  `/sandbox/work/jfc/src/conventions/unfolding.md`.
- Reviewed scope/status inputs:
  `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED_SCOPE_REOPEN_20260524T.md`,
  `phase4_inference/4a_expected/outputs/results/phase4a_scope_reopen_status_20260524T.json`,
  `phase4_inference/4a_expected/review/arbiter/analysis_note_4a_v5_arbiter_20260524T.md`,
  `phase4_inference/4b_partial/review/arbiter/phase4b_v6_arbiter_20260524T.md`,
  and `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_gate_v6_status.json`.
- Phase 3 scope-reopen handoff inputs:
  `phase3_selection/outputs/hadronic_period_luminosity_map.json`,
  `phase3_selection/outputs/hadronic_generated_to_selected_efficiency.json`,
  `phase3_selection/outputs/hadronic_blocker_handoff_scope_reopen.json`, and
  `phase3_selection/outputs/replacement_event_shape_support.json`.

## Artifacts To Produce

- Primary readiness artifact:
  `phase4_inference/4b_partial/outputs/PHASE4B_SCOPE_REOPEN_READINESS_20260524T.md`.
- Machine-readable readiness status:
  `phase4_inference/4b_partial/outputs/results/phase4b_scope_reopen_readiness_20260524T.json`.
- Focused checker:
  `phase4_inference/src/check_p4b_scope_reopen_readiness.py`.
- Pixi task:
  `p4b-scope-reopen-readiness-check`.
- Incremental log:
  `phase4_inference/logs/executor_4b_scope_reopen_readiness_20260524T.md`.

No figures will be produced.

## Acceptance Criteria To Encode

The readiness artifact and JSON will include all six hadronic lineshape
blockers, each with current status, required evidence to unblock, accepted
inputs/provenance, forbidden shortcuts, and a pass flag. All six pass flags
are expected to remain false unless already reviewed evidence proves
otherwise:

1. `exact_local_period_and_luminosity_denominator_mapping`
2. `correction_background_applicability`
3. `full_generated_to_selected_efficiency`
4. `offpeak_acceptance_or_detector_mc`
5. `full_fit_covariance`
6. `isr_convoluted_fit_implementation`

The output must preserve that Table 21 is validation-only and cannot tune,
calibrate, map luminosity, derive efficiency, choose corrections, build
covariance, or fit. It must preserve D19 as
`unsupported_downscope_required`, preserve D22 as support-only with
`approved_for_phase4a=false`, and use only these exact provenance labels:
`measured_from_archived_data`, `measured_from_MC`,
`published_external_input`, and `theory_input`.

The readiness JSON will set the following flags to false:

- `phase4b_execution_authorized`
- `human_gate_package_ready`
- `phase4c_authorized`
- `final_results_authorized`
- `full_unblinding_performed`

The expected next action is
`pause_for_external_inputs_or_targeted_blocker_resolution` unless reviewed
evidence changes the blocker state.

## Verification Plan

Run only focused checks and existing guard checks:

```bash
pixi run p4b-scope-reopen-readiness-check
pixi run p4a-scope-reopen-check
pixi run p4a-check
pixi run lint-plots
pixi run py -m py_compile phase4_inference/src/check_p4b_scope_reopen_readiness.py
git diff --check
git diff --cached --check
```
