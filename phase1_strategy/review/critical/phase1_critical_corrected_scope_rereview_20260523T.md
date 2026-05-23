# Phase 1 Critical Corrected-Scope Re-review

Role: Critical reviewer  
Phase: Phase 1 corrected-scope re-review after arbiter ITERATE fix  
Artifact: `phase1_strategy/outputs/STRATEGY.md`  
Date: 2026-05-23

## Verdict

ITERATE.

The arbiter's substantive corrected-scope findings are almost entirely resolved: the strategy now makes hadronic lineshape and thrust alpha_s active goals, preserves the blocked independent four-channel/R_l/Gamma_l limitation, adds a binding thrust definition, extracts event-shape references, defines Phase 3 option comparisons, adds circularity and anti-tautology guards, and removes the stale broad-blocked conclusion. However, one blocking numeric-source issue remains in the new thrust definition.

## Remaining Category A Issue

### A1.1: The lifetime threshold in the binding thrust definition is not directly cited

`STRATEGY.md` line 42 defines stable particles as `c\tau > 10 mm`. This is a numeric constant entering the binding particle-level observable definition [D19]. The same line says this matches "standard LEP/Rivet stable-particle practice" but does not provide a citation for the 10 mm threshold itself. The nearby ALEPH 2004 Rivet-summary citation supports stable-particle/neutrino inclusion, but the strategy text does not cite a source for the 10 mm value.

This violates the analysis instruction that every number entering the analysis must come from a citable source and that uncited numeric constants are Category A at review. Fix by citing the exact reference defining the stable-particle lifetime threshold used by the event-shape implementation, or by revising the threshold to the value used in the cited reference implementation and citing that source.

## Arbiter Item Checks

### A1: Binding particle-level thrust definition

Mostly resolved, except for the uncited lifetime threshold above.

Evidence:

- Observable and normalization: `STRATEGY.md` line 40 defines `tau = 1 - T` and `(1/N_had) dN_had/dtau`.
- Peak vs scan scope: line 40 makes peak data nominal and scan-inclusive thrust a labelled cross-check after response closure.
- Particle inclusion: line 42 includes charged and neutral particles, photons, and neutrinos.
- Lifetime threshold: line 42 specifies `c tau > 10 mm`, but lacks a direct citation, producing A1.1.
- Phase space and ISR/FSR: line 44 requires full solid angle, ISR phase-space matching, and FSR photon inclusion.
- Reconstructed branch mapping: line 46 maps detector-level `Thrust` in `t` to `1 - Thrust`, with response from `tgen` or `tgenBefore`.
- Commitments: `COMMITMENTS.md` lines 33 and 68 mark [D19] and the precise particle-level definition complete for Phase 1.

### A2: Event-shape references and method-parity decision

Resolved.

Evidence:

- The strategy now extracts three event-shape references at lines 89-95: ALEPH 2004, OPAL 2005, and OPAL 2011.
- OPAL 2005 extraction includes observable definition, bin-by-bin correction formula, covariance/systematics, hadronization treatment, fit policy, and alpha_s targets at line 94.
- OPAL 2011 extraction includes detector-correction reuse, covariance treatment, theory/hadronization systematics, correction-factor range, and NNLO/NNLO+NLLA alpha_s targets at line 95.
- Method parity is explicit at lines 97-99: primary OPAL-style bin-by-bin correction, iterative/matrix unfolding as mandatory cross-check, moment-level fallback if binned unfolding is ill-conditioned, and diagnostic-only status for simpler mean-thrust or NLO-only alpha_s paths.
- `COMMITMENTS.md` lines 34 and 72 record [D20] and literature extraction from ALEPH 2004, OPAL 2005, and OPAL 2011.

### B Findings

Resolved.

Evidence:

- Active Phase 3 comparison plan: `STRATEGY.md` lines 156-164 compare hadronic scan grouping, hadronic efficiency/acceptance correction, and thrust correction/unfolding options with metrics including closure pull, stress-test p-value, covariance condition, data/MC input quality, fit GoF, and stability of `M_Z`, `Gamma_Z`, `sigma0_had`, and thrust alpha_s.
- Aftercut circularity guard: lines 204-206 define the nominal corrected-cross-section path using published luminosity, MC/cited/control-derived efficiency, and source-specific backgrounds; line 428 states published luminosity times published cross-section back-substitution is diagnostic or externally calibrated reproduction only and cannot set the central correction.
- Anti-tautology rule: lines 356-366 classify published-input and mixed-provenance comparisons as independent, partially correlated/mixed, or tautological/formula reproduction; same-source ALEPH transformations may only be labelled formula reproductions.
- Validation target wording: lines 80-81 label current-file `R_l` and `N_nu` targets as conditional, external-input, or mixed-provenance rather than independent local validation.
- Active background priority and nominal lineshape path: lines 143-150 provide a hadronic-background/correction priority table; lines 204-206 choose corrected cross-section points followed by a pseudo-observable fit as nominal, with direct corrected-count fit as cross-check when correlations are non-trivial.

### No stale broad-blocked conclusion or fabricated leptonic measurement

Resolved.

Evidence:

- Search found no stale phrases `success is not redefined`, `not redefine success`, `no independent alpha_s`, `hadronic-only result`, or `all expected physics outputs are null` in `STRATEGY.md`.
- The corrected scope is active in lines 13-15: independent local lepton-channel/R_l/Gamma_l reconstruction is blocked, but hadronic analysis is not blocked.
- Conditional lepton-channel text remains explicitly guarded: lines 168, 174, 249-257, 272, 458, and 528 condition e/mu/tau work on recovered inputs and do not claim a fabricated local leptonic measurement.

### Numeric targets in the new event-shape section

Partly resolved.

Evidence:

- Event-shape alpha_s numerical targets in lines 93-95 have inline citations to ALEPH/OPAL/arXiv sources.
- The uncited remaining numeric constant is the `c tau > 10 mm` stable-particle threshold at line 42, as classified in A1.1.

## Category Summary

- Category A: one remaining issue, A1.1 uncited stable-particle lifetime threshold.
- Category B: none remaining from the arbiter list.
- Category C: none.

No new phase regression ticket is needed. This is a local Phase 1 citation/source fix inside the current corrected-scope iteration.
