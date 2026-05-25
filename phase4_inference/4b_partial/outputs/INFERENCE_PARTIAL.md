# Phase 4b Inference: Hadronic Preparation Status

## Executive Summary

This Phase 4b executor artifact is now a **reference-input hadronic validation package**, not a strict independent ALEPH reproduction and not a final observed result. The fixed-seed 10 percent data check uses seed `2026052304`, fraction `0.1`, hash method `blake2b_digest64_seed_file_entry_run_event`, and selected-key digest `835d24b1caca6aa95fc5ad0ad5caa19c`. It verifies partial-unblinding mechanics, selected hadronic yield coverage, and the downscoped three-energy-point reference-input hadronic lineshape path. It does not quote final local `M_Z`, `Gamma_Z`, `sigma0_had`, local lepton-channel quantities, local `R_l`, local `N_nu`, or local alpha_s.

The strict independent-reproduction ledger remains blocked, but the corrected reference-input ledger is not blocked by those strict-local criteria. The nominal lineshape fit is a **published-reference closure**: it fits the published Table-21/reference cross sections with a leading-log ISR-convolved Breit-Wigner template and fixed published ALEPH `M_Z` and `Gamma_Z`. It gives chi2/ndf = 4.0487/2 with p = 0.1321 using diagonal published-reference uncertainties. Because the effective scale factors are derived from those same reference cross sections, this fit is not an independent archived-data cross-section validation and cannot distinguish a local normalization bias absorbed by the factors. Phase 4c and final-result authorization remain false until the 4b package and review pass.

D19 thrust remains `unsupported_downscope_required`. Existing 10 percent thrust JSONs and figures are retained as pre-downscope audit history only and cannot be used for a human gate, Phase 4c, observed thrust, or thrust alpha_s. The reviewed Phase 3 regression records nominal peak detector-level `Thrust` chi2/ndf = 23.2301 with p = 4.14e-40 and `1994_near_peak` chi2/ndf = 22.4517 with p = 1.22e-38; this artifact does not tune, bypass, or revive that failed path.

The deterministic split scanned 3,050,610 entries and retained 305,413 entries, giving a fraction of 0.100115. The 10 percent selected hadronic diagnostic contains 289,131 selected events. The largest absolute file or scan-group split/yield pull is 1.683, so the current-scope hadronic split/yield mechanics check is `True`.

## Current Scope Guards

The machine-readable current-scope guard is serialized in `phase4_inference/4b_partial/outputs/results/hadronic_phase4b_scope_status.json`. These booleans are the handoff to the note writer, typesetter, and reviewers.

| Guard | Value |
| --- | --- |
| derives_luminosity_from_counts | 0 |
| final_results_authorized | 0 |
| fixed_seed_10_percent_only | 1 |
| full_unblinding_performed | 0 |
| human_gate_package_ready | 1 |
| phase4c_authorized | 0 |
| quotes_alpha_s | 0 |
| quotes_final_mz_gamma_sigma0_had | 0 |
| quotes_local_leptonic_results | 0 |
| quotes_local_n_nu | 0 |
| quotes_local_r_l | 0 |
| reference_input_human_gate_package_ready_after_panel_pass | 1 |
| strict_independent_human_gate_package_ready | 0 |
| uses_published_reference_cross_sections_for_closure | 1 |
| uses_table21_or_archive_fraction_for_correction | 0 |

Branch status summary:

| Branch | Status | Authorization/fabrication guard |
| --- | --- | --- |
| alpha_s | blocked_for_local_extraction | n/a |
| d19_thrust | unsupported_downscope_required | 0 |
| hadronic_lineshape | active_preparation_only | 0 |
| local_lepton_channels | blocked_by_hadronic_aftercut_archive | 0 |
| local_n_nu | blocked_by_missing_local_widths_and_r_l | 0 |
| local_r_l | blocked_by_missing_local_lepton_channels | 0 |

## Inputs And Provenance

The Phase 4b executor reads the Phase 4a expected correction and covariance as frozen upstream inputs. The 10 percent data are used only for validation diagnostics and are not used to retune correction factors or systematic sizes.

| Input | Provenance | Role | Path |
| --- | --- | --- | --- |
| 10 percent archived ALEPH hadronic data | measured_from_fixed_seed_archived_data | Phase 4b validation diagnostics only | /sandbox/work/data |
| Phase 4a thrust correction factors and covariance | measured_from_MC | Detector correction and expected comparison reference | /sandbox/work/jfc/analyses/aleph_zlineshape_alpha_s/phase4_inference/4a_expected/outputs/results/thrust_expected_result.json |
| Phase 3 corrected-scope hadronic yields | measured_from_archived_data | Split-fraction expectation only, not luminosity | /sandbox/work/jfc/analyses/aleph_zlineshape_alpha_s/phase3_selection/outputs/hadronic_yields_corrected_scope.json |
| Published R_l and N_nu context | published_external_reference | Context only; not a local measurement | /sandbox/work/jfc/analyses/aleph_zlineshape_alpha_s/phase4_inference/4a_expected/outputs/results/published_reference_quantities.json |

