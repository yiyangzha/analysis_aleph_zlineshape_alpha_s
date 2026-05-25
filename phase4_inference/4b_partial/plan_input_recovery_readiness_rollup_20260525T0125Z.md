# Plan: Phase 4b Input-Recovery Readiness Rollup Refresh

Session: `20260525T0125Z`

## Scope

Refresh the Phase 4b input-recovery readiness rollup so it incorporates the newly reviewed ISR build/benchmark evidence and Ref. 41 covariance package recovery evidence. This is a readiness/status artifact only. It does not authorize Phase 4b execution, 10% validation, AN/PDF updates, the human gate, Phase 4c, unblinding, final fits, cross sections, or physics results.

## Model Limitation

Repository instructions require all subagents to use `model: "opus"`. This API does not expose `opus` to the orchestrator. I am executing the targeted refresh directly under the executor role workflow and recording this limitation explicitly in this plan, the session log, the markdown artifact, the JSON artifact, and `experiment_log.md`. This limitation does not soften review or readiness standards.

## Inputs

- Previous rollup:
  - `phase4_inference/4b_partial/outputs/PHASE4B_INPUT_RECOVERY_READINESS_ROLLUP_20260525T001341Z.md`
  - `phase4_inference/4b_partial/outputs/results/phase4b_input_recovery_readiness_rollup_20260525T001341Z.json`
  - `phase4_inference/4b_partial/review/critical/phase4b_input_recovery_readiness_rollup_critical_review_20260525T001341Z.md`
- ISR build/benchmark evidence:
  - `phase4_inference/input_recovery/outputs/isr_activation_build_benchmark_20260525T.md`
  - `phase4_inference/input_recovery/outputs/isr_activation_build_benchmark_20260525T.json`
  - `phase4_inference/input_recovery/review/critical/isr_activation_build_benchmark_critical_review_20260525T.md`
- Ref. 41 covariance package recovery evidence:
  - `phase4_inference/input_recovery/outputs/ref41_covariance_package_recovery_20260525T.md`
  - `phase4_inference/input_recovery/outputs/ref41_covariance_package_recovery_20260525T.json`
  - `phase4_inference/input_recovery/logs/fixer_ref41_covariance_package_boundary_20260525T.md`
  - `phase4_inference/input_recovery/review/critical/ref41_covariance_package_recovery_rereview_critical_review_20260525T.md`
- Four existing nonpassing blocker evidence/reviews:
  - period/luminosity mapping extension and review
  - correction/background applicability extension and review
  - generated efficiency semantics extension and review
  - off-peak acceptance extension and review

## Execution Steps

1. Inventory required source and review paths.
2. Read the previous rollup JSON/markdown and relevant evidence summaries.
3. Write a refreshed markdown artifact with all six blocker statuses.
4. Write a machine-readable JSON artifact with statuses, authorization flags, provenance labels, source paths, and self-check metadata.
5. Run a pixi-managed JSON guard verifying:
   - expected statuses,
   - zero passing blockers,
   - all authorization flags false,
   - allowed provenance labels only,
   - all source/review paths exist,
   - no banned extracted text/page files are tracked as outputs.
6. Run `git diff --check`.
7. Append a concise update to `experiment_log.md`.

## Expected Result

The readiness verdict remains blocking:

`blocked_no_phase4b_execution_all_six_hadronic_lineshape_blockers_nonpassing`

Expected `blockers_currently_passing_count = 0`.

## Artifact Outputs

- `phase4_inference/4b_partial/outputs/PHASE4B_INPUT_RECOVERY_READINESS_ROLLUP_20260525T0125Z.md`
- `phase4_inference/4b_partial/outputs/results/phase4b_input_recovery_readiness_rollup_20260525T0125Z.json`

## Non-Goals

- No local fits or cross sections.
- No final physics result.
- No AN/PDF update.
- No use of Table 21 beyond validation-only provenance/status context.
- No construction of a local covariance from unavailable non-published internals.
