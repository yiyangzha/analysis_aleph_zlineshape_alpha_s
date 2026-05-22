# Phase 1 Physics Review: ALEPH Z Lineshape Strategy

Reviewer: Phase 1 Physics Reviewer  
Date: 2026-05-22  
Artifact reviewed: `phase1_strategy/outputs/STRATEGY.md`  
Physics prompt: `prompt.md`

## Inputs and Scope

I read `agents/physics_reviewer.md` in full and reviewed this artifact as a senior collaboration physics reviewer. I read `prompt.md` and `phase1_strategy/outputs/STRATEGY.md` in full. I did not read the methodology or conventions, consistent with the physics-review role.

No compiled PDF or figure files were present for Phase 1. The mandatory figure-inspection check is therefore not applicable to this strategy artifact. The strategy only lists planned flagship figures.

## Verdict

Physics verdict: PASS for Phase 1 strategy.

Finding counts:

| Category | Count |
|---|---:|
| A: must resolve | 0 |
| B: should address before PASS | 0 |
| C: suggestion | 5 |

There are no Category A or Category B findings. I would approve this Phase 1 strategy for progression to Phase 2 on physics grounds.

## Overall Physics Assessment

The strategy is physically sound and appropriately conditional. It correctly recognizes that an absolute Z-lineshape measurement cannot proceed without independent luminosity and beam-energy inputs. The decision in "Summary" and [D1], "The analysis will not derive luminosity from the same event counts and a theoretical cross section," is essential and correct. The [D8] requirement to attempt the lineshape fit only after multiple scan points and independent luminosities are recovered is also correct.

The requested observables are treated with the right physics logic:

- `R_l`: The strategy treats this as a counting-ratio extraction after efficiency, migration, and background correction. This is a valid starting point, provided the later analysis does not use a naive electron-pair count where Bhabha t-channel and s/t interference dominate.
- `N_nu`: The [D2] and [D9] choice to extract this from the invisible width, rather than a direct missing-energy event search, matches the LEP lineshape method.
- Lineshape parameters: The strategy correctly distinguishes raw observed cross sections from the LEP pseudo-observables `M_Z`, `Gamma_Z`, and `sigma^0_had`, including radiative correction and pole-extrapolation requirements.
- `alpha_s(M_Z)`: The [D3] and [D10] path through `R_l` and high-order QCD corrections is physically valid and correctly avoids substituting an event-shape alpha_s measurement.

The limitations are honest enough for a collaboration strategy review. In particular, the strategy states that the local data contain 3,050,610 usable `t` entries, while the local MC contains 771,597 entries at only 91.199997 GeV, and it explicitly warns in [A1]-[A3] that lepton-channel survival, single-energy MC, and luminosity recovery are unresolved gates. This is the right level of caution.

Background identification is broadly complete for Phase 1. The hadronic, e+e-, mu+mu-, and tau+tau- categories include the important reducible and instrumental backgrounds: two-photon production, tau/hadron migration, cosmic rays, beam-gas/beam-wall interactions, t-channel Bhabha scattering, lepton misidentification, detector acceptance, trigger, tracking, and reconstruction effects. The proposed classification strategy is plausible, with a cut-based path, an MVA path gated on label availability, and a hybrid control-region fallback.

## Findings

### C1. Make the invisible-width algebra explicit before Phase 4

Category: C

Evidence: In "Observable Definitions", the artifact says: "The nominal path is the LEP invisible-width extraction, not a direct missing-energy event search" and "derive `Gamma_inv/Gamma_ll` from `sigma^0_had` and `R_l`, then compute `N_nu=(Gamma_inv/Gamma_ll)/(Gamma_nunu/Gamma_ll)_SM`." It also quotes `(Gamma_nunu/Gamma_ll)_SM=1.99125 +/- 0.00083`.

Physics comment: The path is correct, but the strategy should carry the explicit algebra forward so that Phase 4 cannot accidentally use an inconsistent convention. The standard relation should be written with the unit conversion for `sigma^0_had`:

