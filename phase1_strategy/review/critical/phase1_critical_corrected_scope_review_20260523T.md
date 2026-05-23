# Critical Review: Phase 1 Corrected-Scope Strategy Regression

Reviewer: Critical Reviewer  
Phase: Phase 1 strategy regression review after corrected scope  
Artifact under review: `phase1_strategy/outputs/STRATEGY.md`  
Verdict: **FAIL pending Category A fix**

## Scope Checked

I reviewed the corrected prompt, regression ticket, revised strategy, commitments tracker, experiment log, Phase 1 methodology, review protocol, and the extraction/unfolding conventions. This is a strict Phase 1 review, so I evaluate whether the revised strategy itself is complete enough to bind downstream work, not whether later phases might be able to fill in gaps.

## Positive Findings

- The stale broad-blocked conclusion has been removed from the revised strategy. The corrected prompt says the prior broad blocked conclusion was too strong and defines feasible hadronic lineshape, thrust unfolding, thrust alpha_s, and published-input-derived `N_nu`/`R_l` scope (`prompt.md:18-45`). The strategy now says independent four-channel reproduction remains blocked, but hadronic lineshape, thrust unfolding, thrust alpha_s, and published-input-derived `N_nu`/`R_l` are valid continuation goals (`phase1_strategy/outputs/STRATEGY.md:15`). This directly addresses the regression ticket requirement to separate blocked local four-channel/R_l/Gamma_l work from feasible hadronic/thrust work (`phase1_strategy/REGRESSION_TICKET.md:70-80`).
- D10 and D15 are coherent with the corrected scope. D10 now states that local `R_l`-based alpha_s remains blocked while thrust-based alpha_s is explicitly in scope (`phase1_strategy/outputs/STRATEGY.md:173`, `phase1_strategy/outputs/STRATEGY.md:392`). D15 now defines active success as hadronic lineshape, thrust unfolding, thrust alpha_s, and published-input-derived `N_nu`/`R_l` (`phase1_strategy/outputs/STRATEGY.md:397`). The commitments tracker reflects the same revised statuses (`COMMITMENTS.md:24`, `COMMITMENTS.md:29`).
- The strategy does not silently permit fabricated leptonic measurements. It states that local `R_l`, local `Gamma_ll`, local `N_nu`, and local `R_l`-based alpha_s remain blocked without additional lepton-channel inputs (`phase1_strategy/outputs/STRATEGY.md:34-36`, `phase1_strategy/outputs/STRATEGY.md:404`, `phase1_strategy/outputs/STRATEGY.md:412`, `phase1_strategy/outputs/STRATEGY.md:436`). The commitments tracker also records independent e/mu/tau counts and local `R_l`/`Gamma_l`/`N_nu`/`R_l`-alpha_s as blocked (`COMMITMENTS.md:36-38`).
- Hadronic lineshape feasibility is mostly not overstated. The strategy repeatedly conditions scan-dependent measurements on independent luminosities/energies, backgrounds, efficiency/acceptance corrections, covariance assumptions, and the single-energy MC limitation (`phase1_strategy/outputs/STRATEGY.md:59`, `phase1_strategy/outputs/STRATEGY.md:237`, `phase1_strategy/outputs/STRATEGY.md:390`, `phase1_strategy/outputs/STRATEGY.md:441`). This is consistent with the regression ticket's required provenance and feasibility boundaries (`phase1_strategy/REGRESSION_TICKET.md:199-219`).
- Input provenance categories are explicit enough to be usable downstream. D16 defines the four provenance labels, and the strategy provides a planned-input table mapping archived data, MC, published external inputs, and theory inputs to branches (`phase1_strategy/outputs/STRATEGY.md:221-233`, `phase1_strategy/outputs/STRATEGY.md:398`). The commitments tracker carries the same obligation (`COMMITMENTS.md:30`).

## Category A Findings

### A1. The active thrust branch violates Phase 1 unfolding and reference-method requirements by deferring the particle-level definition and detailed event-shape literature extraction.

The corrected scope makes thrust unfolding and thrust-based alpha_s active goals (`prompt.md:36-37`), and the strategy adopts them as active goals (`phase1_strategy/outputs/STRATEGY.md:5`, `phase1_strategy/outputs/STRATEGY.md:15`, `phase1_strategy/outputs/STRATEGY.md:173`). Once thrust is active, `conventions/unfolding.md` applies: it requires a precise particle-level definition, including included particles, phase space, ISR/FSR treatment, and lifetime threshold, and explicitly says this definition "must be stated in the strategy phase" (`/sandbox/work/jfc/src/conventions/unfolding.md:14-20`).

