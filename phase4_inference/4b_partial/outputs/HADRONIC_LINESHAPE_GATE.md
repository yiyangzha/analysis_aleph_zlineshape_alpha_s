# Phase 4b Hadronic Lineshape Gate

This artifact implements a non-destructive candidate gate for the ALEPH hadronic lineshape branch. It moves beyond the previous status-only package by producing fixed-seed 10 percent candidate cross-section inputs, a generated-before MC efficiency candidate path, a three scan-point aggregate diagnostic, a candidate covariance, and a fit-plumbing diagnostic, but it is still not a Phase 4b human-gate approval package.

No final local `M_Z`, `Gamma_Z`, `sigma0_had`, local lepton-channel result, local `R_l`, local `N_nu`, alpha-s result, D19 thrust result, full-data Phase 4c result, or full unblinding is authorized here. Published-input-derived `R_l` and `N_nu` remain context only.

## Inputs And Provenance

The selected yields are measured from the fixed-seed 10 percent archived hadronic data split. Luminosities are the published ALEPH Table 4 values scaled by the fixed split fraction; no luminosity is derived from counts, Table 21 agreement, or archive fractions.

| Scenario | Status | Efficiency | Background fraction | Provenance |
| --- | --- | --- | --- | --- |
| raw_selected_rate | diagnostic_only_no_efficiency_or_background_correction | 1 | 0 | measured_from_archived_data |
| published_charged_track_candidate | candidate_only_not_activated_for_final_cross_sections | 0.9748 | 0.0058 | published_external_input |
| published_calorimeter_candidate | candidate_only_not_activated_for_final_cross_sections | 0.9907 | 0.0068 | published_external_input |
| local_aftercut_retention_candidate | candidate_only_not_full_generated_to_selected_efficiency | 0.94739 | 0 | measured_from_MC |
| generated_before_to_reconstructed_selected_efficiency_candidate | candidate_only_semantics_require_review_not_final | 0.7507 | 0 | measured_from_MC |

| Row | sqrt(s) GeV | 10 percent lumi nb^-1 | Selected | Raw sigma nb | Local-eff candidate sigma nb |
| --- | --- | --- | --- | --- | --- |
| 1992:lcal | 91.276 | 1.230e+03 | 32379 | 26.33 | 27.792 |
| 1992:sical | 91.27 | 874.9 | 19701 | 22.518 | 23.768 |
| 1993:peak-pre-scan | 91.303 | 531.36 | 13557 | 25.514 | 26.93 |
| 1993:peak-2 | 89.432 | 806.96 | 6386 | 7.9137 | 8.3531 |
| 1993:peak | 91.187 | 913.54 | 22011 | 24.094 | 25.432 |
| 1993:peak+2 | 93.015 | 869.03 | 9381 | 10.795 | 11.394 |
| 1994:peak-no-sical | 91.219 | 1.244e+03 | 36251 | 29.142 | 30.76 |
| 1994:peak | 91.197 | 4.270e+03 | 93395 | 21.875 | 23.089 |
| 1995:peak-pre-scan | 91.293 | 1.240e+03 | 20617 | 16.632 | 17.556 |
| 1995:peak-2 | 89.44 | 812.14 | 6057 | 7.4581 | 7.8722 |
| 1995:peak | 91.282 | 487.25 | 19731 | 40.495 | 42.743 |
| 1995:peak+2 | 92.968 | 937.25 | 9665 | 10.312 | 10.885 |

