# Phase 1 Arbiter: Corrected-Scope Regression Review

Role: Arbiter
Phase: Phase 1 corrected-scope regression review
Artifact: `phase1_strategy/outputs/STRATEGY.md`
Date: 2026-05-23

## Verdict

ITERATE.

The corrected strategy resolves the original broad-blocked-scope regression: it preserves the blocked independent local four-channel/R_l/Gamma_l path while making hadronic lineshape, thrust unfolding, thrust-based alpha_s, and labelled published-input-derived R_l/N_nu active continuation goals. However, the active thrust branch is not yet a Phase 1-complete unfolding strategy. The strategy defers the particle-level thrust definition, detailed event-shape reference extraction, numerical targets, and method-parity decision to later phases, despite `conventions/unfolding.md` requiring the particle-level definition in Phase 1 and `methodology/03-phases.md` requiring reference methods and published numerical results before Phase 4a.

The Phase 1 gate cannot pass until the Category A thrust-strategy gaps are fixed and re-reviewed. The Category B findings below also weaken the active corrected scope and must be addressed in the same fixer pass before PASS.

## Structured Adjudication Table

| # | Finding | Source | Their Cat | Final Cat | Rationale |
|---|---|---:|---:|---:|---|
| 1 | Corrected scope separates blocked local four-channel/R_l/Gamma_l work from feasible hadronic lineshape, thrust alpha_s, and labelled published-input-derived R_l/N_nu. | Physics, Critical, Constructive | PASS / positive | None | Accepted. `STRATEGY.md` lines 5, 15, 34-36, 173, and D10/D15 at lines 392 and 397 now align with `prompt.md` and the regression ticket. No fixer should revert this scope. |
| 2 | D10 and D15 are materially revised, and fabricated leptonic measurements remain forbidden. | Physics, Critical, Constructive | PASS / positive | None | Accepted. `COMMITMENTS.md` also records D10 and D15 as formally revised. The independent local lepton/R_l branch remains blocked unless concrete inputs are recovered. |
| 3 | Active thrust branch lacks the required Phase 1 particle-level thrust definition. | Critical, Constructive; Physics did not flag | A, A, PASS | A | Accepted at A. `conventions/unfolding.md` requires the particle-level definition to be stated in the strategy phase, including particle inclusion, phase space, ISR/FSR treatment, and lifetime threshold. The strategy instead says Phase 3/4 must provide the definition (`STRATEGY.md` lines 203-207), Phase 4a must first define the observable (line 315), and the convention table says this will be implemented before Phase 4a results (line 348). Because thrust alpha_s is active, this is not downstream implementation detail. |
| 4 | Event-shape references are named, but quantitative method extraction, numerical targets, and method-parity decision are deferred. | Critical, Constructive; Physics did not flag | A, A, PASS | A | Accepted at A. Phase 1 methodology requires method parity with references and published numerical results in the strategy (`methodology/03-phases.md` lines 207-233). `conventions/unfolding.md` requires reading at least two published analyses before choosing the correction method. The strategy states that only event-shape metadata are verified and detailed correction methods, fit formulae, binning, published numerical thrust results, and systematic programs will be extracted later (`STRATEGY.md` lines 79, 83-85, 352). |
| 5 | Active hadronic/thrust exploration plan is less specific than the blocked four-channel plan. | Constructive | B | B | Accepted at B. Phase 1 requires at least two approaches for Phase 3 or a validated infeasibility justification (`methodology/03-phases.md` lines 198-205). `STRATEGY.md` lines 129-149 give concrete approaches mostly for the conditional four-channel branch, while active hadronic scan grouping, hadronic efficiency correction, and thrust correction choices are described more as prerequisites than as a precommitted comparison plan. This is weaker than required but not A because the strategy does contain some active-scope gates and candidate correction obligations. |
| 6 | `aftercut` efficiency comparison to published luminosity times published cross section needs an explicit circularity guard. | Constructive, Physics | B, C | B | Accepted at B. `STRATEGY.md` line 377 says to quantify `aftercut` efficiency by comparing observed counts to published luminosity times cross section. The artifact has D1 and other anti-circularity guards, but this line could still be misread as a central calibration path. `conventions/extraction.md` requires calibration independence and treats circular luminosity/cross-section derivations as Category A in implementation. At Phase 1, the fix is a B-level wording and decision guard. |
| 7 | Published-input-derived R_l/N_nu quantities need an anti-tautology comparison rule. | Constructive; related Physics C and Critical C | B, C, C | B | Accepted at B. The strategy correctly labels published-input-derived quantities as non-independent, but the validation target table still calls R_l a binding target for the corrected counting-ratio extraction (`STRATEGY.md` line 70) and N_nu/R_l comparisons could become formula reproductions if they use the same publication as both input and comparison. `methodology/06-review.md` treats tautological comparisons presented as validation as a regression red flag. The Phase 1 strategy must precommit the independence classification for these comparisons. |
| 8 | R_l validation target wording should be conditional or external-derived, not an active local counting result. | Critical | C | C, folded into #7 | Valid, but #7 already requires the stronger anti-tautology and provenance-comparison rule. The table row should still be edited in the fixer pass. |
| 9 | Mixed-provenance N_nu or R_l-adjacent quantities should be labelled as mixed-provenance, not purely local or purely published. | Physics | C | C, folded into #7 | Valid. D16/D18 already establish provenance labels, so this is clarifying unless the later artifact presents the quantity as an independent validation. The fixer should add the explicit mixed-provenance label rule while addressing #7. |
| 10 | Hadronic-only background priority table, nominal lineshape fit path choice, and active `[A]` commitments should be clarified. | Constructive | C | C | Valid suggestions. These do not block Phase 1 by themselves, but the nominal path choice can be handled efficiently while fixing B1. Active commitments marked `[A]` in `COMMITMENTS.md` are acceptable for Phase 1 only if downstream gates treat them as binding prerequisites. |

