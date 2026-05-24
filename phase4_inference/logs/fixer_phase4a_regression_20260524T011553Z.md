# Phase 4a Regression Fixer Session

Session: `fixer_phase4a_regression_20260524T011553Z`  
Start: 2026-05-24T01:15:53Z  
Ticket: `phase4_inference/4a_expected/review/regression/REGRESSION_TICKET_PHASE4A_FROM_4B_V2.md`

## Process Boundary

Repository instructions require subagents to run with `model: "opus"`, but
this tool invocation exposes no model override. This fixer proceeds with the
available inherited model under the user-approved limitation.

The Phase 4b 10 percent data are diagnostic-only for this fix. I will not
tune correction factors, covariance sizes, systematic magnitudes, binning,
fit ranges, or method choice to improve the 10 percent validation p-value.
Nominal Phase 4a choices must come from MC closure, response conditioning,
documented branch semantics, published/reference methodology, or predeclared
MC-only diagnostics.

## Planned Finding Groups

1. Response semantics, covariance decomposition, reduced-covariance, and
   stress/alternative-method audit in Phase 4a JSONs and checks.
2. Phase 4a regression figures and `INFERENCE_EXPECTED.md` propagation.
3. Downstream Phase 4b consumer check, or Phase 3 cascade recommendation if
   the detector-level audit identifies the origin upstream.

## Execution Summary

Completed: 2026-05-24T01:54:36Z

- Added Phase 4a response diagnostics, named covariance-source decomposition,
  reduced-covariance basis checks, stress/alternative-method diagnostics, and a
  detector-level cascade audit. The nominal Phase 4a correction and covariance
  choices remain MC-only and were not tuned to the 10 percent validation result.
- Regenerated Phase 4a JSON outputs, figures, figure captions, and
  `INFERENCE_EXPECTED.md`. The artifact now records the response semantics
  guard, named covariance decomposition, normalization-constraint audit, and
  detector-level cascade diagnostic.
- Verification passed with `pixi run p4a-thrust`, `pixi run p4a-status &&
  pixi run p4a-plots && pixi run p4a-artifact && pixi run p4a-check`.
- The audit recommends Phase 3 regression. The detector-level peak tail deficit
  is already present before correction: ratios are 0.9344491250464941 in
  0.16-0.20 and 0.9615299114614473 in 0.20-0.30. The 1994 near-peak diagnostic
  ratios are 0.931589151707906 and 0.9497182987614535. No Phase 3 files were
  changed.

Follow-up ticket:
`phase4_inference/4a_expected/review/regression/REGRESSION_TICKET_PHASE3_FROM_PHASE4A_AUDIT.md`.