## Blinding Protocol

The split is deterministic and event-key based. Each event is keyed by the fixed seed, file name, entry index, `RunNo`, and `EventNo`, then selected if the 64-bit BLAKE2b hash fraction is below 0.10. This makes the split reproducible without relying on mutable RNG state or batch ordering.

Blinding guard status:

| Guard | Value |
| --- | --- |
| Fixed-seed 10 percent only | 1 |
| Full unblinding performed | 0 |
| Phase 4c approval required | 1 |
| Seed | 2,026,052,304 |
| Fraction | 0.1 |

The forbidden outputs absent list is: Phase 4c observed result, full-data corrected thrust distribution, local lepton-channel yields, local R_l, local N_nu, local R_l-based alpha_s, count-derived luminosity. The guard is also serialized in `phase4_inference/4b_partial/outputs/results/blinding_guard.json`.

## Split And Yield Diagnostics

The file-level split fractions are checked against the predeclared 10 percent target with binomial uncertainties. These are split mechanics checks, not cross-section measurements.

| File | Entries | Partial entries | Partial fraction | Partial selected | Entry pull | Selected pull |
| --- | --- | --- | --- | --- | --- | --- |
| LEP1Data1992 | 551,474 | 54,981 | 0.0997 | 52,080 | -0.7469 | -0.7959 |
| LEP1Data1993 | 538,601 | 54,216 | 0.1007 | 51,335 | 1.616 | 1.537 |
| LEP1Data1994P1 | 433,947 | 43,643 | 0.1006 | 41,331 | 1.256 | 1.201 |
| LEP1Data1994P2 | 447,844 | 44,575 | 0.09953 | 42,193 | -1.043 | -1.131 |
| LEP1Data1994P3 | 483,649 | 48,716 | 0.1007 | 46,122 | 1.683 | 1.573 |
| LEP1Data1995 | 595,095 | 59,282 | 0.09962 | 56,070 | -0.983 | -1.374 |

![Partial split fraction by file. The points show the deterministic fixed-seed 10 percent data fraction in each archived data file, with binomial uncertainties around the target fraction. Agreement with the target verifies the split mechanics and is not a physics result.](figures/partial_split_fraction_by_file.pdf)


The scan-group rows compare the partial selected yields with the Phase 3 corrected-scope selected-yield handoff scaled by 0.10. This verifies that the partial sample covers the local scan groups as expected, while preserving the Phase 4a conclusion that a hadronic lineshape fit remains preparation-only.

| Scan group | Partial total | Partial selected | Expected selected | Selected pull |
| --- | --- | --- | --- | --- |
| high_scan | 20,143 | 19,046 | 1.903e+04 | 0.1215 |
| low_scan | 13,139 | 12,443 | 1.236e+04 | 0.7746 |
| near_peak_side | 13,724 | 12,960 | 1.314e+04 | -1.647 |
| peak | 258,407 | 244,682 | 2.444e+05 | 0.5505 |

![Partial hadronic yields by scan group. The 10 percent selected yields are compared with the Phase 3 full-data selected-yield handoff scaled by the predeclared split fraction. These points validate the partial-unblinding split and do not form absolute cross sections or luminosities.](figures/partial_hadronic_yields_by_scan_group.pdf)


## Legacy D19/Thrust Audit Diagnostic

This section is retained only because the fixed-seed 10 percent D19/thrust audit existed before the reviewed D19 downscope. It is not part of the current hadronic-preparation gate, it is not an observed thrust result, and it must not be used to revive thrust alpha_s or Phase 4c thrust processing.

The thrust observable is the same tau = 1 - T binning used in Phase 4a. The Phase 4a bin-by-bin correction factors were applied to the fixed-seed 10 percent detector-level distribution without retuning. The pre-downscope D19-aligned primary validation was the `peak` partition; `all_scan` remained cross-check only until scan-dependent response closure exists. After the reviewed Phase 3 regression, the result is a normalized audit diagnostic only, not a final observed particle-level measurement, not an alpha_s extraction, and not a human-gate package.

