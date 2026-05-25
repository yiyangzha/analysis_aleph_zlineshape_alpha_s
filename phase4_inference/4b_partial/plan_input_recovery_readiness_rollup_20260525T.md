# Plan: Phase 4b Input-Recovery Readiness Rollup Refresh

Session: `input_recovery_readiness_rollup_20260525T001341Z`

## Scope

Refresh the compact Phase 4b input-recovery readiness rollup using the already
reviewed 2026-05-25 off-peak acceptance and full-fit covariance blocker
audits. This is status aggregation only.

Process limitation: repository instructions require subagents to use
`model: "opus"`, but this API exposes no opus option. This execution cannot
claim opus compliance, and every artifact from this refresh will record that
limitation.

## Inputs

Use the existing reviewed source and review paths only:

- Prior rollup:
  `phase4_inference/4b_partial/outputs/PHASE4B_INPUT_RECOVERY_READINESS_ROLLUP_20260524T233406Z.md`
- Prior rollup review:
  `phase4_inference/4b_partial/review/critical/phase4b_input_recovery_readiness_rollup_critical_review_20260524T233406Z.md`
- Off-peak acceptance audit and review:
  `phase4_inference/input_recovery/outputs/offpeak_acceptance_extension_20260525T000000Z.md`
  and
  `phase4_inference/input_recovery/review/critical/offpeak_acceptance_extension_critical_review_20260525T000000Z.md`
- Full-fit covariance audit and review:
  `phase4_inference/input_recovery/outputs/full_covariance_extension_20260525T000000Z.md`
  and
  `phase4_inference/input_recovery/review/critical/full_covariance_extension_critical_review_20260525T000000Z.md`
- Existing cited period/luminosity, correction/background,
  generated-efficiency, ISR, and selected-yield readiness artifacts/reviews
  from the prior rollup.

## Outputs

- Markdown rollup:
  `phase4_inference/4b_partial/outputs/PHASE4B_INPUT_RECOVERY_READINESS_ROLLUP_20260525T001341Z.md`
- JSON rollup:
  `phase4_inference/4b_partial/outputs/results/phase4b_input_recovery_readiness_rollup_20260525T001341Z.json`
- Session log:
  `phase4_inference/4b_partial/logs/executor_input_recovery_readiness_rollup_20260525T001341Z.md`
- Concise appended entry in `experiment_log.md`.

## Guard Requirements

- Keep all six blockers non-passing and set
  `blockers_currently_passing_count=0`.
- Preserve requested status labels exactly:
  `blocked_exact_mapping_not_recovered`,
  `candidate_only_not_activated`,
  `still_blocked_near_peak_candidate_only`, `STILL BLOCKED`,
  `row_level_candidate_covariance_not_final_fit_covariance`, and
  `activation_plan_ready_not_implemented`.
- Update only the source/review paths for
  `offpeak_acceptance_or_detector_mc` and `full_fit_covariance` to cite their
  2026-05-25 artifacts and reviews.
- Keep every authorization boolean false, including Phase 4b execution,
  10 percent validation, AN/PDF update, human gate, Phase 4c, full
  unblinding, final results, cross sections/fits, event-shape path, local
  `R_l`/`N_nu`, and alpha-s.
- Use only exact provenance labels:
  `measured_from_archived_data`, `measured_from_MC`,
  `published_external_input`, and `theory_input`.
- Ensure every cited source artifact and review path exists.

## Validation

Run only narrow required checks:

- Pixi-managed JSON parse and custom guard check.
- `git diff --check`.

No Phase 4b 10 percent validation, AN/PDF update, local fit, cross-section
derivation, broad phase task, extra source search, human gate, Phase 4c, full
unblinding, final result, event-shape path, local `R_l`/`N_nu`, or alpha-s
work will be performed or authorized.
