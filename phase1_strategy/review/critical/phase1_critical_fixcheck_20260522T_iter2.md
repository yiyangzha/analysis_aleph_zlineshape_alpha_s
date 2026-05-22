# Phase 1 Critical Fix-Check: Lepton-Channel Recoverability Gate, Iteration 2

Reviewer: critical fix-check reviewer  
Date: 2026-05-22  
Artifact under review: `phase1_strategy/outputs/STRATEGY.md`  
Residual under review: `phase1_strategy/review/arbiter/phase1_arbiter_rereview_20260522T_iter1.md` finding 8

## Scope

This is a focused Phase 1 fix-check. I reviewed only whether the residual
Category B is resolved: the Phase 2/3 lepton-channel recoverability gate must
not rely on undefined "stable high-purity seed selections", and must define
objective candidate presence, purity/contamination, stability, marginal, and
fail criteria. I also checked whether the narrow edit introduced a new
Category A/B issue or circularity loophole.

Inputs read in full with complete-file fallback: `agents/critical_reviewer.md`,
`phase1_strategy/review/arbiter/phase1_arbiter_rereview_20260522T_iter1.md`,
`phase1_strategy/logs/fixer_phase1_iter2_20260522T.md`,
`phase1_strategy/outputs/STRATEGY.md`, `prompt.md`,
`methodology/06-review.md`, `methodology/03-phases.md`,
`conventions/extraction.md`, `experiment_log.md`, and `retrieval_log.md`.
No figures or PDFs exist for this Phase 1 fix-check.

## Verdict

**PASS for the focused fix-check.**

The residual Category B is resolved. The revised gate at
`phase1_strategy/outputs/STRATEGY.md:359` replaces the previous undefined
phrase with an operational rule. I find no new Category A or B issue in the
narrow edit, and no new circularity loophole.

## Evidence Matrix

| Required element | Evidence | Verdict |
|---|---|---|
| Old undefined gate removed | Text search finds the exact phrase "stable high-purity seed selections" only in the prior arbiter/fixer/log artifacts, not in the revised `STRATEGY.md`. In the strategy, the recoverability gate is now the operational row at `STRATEGY.md:359`. | Resolved |
| Candidate presence | `STRATEGY.md:359` requires every period entering nominal `R_l` to have e+e-, mu+mu-, and tau+tau- seed candidates with finite corrected seed rates and uncertainties. | Resolved |
| Purity/contamination evidence | `STRATEGY.md:359` requires each channel-period to have a purity or contamination estimate from MC truth labels if available, or otherwise from independent data sidebands/control regions. This is objective and source-qualified. | Resolved |
| Stability criterion | `STRATEGY.md:359` requires the per-period corrected seed rate or purity to satisfy chi2/ndf <= 3, or a pre-declared exact-binomial/toy GoF when chi2 is inappropriate. This is consistent with extraction-convention stability guidance that poor GoF, chi2/ndf > 3, is not a stable operating point (`conventions/extraction.md:131-135`). | Resolved |
| Link to closure/migration test | `STRATEGY.md:359` requires seed definitions sufficient to attempt the next-row four-channel migration/control-label closure, and `STRATEGY.md:360` requires split-sample closure pull < 2 sigma. This prevents a seed-only gate from being mistaken for final validation. | Resolved |
| Marginal state | The conditional action in `STRATEGY.md:359` defines marginal channels as having candidates and objective purity/contamination evidence, but 3 < chi2/ndf <= 5 or equivalent borderline GoF in a statistically weak period; such channels remain cross-checks unless calibration brings them to the pass threshold. | Resolved |
| Fail state and action | The fail action in `STRATEGY.md:359` covers no candidates, no objective purity/contamination estimate, no defensible stability test, chi2/ndf > 5 after attempted calibration, or inability to attempt closure; it triggers strategy revision and forbids quoting `R_l`, `N_nu`, and `alpha_s(M_Z)` as independent event-count measurements. | Resolved |

## New A/B and Circularity Check

I found no new blocking issue from the edit.

- The remaining uses of "high-purity" in `STRATEGY.md:108`, `STRATEGY.md:123`,
  `STRATEGY.md:131`, `STRATEGY.md:348`, and `STRATEGY.md:351` are descriptive
  control-sample or method-attempt language, not the recoverability pass
  condition. They are bounded by independent-control, closure, purity, or
  period-stability requirements nearby, so they do not recreate the residual
  Category B.
- The edited gate does not calibrate by assuming the final answer. Its
  purity/contamination sources are MC truth labels or independent data
  sidebands/control regions (`STRATEGY.md:359`), consistent with the
  calibration-independence requirement in `conventions/extraction.md:62-71`.
- The strategy still blocks the principal circularity risk: it forbids
  deriving luminosity from the same event counts and theory cross section
  (`STRATEGY.md:7`, `STRATEGY.md:312`) and requires a machine-readable
  independent luminosity/beam-energy table before absolute cross sections or
  lineshape measurements (`STRATEGY.md:159`, `STRATEGY.md:325`,
  `STRATEGY.md:365`). This is consistent with the extraction convention's
  warning that circular luminosity derivation is Category A when published
  luminosities exist (`conventions/extraction.md:216-241`).
- `STRATEGY.md:389` still says lepton-channel recoverability is unresolved.
  I do not classify this as a contradiction: the feasibility is correctly
  unresolved until Phase 2 inspects the archive, while the decision gate is
  now objectively specified.

## Findings

No Category A findings.

No Category B findings.

No Category C findings.

## Regression Audit

No Phase Regression trigger is present in this focused Phase 1 fix-check.
There are no Phase 1 validation-test results, extracted measurements,
systematic budgets, GoF toys, flat-prior bin exclusions, or figures to audit.
The relevant circularity check is addressed above, and the fix preserves the
strategy-revision fail action for unrecoverable lepton channels.

## Counts

- Category A: 0
- Category B: 0
- Category C: 0