| Partition | Role | Selected | Tau in bins | Primary | Cross-check only |
| --- | --- | --- | --- | --- | --- |
| peak | primary_d19_aligned_validation | 244,682 | 244,682 | 1 | 0 |
| 1994_near_peak | response_matched_subset_diagnostic | 129,040 | 129,040 | 0 | 0 |
| near_peak_side | off_peak_diagnostic | 12,960 | 12,960 | 0 | 0 |
| low_scan | off_peak_diagnostic | 12,443 | 12,443 | 0 | 0 |
| high_scan | off_peak_diagnostic | 19,046 | 19,046 | 0 | 0 |
| off_peak_sideband | off_peak_combined_diagnostic | 44,449 | 44,449 | 0 | 0 |
| all_scan | cross_check_only_not_nominal | 289,131 | 289,131 | 0 | 1 |

The partition table is serialized in `phase4_inference/4b_partial/outputs/results/partial_thrust_partition_diagnostics.json`. It uses the same selected event keys as the original fixed-seed 10 percent split; no new random split and no full-data access are introduced.

| No-tuning contract item | Value |
| --- | --- |
| binning_or_fit_range_changed_after_10_percent_data | 0 |
| correction_factors_retuned_after_10_percent_data | 0 |
| covariance_resized_after_10_percent_data | 0 |
| interpretation | Partition diagnostics localize the validation alarm; they do not authorize data-driven retuning. |
| systematic_sizes_changed_after_10_percent_data | 0 |

| Bin | Tau low | Tau high | Reco count | Corrected density | Data minus expected | Pull |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0.02 | 5.402e+04 | 6.54 | -0.04639 | -0.4736 |
| 1 | 0.02 | 0.04 | 7.162e+04 | 15.91 | 0.2594 | 1.649 |
| 2 | 0.04 | 0.06 | 3.769e+04 | 8.608 | 0.1173 | 1.484 |
| 3 | 0.06 | 0.08 | 2.256e+04 | 5.196 | 0.007506 | 0.135 |
| 4 | 0.08 | 0.1 | 1.535e+04 | 3.543 | 0.005815 | 0.1048 |
| 5 | 0.1 | 0.12 | 1.072e+04 | 2.474 | -0.08287 | -1.425 |
| 6 | 0.12 | 0.16 | 1.383e+04 | 1.618 | -0.03132 | -1.546 |
| 7 | 0.16 | 0.2 | 8112 | 0.95 | -0.05136 | -3.018 |
| 8 | 0.2 | 0.3 | 9378 | 0.4441 | -0.01637 | -2.559 |
| 9 | 0.3 | 0.5 | 1413 | 0.03692 | -0.00136 | -0.9634 |

![Primary peak detector-level thrust data and MC comparison. The upper panel compares the fixed-seed 10 percent peak-partition data tau distribution with the Phase 4a validation-half reconstructed MC shape, and the lower panel shows the data-to-MC ratio. This was the pre-downscope D19-aligned detector diagnostic and is now retained as audit history only.](figures/partial_detector_thrust_data_mc_ratio.pdf)


![Primary peak corrected 10 percent thrust diagnostic. The corrected peak-partition normalized tau distribution is compared with the Phase 4a expected particle-level truth reference using the carried diagnostic covariance. This is a data-readiness check, not a final observed thrust result.](figures/partial_corrected_thrust_vs_expected.pdf)


![Primary peak corrected 10 percent thrust pulls. Pulls compare the corrected peak-partition density with the Phase 4a expected truth reference using the total diagnostic covariance. Threshold lines mark the predeclared 3 sigma diagnostic warning level without implying any retuning of the correction.](figures/partial_corrected_thrust_pulls.pdf)


| Partition | Chi2 | NDF | Chi2/NDF | p-value | Pull RMS | |pull| > 2 | |pull| > 3 | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| peak | 35.55 | 9 | 3.95 | 4.766e-05 | 1.618 | 2 | 1 | review_required_chi2_alarm |
| 1994_near_peak | 38.14 | 9 | 4.238 | 1.643e-05 | 1.675 | 3 | 0 | review_required_chi2_alarm |
| near_peak_side | 14.33 | 9 | 1.592 | 0.1111 | 1.219 | 1 | 0 | passes_predeclared_diagnostic_thresholds |
| low_scan | 4.961 | 9 | 0.5513 | 0.8377 | 0.749 | 0 | 0 | passes_predeclared_diagnostic_thresholds |
| high_scan | 24.21 | 9 | 2.69 | 0.003985 | 1.526 | 4 | 0 | review_required_chi2_pvalue_alarm |
| off_peak_sideband | 15.68 | 9 | 1.742 | 0.07388 | 1.188 | 1 | 0 | passes_predeclared_diagnostic_thresholds |
| all_scan | 34.8 | 9 | 3.867 | 6.461e-05 | 1.574 | 2 | 0 | review_required_chi2_alarm |

