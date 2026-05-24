# Phase 4a v4 Physics Review

Reviewer: Physics reviewer  
Date: 2026-05-24  
Artifact: `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v4.pdf`  
Source inspected: `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v4.md`

## Verdict

PASS for Phase 4a preparation only.

I do not approve any final ALEPH Z-lineshape result, local lepton-channel result, local `R_l`, local `N_nu`, local `R_l` alpha-s, or D19/thrust downstream result. The v4 note and sidecar contracts correctly keep those paths blocked or downscoped. No Category A or Category B physics findings remain for this Phase 4a preparation artifact.

## Scope Checks

| Check | Assessment |
| --- | --- |
| No-final-result boundary | Satisfied. The note states that `M_Z`, `Gamma_Z`, and `sigma0_had` are null/fit-unquoted; no final Z-pole fitted value is presented. |
| Hadronic-only continuation | Satisfied. The active branch is hadronic selected-yield/source-preparation only. |
| Local lepton/`R_l`/`N_nu` guard | Satisfied. The note repeats that local e/mu/tau, local `R_l`, local `Gamma_l`, local `N_nu`, and local `R_l` alpha-s are blocked. |
| D19/thrust revival guard | Satisfied. D19 is labelled `unsupported_downscope_required`; thrust correction material is audit history only and is not promoted to Phase 4b/4c or alpha-s. |
| Provenance clarity | Satisfied. Archived data, MC, published external inputs, and theory/model inputs are separated consistently. |
| Covariance contract | Satisfied for preparation. Selected-count and luminosity preparation matrices are identified, while beam-energy convention, correction/background covariance, Ref. 41, and final corrected-cross-section covariance remain inactive or missing. |
| ISR/model contract | Satisfied for preparation. The ISR-convoluted Breit-Wigner requirement is source-traced and explicitly not implemented as a fit. |
| Correction/background contract | Satisfied for preparation. ALEPH Table 9 candidates are not activated without local denominator/selection-equivalence proof. |
| Off-peak acceptance contract | Satisfied for preparation. Peak-only local MC and missing schema-matched off-peak correction remain blockers. |

## Findings

### Category A

None.

### Category B

None.

### Category C

C1. The raw and selected data/MC diagnostic plots show several large shape disagreements, including charged multiplicity, visible momentum, thrust, and sphericity. The note correctly quarantines these plots and does not use them as validation or correction evidence. For the next AN revision, consider visually labelling these figure groups as "diagnostic only" in the plotted legend or panel text, not only in the caption, to reduce the chance that a reader mistakes them for successful validation.

C2. The hadronic applicability and archive-fraction figures necessarily compare local selected rates to ALEPH Table 21 references. The anti-circularity language is strong and sufficient for this phase. In the next implementation pass, keep these plots out of any Phase 4b human-gate summary unless the same slide/page carries the explicit "not a correction, not a calibration, not a fit input" statement.

## Figure Inspection

I inspected the figure directory quick-look PNGs corresponding to the PDF figures. The major physics features are consistent with the note's interpretation:

- Raw detector-level event-shape and multiplicity data/MC comparisons visibly disagree in several regions, but the note presents these as modelling warnings and blocker evidence, not as precision validation.
- The thrust closure, correction-factor, covariance, response, stress-test, and method-comparison figures are labelled as Open Simulation / Phase 4a and support only MC-only audit history.
- The hadronic readiness, applicability, period-mapping, covariance, correction, and off-peak figures do not display a final fit or final corrected cross section.
- I found no figure that accidentally quotes or implies final `M_Z`, `Gamma_Z`, `sigma0_had`, local `R_l`, local `N_nu`, local alpha-s, or observed thrust.

## Physics Assessment

The v4 artifact is physically honest for Phase 4a. It has converged from an over-broad blocked conclusion to a narrower and defensible hadronic preparation state without fabricating the missing lepton channels. The hadronic branch remains scientifically plausible only as preparation because selected hadronic counts exist and published ALEPH luminosity/energy/correction sources have been recovered, but it correctly refuses to form final cross sections or fit lineshape parameters while period mapping, correction applicability, off-peak acceptance, covariance, and ISR/EW model implementation are unresolved.

The D19/thrust material is potentially dangerous because it contains a full correction-chain story, but v4 keeps it quarantined after the reviewed Phase 3 regression. The note explicitly states that the MC-only thrust closure is not an observed result, not an independent published comparison, and not an alpha-s extraction. That satisfies the no-revival requirement.

The full-covariance handling for the retained thrust audit is acceptable at preparation depth: the note uses reduced covariance for normalized-density chi2, reports the diagonal-only numbers as diagnostic, and identifies overcoverage in stress tests rather than overselling it. Since the D19 branch is downscoped, remaining thrust limitations are not blockers for this hadronic-preparation Phase 4a artifact.

## Approval Boundary

This PASS applies only to the Phase 4a v4 preparation PDF/source package. It does not authorize Phase 4b, Phase 4c, unblinding, a human-gate package, final corrected hadronic cross sections, fitted Z-pole parameters, local lepton-channel measurements, local `R_l`, local `N_nu`, or local alpha-s.
