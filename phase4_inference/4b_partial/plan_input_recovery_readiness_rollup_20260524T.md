# Phase 4b Input-Recovery Readiness Rollup Plan

Date: 2026-05-24 UTC
Session: `input_recovery_readiness_rollup_20260524T233406Z`

## Scope

Create a compact Phase 4b readiness aggregation from the newly reviewed
input-recovery artifacts and the existing selected-yield readiness status.
This is a status rollup only. It will not run Phase 4b 10 percent validation,
update analysis-note or PDF files, run local fits, derive cross sections, quote
final physics results, open an event-shape path, or authorize any alpha-s
quantity.

## Process Limitations

- Repository instructions require subagents to use `model: "opus"`, but this
  API exposes no opus option. This limitation must be recorded in every
  artifact from this pass.
- This interface exposes no dedicated Read tool, and `rg` is unavailable. The
  required context was read with non-mutating full-file shell fallbacks.

## Inputs

Use these reviewed inputs as source evidence:

- `phase4_inference/4b_partial/outputs/PHASE4B_INPUT_RECOVERY_READINESS_EXTENSION_20260524T221920Z.md`
- `phase4_inference/4b_partial/outputs/PHASE4B_SELECTED_YIELD_READINESS_STATUS_20260524T223648Z.md`
- `phase4_inference/input_recovery/outputs/period_luminosity_mapping_source_extension_20260524T224955Z.md`
- `phase4_inference/input_recovery/review/critical/period_luminosity_mapping_source_extension_critical_review_20260524T224955Z.md`
- `phase4_inference/input_recovery/outputs/isr_activation_feasibility_20260524T230152Z.md`
- `phase4_inference/input_recovery/review/critical/isr_activation_feasibility_critical_review_20260524T230152Z.md`
- `phase4_inference/input_recovery/outputs/correction_background_applicability_extension_20260524T231945Z.md`
- `phase4_inference/input_recovery/review/critical/correction_background_applicability_extension_critical_review_20260524T231945Z.md`
- `phase4_inference/input_recovery/outputs/generated_efficiency_semantics_extension_20260524T232113Z.md`
- `phase4_inference/input_recovery/review/critical/generated_efficiency_semantics_extension_critical_review_20260524T232113Z.md`

## Execution Steps

1. Write a timestamped markdown rollup under
   `phase4_inference/4b_partial/outputs/`.
2. Write matching machine-readable JSON under
   `phase4_inference/4b_partial/outputs/results/`.
3. Keep all six hadronic lineshape blockers non-passing, with exactly these
   status labels where reviewed evidence justifies updates:
   `blocked_exact_mapping_not_recovered`,
   `candidate_only_not_activated`,
   `still_blocked_near_peak_candidate_only`,
   `STILL BLOCKED`,
   `row_level_candidate_covariance_not_final_fit_covariance`, and
   `activation_plan_ready_not_implemented`.
4. Record exact source artifact and review paths for each blocker.
5. Append a concise unique-heading entry to `experiment_log.md`.
6. Append a session log under `phase4_inference/4b_partial/logs/`.
7. Run Pixi-managed JSON guards enforcing:
   `blockers_currently_passing_count=0`, every blocker
   `current_passes=false`, all requested authorization booleans false, exact
   provenance labels only, and source/review paths present for each blocker.
8. Run `git diff --check`.

## Expected Output

Readiness verdict:
`blocked_no_phase4b_execution_all_six_hadronic_lineshape_blockers_nonpassing`.

No scripts, figures, analysis-note files, PDF files, cross-section tables,
local fits, or final physics-result artifacts will be created or modified.