![Partitioned thrust chi2 summary. The markers show full-covariance chi2/ndf for the fixed-seed 10 percent peak, 1994 near-peak, off-peak, and all-scan partitions. The primary peak and all-scan cross-check are distinguished so the pre-downscope D19 scope and the post-review D19 block remain visible.](figures/partial_partition_chi2_summary.pdf)


![All-scan detector-level thrust cross-check. The upper panel compares the fixed-seed 10 percent scan-inclusive data tau distribution with the Phase 4a validation-half reconstructed MC shape, and the lower panel shows the data-to-MC ratio. This figure is labelled cross-check only because D19 does not permit scan-inclusive nominal thrust use without scan-dependent response closure.](figures/partial_all_scan_detector_thrust_data_mc_ratio.pdf)


![All-scan corrected 10 percent thrust cross-check. The corrected scan-inclusive normalized tau distribution is compared with the Phase 4a expected particle-level truth reference using the same frozen correction and covariance inputs. It is diagnostic only and is not promoted to the nominal Phase 4b validation.](figures/partial_all_scan_corrected_thrust_vs_expected.pdf)


![All-scan corrected 10 percent thrust pulls. Pulls compare the corrected scan-inclusive density with the Phase 4a expected truth reference using the total diagnostic covariance. Threshold lines mark the same predeclared warning level used for the primary peak partition.](figures/partial_all_scan_corrected_thrust_pulls.pdf)


The primary comparison uses the Phase 4a validation truth density as the expected reference and the reduced full covariance with the final bin dropped because normalized densities have a unit-area constraint. The secondary comparison to the Phase 4a corrected expected density gives chi2/ndf = 44.56/9 = 4.951 with p = 1.113e-06. The peak and 1994 near-peak partitions still fail the predeclared chi2/p-value checks, so the regression is not cleared by demoting scan-inclusive aggregation alone.

## Covariance Diagnostics

The total diagnostic covariance is the sum of the 10 percent data statistical covariance after applying the Phase 4a correction factors and the Phase 4a expected-model covariance. This carries the approved Phase 4a uncertainty model into the partial data validation without resizing any systematic after seeing data.

| Matrix | Rank | Min eig. | Max eig. | Cond. | PSD |
| --- | --- | --- | --- | --- | --- |
| data_stat_density_covariance | 9 | 3.148e-20 | 0.002804 | 883.4 | 1 |
| phase4a_expected_model_covariance_density | 9 | -9.978e-20 | 0.0366 | 1.034e+04 | 1 |
| total_diagnostic_covariance_density | 9 | 7.598e-21 | 0.03882 | 5763 | 1 |
| total_diagnostic_covariance_reduced_drop_last_bin | 9 | 4.849e-06 | 0.03882 | 8005 | 1 |

![Primary peak partial thrust covariance correlation. The matrix shows the total diagnostic correlation used for the peak corrected-thrust comparison after adding data statistics and Phase 4a expected-model covariance. The unit-area normalization constraint is handled by dropping the final bin for chi2 calculations.](figures/partial_covariance_correlation.pdf)


The covariance-component diagnostics below are diagnostics only. They decompose the primary peak residual with data-stat-only, Phase 4a-model-only, and total covariance choices; they do not redefine the pass/fail statistic.

| Component | Chi2 | NDF | Chi2/NDF | p-value | Trace fraction |
| --- | --- | --- | --- | --- | --- |
| data_stat_only | 84.37 | 9 | 9.374 | 2.18e-14 | 0.1455 |
| phase4a_model_only | 78.53 | 9 | 8.725 | 3.166e-13 | 0.8545 |
| total | 35.55 | 9 | 3.95 | 4.766e-05 | 1 |

The leading reduced-covariance eigenmodes localize which whitened residuals dominate the primary peak chi2. These values are serialized in `phase4_inference/4b_partial/outputs/results/partial_validation_comparisons.json` and plotted for the primary and cross-check partitions.

| Mode | Eigenvalue | Whitened residual | Chi2 contribution |
| --- | --- | --- | --- |
| 3 | 0.0007044 | -3.245 | 10.53 |
| 4 | 0.001543 | -2.768 | 7.662 |
| 2 | 0.0003372 | 2.333 | 5.444 |
| 7 | 0.003903 | 2.287 | 5.229 |
| 1 | 0.0001082 | -1.632 | 2.664 |