```text
Gamma_inv/Gamma_l =
sqrt(12*pi*R_l / (M_Z^2*sigma^0_had)) - R_l - 3
```

where `sigma^0_had` is converted to GeV^-2 and the subtraction of 3 assumes charged-lepton universality with three charged leptons. This is a suggestion, not a blocker, because the artifact already selects the correct invisible-width method.

### C2. Specify the electroweak input convention for the `alpha_s(M_Z)` extraction

Category: C

Evidence: In "Observable Definitions", [D3] says the nominal extraction uses `R_l` and "the N4LO QCD correction to the hadronic Z width." In "Systematic Uncertainty Plan", the QCD correction row says to propagate "`R_l` uncertainty, electroweak input uncertainty, quark-mass/singlet terms, missing higher-order estimate from cited QCD references, and numerical inversion uncertainty."

Physics comment: This is directionally right. The later implementation should also state the electroweak input scheme before extracting `alpha_s(M_Z)`: which SM inputs are fixed or varied, how b- and c-mass effects enter, how axial singlet/top terms enter, and whether the extraction is performed relative to a ZFITTER/LEP-style prediction or a separately implemented width formula. This avoids turning a QCD extraction into an underdocumented electroweak fit. This is Category C because the strategy already acknowledges these ingredients.

### C3. Make the electron-channel decision boundary explicit

Category: C

Evidence: In "Background Classification / e+e- Category", the artifact correctly states that "t-channel Bhabha scattering and s/t interference" are "large enough that the e channel requires the published LEP treatment rather than a naive lepton-pair count." In "Observable Definitions", the counting estimator is described as starting from corrected category counts and forming hadronic-to-leptonic ratios.

Physics comment: The strategy should make the operational decision boundary explicit: if the Bhabha and s/t treatment is not recovered at LEP quality, the electron channel should be excluded from the nominal `R_l` average or used only as a cross-check, with `R_mu` and `R_tau` carrying the nominal lepton ratio where possible. This does not block Phase 1 because the artifact already identifies the electron-channel complication.

### C4. Do not overstate split-MC closure as an independent validation

Category: C

Evidence: In "Extraction Convention Enumeration", the artifact says "Independent closure test" will be implemented "with an MC split if no fully independent MC sample exists" and that "Pulls must be non-tautological."

Physics comment: A train/test or derivation/closure split of the same generator sample is useful and should be done, but it is not an independent validation of generator modeling, detector modeling, or radiative corrections. It primarily checks implementation and statistical overtraining. Later artifacts should label this as split-sample closure unless an alternative generator, independent production, or data control sample is used. This is Category C because the strategy already recognizes the lack of a fully independent sample as a limitation.

### C5. Add quantitative OPAL/L3 comparison targets or call them method references

Category: C

Evidence: In "Reference Analyses and Validation Targets", the ALEPH row provides explicit targets: `M_Z = 91.1885 +/- 0.0031 GeV`, `Gamma_Z = 2.4951 +/- 0.0043 GeV`, `sigma^0_had = 41.559 +/- 0.058 nb`, and `R_l = 20.725 +/- 0.039`. The LEP EWWG row provides `N_nu = 2.9840 +/- 0.0082`. The OPAL and L3 rows are useful but do not provide numerical targets.

Physics comment: If OPAL and L3 are meant as validation targets, give their numerical lineshape or `R_l` values. If they are intended only as method-parity references, label them that way. This is not a physics blocker because ALEPH 1999 and LEP EWWG 2006 are the relevant primary validation targets for this analysis.

## Method-Health Checks

No statistical results, chi2 values, p-values, pulls, covariance matrices, closure plots, or data/MC comparisons are presented in this Phase 1 artifact. There is therefore no evidence of inflated uncertainties, tautological closure presented as a result, suspiciously perfect agreement, or visually obvious data/MC disagreement at this stage.

The strategy includes appropriate future gates against these problems: [D1] prevents luminosity circularity, [D11] forbids arbitrary systematic inflations, [D8] blocks lineshape fitting without independent luminosity, and the Phase 2/3 handoff asks whether lepton candidates, PID semantics, event weights, and MC channel labels are actually usable.
