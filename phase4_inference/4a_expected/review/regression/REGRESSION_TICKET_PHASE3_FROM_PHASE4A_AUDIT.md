# Regression Ticket: Phase 3 From Phase 4a Audit

Created: 2026-05-24 UTC  
Raised by: Phase 4a regression fixer  
Origin recommended: Phase 3 selection / detector-level data-MC modeling  
Blocking: Phase 4b human gate and Phase 4c

## Trigger

Phase 4b v2 fixed the D19 sample-scope issue, but the D19-aligned `peak`
corrected-thrust validation still fails:

| Partition | Corrected chi2/NDF | p-value | Status |
| --- | --- | --- | --- |
| `peak` | 35.54895677015289/9 | 4.7657858758371144e-05 | `review_required_chi2_alarm` |
| `1994_near_peak` | 38.14345019943581/9 | 1.642807796952022e-05 | `review_required_chi2_alarm` |

The Phase 4a regression audit found that the detector-level tail difference is
already visible before the Phase 4a correction is applied, so further Phase 4a
covariance inflation or correction retuning would violate the no-tuning guard.

## Phase 4a Audit Outcome

The Phase 4a audit added named response, covariance, reduced-covariance, stress,
alternative-method, and detector-level cascade diagnostics:

- `thrust_response_diagnostics.json`: nominal `t` to `tgen` response diagonal
  fraction is 0.5889609661206611 and condition number is 11.985378155252175.
  The event-key matched `tgenBefore` cross-check is not promoted to nominal
  without archive semantic documentation.
- `thrust_covariance_decomposition.json`: included named sources reconstruct
  the total covariance exactly within serialized precision. Reduced-trace
  fractions are 0.23722846393181324 for MC statistical correction uncertainty,
  0.7627715360681867 for correction-method/migration uncertainty, and 0.0 for
  truth-branch semantics. The validation-only stress source has reduced-trace
  fraction 0.0998995774642234. No included source exceeds the 80% reduced-trace
  dominance threshold.
- `thrust_reduced_covariance_diagnostics.json`: the split-closure drop-final
  chi2 and sum-zero projection chi2 both equal 7.182718948116 within numerical
  precision, validating the normalization-constraint treatment.
- `thrust_regression_audit_from_4b.json`: records the 10% detector-level
  diagnostic only. It is explicitly not used for nominal Phase 4a model choices.

These checks do not justify changing Phase 4a correction factors, covariance
sizes, systematic magnitudes, binning, fit ranges, or method choice using the
10% data.

## Detector-Level Cascade Evidence

The frozen 10% data/MC detector-level ratios show the same tail deficit before
correction:

| Partition | Ratio 0.16-0.20 | Ratio 0.20-0.30 | Role |
| --- | --- | --- | --- |
| `peak` | 0.9344491250464941 | 0.9615299114614473 | primary D19-aligned validation |
| `1994_near_peak` | 0.931589151707906 | 0.9497182987614535 | response-matched subset diagnostic |

Phase 3 already reports selected detector-level thrust as poor diagnostic
modeling: normalized-shape chi2/ndf = 6.57 after the stored archive selection in
`phase3_selection/outputs/SELECTION.md`.

## Required Phase 3 Investigation

Open a Phase 3 regression before further Phase 4b approval. The investigation
should audit detector-level cascade conditions that can produce the observed
tail deficit, including:

- selected `t` branch semantics and whether the Phase 3 selected detector-level
  thrust distribution is the correct correction target;
- archive `passesAll` versus component-flag behavior and any period-dependent
  selection effects;
- data/MC energy, period, and sample-composition matching for the near-peak
  validation subset;
- detector-level modeling mismatches in the thrust tail and related event-shape
  variables;
- whether Phase 3 should mark thrust as unsupported for validation, introduce a
  documented detector-level conditioning requirement, or revise the selected
  sample definition before rerunning Phase 4a/4b.

The 10% data may diagnose the origin only. Do not tune selections, correction
factors, covariance sizes, systematic magnitudes, binning, fit ranges, or method
choice to improve the 10% validation p-value.

## Stop Point

This fixer stops at the Phase 3 cascade recommendation and does not modify Phase
3 code, artifacts, or selections. Phase 4b human gate and Phase 4c remain
blocked until Phase 3 regression, downstream reruns, and fresh review complete.
