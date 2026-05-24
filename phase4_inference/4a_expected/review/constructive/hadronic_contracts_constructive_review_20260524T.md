# Constructive Review: Hadronic Covariance and ISR Model Contracts

Date: 2026-05-24 UTC

Reviewer role: constructive reviewer. Repository instructions request
subagents with `model: "opus"`, but this spawn interface exposes no opus model
override. I proceeded under the inherited model and treat that as a process
limitation, not a physics finding.

## Scope Reviewed

- `phase4_inference/4a_expected/outputs/HADRONIC_COVARIANCE_CONTRACT.md`
- `phase4_inference/4a_expected/outputs/hadronic_covariance_contract.json`
- `phase4_inference/4a_expected/outputs/HADRONIC_ISR_MODEL_CONTRACT.md`
- `phase4_inference/4a_expected/outputs/hadronic_isr_model_contract.json`

Context read:

- `prompt.md`
- `phase4_inference/CLAUDE.md`
- `phase4_inference/4a_expected/outputs/HADRONIC_CONTINUATION.md`
- `phase4_inference/input_recovery/outputs/UNBLOCKING_REQUEST.md`
- `experiment_log.md`
- `agents/constructive_reviewer.md`
- Relevant Phase 4a/review/convention excerpts from `methodology/03-phases.md`,
  `methodology/06-review.md`, and `conventions/extraction.md`

## Verdict

PASS for these targeted preparation contracts.

This review does not approve final results, Phase 4b validation, Phase 4c, or
any final `M_Z`, `Gamma_Z`, `sigma0_had`, `R_l`, `N_nu`, or `alpha_s` result.
The reviewed artifacts are correctly framed as preparation/readiness contracts.

## A Findings

None.

## B Findings

None.

## C Findings

1. **Add explicit machine-readable phase-transition guards.**

   The prose decision state is clear, and the covariance JSON has
   `final_fit_unblocked: false` plus `no_final_results`. The ISR JSON has
   `blocked_for_final_fit: true`, `fit_performed: false`, and
   `final_results_quoted: false`. To prevent future automation from treating
   these contracts as a phase gate, add explicit booleans to both JSON payloads:
   `phase4b_authorized: false`, `phase4c_authorized: false`, and
   `continue_preparation_only: true`. This is clarity hardening, not a blocker,
   because the current prose and status fields already forbid final use.

2. **Give each external request an acceptance test.**

   The current requests are actionable enough for a human: Ref. 41/full
   covariance, run-period mapping, local ROOT denominator semantics, Table 9
   applicability, Table 2 convention, and ZFITTER/TOPAZ0-equivalent machinery
   are all named. The next iteration would be harder to misuse if each request
   also had a short "accepted when" clause. Examples: Ref. 41 is accepted only
   when row labels, covariance blocks, units, and correlation conventions can be
   mapped to the Table 4 scan rows; the ISR implementation is accepted only
   when it reproduces ALEPH/ZFITTER reference cross sections or published
   validation targets within a stated tolerance.

3. **Mirror the preparation/final-fit boundary in a compact decision table.**

   `HADRONIC_COVARIANCE_CONTRACT.md` already has a readiness table, and
   `HADRONIC_ISR_MODEL_CONTRACT.md` has status and authorized-future tables.
   A shared three-row decision table would reduce downstream ambiguity:
   `continue_preparation = yes`, `run_10_percent_data_validation = no`,
   `quote_final_lineshape_parameters = no`. This should appear in both markdown
   contracts and be serialized in both JSON files.

## Boundary Check

The preparation/final-fit boundary is clear enough for PASS.

- The covariance contract status is
  `partial_covariance_contract_recovered_not_fit_ready`, and its final-fit
  statement says it activates only preparation-level selected-count and
  luminosity source matrices and does not unblock final corrected cross
  sections, final fit covariance, or final `M_Z/Gamma_Z/sigma0_had` results.
- The covariance JSON records `final_fit_unblocked: false` and
  `no_final_results` fields forbidding final covariance construction, count-
  derived luminosity, Table 21 archive-fraction calibration, and quoted
  lineshape parameters.
- The ISR contract records `blocked_for_final_fit: true`,
  `toy_sanity_only: true`, `fit_performed: false`, and
  `final_results_quoted: false`.
- The ISR JSON anti-tautology guard explicitly forbids fitting local archived
  data or published Table 21 data and deriving luminosity or efficiency from
  published cross sections.

## External Request Check

The next external requests are actionable. They identify concrete missing
objects rather than vague "more information":

- ALEPH Ref. 41 / ALEPH 99-086 / PHYSIC 99-033 or equivalent full covariance.
- Official 1990-1995 Z-scan run-period mapping and treatment of indicative
  luminosity rows.
- Local ROOT file documentation connecting `RunNo`, file names, `Energy`
  metadata, period labels, luminosity denominators, and sampling/prescale
  semantics.
- Selection-equivalence or closure evidence for applying EP-99-104 Table 9
  corrections to the compact aftercut archive.
- Resolution of the Table 2 superscript-square beam-energy convention.
- A maintained ZFITTER/TOPAZ0-equivalent or officially reviewed LEP radiator
  and electroweak correction module.

The C-level improvement above is to add acceptance criteria for each request,
so that future agents can mark a request recovered only when the usable
interface is proven.

## Decision-State Check

The decision after these contracts is obvious:

- Continue hadronic lineshape preparation.
- Do not proceed to Phase 4b or Phase 4c from these contracts.
- Do not quote final lineshape parameters or any local leptonic, `R_l`,
  `N_nu`, or `R_l`-based `alpha_s` result.
- Keep D19 thrust paths downscoped as stated in the continuation context.

## Regression Checklist

- Validation test failures without three documented remediation attempts: no
  new validation failure in these contracts.
- Single systematic >80% of total uncertainty: not applicable; no final
  uncertainty budget is built.
- GoF toy distribution inconsistent with observed chi2: not applicable; no
  fit is performed.
- Flat-prior gate excluding >50% of bins: not applicable.
- Tautological comparison presented as independent validation: no. The
  artifacts explicitly forbid Table 21 or local-count circular calibration.
- Visually identical distributions that should be independent: not applicable.
- Result >30% from well-measured reference: not applicable; no result quoted.
- Binding Phase 1 commitments silently replaced: no evidence in these targeted
  contracts; the contracts preserve the anti-circularity and no-final-fit
  commitments.
- Fit chi2 identically zero: not applicable; no fit is performed.

## Final Assessment

These contracts strengthen the hadronic branch by converting broad blockers
into explicit preparation artifacts while preserving the final-fit stop. The
remaining work is request/guard polish at Category C level, not a blocker for
the contracts themselves.