![Primary peak whitened residuals. The bars show the reduced-covariance eigenmode residuals for the peak corrected-thrust comparison with the Phase 4a expected truth reference. This decomposes the failing chi2 without changing correction factors, binning, or covariance sizes.](figures/partial_whitened_residuals_peak.pdf)


![All-scan whitened residuals. The bars show the reduced-covariance eigenmode residuals for the scan-inclusive cross-check against the Phase 4a expected truth reference. This is audit-only and remains separate from the pre-downscope peak validation.](figures/partial_whitened_residuals_all_scan.pdf)


## Hadronic Lineshape Readiness

For strict independent ALEPH reproduction, exact local period mapping, source-specific background inputs, off-peak acceptance, exact ZFITTER/TOPAZ0-style ISR implementation, and active local covariance remain blockers. For the corrected reference-input path, these are provenance limitations handled by published external inputs, not blockers to the three-energy-point Phase 4b validation.

The hadronic lineshape branch remains active as preparation, but it is not approved for Phase 4c or final local parameter extraction.

| Requirement | Status | Evidence |
| --- | --- | --- |
| published luminosity | partial | ALEPH Table 4 rows are transcribed; rows marked indicative_from_selected_hadrons are not independent luminosity inputs. |
| published beam energy | partial | ALEPH Table 4 energies are transcribed; Table 2 covariance is not activated numerically. |
| archived selected hadronic yields | active | Phase 3 corrected-scope selected yields are assigned to Table 4 rows by same-year nearest energy. |
| hadronic backgrounds | partial_candidate_not_activated | ALEPH Section 8 and Table 9 provide published background candidates, but local aftercut applicability and covariance are not reviewed. |
| hadronic efficiency and acceptance | partial | local MC provides candidate aftercut-retention efficiency only; ALEPH Table 9 and Section 8.1 provide published selection-efficiency and off-peak acceptance evidence, but neither is activated as a local compact-aftercut correction. |
| off-peak detector modelling | partial_candidate_not_activated | ALEPH Section 6.2 documents full detector-simulation samples at peak and off-peak, but accessible local detector MC remains single-energy near-peak MC and no matched off-peak local correction is activated. |
| ISR-convoluted fit model | contract_recovered_not_implemented | ALEPH Section 13 gives the ISR-convoluted Breit-Wigner and fit-covariance contract; implementation remains blocked until non-circular corrected cross-section inputs exist. |
| full fit covariance | blocked | beam-energy, luminosity, background, efficiency, and statistical covariance are not activated in one reviewed fit covariance. |

The strict-local blocker table is consolidated from the reviewed Phase 4a v4 hadronic contracts. Each listed item remains required for strict independent reproduction, but the active reference-input validation handles the corresponding missing inputs with explicit `published_external_input` provenance.

| Blocker | Status | Needed before strict gate | Needed before reference-input gate | Evidence |
| --- | --- | --- | --- | --- |
| exact_local_period_and_luminosity_denominator_mapping | blocked | 1 | 0 | Local year/energy nearest matching exists, but official run boundaries, period labels, and archive denominator semantics remain unrecovered. |
| hadronic_correction_and_background_applicability | nonfinal_applicability_contract_source_traced | 1 | 0 | Published ALEPH correction/background candidates are source-traced but not activated for the local compact aftercut archive. |
| offpeak_acceptance_or_detector_mc | STILL BLOCKED | 1 | 0 | Local detector MC is peak-only while archived data include off-peak scan points; no schema-matched acceptance correction is active. |
| full_fit_covariance | partial_covariance_contract_recovered_not_fit_ready | 1 | 0 | Correction/background covariance, ALEPH Ref. 41, and final corrected-cross-section covariance remain missing or inactive. |
| isr_convoluted_fit_implementation | contract_recovered_fit_blocked | 1 | 0 | The ISR/Breit-Wigner contract is recovered, but the model is not implemented against non-circular corrected cross sections. |

![Hadronic lineshape readiness at Phase 4b. The statuses carry forward the Phase 4a readiness assessment after adding 10 percent split diagnostics. Exact period mapping, backgrounds, off-peak acceptance, ISR modelling, and active covariance remain insufficient for a non-circular lineshape fit.](figures/partial_lineshape_readiness.pdf)


No luminosity is derived from selected counts. Published ALEPH luminosity and beam-energy inputs remain preparation inputs only until their covariance and local-period mapping are reviewed.

## Hadronic Lineshape Gate Attempt

This continuation adds a candidate hadronic cross-section input table, a user-requested three scan-point generated-before MC efficiency path, and the active reference-input lineshape validation under the same fixed-seed 10 percent Phase 4b boundary. The retired v6 row-level path remains excluded.

