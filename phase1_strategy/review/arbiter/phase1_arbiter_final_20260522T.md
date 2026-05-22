# Phase 1 Final Arbiter Review: ALEPH Z Lineshape Strategy

Arbiter: Phase 1 final arbiter after focused fix iteration 2  
Date: 2026-05-22  
Artifact: `phase1_strategy/outputs/STRATEGY.md`  
Prior arbiter: `phase1_strategy/review/arbiter/phase1_arbiter_20260522T_phase1.md`  
Prior re-review: `phase1_strategy/review/arbiter/phase1_arbiter_rereview_20260522T_iter1.md`  
Focused fix-check: `phase1_strategy/review/critical/phase1_critical_fixcheck_20260522T_iter2.md`

## Scope

I read `agents/arbiter.md` and followed its adjudication template. I also read the physics prompt, revised strategy, both prior arbiter decisions, the fixer iteration 2 log, the focused critical fix-check, previous Phase 1 re-reviews, `methodology/06-review.md`, the Phase 1 methodology context from `methodology/03-phases.md`, `conventions/extraction.md`, `experiment_log.md`, and `retrieval_log.md`.

The requested LEP RAG tools are still not exposed in this environment. I did not invent corpus results. This final adjudication relies on the revised strategy, the logged public-source retrieval history, methodology, conventions, and review artifacts.

Phase 1 produced no figures or PDF, so plot-validator, rendering, and PDF-specific red flags are not applicable.

## Verdict

**PASS.**

The only residual Category B from the previous arbiter was the undefined lepton-channel recoverability gate. Iteration 2 resolves it: the revised handoff row now requires channel-period seed candidates with finite corrected rates and uncertainties, objective purity or contamination estimates, a stability criterion of `chi2/ndf <= 3` or a pre-declared exact-binomial/toy GoF, defined marginal behavior for `3 < chi2/ndf <= 5`, and explicit failure conditions that trigger strategy revision and forbid quoting $R_\ell$, $N_\nu$, and $\alpha_s(M_Z)$ as independent archive measurements.

No unresolved Category A or B items remain from the Phase 1 review cycle. No Phase Regression trigger is present.

## Structured Adjudication Table

| # | Finding | Source | Their Cat | Final Cat | Rationale |
|---|---|---:|---:|---:|---|
| 1 | Initial validation-target blocker was resolved. | Prior arbiter, physics, critical, constructive | A then PASS | None | The revised strategy now gives cited numerical targets for $M_Z$, $\Gamma_Z$, $\sigma^0_\mathrm{had}$, $R_\ell$, $N_\nu$, and $\alpha_s(M_Z)$, and labels OPAL/L3 as method-context references only. No reviewer left an A/B issue open here. |
| 2 | Initial background/control strategy weakness was resolved. | Prior arbiter, physics, critical, constructive | B then PASS | None | The source-by-source table covers two-photon, four-fermion, cosmic, beam-gas/beam-wall, Bhabha t-channel/s-t interference, lepton mis-ID, and tau/hadron migration with control handles, normalization strategy, and uncertainty sources. |
| 3 | Initial generator/model-comparison weakness was resolved. | Prior arbiter, physics, critical, constructive | B then PASS | None | [D13] keeps archived ALEPH MC as the detector-level correction source and limits PYTHIA/HERWIG-style samples to model comparison unless detector simulation is found. Split-MC is labelled split-sample closure, not independent model validation. |
| 4 | Initial luminosity/beam-energy circularity risk was resolved for Phase 1. | Prior arbiter, physics, critical, constructive | B then PASS | None | [D1], [D8], and [D14] forbid derived luminosity for quoted measurements and require a machine-readable independent luminosity/beam-energy table before absolute cross sections or lineshape parameters are quoted. |
| 5 | Initial width and $\alpha_s$ formula-contract weakness was resolved for Phase 1. | Prior arbiter, physics, critical, constructive | B then PASS | None | The strategy fixes the width algebra, natural-unit conversion requirement, full-covariance propagation, and exact Phase 4a retrieval requirements for the $R_\ell \to \alpha_s(M_Z)$ inversion. |
| 6 | Initial downscope evidence weakness was resolved. | Prior arbiter, critical, constructive | B then PASS | None | The downscope table now lists concrete required attempts and failure criteria before accepting limitations for missing lepton labels, off-peak efficiency, generator comparisons, and data-driven lepton-ID controls. |
| 7 | Category C cleanup from the initial arbiter was resolved. | Prior arbiter, critical, constructive | C then PASS | None | The electron-channel nominal/cross-check boundary, split-sample closure wording, and pixi prose were updated consistently. |
| 8 | Residual undefined lepton-channel recoverability gate is resolved by iteration 2. | Prior arbiter re-review; focused critical fix-check | B then PASS | None | The old subjective phrase is no longer the gate. The revised row defines candidate presence, purity/contamination evidence, stability, marginal, and fail criteria. The focused critical fix-check found A=0, B=0, C=0 and no new circularity loophole. I independently verified the revised `STRATEGY.md` row. |
| 9 | Add a Phase 4a numerical smoke test for the width chain. | Physics re-review | C | C carry-forward | Valid non-blocking suggestion. Phase 4a should feed the ALEPH target vector/covariance through the implemented width transformation and check the derived invisible-width chain against the published target. |
| 10 | Preserve generator-level object-definition notes for PYTHIA/HERWIG comparisons. | Physics re-review | C | C carry-forward | Valid non-blocking suggestion. Phase 2/3 should record stable-particle, tau-decay, ISR/FSR, and visible-particle definitions for model-comparison samples. |
| 11 | Expand the reference-systematics comparison before Phase 4a. | Critical and constructive re-reviews | C | C carry-forward | Valid non-blocking suggestion. Phase 4a must build the required row-by-row completeness table comparing conventions, ALEPH, OPAL/L3 method context, and this analysis. |

