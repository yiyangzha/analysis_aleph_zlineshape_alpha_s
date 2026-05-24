# Phase 4b Hadronic Lineshape Gate v6

This artifact is a Phase 4b v6 hadronic-lineshape gate continuation. It is versioned and non-destructive relative to v5. It adds twelve row-level candidate inputs, a generated-before denominator audit, a row-level candidate covariance, and an explicit unblockability/downscope matrix.

The package is not a final result. It quotes no local `M_Z`, `Gamma_Z`, `sigma0_had`, local lepton-channel result, local `R_l`, local `N_nu`, `alpha_s`, D19 thrust result, Phase 4c result, or full-data result. Table 21 is used only as a validation overlay and is not used for calibration, tuning, luminosity, corrections, efficiency, or fit choices.

## Row-Level Candidate Inputs

The selected yields are the fixed-seed 10 percent archived hadronic split. Published luminosities are ALEPH Table 4 external inputs scaled by the split fraction. The generated-before MC efficiency remains candidate-only and is not promoted to a final scan-wide correction.

| Row | sqrt(s) GeV | 10 percent lumi nb^-1 | Selected | Candidate sigma nb | Candidate unc nb | Ratio to Table 21 |
| --- | --- | --- | --- | --- | --- | --- |
| 1992:lcal | 91.276 | 1.230e+03 | 32379 | 35.074 | 0.20591 | 1.1412 |
| 1992:sical | 91.27 | 874.9 | 19701 | 29.996 | 0.21742 | 0.97924 |
| 1993:peak-pre-scan | 91.303 | 531.36 | 13557 | 33.987 | 0.29698 | 1.109 |
| 1993:peak-2 | 89.432 | 806.96 | 6386 | 10.542 | 0.13266 | 1.0658 |
| 1993:peak | 91.187 | 913.54 | 22011 | 32.096 | 0.22 | 1.0534 |
| 1993:peak+2 | 93.015 | 869.03 | 9381 | 14.38 | 0.1497 | 1.0248 |
| 1994:peak-no-sical | 91.219 | 1.244e+03 | 36251 | 38.82 | 0.20514 | 1.2747 |
| 1994:peak | 91.197 | 4.270e+03 | 93395 | 29.139 | 0.097946 | 0.95885 |
| 1995:peak-pre-scan | 91.293 | 1.240e+03 | 20617 | 22.155 | 0.15484 | 0.7224 |
| 1995:peak-2 | 89.44 | 812.14 | 6057 | 9.9349 | 0.12932 | 0.99568 |
| 1995:peak | 91.282 | 487.25 | 19731 | 53.943 | 0.41192 | 1.7669 |
| 1995:peak+2 | 92.968 | 937.25 | 9665 | 13.737 | 0.14263 | 0.96081 |

