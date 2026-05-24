# Plan: off-peak acceptance or detector-MC extension

Session prefix: `20260525T`

Model limitation: repository instructions require analysis subagents to use model `opus`, but this API exposes no selectable `opus` option. This limitation is recorded here and will be repeated in the output markdown, JSON, experiment-log entry, and session log.

## Scope

This is a targeted Phase 4b input-recovery extension for the `offpeak_acceptance_or_detector_mc` blocker only. I will not run Phase 4b 10% validation, update analysis-note or PDF files, run local fits, derive cross sections, quote final physics results, infer selected-count residuals, or use Table 21 for acceptance/correction.

## Required reads

Read the required context artifacts in full, including:

- `prompt.md`
- `AGENTS.md`
- `phase4_inference/CLAUDE.md`
- `COMMITMENTS.md`
- `experiment_log.md`
- `phase4_inference/4a_expected/outputs/HADRONIC_OFFPEAK_ACCEPTANCE.md`
- `phase4_inference/4a_expected/outputs/hadronic_offpeak_acceptance.json`
- `phase4_inference/input_recovery/outputs/run_period_local_metadata.md`
- `phase4_inference/input_recovery/outputs/correction_background_applicability_extension_20260524T231945Z.md`
- `phase4_inference/input_recovery/review/critical/correction_background_applicability_extension_critical_review_20260524T231945Z.md`
- `phase4_inference/input_recovery/outputs/generated_efficiency_semantics_extension_20260524T232113Z.md`
- `phase4_inference/input_recovery/review/critical/generated_efficiency_semantics_extension_critical_review_20260524T232113Z.md`
- `phase4_inference/4b_partial/outputs/PHASE4B_INPUT_RECOVERY_READINESS_ROLLUP_20260524T233406Z.md`
- `phase4_inference/4b_partial/review/critical/phase4b_input_recovery_readiness_rollup_critical_review_20260524T233406Z.md`

Because this interface has no dedicated Read tool, filesystem reads will use shell commands that read whole files without line limits.

## Evidence checks

1. Inspect local artifacts for the current blocker definition, previous verdict, and exact missing evidence.
2. Search local files and metadata for schema-matched off-peak detector MC or an acceptance-vs-energy correction with uncertainty/covariance.
3. Check EP-99-104 and DPHEP/FCC/local/public evidence only for whether it provides the strict required match: local compact `recons_aftercut` schema compatibility, uncertainty/covariance, and selection-equivalence.
4. Preserve `current_passes=false` unless the recovered evidence satisfies that full standard.

## Outputs

Write:

- `phase4_inference/input_recovery/outputs/offpeak_acceptance_extension_20260525T*.md`
- `phase4_inference/input_recovery/outputs/offpeak_acceptance_extension_20260525T*.json`
- append a concise unique-heading entry to `experiment_log.md`
- append `phase4_inference/input_recovery/logs/executor_offpeak_acceptance_extension_20260525T*.md`

The JSON will keep all authorization booleans false for Phase 4b execution, 10% validation, AN/PDF update, human gate, Phase 4c, full unblinding, final results, cross sections/fits, local `R_l`/`N_nu`, and `alpha_s`. It will also set `table21_used_for_acceptance_or_correction=false` and avoid selected-count or Table 21 residual inference.

## Validation

Run Pixi-managed JSON guard checks and `git diff --check`. Do not use bare `python`, `pip`, or `conda`.