No reviewer Category A/B finding is dismissed. No finding is treated as out of scope.

## Residual Gate Check

The previous arbiter required an operational lepton-channel recoverability gate. The revised strategy now states that, for every period entering nominal $R_\ell$:

- e+e-, mu+mu-, and tau+tau- seed candidates must exist with finite corrected seed rates and uncertainties;
- each channel-period must have an objective purity or contamination estimate from MC truth labels, or from independent data sidebands/control regions if truth labels are unavailable;
- the per-period corrected seed rate or purity must satisfy `chi2/ndf <= 3`, or a pre-declared exact-binomial/toy GoF when chi2 is inappropriate;
- a marginal channel is defined as having candidates and objective purity/contamination evidence but `3 < chi2/ndf <= 5` or equivalent borderline GoF in a statistically weak period;
- a failed channel is defined by no candidates, no objective purity/contamination estimate, no defensible stability test, `chi2/ndf > 5` after attempted calibration, or inability to attempt the next-row closure gate.

This is an operational Phase 1 gate. The fact that lepton-channel recoverability itself remains unknown until Phase 2 is not a contradiction; Phase 1's job is to define the objective decision rule, and it now does.

## Independent Regression and Checklist Audit

- Validation test failures without three documented remediation attempts: **not applicable**. Phase 1 has no validation tests or extracted results.
- Single systematic greater than 80% of total uncertainty: **not applicable**. No uncertainty budget exists yet.
- GoF toy distribution inconsistent with observed chi2: **not applicable**. No fits or toys exist yet.
- Flat-prior gate or bin exclusion greater than 50%: **not applicable**. No bin exclusions exist yet.
- Tautological comparison presented as independent validation: **not triggered**. The strategy labels split-MC as split-sample closure and blocks circular luminosity derivation through [D1], [D8], and [D14].
- Visually identical distributions that should be independent: **not applicable**. Phase 1 produced no figures.
- Result with greater than 30% relative deviation from a well-measured reference value: **not applicable**. Phase 1 defines validation targets but extracts no results.
- Binding [D] commitments traceability: **satisfied for Phase 1**. [D1]-[D14] are present and traceable to strategy text. The residual [D5]/handoff weakness identified in the previous arbiter has been repaired.
- Circular luminosity alarm: **guarded**. The strategy explicitly forbids deriving luminosity from the same event counts and theory cross section for any quoted measurement and requires a machine-readable independent luminosity/beam-energy table before absolute cross sections or lineshape parameters are quoted.
- Fit chi2 identically zero alarm: **not applicable**. No fit exists yet; the strategy specifically warns against the circular setup that would make such a fit algebraic.

No Phase Regression investigation is required.

## Category C Carry-Forward Notes

1. Phase 4a should include a numerical smoke test of the width and invisible-width transformation using the ALEPH validation vector and covariance.
2. Phase 2/3 should document generator-level object definitions for PYTHIA/HERWIG comparisons, including stable-particle, tau-decay, ISR/FSR, and visible-particle conventions.
3. Phase 4a should expand the reference-systematics comparison into the required row-by-row completeness table against conventions and reference analyses.

These are carry-forward suggestions, not Phase 1 blockers.

## Final Decision

PASS.
