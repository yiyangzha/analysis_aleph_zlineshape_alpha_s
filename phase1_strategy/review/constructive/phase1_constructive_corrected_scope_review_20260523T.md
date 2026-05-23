# Constructive Review: Phase 1 Corrected-Scope Strategy Regression

Reviewer role: constructive reviewer  
Artifact reviewed: `phase1_strategy/outputs/STRATEGY.md`  
Regression context: `prompt.md`, `phase1_strategy/REGRESSION_TICKET.md`, `COMMITMENTS.md`  
Verdict: **ITERATE**

## Overall Assessment

The corrected strategy is substantially stronger than the stale broad-blocked scope. It now explicitly keeps independent local e+e-, mu+mu-, tau+tau-, local `R_l`, local `Gamma_l`, local `N_nu`, and local `R_l`-based `alpha_s` blocked unless new inputs are recovered, while making hadronic lineshape, thrust unfolding, thrust-based `alpha_s`, and published-input-derived `R_l`/`N_nu` active continuation goals (`STRATEGY.md` lines 13-17, 383-400). That satisfies the central regression-ticket requirement not to fabricate leptonic measurements and not to stop the hadronic analysis.

However, two active-scope items are still under-specified enough to mislead downstream executors. The strategy defers a particle-level thrust definition even though the unfolding convention requires it in Phase 1, and it defers quantitative event-shape reference extraction even though Phase 1 methodology requires published numerical reference results before Phase 4a. These are blocking for a thrust `alpha_s` branch intended to proceed beyond planning.

## Category A Findings

### A1. The active thrust measurement lacks the required Phase 1 particle-level definition

Evidence:

- `conventions/unfolding.md` requires a precise particle-level definition to be stated in the strategy phase and held fixed throughout: particle inclusion, phase space, ISR/FSR treatment, and lifetime threshold (lines 14-19).
- The corrected strategy instead says Phase 3/4 must provide the particle-level definition before the thrust branch can quote a result (`STRATEGY.md` lines 203-210), and the convention table says the definition will be implemented before Phase 4a thrust results (`STRATEGY.md` line 348).
- The thrust contract repeats that Phase 4a must first define the observable (`STRATEGY.md` lines 313-315).

Why this blocks advancement:

The particle-level definition determines what is being unfolded and what theory prediction can be compared. Letting Phase 3 or Phase 4a choose it later creates a silent observable-definition degree of freedom after exploration has seen the data/MC behavior. That violates the unfolding convention and weakens the corrected scope: thrust-based `alpha_s` is active, so its observable must be fixed now or explicitly downscoped to “planned but not yet active.”

Required fix:

Add a Phase 1 binding thrust particle-level definition, including at minimum visible vs all stable particles, treatment of neutrinos and photons, lifetime threshold, acceptance/phase space, ISR/FSR convention, normalization, and whether the fitted variable is `T`, `1-T`, or a binned range. If the existing archive cannot support the preferred ALEPH definition, state the alternate definition and its reference/theory implications now.

### A2. Event-shape reference analyses are named but their quantitative methods and numerical targets are deferred

Evidence:

- Phase 1 methodology requires 2-3 reference analyses, tabulated systematic programs, and extracted published numerical results before Phase 4a (`methodology/03-phases.md` lines 207-233). Review completeness rules make omissions without justification Category A (`methodology/06-review.md` lines 301-304).
- The strategy lists ALEPH/OPAL event-shape references but explicitly says only metadata are verified and that detailed correction method, fit formula, binning, published numerical thrust results, and systematic program must be extracted later (`STRATEGY.md` lines 79-85).
- The unfolding convention requires reading at least two published analyses before choosing the correction method and documenting correction method, response construction, validation tests, and dominant systematics (`conventions/unfolding.md` lines 34-49).

Why this blocks advancement:

The thrust branch is now an active measurement branch, not a speculative future add-on. Downstream executors need the published thrust alpha_s values, fit ranges, correction methods, and dominant systematic sources as binding method-parity targets before designing the response, stress tests, covariance, and theory comparison. Deferring that extraction to Phase 4a risks method drift and leaves reviewers without quantitative validation targets.

Required fix:

For at least two event-shape references, add a table with the observable, particle-level/correction definition, correction/unfolding method, response construction, validation checks, dominant systematics, fit theory/order/range, and published `alpha_s(M_Z)` or thrust-distribution numerical targets with uncertainties. If a source cannot be fully extracted, replace it or document why the thrust branch cannot yet quote `alpha_s`.

## Category B Findings

### B1. The active hadronic selection/extraction exploration plan is thinner than the blocked four-channel plan

Evidence:

- Phase 1 requires a selection exploration plan with at least two approaches to try in Phase 3, or a validated infeasibility justification (`methodology/03-phases.md` lines 198-206).
- The strategy’s named approaches A/B/C are primarily four-channel approaches that are conditional on recovered lepton inputs (`STRATEGY.md` lines 129-149).
- For the active hadronic/thrust path, the strategy gives required outputs and candidate unfolding methods (`STRATEGY.md` lines 194-210, 349-351), but it does not give the same concrete “try both and compare by these metrics” plan for hadronic scan grouping, hadronic efficiency correction, or thrust correction method.