| Row | sqrt(s) GeV | Selected | 10 percent lumi nb^-1 | Local-eff candidate sigma nb | Status |
| --- | --- | --- | --- | --- | --- |
| 1992:lcal | 91.28 | 32,379 | 1230 | 27.79 | candidate_input_not_final_measurement |
| 1992:sical | 91.27 | 19,701 | 874.9 | 23.77 | candidate_input_not_final_measurement |
| 1993:peak-pre-scan | 91.3 | 13,557 | 531.4 | 26.93 | candidate_input_not_final_measurement |
| 1993:peak-2 | 89.43 | 6,386 | 807 | 8.353 | candidate_input_not_final_measurement |
| 1993:peak | 91.19 | 22,011 | 913.5 | 25.43 | candidate_input_not_final_measurement |
| 1993:peak+2 | 93.02 | 9,381 | 869 | 11.39 | candidate_input_not_final_measurement |
| 1994:peak-no-sical | 91.22 | 36,251 | 1244 | 30.76 | candidate_input_not_final_measurement |
| 1994:peak | 91.2 | 93,395 | 4270 | 23.09 | candidate_input_not_final_measurement |
| 1995:peak-pre-scan | 91.29 | 20,617 | 1240 | 17.56 | candidate_input_not_final_measurement |
| 1995:peak-2 | 89.44 | 6,057 | 812.1 | 7.872 | candidate_input_not_final_measurement |
| 1995:peak | 91.28 | 19,731 | 487.2 | 42.74 | candidate_input_not_final_measurement |
| 1995:peak+2 | 92.97 | 9,665 | 937.2 | 10.88 | candidate_input_not_final_measurement |

![Candidate hadronic cross sections. The points show fixed-seed 10 percent selected archived hadronic yields divided by published ALEPH luminosities under explicitly labelled correction scenarios, including the generated-before MC candidate. These are candidate diagnostics, not final corrected cross sections, because correction/background applicability and full covariance remain incomplete.](figures/candidate_hadronic_cross_sections.pdf)


The scan-aggregate path sums fixed-seed selected yields and scaled published ALEPH Table 4 luminosities into `low_scan`, `peak`, and `high_scan`. The `near_peak_side` selected-yield row is folded into the luminosity-weighted peak aggregate, giving 244,682 + 12,960 = 257,642 selected events. The generated-before MC efficiency candidate brings the three aggregate cross sections near the published hadronic scale, but it remains candidate-only because the `tgenBefore` denominator semantics, correction/background applicability, off-peak acceptance, and full covariance are not reviewed as final. Table 21 is used only as an explicit published-reference input for the downscoped closure path; `table21_used_for_calibration=false` remains serialized for the retired strict-local candidate comparisons.

| Scan group | sqrt(s) GeV | Selected | 10 percent lumi nb^-1 | Generated-before sigma nb | Table 21 reference nb | Status |
| --- | --- | --- | --- | --- | --- | --- |
| low_scan | 89.44 | 12,443 | 1619 | 10.24 | 9.935 | scan_aggregate_candidate_input_not_final_measurement |
| peak | 91.23 | 257,642 | 1.079e+04 | 31.81 | 30.51 | scan_aggregate_candidate_input_not_final_measurement |
| high_scan | 92.99 | 19,046 | 1806 | 14.05 | 14.17 | scan_aggregate_candidate_input_not_final_measurement |

| Scan group | Ratio to Table 21 | Pull | Table 21 used for calibration |
| --- | --- | --- | --- |
| low_scan | 1.03 | 3.117 | 0 |
| peak | 1.042 | 18.61 | 0 |
| high_scan | 0.9913 | -1.134 | 0 |

![Scan-aggregate generated-before hadronic cross sections. The markers show the three scan-group candidate inputs built from summed fixed-seed selected yields and summed scaled published ALEPH Table 4 luminosities. Published Table 21 hadronic cross sections are overlaid only as validation references and are not used to choose, tune, or calibrate the generated-before efficiency.](figures/candidate_hadronic_scan_group_cross_sections.pdf)


![Candidate fit residuals. The residuals compare candidate cross-section inputs to the non-final toy diagnostic fit and are shown only to test plumbing and identify scale problems. The three-point scan-aggregate fit is underconstrained by construction and does not authorize final resonance-parameter results.](figures/candidate_hadronic_fit_residuals.pdf)


![Candidate covariance correlation. The matrix visualizes the current scan-aggregate candidate covariance for the generated-before scenario, including the common candidate-efficiency component. The matrix is a diagnostic covariance only and is not the final hadronic lineshape fit covariance.](figures/candidate_hadronic_covariance_correlation.pdf)