![V6 row-level candidate hadronic cross sections. The points use fixed-seed 10 percent selected archived hadronic yields, published ALEPH Table 4 luminosities, and the generated-before MC efficiency candidate. Published Table 21 cross sections are drawn only as validation references and are not used to tune or calibrate the candidate inputs.](figures/hadronic_lineshape_v6_row_cross_sections.pdf){#fig:hadronic-lineshape-v6-row-cross-sections}

![V6 Table 21 validation ratios. The ratios localize where candidate row-level inputs differ from the published ALEPH validation table. This diagnostic does not define any correction, scale factor, luminosity, efficiency, or fit target.](figures/hadronic_lineshape_v6_table21_ratios.pdf){#fig:hadronic-lineshape-v6-table21-ratios}

## Generated-Before Denominator Audit

The generated-before candidate is improved relative to v5 only as a documented near-peak candidate. The local MC has one reconstructed energy and `tgenBefore` has more entries than `t`, but no recovered source proves final generated-denominator semantics, scan-wide off-peak applicability, or local selection-equivalence to ALEPH Table 9.

| Item | Value |
| --- | --- |
| audit status | near_peak_generated_before_candidate_audited_not_scan_wide_final |
| near-peak candidate support | True |
| scan-wide final efficiency support | False |
| MC energy coverage | local MC reconstructed `Energy` is 91.199997 GeV only |

## Candidate Covariance

The v6 covariance is row-level and uses selected-count statistics, published luminosity statistical terms where available, a common generated-before MC-efficiency candidate term, and source-backed ALEPH Tables 5 and 7 luminosity systematic candidates where the luminosity row is measured. It is still not the final fit covariance because correction/background, off-peak acceptance, beam-energy, Ref. 41, and final corrected-cross-section covariance terms remain incomplete.

| Diagnostic | Value |
| --- | --- |
| rank | 12 |
| min eigenvalue | 0.010262 |
| condition number | 16.834 |
| PSD | True |

![V6 row-level candidate covariance correlation. The matrix shows correlations among the twelve row-level generated-before candidate inputs, including common candidate-efficiency and candidate luminosity systematic components. This is a diagnostic covariance only, not the final hadronic lineshape fit covariance.](figures/hadronic_lineshape_v6_covariance_correlation.pdf){#fig:hadronic-lineshape-v6-covariance-correlation}

## Reduced Fit Diagnostic

The v6 reduced fit is a non-final diagnostic only. It fixes external ALEPH reference `M_Z` and `Gamma_Z` values from the cited strategy/source artifacts, fits only a toy amplitude, uses the row-level candidate covariance, and has positive degrees of freedom when computed. It is not ISR-convoluted, not ZFITTER-equivalent, and not a measurement of any resonance parameter.

| Item | Value |
| --- | --- |
| fit status | computed_reduced_diagnostic_not_final |
| n points | 10 |
| n parameters | 1 |
| ndf | 9 |
| chi2 | 5.327e+03 |
| p-value | 0 |
| fit triviality alarm | False |
| human gate package ready | False |
| phase4c authorized | False |

![V6 reduced fit residuals. The residuals compare row-level candidate inputs to a non-final toy Lorentzian with fixed external ALEPH reference `M_Z` and `Gamma_Z`. This figure is a scale and residual diagnostic only and does not authorize final local resonance-parameter results.](figures/hadronic_lineshape_v6_reduced_fit_residuals.pdf){#fig:hadronic-lineshape-v6-reduced-fit-residuals}

## Gate And Downscope Status

The v6 package remains blocked for Phase 4b human-gate approval because required inputs are still unavailable. It should be reviewed as an explicit unblockability/downscope package, not as approval to unblind or proceed to Phase 4c.

The machine-readable downscope recommendation is `formal_review_required`. The recommended action is reviewed downscope or pause for external inputs, not Phase 4c authorization.

| Criterion | Status | Passes human gate | Needed before human gate |
| --- | --- | --- | --- |
| exact_local_period_and_luminosity_denominator_mapping | blocked_exact_mapping_not_recovered | False | True |
| correction_background_applicability | candidate_only_not_activated | False | True |
| full_generated_to_selected_efficiency | near_peak_generated_before_candidate_audited_not_scan_wide_final | False | True |
| offpeak_acceptance_or_detector_mc | STILL BLOCKED | False | True |
| full_fit_covariance | row_level_candidate_covariance_not_final_fit_covariance | False | True |
| isr_convoluted_fit_implementation | reduced_toy_diagnostic_not_zfitter_equivalent | False | True |
| fit_triviality_alarm_for_diagnostic | cleared_for_reduced_diagnostic | True | False |

![V6 blocker matrix. The matrix summarizes which human-gate criteria are still failed, partially improved, or diagnostic-only. The purpose is to make the downscope/unblocking decision reviewable without quoting any final physics result.](figures/hadronic_lineshape_v6_blocker_matrix.pdf){#fig:hadronic-lineshape-v6-blocker-matrix}

## Machine-Readable Outputs

- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_gate_v6_status.json`
- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_row_inputs_v6.json`
- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_row_inputs_v6.csv`
- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_period_mapping_v6.json`
- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_generated_before_semantics_v6.json`
- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_covariance_v6.json`
- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_reduced_fit_v6.json`
- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_unblockability_matrix_v6.json`

## Reproduction

```bash
pixi run p4b-hadronic-lineshape-gate-v6
pixi run p4b-hadronic-lineshape-plots-v6
pixi run p4b-check
```