Impact:

Phase 3 could default to one convenient scan grouping or correction method without a precommitted comparison. The strategy partially mitigates this with operating-point stability and alternative-method rows, so this is not as severe as A1/A2, but the active scope deserves the same exploration discipline as the blocked four-channel branch.

Suggested fix:

Add a short active-scope comparison plan, for example: energy-value binning vs published-run/period mapping for hadronic yields; MC efficiency-only vs published/ALEPH-correction constrained efficiency; bin-by-bin correction vs iterative unfolding or matrix unfolding for thrust. Define metrics: closure pull, stress-test p-value, covariance condition, data/MC input quality, fit GoF, and stability of `M_Z`, `Gamma_Z`, `sigma0_had`, and thrust `alpha_s`.

### B2. The “aftercut efficiency from published cross section” language needs a circularity guard

Evidence:

- The systematic plan says to quantify `aftercut` efficiency by comparing observed hadronic counts to published luminosity times cross section where possible (`STRATEGY.md` line 377).
- The same artifact correctly forbids circular luminosity derivation and final-target-dependent calibration (`STRATEGY.md` lines 7, 329-330, 383, 396).

Impact:

As written, a downstream executor could interpret the published cross-section comparison as a calibration input to the hadronic lineshape fit. That would be circular if the same published lineshape or cross sections are later used as validation targets. The intent appears to be diagnostic or an external consistency bound, but the line should say so explicitly.

Suggested fix:

Clarify that published cross-section comparisons may be used only as diagnostics or as cited external detector-correction inputs when the correction is independent of the fitted target. The nominal efficiency should come from detector MC, published ALEPH selection-efficiency corrections, or independently calibrated control quantities, with any reference-cross-section back-substitution labelled non-nominal.

### B3. Published-input-derived `R_l`/`N_nu` needs an anti-tautology comparison rule

Evidence:

- The strategy correctly states that published-input-derived `R_l` and `N_nu` are reference quantities only, not local independent measurements (`STRATEGY.md` lines 15, 34-35, 398-400, 443).
- The validation-target table still labels ALEPH/LEP `N_nu` as binding targets for the derived invisible-width result (`STRATEGY.md` line 71).

Impact:

If the derived quantity uses the same published values as inputs and is then compared to the same publication’s derived `N_nu`, the comparison is an algebra/reproduction check, not independent validation. The strategy should prevent later AN prose from overstating such agreement.

Suggested fix:

Add a rule that published-input-derived quantities must state which inputs were used and whether each comparison is independent, partially correlated, or tautological. Same-source reproduction should be labelled “formula/provenance reproduction,” while independent validation should use a source not used in the derivation or an explicit covariance-aware comparison.

## Category C Suggestions

- The background plan is broad and useful, but the active hadronic branch would benefit from a compact “hadronic-only priority” table separating two-photon, four-fermion, beam-gas/beam-wall, tau contamination, and preselection/trigger effects from the conditional lepton-channel migration program (`STRATEGY.md` lines 115-127).
- The strategy should state whether the hadronic lineshape branch aims for `sigma_had(s)` points first and then pseudo-observable fitting, or a direct fit to corrected counts with luminosity and efficiency nuisances. Both can be defensible, but downstream Phase 4 needs one nominal path plus a cross-check.
- `COMMITMENTS.md` is aligned with the corrected scope, but many active commitments are `[A]`. That is acceptable at Phase 1 regression, provided Phase 3 and Phase 4a re-execution treat them as binding and do not advance to 4b while any active prerequisite remains unresolved.

## Strengths To Preserve

- The no-fabrication guard is clear: local leptonic channels and local `R_l` remain blocked unless concrete inputs are recovered (`STRATEGY.md` lines 13-17, 412, 436-445).
- The provenance model is strong and should become a table in every downstream artifact (`STRATEGY.md` lines 221-235; `COMMITMENTS.md` D16-D18).
- The luminosity and beam-energy recovery contract is appropriately non-circular and concrete (`STRATEGY.md` lines 177-190).
- The systematic variation policy correctly forbids arbitrary conservative variations (`STRATEGY.md` lines 361-377).

## Regression Checklist

- Validation test failures without remediation attempts: not evaluated at Phase 1; no new validation results claimed.
- Single systematic > 80% of total uncertainty: not applicable at Phase 1.
- GoF toy distribution inconsistent with observed chi2: not applicable at Phase 1.
- Flat-prior gate excluding > 50% of bins: not applicable at Phase 1.
- Tautological comparison presented as independent validation: potential risk for published-input-derived `N_nu`/`R_l`; recorded as B3.
- Visually identical independent distributions: not applicable; no figures in Phase 1.
- Result > 30% relative deviation from reference: not applicable; no result quoted.
- Binding commitments fulfilled: D10/D15 are now formally revised; D16-D18 added. A1/A2 show active thrust commitments are not yet specific enough.
- Fit chi2 identically zero: not applicable at Phase 1.

## Final Recommendation

ITERATE before Phase 1 regression PASS. The corrected scope is directionally sound and should not revert to the broad blocked conclusion, but the active thrust branch needs a fixed particle-level definition and quantitative reference-analysis extraction before downstream execution can be trusted.