The revised strategy does not state that particle-level thrust definition. It instead says Phase 3/4 must provide it (`phase1_strategy/outputs/STRATEGY.md:207`) and the convention table says it will be implemented "before Phase 4a thrust results" (`phase1_strategy/outputs/STRATEGY.md:348`). That is a Phase 1 convention miss, not a downstream implementation detail.

The same problem appears for method parity and reference extraction. Phase 1 methodology requires method parity with published analyses and says the strategy must either commit to the same/better method or justify a simpler method with a published-method cross-check (`/sandbox/work/jfc/src/methodology/03-phases.md:207-223`). It also requires 2-3 reference analyses with published numerical results and uncertainties recorded in the strategy (`/sandbox/work/jfc/src/methodology/03-phases.md:227-233`). The unfolding convention requires reading at least two published analyses before choosing the correction method and documenting their correction method, response construction, validation tests, and dominant systematics (`/sandbox/work/jfc/src/conventions/unfolding.md:34-47`).

The strategy names event-shape references, but only as metadata and future work. It says Phase 4a must extract the detailed correction method, fit formula, binning, published numerical thrust results, and systematic program before quoting thrust alpha_s (`phase1_strategy/outputs/STRATEGY.md:79`). The rows for ALEPH and OPAL event-shape references likewise say detailed numbers, covariance, observables, perturbative order, and systematics must be extracted later (`phase1_strategy/outputs/STRATEGY.md:83-85`). The unfolding convention table then defers the correction-method choice to "after reference-method extraction" (`phase1_strategy/outputs/STRATEGY.md:349`) and says the literature requirement will be implemented later (`phase1_strategy/outputs/STRATEGY.md:352`).

This blocks Phase 1 PASS because the corrected strategy made thrust alpha_s part of the active success scope. A Phase 1 strategy cannot activate an unfolding measurement while postponing the observable definition, published-method extraction, and numerical reference targets that Phase 1 is required to define.

Required fix:

- Define the particle-level thrust observable in `STRATEGY.md`: particle inclusion, phase space, lifetime threshold/stable-particle convention, treatment of neutrinos, ISR/FSR, and whether the measurement is peak-only or uses scan data.
- Extract and tabulate at least two event-shape reference analyses at Phase 1 depth: correction/unfolding method, response construction, validation tests, dominant systematics, perturbative/hadronization treatment, fit ranges where available, and published thrust/alpha_s numerical targets with uncertainties.
- Make an explicit method-parity decision for the local thrust analysis: primary correction method, at least one alternative method cross-check, and why any deviation from ALEPH/OPAL published practice is acceptable.

## Category B Findings

None beyond A1. The remaining corrected-scope issues I checked are either adequately addressed or become downstream implementation obligations after the Phase 1 thrust definition/reference gap is fixed.

## Category C Findings

### C1. Clarify that the `R_l` validation target is conditional or external-derived, not an active local counting result.

The validation table says `R_l` is the "Binding target for the corrected counting-ratio extraction" (`phase1_strategy/outputs/STRATEGY.md:70`). Elsewhere the strategy correctly states local `R_l` is blocked and published `R_l` may enter only as an external-input-derived reference quantity (`phase1_strategy/outputs/STRATEGY.md:34`, `phase1_strategy/outputs/STRATEGY.md:389`, `phase1_strategy/outputs/STRATEGY.md:400`). To avoid downstream stale-scope confusion, revise the `R_l` table row to say the target is binding only for a future recovered local counting path and for labelled published-input-derived reference quantities.

## Regression Assessment

The revised strategy fixes the core D10/D15 regression: thrust alpha_s is in scope without being presented as an `R_l` substitute, and the fully independent lepton/R_l/Gamma_l branch remains blocked rather than fabricated. However, because thrust is now active, the strategy must satisfy the Phase 1 obligations for an unfolding/event-shape measurement. It currently does not. This is a Phase 1-local fix, not a new downstream regression trigger: fix the strategy before advancing to downstream re-execution.

## Final Verdict

**FAIL.** Resolve A1, then re-review. C1 can be handled in the same strategy edit without requiring a separate review if the arbiter agrees it is purely clarifying.