| Item | Value |
| --- | --- |
| gate status | candidate_diagnostics_human_gate_blocked |
| human gate ready | 0 |
| fit diagnostic | computed_diagnostic_not_final |
| fit scenario | generated_before_to_reconstructed_selected_efficiency_candidate |
| fit triviality alarm | 1 |
| reason not final | This is not final: the fit uses candidate cross sections, incomplete covariance, and a toy Lorentzian model rather than a ZFITTER-equivalent ISR-convoluted Breit-Wigner. Parameters are diagnostic plumbing checks only; for three scan groups and three toy parameters the fit is algebraically underconstrained and must not be treated as validation. |

| Blocker | Status | Needed before human gate |
| --- | --- | --- |
| exact_local_period_and_luminosity_denominator_mapping | blocked | 1 |
| correction_background_applicability | candidate_only_not_activated | 1 |
| full_generated_to_selected_efficiency | candidate_serialized_generated_before_semantics_require_review | 1 |
| offpeak_acceptance_or_detector_mc | blocked | 1 |
| full_fit_covariance | incomplete | 1 |
| isr_convoluted_fit_implementation | toy_diagnostic_only_not_zfitter_equivalent | 1 |

## Reference-Input Hadronic Lineshape Validation

The active downscoped path records effective Table-21/reference scale factors between the local generated-before candidate and the published reference cross sections. The nominal fit then uses the three published reference cross sections for a leading-log ISR-template closure. Published ALEPH `M_Z` and `Gamma_Z` are fixed external inputs, so the fit floats only the normalization. The fitted normalization is an ISR-template amplitude, not the deconvolved LEP `sigma0_had` pseudo-observable, and the closure is not an independent local cross-section validation.

| Item | Value |
| --- | --- |
| nominal fit status | computed |
| nominal chi2/ndf | 4.0487/2 |
| nominal p-value | 0.1321 |
| ISR-template amplitude nb | 44.09 |
| amplitude uncertainty nb | 0.03169 |
| nominal covariance | diagonal published-reference cross-section uncertainties |
| nominal role | published Table-21/reference cross sections for model-plumbing closure |
| local-MC-only cross-check chi2/ndf | 55.824/2 |
| local-MC-only cross-check p-value | 7.552e-13 |

| Scan group | Effective Table-21/reference scale factor | Published-reference-only uncertainty | Local-reference pull |
| --- | --- | --- | --- |
| low_scan | 0.9704 | 0.002813 | 3.264 |
| peak | 0.9593 | 0.0007484 | 19.8 |
| high_scan | 1.009 | 0.002424 | -1.193 |

![Reference-input hadronic lineshape closure. The fitted points are the three published Table-21/reference hadronic cross sections associated with the fixed-seed 10 percent selected-yield rows, and the curve is the leading-log ISR-convolved Breit-Wigner shape with published ALEPH M_Z and Gamma_Z fixed. The open squares show the local generated-before candidate as a cross-check only; the fitted normalization is not the deconvolved LEP sigma0_had pseudo-observable and not an independent ALEPH official reproduction.](figures/reference_input_hadronic_lineshape_fit.pdf)


## Blocked And External-Reference Quantities

The independent local e+e-, mu+mu-, and tau+tau- paths remain blocked by the archived aftercut ntuple organization. Consequently, local `R_l`, local `N_nu`, local `R_l`-based alpha_s, and local lepton-channel covariance are not computed in Phase 4b.

Published-input-derived `R_l`, `N_nu`, and width quantities remain external references only. They can be cited for context in the analysis note, but this Phase 4b artifact does not turn them into archive-derived measurements.

## Commitment Status

