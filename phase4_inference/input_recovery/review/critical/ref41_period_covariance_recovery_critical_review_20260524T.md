# Critical Review: Ref. 41 Period/Covariance Recovery Extension

Date: 2026-05-24 UTC

Artifact under review:
`phase4_inference/input_recovery/outputs/ref41_period_covariance_recovery_20260524T.md`

Machine-readable artifact:
`phase4_inference/input_recovery/outputs/ref41_period_covariance_recovery_20260524T.json`

## Review Scope

This is a focused critical review of the Ref. 41 / ALEPH 99-086 /
PHYSIC 99-033 period-covariance source-recovery extension only. It is not a
full Phase 4b AN/PDF review. The reviewed extension creates no figures, no new
analysis scripts, and no final physics values.

Process limitation recorded: repository instructions require subagents with
`model: "opus"`, but this session's spawn/API surface does not expose an opus
model option. This review therefore cannot claim opus compliance. The artifact
itself records the same limitation at
`ref41_period_covariance_recovery_20260524T.md:26-31`.

## Evidence Checked

- The artifact status is explicitly `bibliographic_source_existence_only` at
  `ref41_period_covariance_recovery_20260524T.md:7-14`, and the JSON matches
  with `"executive_status": "bibliographic_source_existence_only"` at
  `ref41_period_covariance_recovery_20260524T.json:19`.
- The source-probe table qualifies old/current ALEPH URL probes as HTTP
  302/403/503 negative access evidence and qualifies the LAPP activity-report
  hit as bibliographic/source-existence evidence only at
  `ref41_period_covariance_recovery_20260524T.md:36-43`.
- The artifact states no actual complementary covariance package or equivalent
  official covariance/run-period package was recovered at
  `ref41_period_covariance_recovery_20260524T.md:13-14`. The JSON repeats this
  at `ref41_period_covariance_recovery_20260524T.json:174-175`.
- All six blocker update entries in the JSON have `passes: false` at
  `ref41_period_covariance_recovery_20260524T.json:180-220`.
- The markdown blocker table keeps exact period/luminosity mapping, full fit
  covariance, correction/background applicability, generated-to-selected
  efficiency, off-peak acceptance/MC, and ISR fit implementation non-passing
  at `ref41_period_covariance_recovery_20260524T.md:79-88`.
- Authorization remains closed in markdown: `actual_ref41_package_recovered`
  and `phase4b_execution_authorized` are false at
  `ref41_period_covariance_recovery_20260524T.md:90-103`. The JSON includes
  `blockers_promoted_to_passing=false`, `fit_covariance_created=false`,
  `phase4b_execution_authorized=false`, `event_shape_results_authorized=false`,
  `local_lepton_results_authorized=false`, and `alpha_s_authorized=false` at
  `ref41_period_covariance_recovery_20260524T.json:6-14`.
- The controlling readiness contract continues to mark Table 21 as
  validation-only at `PHASE4B_SCOPE_REOPEN_READINESS_20260524T.md:57-66`, and
  its blocker acceptance table keeps all six blockers false at
  `PHASE4B_SCOPE_REOPEN_READINESS_20260524T.md:79-88`.
- The readiness JSON reports `blockers_currently_passing_count: 0` at
  `phase4b_scope_reopen_readiness_20260524T.json:176`, and Table 21 remains
  `role: "validation_only"` with `table21_used_for_calibration: false` at
  `phase4b_scope_reopen_readiness_20260524T.json:234-235`.
- The experiment log records the same constraint: bibliographic evidence is
  not treated as blocker-resolving, exact mapping and covariance remain
  non-passing, and no final values or unauthorized products were produced at
  `experiment_log.md:1968-1986`.

## Narrow Verification Commands

I ran a narrow JSON guard assertion over:

- `phase4_inference/input_recovery/outputs/ref41_period_covariance_recovery_20260524T.json`
- `phase4_inference/4b_partial/outputs/results/phase4b_d22_readiness_extension_20260524T.json`
- `phase4_inference/4b_partial/outputs/results/phase4b_scope_reopen_readiness_20260524T.json`

The assertion checked that relevant authorization booleans remain false, that
all blocker pass flags remain false, and that Table 21 remains
validation-only where present. Output: `JSON guard assertions passed`.

I also ran `git diff --check`; it produced no output.

## Review Checks

1. Bibliographic/source-existence evidence is distinguished from actual Ref. 41
   package recovery: PASS. The LAPP evidence is explicitly limited to
   bibliographic/source-existence evidence, and the artifact states the
   covariance package was not recovered.
2. Exact period/luminosity mapping and full fit covariance remain non-passing:
   PASS. The markdown and JSON keep both blockers non-passing and do not
   promote any recovered source to an official package.
3. Table 21, corrections, fit covariance, and final fit inputs are not
   activated: PASS. The controlling readiness artifact keeps Table 21
   validation-only and forbids Table 21 use for calibration, correction,
   efficiency, covariance, or fit input.
4. Phase 4b execution, 10 percent validation, human gate, Phase 4c, full
   unblinding, final results, event-shape results, local lepton/R_l/Gamma_l/
   N_nu, and alpha-s authorization are avoided: PASS. The reviewed JSON and
   markdown authorization flags are false.
5. Markdown and JSON consistency: PASS. Status, package-recovery booleans,
   blocker pass flags, and authorization posture match across the reviewed
   markdown and JSON.
6. Six hadronic blockers remain non-passing: PASS. All six JSON blocker
   entries have `passes: false`; the readiness JSON has
   `blockers_currently_passing_count: 0`.
7. Source-probe records are plausible and appropriately qualified: PASS. HTTP
   403/503 and Cloudflare/CDS access failures are framed as negative access or
   negative search evidence, not source recovery. Indexed snippets are
   explicitly not treated as covariance recovery.
8. Regression checklist trigger introduced or hidden: PASS. The extension does
   not introduce validation results, systematics, GoF toys, flat-prior gates,
   independent-distribution comparisons, final fit values, or new physics
   comparisons. Existing blockers remain visible and non-passing.

## Regression Checklist

- Validation test failures without 3 documented remediation attempts: not
  applicable; no validation test was run in this source-recovery extension.
- Single systematic > 80% of total uncertainty: not applicable; no systematic
  budget was produced.
- GoF toy distribution inconsistent with observed chi2: not applicable; no GoF
  toy or fit result was produced.
- Flat-prior gate excluding > 50% of bins: not applicable.
- Tautological comparison presented as independent validation: not introduced.
  Table 21 remains validation-only and forbidden as calibration/input.
- Visually identical distributions that should be independent: not applicable;
  no figures or distributions were produced.
- Result with > 30% relative deviation from a well-measured reference: not
  applicable; no final or diagnostic physics result was produced.
- Binding strategy commitments silently replaced: not introduced by this
  scoped source-recovery extension. The six active hadronic blockers remain
  non-passing and no alternate fit path is promoted.
- Fit chi2 identically zero or numerically trivial: not applicable; no fit was
  created.

## Findings

### Category A

None.

### Category B

None.

### Category C

None.

## Verdict

PASS for the scoped Ref. 41 / period-covariance source-recovery extension.

This PASS does not authorize Phase 4b execution, 10 percent validation, the
human gate, Phase 4c, full unblinding, final hadronic lineshape results,
event-shape results, local lepton results, local `R_l`, local `Gamma_l`, local
`N_nu`, fit covariance, activated corrections, or alpha-s.
