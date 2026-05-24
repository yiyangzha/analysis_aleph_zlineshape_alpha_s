# Phase 4b v5 Physics Review

Reviewer: physics reviewer
Timestamp: 2026-05-24T16:10:27Z
Artifact: `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v5.pdf`

## Verdict

PASS for the stated diagnostic scope.

This is not a human-gate approval, not a Phase 4c authorization, and not an approval of any final local lineshape, leptonic, R_l, N_nu, alpha_s, or thrust result. Within that boundary, the v5 package honestly frames the generated-before scan aggregate as candidate-only and preserves the required no-final-result guards.

## Findings

Category A: 0

Category B: 0

Category C: 0

## Scope Checks

- The note states in the abstract and current-scope sections that v5 is a status/diagnostic update, not a Phase 4b human-gate approval package and not a Phase 4c authorization.
- The generated-before scan aggregate is consistently labelled as `generated_before_to_reconstructed_selected_efficiency_candidate`, with explicit caveats that the `tgenBefore` denominator semantics still require review before nominal use.
- Table 21 is consistently described as validation-only. The scan JSON has `table21_used_for_calibration=false`, `table21_validation_only=true`, `derive_correction_from_table21_agreement=false`, and `derive_luminosity_from_counts=false`.
- The three-point toy fit is not presented as validation or a final measurement. The fit JSON has `n_points=3`, `n_parameters=3`, `ndf=0`, `chi2=6.924990764226901e-25`, `fit_triviality_alarm=true`, and `validation_use=not_validation_underconstrained`.
- The only toy fit parameter values I found are serialized under `diagnostic_parameters_not_final_results` in `hadronic_lineshape_fit_diagnostic.json`; the note and gate artifact do not quote them as local `M_Z`, `Gamma_Z`, or `sigma0_had`.
- Searches of the note, gate artifact, and result JSONs did not find fabricated final local `M_Z`, `Gamma_Z`, `sigma0_had`, local e/mu/tau channels, local `R_l`, local `N_nu`, or alpha_s. The global guards report all corresponding quote flags as false.
- D19 thrust remains explicitly `unsupported_downscope_required` and legacy-audit-only; v5 does not revive it.

## Figure Inspection

Inspected rendered PNG companions for the referenced PDF figures:

- `candidate_hadronic_cross_sections.png`: row-level candidate scenarios are visibly diagnostic. The generated-before candidate is separated from raw/aftercut scenarios as expected; no final-correction language appears in the figure legend.
- `candidate_hadronic_scan_group_cross_sections.png`: the generated-before candidate and Table 21 overlay are visually distinct. The peak point is high relative to Table 21, consistent with the serialized ratio 1.0424 and pull 18.605; the note correctly treats this as a scale diagnostic, not validation or calibration.
- `candidate_hadronic_covariance_correlation.png`: the matrix is a three-bin diagnostic correlation display with small off-diagonal correlations and no claim of a final fit covariance.
- `candidate_hadronic_fit_residuals.png`: the residuals are exactly zero within plotting precision, as expected for a three-point, three-parameter toy fit. This would be a physics alarm if presented as validation, but the note and JSON explicitly flag `fit_triviality_alarm=true` and block validation use.
- `partial_split_fraction_by_file.png` and `partial_hadronic_yields_by_scan_group.png`: these support split/yield mechanics only, and the note frames them that way.

## Residual Physics Risk

The candidate generated-before efficiency path has not been physics-approved. The peak Table 21 pull is large, and the final covariance, correction/background applicability, off-peak acceptance, beam-energy/luminosity correlations, and ISR-convoluted Breit-Wigner model remain missing. These are correctly retained as blockers before any human-gate package.

No regression trigger is raised by this diagnostic package because the problematic pieces are not being used as final validation, calibration, or measurement outputs.
