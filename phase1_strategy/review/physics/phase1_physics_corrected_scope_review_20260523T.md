# Phase 1 Physics Review: Corrected Scope Regression

Reviewer: Physics reviewer  
Session: corrected scope review, 2026-05-23  
Artifact reviewed: `phase1_strategy/outputs/STRATEGY.md`  
Context reviewed: `prompt.md`, `phase1_strategy/REGRESSION_TICKET.md`, `COMMITMENTS.md`

## Verdict

PASS from the physics-review perspective.

I find no Category A or Category B physics issues in the revised Phase 1 strategy. The corrected strategy now makes the essential physics distinction that the fully independent four-channel ALEPH reproduction is blocked by the local `aftercut` ntuples, while the hadronic lineshape branch, thrust unfolding, thrust-based alpha_s branch, and published-input-derived R_l/N_nu branch remain feasible continuation goals.

No compiled PDF or figures exist for this Phase 1 strategy artifact, so figure inspection is not applicable in this review.

## Evidence for Approval

- Corrected scope is explicitly adopted. The strategy defines two active archive-supported branches: hadronic scan-yield/lineshape extraction and thrust/event-shape alpha_s, with published-input-derived R_l and N_nu labelled as derived/reference quantities rather than local four-channel measurements.
- The lepton-channel limitation is preserved rather than rationalized away. The strategy states that local e+e-, mu+mu-, tau+tau-, local R_l, local Gamma_l, local N_nu, and local R_l-based alpha_s remain blocked unless additional inputs are recovered.
- D10 and D15 are materially revised. D10 now separates the blocked local R_l alpha_s path from the active thrust-based alpha_s path. D15 now defines hadronic lineshape, thrust unfolding, thrust alpha_s, and published-input-derived N_nu/R_l as the active success scope while preserving the conditional four-channel objective if inputs are recovered.
- No fabricated leptonic measurements are introduced. The strategy repeatedly requires missing lepton counts, labels, efficiencies, backgrounds, and covariances before any local R_l branch can be quoted.
- Input provenance is now a binding part of the plan. The strategy requires every planned input to be labelled as archived data, MC, published external input, or theory input, and it decomposes mixed-source quantities before use.
- The hadronic lineshape plan has the right physics guardrails: independent luminosity and beam energy, no luminosity back-calculation from event counts, published/cited background inputs, MC-derived efficiency, ISR-convoluted Breit-Wigner or LEP-parity model, and covariance handling before quoting M_Z, Gamma_Z, or sigma0_had.
- The thrust alpha_s plan is physically distinct from R_l alpha_s and has the necessary prerequisites: particle-level thrust definition, response/efficiency correction, closure and stress tests, covariance construction, event-shape theory, nonperturbative/hadronization treatment, and reference-method parity.
- The systematic plan rejects arbitrary round-number variations and requires measured or cited uncertainties. This is especially important for background normalization, off-peak acceptance with single-energy MC, hadronization/model dependence, and perturbative event-shape theory.

## Findings

### Category A

None.

### Category B

None.

### Category C

1. Clarify downstream that the `aftercut` efficiency comparison to published luminosity times published cross section is a validation or diagnostic unless the resulting quantity is explicitly labelled as an external-input-calibrated reproduction. It should not become the central efficiency calibration for an independent hadronic cross-section measurement without a clear circularity guard.

2. When Phase 4 derives N_nu or R_l-adjacent quantities from a mixture of local sigma0_had and published R_l inputs, label them as mixed-provenance derived quantities, not fully independent local measurements and not purely published-input quantities.

## Publication-Readiness Assessment

As a Phase 1 strategy, this is now physics-approvable for downstream re-execution. It does not yet prove that the measurement will work: the decisive physics tests are still the luminosity/energy mapping, off-peak efficiency handling with single-energy MC, full-covariance lineshape fit behavior, thrust closure/stress tests, and event-shape theory/hadronization systematics. The strategy correctly treats those as prerequisites rather than assuming them away.

I would approve advancing from this corrected Phase 1 strategy into the revised Phase 3/4a work, with the Category C clarifications carried into downstream implementation.