## Regression Check

- Validation test failures without 3 documented remediation attempts: not applicable at Phase 1; no validation result is claimed.
- Single systematic > 80% of total uncertainty: not applicable at Phase 1.
- GoF toy distribution inconsistent with observed chi2: not applicable at Phase 1.
- Flat-prior gate excluding > 50% of bins: not applicable at Phase 1.
- Tautological comparison presented as independent validation: not yet claimed, but there is a credible Phase 1 risk for published-input-derived R_l/N_nu. This is adjudicated as B in finding #7 and must be fixed before PASS.
- Visually identical distributions that should be independent: not applicable; no Phase 1 figures.
- Result with > 30% relative deviation from a well-measured reference: not applicable; no result extracted.
- Binding commitments from strategy fulfilled: D10 and D15 are revised correctly, but D17 is not Phase 1-complete because the active thrust branch defers the particle-level definition and reference-method extraction. This is a local Phase 1 iteration, not a new downstream regression.
- Fit chi2 identically zero: not applicable at Phase 1.

No new regression ticket is required. The current issue is a Phase 1-local strategy completion failure within the ongoing corrected-scope regression.

## Fixer Instructions

Fix the Phase 1 strategy and `COMMITMENTS.md` non-destructively. Do not revert the corrected hadronic/thrust scope and do not reintroduce fabricated leptonic measurements.

Required Category A fixes:

1. Add a binding particle-level thrust definition in `STRATEGY.md`. It must specify particle inclusion, stable-particle/lifetime threshold, treatment of neutrinos, photons, ISR/FSR, acceptance/phase space, whether the result is peak-only or scan-inclusive, the normalized observable to fit (`T` or `1-T` and bin/range policy), and how this maps to the reconstructed branch available in the archive.
2. Extract at least two event-shape reference analyses at Phase 1 depth. The strategy must tabulate, for each reference: observable definition, correction/unfolding method, response construction, validation/closure tests, covariance treatment where available, dominant detector/hadronization/theory systematics, perturbative/hadronization treatment, fit range/order where available, and published thrust or alpha_s numerical targets with uncertainties. Then make an explicit local method-parity decision: primary thrust correction method, alternative method cross-check, and justification for any deviation from ALEPH/OPAL practice.

Required Category B fixes:

3. Add an active-scope Phase 3 comparison plan for hadronic scan grouping, hadronic efficiency/acceptance correction, and thrust correction/unfolding method. Include at least two options for each where feasible and define quantitative metrics such as closure pull, stress-test p-value, covariance condition, data/MC input quality, fit GoF, and stability of M_Z, Gamma_Z, sigma0_had, and thrust alpha_s.
4. Rewrite the `aftercut` efficiency comparison language so published cross-section back-substitution is only a diagnostic or explicitly external-input-calibrated reproduction. The nominal efficiency/correction path must come from detector MC, cited ALEPH detector corrections, or independently calibrated controls, with no final-target circularity.
5. Add an anti-tautology rule for published-input-derived and mixed-provenance R_l/N_nu quantities. Every such comparison must list inputs used and classify comparisons as independent, partially correlated, or tautological/formula reproduction. Same-source reproduction must not be presented as independent validation.

Optional Category C edits to include if low-cost:

6. Change the validation-target table wording for R_l and N_nu so it is conditional on a recovered local counting path or explicitly labelled as external/mixed-provenance reference reproduction.
7. Add a compact active hadronic-background priority table and state the nominal hadronic lineshape fit path: corrected cross-section points followed by pseudo-observable fit, or direct fit to corrected counts with luminosity/efficiency/background nuisance terms.

After the fixer writes the revised artifacts, run a fresh Phase 1 re-review focused on these findings before advancing.

Final verdict: ITERATE.