![Candidate hadronic cross sections. The points show fixed-seed 10 percent selected archived hadronic yields divided by published ALEPH luminosities under explicitly labelled correction scenarios. These are candidate diagnostics, not final corrected cross sections, because correction/background applicability and full covariance remain incomplete.](figures/candidate_hadronic_cross_sections.pdf){#fig:candidate-hadronic-cross-sections}

## Three Scan-Group Candidate Path

The user-requested scan-point path aggregates the fixed-seed 10 percent rows into `low_scan`, `peak`, and `high_scan`. It sums selected yields and scaled published ALEPH Table 4 luminosities, computes a luminosity-weighted `sqrt(s)`, and evaluates every correction scenario. The primary diagnostic scenario is `generated_before_to_reconstructed_selected_efficiency_candidate`, but it remains semantically candidate-only until the generated-before denominator is reviewed.

| Scan group | sqrt(s) GeV | 10 percent lumi nb^-1 | Selected | Generated-before sigma nb | Table 21 reference nb |
| --- | --- | --- | --- | --- | --- |
| low_scan | 89.436 | 1.619e+03 | 12443 | 10.237 | 9.9346 |
| peak | 91.234 | 1.079e+04 | 257642 | 31.808 | 30.514 |
| high_scan | 92.991 | 1.806e+03 | 19046 | 14.046 | 14.17 |

The Table 21 comparison is a validation-only overlay. It reports ratios and diagonal pulls against luminosity-weighted published cross sections, and `table21_used_for_calibration=false` is serialized for every comparison.

| Scan group | Scenario | Ratio to Table 21 | Pull | Table 21 used for calibration |
| --- | --- | --- | --- | --- |
| low_scan | generated_before_to_reconstructed_selected_efficiency_candidate | 1.0305 | 3.1169 | False |
| peak | generated_before_to_reconstructed_selected_efficiency_candidate | 1.0424 | 18.605 | False |
| high_scan | generated_before_to_reconstructed_selected_efficiency_candidate | 0.99129 | -1.1336 | False |

![Scan-aggregate generated-before hadronic cross sections. The markers show the three scan-group candidate inputs built from summed fixed-seed selected yields and summed scaled published ALEPH Table 4 luminosities. Published Table 21 hadronic cross sections are overlaid only as validation references and are not used to choose, tune, or calibrate the generated-before efficiency.](figures/candidate_hadronic_scan_group_cross_sections.pdf){#fig:candidate-hadronic-scan-group-cross-sections}

## Candidate Covariance

The serialized candidate covariance includes selected-count statistics, published luminosity statistical errors where ALEPH Table 4 provides them, and the candidate correction/background uncertainty for the primary generated-before diagnostic scenario. It remains incomplete for final fitting because the correlated luminosity systematics, beam-energy covariance semantics, correction/background covariance, off-peak acceptance covariance, and final corrected-cross-section covariance are not active.

| Diagnostic | Value |
| --- | --- |
| rank | 3 |
| min eigenvalue | 0.0042656 |
| condition number | 2.5106 |
| PSD | True |

![Candidate covariance correlation. The matrix visualizes the current scan-aggregate candidate covariance for the generated-before scenario, including the common candidate-efficiency component. The matrix is a diagnostic covariance only and is not the final hadronic lineshape fit covariance.](figures/candidate_hadronic_covariance_correlation.pdf){#fig:candidate-hadronic-covariance-correlation}

## Fit Diagnostic

The fit diagnostic uses a toy Lorentzian in `sqrt(s)`, not the ALEPH ISR-convoluted Breit-Wigner with ZFITTER-equivalent electroweak corrections. Its parameters are plumbing diagnostics only and must not be quoted as final resonance parameters. The three scan-group toy fit has three points and three free parameters, so the `fit_triviality_alarm` is expected and prevents treating the exact fit as validation.

| Item | Value |
| --- | --- |
| fit status | computed_diagnostic_not_final |
| scenario | generated_before_to_reconstructed_selected_efficiency_candidate |
| chi2/ndf | 6.925e-25/0 |
| p-value | missing |
| fit triviality alarm | True |
| final results authorized | False |
| reason not final | This is not final: the fit uses candidate cross sections, incomplete covariance, and a toy Lorentzian model rather than a ZFITTER-equivalent ISR-convoluted Breit-Wigner. Parameters are diagnostic plumbing checks only; for three scan groups and three toy parameters the fit is algebraically underconstrained and must not be treated as validation. |

![Candidate fit residuals. The residuals compare candidate cross-section inputs to the non-final toy diagnostic fit and are shown only to test plumbing and identify scale problems. This is not an ISR-convoluted Breit-Wigner validation and does not authorize final `M_Z`, `Gamma_Z`, or `sigma0_had` results.](figures/candidate_hadronic_fit_residuals.pdf){#fig:candidate-hadronic-fit-residuals}

## Gate Status

The gate remains human-gate blocked. The work removed the status-only blocker for candidate cross-section inputs, but it did not remove the physics blockers needed for an approval package.

| Blocker | Status | Needed before human gate |
| --- | --- | --- |
| exact_local_period_and_luminosity_denominator_mapping | blocked | True |
| correction_background_applicability | candidate_only_not_activated | True |
| full_generated_to_selected_efficiency | candidate_serialized_generated_before_semantics_require_review | True |
| offpeak_acceptance_or_detector_mc | blocked | True |
| full_fit_covariance | incomplete | True |
| isr_convoluted_fit_implementation | toy_diagnostic_only_not_zfitter_equivalent | True |

## Machine-Readable Outputs

- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_gate_inputs.json`: row-level candidate cross-section inputs and provenance.
- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_gate_inputs.csv`: compact tabular view of the candidate cross-section inputs.
- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_scan_group_inputs.json`: three scan-group aggregate candidate cross-section inputs and Table 21 validation-only comparisons.
- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_scan_group_inputs.csv`: compact tabular view of the scan-group candidate inputs.
- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_gate_covariance.json`: candidate covariance components and missing final-covariance ledger.
- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_fit_diagnostic.json`: non-final toy fit diagnostic and residuals.
- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_gate_status.json`: gate status, blockers removed, blockers retained, and authorization guards.

## Reproduction

```bash
pixi run p4b-hadronic-lineshape-gate
pixi run p4b-hadronic-lineshape-plots
pixi run p4b-check
```
