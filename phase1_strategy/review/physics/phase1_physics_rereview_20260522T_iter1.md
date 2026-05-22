# Phase 1 Physics Re-Review: ALEPH Z Lineshape Strategy

Reviewer: Phase 1 physics reviewer, fresh re-review after fixer iteration 1  
Date: 2026-05-22  
Artifact: `phase1_strategy/outputs/STRATEGY.md`  
Previous arbiter verdict: `phase1_strategy/review/arbiter/phase1_arbiter_20260522T_phase1.md`  
Fixer log: `phase1_strategy/logs/fixer_phase1_iter1_20260522T.md`

## Verdict

**PASS from physics review.**

The revised strategy is physically sound for Phase 1. I find no Category A or Category B physics issues. The prior physics-relevant blockers are now addressed well enough to let the analysis proceed to Phase 2, with the caveat that the downstream executors must treat the new gates as binding commitments rather than prose.

No compiled PDF or figures exist for this Phase 1 artifact, so the mandatory figure inspection is not applicable.

## Re-Review of Fixer Targets

### Validation Targets

**Status: sound.** The strategy now gives a numerical validation target for every requested output: `M_Z`, `Gamma_Z`, `sigma0_had`, `R_l`, `N_nu`, and `alpha_s(M_Z)` in the validation table. The ALEPH same-experiment target is correctly separated from LEP/PDG external consistency targets, and OPAL/L3 are explicitly demoted to method-context references rather than ambiguous numerical targets. This fixes the prior validation-target blocker.

Evidence: `STRATEGY.md` lines 51-68, especially the complete target table and the method-context table.

### Background and Control Plan

**Status: sound.** The source-by-source plan now identifies the relevant reducible and instrumental backgrounds by channel, including two-photon, four-fermion, cosmic, beam-gas/beam-wall, Bhabha t-channel and s/t interference, lepton mis-ID, and tau/hadron migration. It also states the control or sideband handle, normalization route, and uncertainty source for each. The plan is not pretending to know residual fractions before Phase 2; it requires measured fractions per year/period/energy bin, which is the correct Phase 1 stance for archived ntuples.

Evidence: `STRATEGY.md` lines 71-109.

### Generator Comparison Contract

**Status: sound.** The revised contract keeps the archived ALEPH MC as the detector-level correction source and limits PYTHIA/HERWIG to model comparison or particle-level stress testing unless a detector-simulated alternative is found. That boundary is important and now explicit. The text also correctly prevents split-MC closure from being presented as independent generator validation.

Evidence: `STRATEGY.md` lines 133-145 and 277-280.

### Luminosity and Beam-Energy Gate

**Status: sound.** The machine-readable luminosity and beam-energy table is now a hard prerequisite for absolute cross sections and lineshape parameters. The recovery checklist has the right physics safeguards: ALEPH first, HEPData search, LEP EWWG checks, local run/energy/year matching, covariance labels, aggregate-only downscope, and exclusion before unblinding for unmatched bins. This closes the main circular-fit risk.

Evidence: `STRATEGY.md` lines 157-170 and the handoff gate at line 365.

### Formula Contract

**Status: sound.** The width algebra has the correct LEP pole relation and the correct dependence under lepton universality:

`sigma0_had = 12 pi Gamma_ee Gamma_had / (M_Z^2 Gamma_Z^2)`,
with `Gamma_had = R_l Gamma_ll`, giving
`Gamma_ll = Gamma_Z M_Z sqrt(sigma0_had,nat / (12 pi R_l))`.

The invisible-width chain, the required natural-unit conversion, and full-covariance propagation are explicit. The `R_l -> alpha_s(M_Z)` expression is still a dependency skeleton, but it is acceptable for Phase 1 because it requires the exact cited N4LO formula, electroweak inputs, quark-mass/singlet terms, and an independent implementation before any result is quoted. I also checked the width algebra with ALEPH-scale inputs and found no dimensional or sign problem.

Evidence: `STRATEGY.md` lines 187-259.

### Electron-Channel Boundary

**Status: sound.** The electron channel is now included in the nominal `R_l` average only if Bhabha t-channel and s/t-interference corrections and their covariance are implemented; otherwise it is a cross-check. That is the right physics boundary because a naive e+e- count would not be a clean s-channel leptonic width measurement.

Evidence: `STRATEGY.md` lines 82, 107, 323, and 364.

## Findings

### Category A

None.

### Category B

None.

### Category C

**C1. Add a Phase 4a numerical smoke test for the width chain.**  
The strategy has the correct formula contract, but Phase 4a should explicitly test the implemented module by feeding the ALEPH target vector and covariance into the width transformation and checking that it reproduces the published ALEPH invisible-width result within the expected precision. This is non-blocking because the current algebra is physically correct, but it would catch unit-conversion and covariance-wiring mistakes early.

Evidence: `STRATEGY.md` lines 187-231 define the width chain and full-covariance propagation.

**C2. Preserve generator-level object-definition notes when doing PYTHIA/HERWIG comparisons.**  
The independent generator plan is physically reasonable, but Phase 2/3 should record the stable-particle, tau-decay, ISR/FSR, and visible-particle definitions used in the particle-level comparisons. Without that, a later hadronization or tau/hadron migration difference could be partly a definition mismatch. This is not a blocker because the strategy already limits these samples to stress tests and model systematics, not detector efficiencies.

Evidence: `STRATEGY.md` lines 133-145 and 280.

## Publication-Readiness Assessment

As a Phase 1 strategy, I would approve this for the next phase. It does not overclaim what the archived data can support. The major physics risks - missing leptonic channels, single-energy detector MC, absolute luminosity recovery, Bhabha contamination in the electron channel, and exact `alpha_s` theory inputs - are now acknowledged as explicit gates with physically sensible failure modes.

The key downstream risk is process drift: if later phases quote absolute lineshape parameters without the luminosity/energy table, use particle-level PYTHIA/HERWIG as detector efficiency corrections, or include the electron channel without the Bhabha/s-t covariance, that would become a physics blocker. The Phase 1 strategy itself now guards against those failures.

## Category Counts

- Category A: 0
- Category B: 0
- Category C: 2
