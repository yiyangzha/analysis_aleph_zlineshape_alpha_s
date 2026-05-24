# Constructive Review: Hadronic Correction/Background and Off-Peak Acceptance Contracts

Date: 2026-05-24 UTC

Reviewer role: constructive reviewer. Repository instructions request
subagents with `model: "opus"`, but this spawn interface exposes no opus model
override. I proceeded under the inherited model and record this as a process
limitation, not a physics finding.

## Scope Reviewed

- `phase4_inference/4a_expected/outputs/HADRONIC_CORRECTION_CONTRACT.md`
- `phase4_inference/4a_expected/outputs/hadronic_correction_contract.json`
- `phase4_inference/4a_expected/outputs/HADRONIC_OFFPEAK_ACCEPTANCE.md`
- `phase4_inference/4a_expected/outputs/hadronic_offpeak_acceptance.json`

Context read:

- `prompt.md`
- `phase4_inference/CLAUDE.md`
- `phase4_inference/input_recovery/outputs/UNBLOCKING_REQUEST.md`
- `phase4_inference/4a_expected/outputs/HADRONIC_COVARIANCE_CONTRACT.md`
- `experiment_log.md`
- `/sandbox/work/jfc/src/agents/constructive_reviewer.md`
- Relevant review/convention context from `/sandbox/work/jfc/src/methodology/06-review.md`
  and `/sandbox/work/jfc/src/conventions/extraction.md`
- `phase4_inference/src/check_expected_artifact.py`

## Verdict

ITERATE for these targeted preparation contracts.

There are no Category A findings. There is one Category B finding: the
contracts and their checker do not explicitly encode the phase-transition
decision that this work authorizes source preparation only and does not
authorize Phase 4b, Phase 4c, a human-gate package, unblinding, or final
results. This review does not approve final results.

## A Findings

None.

## B Findings

1. **Encode the phase-transition stop directly in both contracts and in
   `p4a-check`.**

   The corrected continuation scope says the hadronic lineshape branch remains
   "active only as preparation" and final `M_Z`, `Gamma_Z`, or `sigma0_had`
   must not be quoted until all non-circular inputs, covariance, and model
   requirements are implemented and reviewed (`prompt.md:69-73`). The
   correction contract blocks final corrected cross sections and fitted
   parameters (`HADRONIC_CORRECTION_CONTRACT.md:89-91`), and the off-peak
   contract blocks final cross sections and off-peak correction activation
   (`HADRONIC_OFFPEAK_ACCEPTANCE.md:5`, `:95`). However, neither reviewed
   markdown contract states the required downstream decision in plain terms:
   continue source preparation only; do not proceed to Phase 4b or Phase 4c;
   do not prepare a human-gate package or unblind from these contracts.

   The guard gap is also machine-readable. `check_expected_artifact.py`
   requires the correction and off-peak contracts to contain non-final,
   candidate-only, and blocked-cross-section phrases (`check_expected_artifact.py:590-609`),
   but it does not require contract-local flags such as
   `continue_source_preparation_only: true`, `phase4b_authorized: false`,
   `phase4c_authorized: false`, `human_gate_authorized: false`, or
   `unblinding_authorized: false`.

   This is Category B because a future executor could misread
   `preparation_component_source_traced` or a recovered source candidate as a
   phase-gate improvement, especially with the older unblocking request still
   saying Phase 4b data validation remains invalid until broader inputs are
   recovered (`UNBLOCKING_REQUEST.md:8`, `:25-27`). The fix is small and
   should be made before PASS:

   - Add a compact decision table to both markdown contracts:
     `continue_source_preparation_only = yes`,
     `phase4b_authorized = no`, `phase4c_authorized = no`,
     `human_gate_or_unblinding_authorized = no`,
     `final_results_authorized = no`.
   - Add the same fields to both JSON payloads.
   - Update `p4a-check` to require those phrases and false booleans for these
     two contracts.

## C Findings

1. **Split the correction/background external request into deliverables with
   acceptance criteria.**

   The correction request is concrete enough to act on: it asks for official
   run-period mapping, local archive metadata, run-number namespace/conversion,
   prescale/skim semantics, indicative-row treatment, Ref. 41 or equivalent
   covariance metadata, selection-equivalence or closure documentation, source-
   specific background applicability, and uncertainty/correlation treatment
   (`HADRONIC_CORRECTION_CONTRACT.md:85-87`). A future handoff would be more
   robust if the request were split into separate deliverables, each with an
   "accepted when" condition: period mapping, local schema denominator,
   Table 9 selection-equivalence closure, background central values/units, and
   source-level covariance.

2. **Mirror the off-peak request's central-value specificity in the
   correction/background request.**

   The off-peak request explicitly asks for correction central values by scan
   point or a validated energy parameterization, statistical and systematic
   uncertainties, and covariance/correlation treatment
   (`HADRONIC_OFFPEAK_ACCEPTANCE.md:97-99`). The correction/background request
   asks for applicability and uncertainty/correlation metadata, but should also
   ask explicitly for the central efficiency/background values, units, and
   denominator convention to be delivered in a row-mapped machine-readable
   form before activation.

## Constructive Checks

The preparation/final boundary is mostly strong. The correction contract keeps
every published correction/background component candidate-only and marks each
as `blocked_for_final_cross_sections` (`HADRONIC_CORRECTION_CONTRACT.md:25-30`,
`:75-77`). It also forbids deriving correction factors, efficiencies,
background normalization, archive fractions, luminosity, or acceptance factors
from Table 21 agreement or local implied archive fractions
(`HADRONIC_CORRECTION_CONTRACT.md:83`).

The off-peak contract is similarly conservative. It states that it does not
quote final corrected cross sections or final lineshape parameters and does
not activate an off-peak correction (`HADRONIC_OFFPEAK_ACCEPTANCE.md:5`). Its
local coverage diagnostic is explicitly diagnostic-only, with Table 21
agreement, implied archive fractions, and selected-rate ratios not used to
infer an acceptance correction (`HADRONIC_OFFPEAK_ACCEPTANCE.md:22`). The
activation contract requires schema-matched off-peak detector MC or an
explicitly schema-matched acceptance model, selection-equivalence or closure,
uncertainties/covariance, and independence from Table 21/archive-fraction
targets (`HADRONIC_OFFPEAK_ACCEPTANCE.md:79-95`).

The next external requests are actionable, with the B finding focused on
phase-gate hardening rather than missing physics content. The correction
request is broad but names the missing objects; the off-peak request is a
good model of what a fully actionable request looks like because it specifies
schema/file mapping, generated-to-selected denominator, period mapping,
selection-equivalence or closure, central values or parameterization,
uncertainties, and covariance.

## Regression Checklist

- Validation test failures without three documented remediation attempts: no
  new validation result is accepted by these contracts.
- Single systematic > 80% of total uncertainty: not applicable; no final
  uncertainty budget is built.
- GoF toy distribution inconsistent with observed chi2: not applicable; no
  fit is performed.
- Flat-prior gate excluding > 50% of bins: not applicable.
- Tautological comparison presented as independent validation: no. Both
  contracts explicitly forbid Table 21/archive-fraction circular corrections.
- Visually identical distributions that should be independent: not applicable;
  no figures are reviewed here.
- Result > 30% from a well-measured reference value: not applicable; no
  physics result is quoted.
- Binding Phase 1 commitments silently replaced: no evidence in these
  targeted contracts; anti-circularity and no-final-result commitments are
  preserved.
- Fit chi2 identically zero: not applicable; no fit is performed.

No phase regression is triggered. Re-review is needed after the Category B
phase-transition guard is added.