| Commitment | Phase 4b status |
| --- | --- |
| D1 | Resolved guard remains active: no count-derived luminosity or absolute cross section is formed. |
| D10 | The 10 percent thrust diagnostic is retained as audit history only; thrust alpha_s is downscoped because D19 is unsupported for the current local archive. |
| D11 | No systematic is resized after seeing 10 percent data; Phase 4a covariance is carried forward. |
| D15 | Corrected four-channel and hadronic-readiness guards are preserved, but the prior active thrust branch is superseded by the Phase 3 D19 downscope. |
| D17 | Unfolding/correction conventions remain binding for any future thrust scope; current thrust diagnostics are audit-only after the D19 downscope. |
| D18 | Published R_l and N_nu remain external reference context only. |
| D19 | unsupported_downscope_required: reviewed Phase 3 nominal peak and 1994_near_peak detector-level thrust gates fail; this Phase 4b artifact is superseded for D19-based human-gate and Phase 4c thrust use. |
| D21 | Published-input anti-tautology rule preserved. |
| D5 | Resolved guard remains active: no local four-channel classification is attempted. |
| D7 | Blocked guard remains active: no local R_l is formed from archived aftercut files. |
| D8 | Hadronic lineshape strict-independent extraction remains blocked; the corrected reference-input path adds a published-reference closure fit. |
| downstream_d19_downscope | d19_status=unsupported_downscope_required; phase4b_human_gate_status=reference_input_hadronic_review_ready_d19_thrust_blocked; phase4c_hadronic_status=not_authorized_until_phase4b_hadronic_gate; phase4c_thrust_status=blocked_by_phase3_d19_downscope |
| phase4b_human_gate_status | reference_input_hadronic_review_ready_d19_thrust_blocked |
| phase4b_validation_status | review_required_chi2_alarm |
| phase4c_hadronic_status | not_authorized_until_phase4b_hadronic_gate |
| phase4c_thrust_status | blocked_by_phase3_d19_downscope |

## Machine-Readable Outputs

- `phase4_inference/4b_partial/outputs/results/partial_split_manifest.json`: deterministic split configuration, file counts, and selected-key digest.
- `phase4_inference/4b_partial/outputs/results/partial_hadronic_yields.json`: 10 percent selected yields by file, year, and scan group.
- `phase4_inference/4b_partial/outputs/results/partial_thrust_data_result.json`: corrected 10 percent thrust diagnostic and covariance arrays.
- `phase4_inference/4b_partial/outputs/results/partial_validation_comparisons.json`: pulls and full-covariance chi2 comparisons to Phase 4a expected references.
- `phase4_inference/4b_partial/outputs/results/partial_covariance_diagnostics.json`: covariance matrices, correlations, eigenvalues, rank, and PSD checks.
- `phase4_inference/4b_partial/outputs/results/partial_thrust_partition_diagnostics.json`: D19-relevant partition diagnostics, covariance decompositions, eigenmode residuals, and no-tuning metadata.
- `phase4_inference/4b_partial/outputs/results/partial_input_provenance.json`: provenance labels for the inputs used here.
- `phase4_inference/4b_partial/outputs/results/partial_commitment_status.json`: commitment status and D19 downscope block for Phase 4b.
- `phase4_inference/4b_partial/outputs/results/blinding_guard.json`: fixed-seed partial-unblinding guard and forbidden-output checklist.
- `phase4_inference/4b_partial/outputs/results/hadronic_phase4b_scope_status.json`: current hadronic-preparation status guard, hadronic split/yield validation verdict, and blocker table.
- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_gate_inputs.json`: candidate hadronic cross-section inputs, correction choices, and provenance classes.
- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_scan_group_inputs.json`: three scan-group aggregate candidate inputs and Table 21 validation-only comparisons.
- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_gate_covariance.json`: candidate covariance components and missing final-covariance ledger.
- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_fit_diagnostic.json`: non-final toy fit diagnostic and residuals.
- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_gate_status.json`: gate attempt status, blockers removed, blockers retained, and authorization guards.
- `phase4_inference/4b_partial/outputs/results/reference_input_hadronic_lineshape_fit.json`: active three-energy-point reference-input hadronic validation fit.
- `phase4_inference/4b_partial/outputs/HADRONIC_LINESHAPE_GATE.md`: focused hadronic-lineshape gate artifact.
- `phase4_inference/4b_partial/outputs/REFERENCE_INPUT_HADRONIC_LINESHAPE_4B.md`: focused reference-input lineshape validation artifact.
- `phase4_inference/4b_partial/outputs/arrays/partial_thrust_arrays.npz`: compact numerical arrays for the note writer and reviewers.

Reproduction commands:

```bash
pixi run p4b-partial
pixi run p4b-plots
pixi run p4b-hadronic-lineshape-gate
pixi run p4b-hadronic-lineshape-plots
pixi run p4b-reference-input-lineshape
pixi run p4b-reference-input-lineshape-plots
pixi run p4b-artifact
pixi run p4b-check
```

The combined task is:

```bash
pixi run p4b
```

## Human Gate Status

This artifact is ready for review as the **reference-input** Phase 4b human-gate package after the note writer and typesetter update the compiled PDF. It is not ready for strict independent ALEPH reproduction approval. D19 thrust remains `unsupported_downscope_required`, and Phase 4c remains unauthorized until the reference-input 4b package and review pass.

The note writer must present the two ledgers separately: strict independent reproduction remains blocked, while reference-input hadronic validation is the active 4b path. It should not ask the human to approve full unblinding from this executor output alone.
