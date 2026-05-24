# Investigator Session Log: Phase 4a From Phase 4b v2

Session: `investigator_phase4a_from_4b_v2_20260523T`  
Date: 2026-05-24 UTC  
Role: Phase-regression investigator  
Output ticket: `phase4_inference/4a_expected/review/regression/REGRESSION_TICKET_PHASE4A_FROM_4B_V2.md`

## Process Limitation

The repository process requires analysis subagents to use `model: "opus"`, but
this execution tool exposes no model override. I proceeded with the inherited
available model because the user explicitly identified this limitation. I did
not edit analysis code, JSON result files, figures, markdown analysis outputs,
TeX, or PDFs.

The local `rg` command is unavailable in this container, so file discovery and
inspection used standard shell tools plus `pixi run py` for structured JSON
inspection.

## Inputs Read

- `/sandbox/work/jfc/src/agents/investigator.md`
- `/sandbox/work/jfc/src/methodology/06-review.md`, especially the human-gate
  regression protocol and section 6.7 regression triggers
- `/sandbox/work/jfc/src/methodology/03-phases.md`, Phase 4 requirements
- `phase4_inference/4b_partial/review/arbiter/phase4b_arbiter_v2_20260523T.md`
- Phase 4b v2 physics, critical, constructive, plot-validation, and BibTeX
  validation reports under `phase4_inference/4b_partial/review/`
- `phase4_inference/4b_partial/review/regression/REGRESSION_TICKET.md`
- `phase4_inference/4b_partial/outputs/INFERENCE_PARTIAL.md`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v2.md`
- `phase4_inference/4b_partial/outputs/results/partial_validation_comparisons.json`
- `phase4_inference/4b_partial/outputs/results/partial_thrust_partition_diagnostics.json`
- `phase4_inference/4b_partial/outputs/results/partial_covariance_diagnostics.json`
- `phase4_inference/4b_partial/outputs/results/partial_thrust_data_result.json`
- `phase4_inference/4b_partial/outputs/results/partial_commitment_status.json`
- `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED.md`
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v3.md`
- `phase4_inference/4a_expected/outputs/results/thrust_expected_result.json`
- `phase4_inference/4a_expected/outputs/results/thrust_validation.json`
- `phase4_inference/4a_expected/outputs/results/thrust_systematics.json`
- `phase4_inference/src/p4a_expected_thrust.py`
- Phase 3 corrected-scope thrust/selection context in `SELECTION.md`,
  `SELECTION_CORRECTED_SCOPE.md`, and relevant JSON handoff files
- `experiment_log.md`
- `regression_log.md`

The requested legacy path `phase4_inference/4a_expected/results/` does not
exist in this repository layout; Phase 4a result JSONs are under
`phase4_inference/4a_expected/outputs/results/`.

## Evidence Summary

Phase 4b v2 fixed the D19 sample-scope problem. The primary validation
partition is `peak`, and `all_scan` is cross-check only. The same fixed 10
percent split is preserved, with selected-key digest
`835d24b1caca6aa95fc5ad0ad5caa19c`, and the no-tuning contract records no
post-10 percent changes to correction factors, covariance, systematic sizes,
binning, or fit ranges.

The primary `peak` corrected-thrust validation still fails with chi2/ndf =
35.54895677015289/9, p = 4.7657858758371144e-05, max abs pull =
3.0181394759920512, pull RMS = 1.6181714745188653, two bins with abs pull > 2,
one bin with abs pull > 3, and status `review_required_chi2_alarm`.
`1994_near_peak` also fails with chi2/ndf = 38.14345019943581/9 and p =
1.642807796952022e-05. This exhausts the all-scan-only explanation.

The Phase 4b peak covariance decomposition shows data-stat-only chi2/ndf =
84.36905526717284/9, Phase 4a-model-only chi2/ndf =
78.52889622828032/9, and total chi2/ndf = 35.54895677015289/9. The aggregate
Phase 4a model covariance contributes 85.44764927737998 percent of the total
reduced trace and must be decomposed into named sources.

Phase 4a currently uses a `t -> tgen` bin-by-bin response, response diagonal
fraction 0.5889609661206611, an NNLS alternative cross-check, a zero-impact
matched `tgenBefore - tgen` semantic comparison, total covariance with method
and semantic outer products, and reduced covariance chi2 with the final bin
dropped for the normalized-density constraint. The stress tests pass but are
overcovered for smooth deformations, so the observed peak residual motivates a
Phase 4a response/covariance audit.

## Ticket Produced

I wrote
`phase4_inference/4a_expected/review/regression/REGRESSION_TICKET_PHASE4A_FROM_4B_V2.md`.
The ticket assigns the next origin phase to Phase 4a response/covariance
modeling, distinguishes the fixed D19 sample-scope issue from the remaining
validation failure, scopes concrete fixer tasks, and keeps Phase 4c blocked.

## Files Modified

- Added `phase4_inference/4a_expected/review/regression/REGRESSION_TICKET_PHASE4A_FROM_4B_V2.md`
- Appended `regression_log.md`
- Added this session log

No code or analysis output artifacts were edited.
