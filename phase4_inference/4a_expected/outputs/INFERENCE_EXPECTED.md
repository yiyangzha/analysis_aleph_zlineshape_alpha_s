# Phase 4a Expected Inference: Corrected Scope

## Summary

Phase 4a now has a corrected-scope expected inference product. The independent four-channel ALEPH reproduction remains blocked, so this artifact does not quote local e+e-, mu+mu-, tau+tau-, local $R_l$, local $N_\nu$, local $R_l$-based $\alpha_s(M_Z)$, or observed-data results. The originally active output was an MC-only expected thrust correction with validation, plus a hadronic-lineshape readiness assessment based on published-input availability.

**Supersession status after reviewed Phase 3 regression:** the thrust-correction portion of this artifact is retained as audit history only. The reviewed Phase 3 regression sets D19 to `unsupported_downscope_required` in `phase3_selection/outputs/phase3_regression_d19_status_from_4a.json`: nominal peak detector-level `Thrust` fails with chi2/ndf = 23.2301 and p = 4.14e-40, and `1994_near_peak` fails with chi2/ndf = 22.4517 and p = 1.22e-38. Therefore this Phase 4a artifact is superseded for thrust $\alpha_s$, observed thrust results, D19-based Phase 4b human-gate approval, and Phase 4c thrust use. The D19 downscope does not block the hadronic lineshape continuation branch.

All Phase 4a numerical outputs are machine-readable under `phase4_inference/4a_expected/outputs/results/`. The analysis note writer should read those JSON files directly rather than transcribing from this prose.

## Input Provenance

| Input | Provenance | Path |
| --- | --- | --- |
| hadronic selected yields | measured_from_archived_data | /sandbox/work/jfc/analyses/aleph_zlineshape_alpha_s/phase3_selection/outputs/hadronic_yields_corrected_scope.json |
| hadronic efficiency candidates | measured_from_MC | /sandbox/work/jfc/analyses/aleph_zlineshape_alpha_s/phase3_selection/outputs/hadronic_efficiency_inputs_corrected_scope.json |
| thrust response and correction | measured_from_MC | /sandbox/work/jfc/analyses/aleph_zlineshape_alpha_s/phase4_inference/4a_expected/outputs/results/thrust_expected_result.json |
| ALEPH luminosity and beam-energy tables | published_external_input | /sandbox/work/jfc/analyses/aleph_zlineshape_alpha_s/phase4_inference/4a_expected/outputs/aleph_ep_99_104_inputs.json |
| published cross-section ratio references | published_external_input_derived_reference | /sandbox/work/jfc/analyses/aleph_zlineshape_alpha_s/phase4_inference/4a_expected/outputs/results/published_reference_quantities.json |

The key guard is unchanged from the corrected strategy: luminosity is never derived from the same local event counts that would enter a cross-section or lineshape fit. Published ALEPH luminosity and beam-energy inputs are preparation inputs only until exact period mapping, covariance activation, background inputs, and off-peak acceptance are complete.

## Hadronic Lineshape Readiness

| Required input | Status | Evidence |
| --- | --- | --- |
| published luminosity | partial | ALEPH Table 4 transcribed; exact local period assignment still preparation-only |
| published beam energy | partial | ALEPH Tables 2 and 4 transcribed; covariance convention unresolved |
| luminosity covariance | partial | ALEPH Tables 5-7 transcribed; active covariance not yet built |
| exact local period mapping | blocked | local files are merged and lack paper period labels |
| hadronic backgrounds | blocked | no source-specific published/control uncertainties activated |
| hadronic efficiency and acceptance | partial | near-peak local MC conditional efficiency exists; off-peak acceptance absent |
| off-peak detector modelling | blocked | conditional on events already present in reconstructed aftercut ntuples; not a full generated-to-selected efficiency |
| ISR-convoluted fit model | blocked | not implemented until non-circular corrected cross-section inputs exist |
| full fit covariance | blocked | Ref. 41 or equivalent covariance package not recovered and activated |

The hadronic lineshape branch is active as preparation but blocked for fitted values. The Phase 4a result JSON keeps `M_Z`, `Gamma_Z`, and `sigma0_had` null, and `hadronic_lineshape_status.json` records `fit_quoted = false`.

## Thrust Expected Correction

The thrust observable is $\tau = 1 - T$ using the Phase 1 D19 particle-level definition. Phase 4a used MC-only pseudo-data: the derivation half of the local ALEPH MC supplied bin-by-bin correction factors, and the statistically independent validation half was corrected and compared to validation truth. After the reviewed Phase 3 regression, these products are audit-only because selected detector-level D19 thrust support is not validated for the current local archive.

| Tau bin | Center | Correction | Correction unc. | Expected density | Total unc. |
| --- | --- | --- | --- | --- | --- |
| 0.00-0.02 | 0.01 | 0.5925 | 0.0034 | 6.573 | 0.094 |
| 0.02-0.04 | 0.03 | 1.087 | 0.0047 | 15.66 | 0.15 |
| 0.04-0.06 | 0.05 | 1.118 | 0.0065 | 8.496 | 0.068 |
| 0.06-0.08 | 0.07 | 1.127 | 0.0084 | 5.199 | 0.045 |
| 0.08-0.10 | 0.09 | 1.13 | 0.01 | 3.515 | 0.048 |
| 0.10-0.12 | 0.11 | 1.129 | 0.012 | 2.513 | 0.053 |
| 0.12-0.16 | 0.14 | 1.146 | 0.011 | 1.665 | 0.015 |
| 0.16-0.20 | 0.18 | 1.146 | 0.014 | 1.017 | 0.014 |
| 0.20-0.30 | 0.25 | 1.159 | 0.013 | 0.462 | 0.0046 |
| 0.30-0.50 | 0.4 | 1.279 | 0.037 | 0.0375 | 0.001 |

The response diagonal fraction is 0.589. The normalized-density covariance is singular by construction because the distribution integrates to unity; full-covariance chi2 values therefore use the reduced covariance with the final bin dropped.

### Regression Audit: Response Semantics and Method Adequacy

The Phase 4a regression audit does not tune the correction using 10% data. It records response, semantic, and covariance diagnostics needed to decide whether Phase 4a can validly absorb the Phase 4b validation failure.

| Diagnostic | Value | Interpretation |
| --- | --- | --- |
| Nominal t to tgen response diagonal fraction | 0.589 | entry-aligned selected MC response |
| Nominal response condition number | 11.99 | positive singular values of column-normalized response |
| Matched tgenBefore pairs | 731006 | not_promoted_to_nominal_without_archive_semantic_documentation |
| Max tgenBefore minus tgen density shift | 0 | semantic cross-check only |

The nominal `t` to `tgen` response remains the frozen Phase 4a correction input because `t` and `tgen` have matched entry counts. The `tgenBefore` tree has more entries and is only event-key matched for selected reconstructed events; it is not promoted to nominal without external archive documentation of the particle-level semantics.

## Validation

| Test | Chi2 | NDF | p-value | Verdict |
| --- | --- | --- | --- | --- |
| Split closure full covariance | 7.183 | 9 | 0.618 | True |
| Split closure diagonal | 5.84 | 9 | 0.756 | diagnostic |
| Alternative NNLS cross-check (stat cov.) | 14.44 | 9 | 0.108 | True |
| Stress 5% | 3.279 | 9 | 0.952 | True |
| Stress 10% | 3.339 | 9 | 0.949 | True |
| Stress 20% | 3.465 | 9 | 0.943 | True |
| Stress 50% | 3.847 | 9 | 0.921 | True |

The split closure is the primary Phase 4a validation because it uses statistically independent MC halves. The stress tests apply graded truth-shape deformations of 5%, 10%, 20%, and 50% to the validation half; their pass/fail metric is the reduced full-covariance chi2, and diagonal chi2 is retained only as a diagnostic. The alternative-method cross-check uses non-negative least-squares inversion of the response matrix and is tested against the reduced statistical covariance, independent of the correction-method outer-product uncertainty. The truth-tree semantic variation compares matched `tgen` and `tgenBefore` distributions and remains a blocker for any final thrust-based $\alpha_s(M_Z)$ quote until the archive particle-level semantics are documented.

| Stress | Pull RMS | Max |pull| | Diag. chi2 | Diag. p | Dominant variance |
| --- | --- | --- | --- | --- | --- |
| 5% | 0.594 | 1.16 | 3.172 | 0.957 | correction_factor_uncertainty |
| 10% | 0.596 | 1.14 | 3.2 | 0.956 | correction_factor_uncertainty |
| 20% | 0.602 | 1.11 | 3.259 | 0.953 | correction_factor_uncertainty |
| 50% | 0.615 | 1.03 | 3.406 | 0.946 | correction_factor_uncertainty |

The stress-test pull RMS values below 0.7 indicate overcoverage for these smooth deformations. The serialized coverage diagnostics identify the combined validation-target statistics, corrected-reco statistics, and correction-factor uncertainty as limiting the resolving power; Phase 4a can establish correction-chain readiness but cannot claim sensitivity to small smooth truth-shape tilts at the quoted uncertainty level.

## Systematics

| Source | Variation size source | Status | Max abs density impact |
| --- | --- | --- | --- |
| MC statistical uncertainty | event-category bootstrap equivalent to event-level resampling for this binned correction chain | propagated | 0.0566 |
| Correction method | measured difference between bin-by-bin correction and NNLS response-matrix correction | propagated_as_outer_product | 0.139 |
| Truth-tree semantics | measured difference between matched tgen and tgenBefore truth densities | candidate_systematic_blocks_final_alpha_s_without_documentation | 0 |
| Stress non-closure | graded shape-deformation closure residuals | validation_only_not_added_to_total_covariance | 0.0434 |

Every systematic or validation variation is measured from MC or published inputs. No arbitrary flat variation, including no placeholder ±50% background variation, is introduced.

### Named Covariance Decomposition

The former aggregate Phase 4a model covariance is now decomposed into named machine-readable sources. The included covariance sources reconstruct the total covariance with maximum absolute matrix difference 0.

| Source | Included | Reduced trace [%] | Max impact | Status |
| --- | --- | --- | --- | --- |
| mc statistical correction uncertainty | yes | 23.7 | 0.0566 | included_in_total |
| correction method migration uncertainty | yes | 76.3 | 0.139 | included_in_total_as_outer_product |
| truth branch semantics uncertainty | yes | 0 | 0 | included_in_total_as_outer_product_but_semantics_remain_blocker |
| stress nonclosure shape dependence | validation only | 9.99 | 0.0434 | validation_only_not_in_total |

The reduced-trace dominance audit status is `review_required`. The correction-method/migration source is the largest included source but remains below the 80% reduced-trace threshold; any bin-local diagonal dominance is serialized for reviewer inspection in `thrust_covariance_decomposition.json`.

### Reduced-Covariance Basis Audit

| Diagnostic | Drop-final chi2 | Projection chi2 | Drop-bin spread |
| --- | --- | --- | --- |
| Split closure stat covariance | 7.183 | 7.183 | 3.94e-13 |
| NNLS shift stat covariance | 14.44 | 14.44 | 2.21e-13 |

The drop-final-bin convention is numerically equivalent to the sum-zero projection for the split closure and NNLS-shift diagnostics. This check verifies the normalization-constraint treatment and is independent of the 10% data.

### Detector-Level Cascade Diagnostic

The Phase 4b 10% sample is used here only to diagnose origin, not to change Phase 4a correction factors, covariance sizes, systematic magnitudes, binning, fit ranges, or method choice.

| Partition | Ratio 0.16-0.20 | Ratio 0.20-0.30 | Corrected chi2/NDF | p-value | Status |
| --- | --- | --- | --- | --- | --- |
| peak | 0.934 | 0.962 | 35.55/9 | 4.77e-05 | review_required_chi2_alarm |
| 1994_near_peak | 0.932 | 0.95 | 38.14/9 | 1.64e-05 | review_required_chi2_alarm |

Regression audit status: `phase3_cascade_recommended`. Recommendation: Open a Phase 3 regression before further Phase 4b approval: peak and 1994_near_peak corrected validations fail, and the peak detector-level tail deficit is already visible before applying Phase 4a correction.

## Figures

![Hadronic lineshape readiness. Each point marks whether a required input is blocked, partial, or ready for a non-circular hadronic lineshape fit. The branch remains preparation-only because exact period mapping, background inputs, off-peak acceptance, and active covariance are not complete.](figures/hadronic_lineshape_readiness.pdf){#fig:hadronic_lineshape_readiness}

![Split-sample thrust closure pulls. Pulls compare the corrected validation-half pseudo-data with validation truth using the normalized-density statistical covariance. The final bin is omitted from the full-covariance chi2 because the normalized covariance has a unit-area constraint.](figures/thrust_closure_pulls.pdf){#fig:thrust_closure_pulls}

![Thrust correction factors. The bin-by-bin factors use the derivation half of the MC sample and are shown with finite-MC uncertainties propagated from detector and particle counts. These factors are applied only to MC pseudo-data in Phase 4a.](figures/thrust_correction_factors.pdf){#fig:thrust_correction_factors}

![Thrust total covariance correlation. The matrix visualizes the normalized-density covariance after adding measured correction-method and truth-semantics outer-product components. The normalization constraint produces strong bin-to-bin correlations that are handled by the reduced-covariance chi2.](figures/thrust_covariance_correlation.pdf){#fig:thrust_covariance_correlation}

![Thrust covariance source decomposition. The points show the reduced trace fraction for each named Phase 4a covariance or validation source, with filled circles indicating components included in the total covariance and the square indicating a validation-only stress source. The correction-method/migration component is the largest included source, while no included source exceeds the 80% reduced-trace audit threshold.](figures/thrust_covariance_source_trace.pdf){#fig:thrust_covariance_source_trace}

![Detector-level cascade diagnostic from the frozen 10% validation sample. The ratios compare the Phase 4b peak and 1994 near-peak detector-level data densities with the Phase 4a validation-half reconstructed MC density before correction. This figure is diagnostic-only and is not used to tune the Phase 4a correction or covariance.](figures/thrust_detector_cascade_diagnostic.pdf){#fig:thrust_detector_cascade_diagnostic}

![Corrected expected thrust distribution. The corrected validation-half MC pseudo-data are compared with the statistically independent validation truth distribution using the total preparation covariance. Agreement here is a closure diagnostic, not an observed ALEPH data result.](figures/thrust_expected_distribution.pdf){#fig:thrust_expected_distribution}

![Thrust correction-method comparison. The bin-by-bin corrected validation density is compared with the NNLS response-matrix density using the same statistical uncertainty scale for display. The method difference is serialized as a named covariance component rather than hidden in an aggregate model uncertainty.](figures/thrust_method_comparison.pdf){#fig:thrust_method_comparison}

![Reduced-covariance basis audit. The points show the chi2 obtained when each normalized-density bin is dropped in turn for the split-closure and NNLS-shift diagnostics. The flatness of the scan verifies that the final-bin drop convention is equivalent to other valid reduced bases for these diagnostics.](figures/thrust_reduced_covariance_basis.pdf){#fig:thrust_reduced_covariance_basis}

![Thrust response matrix. The matrix is derived from the MC-only Phase 4a split using reconstructed detector-level thrust and matched `tgen` particle-level thrust, and each particle-level column is normalized to unit probability. After the reviewed Phase 3 D19 downscope, the response-matrix cross-check and covariance diagnostics are retained as audit history only.](figures/thrust_response_matrix.pdf){#fig:thrust_response_matrix}

![Thrust response semantics comparison. The same-bin response probabilities are shown for the nominal `t` to `tgen` response and the event-key matched `t` to `tgenBefore` response. The agreement is a numerical cross-check only; it does not prove the particle-level semantics needed for a final alpha-s extraction.](figures/thrust_response_semantics.pdf){#fig:thrust_response_semantics}

![Thrust stress-test diagnostics. The points summarize graded 5%, 10%, 20%, and 50% truth-shape deformations applied to the validation half before correction, using the reduced full-covariance p-value as the primary statistic. The test checks whether the nominal correction can recover shapes that differ from the derivation prior and exposes the limited resolving power when all validation uncertainties are included.](figures/thrust_stress_tests.pdf){#fig:thrust_stress_tests}

![Thrust systematic impact summary. The curves show measured per-bin impacts from MC statistics, correction-method comparison, truth-tree semantics, and stress non-closure diagnostics. The truth-tree semantic curve is exactly zero for the current binned matched comparison, but it remains an unresolved semantic blocker for final thrust alpha-s rather than evidence that the archive truth definition is fully documented.](figures/thrust_systematic_impacts.pdf){#fig:thrust_systematic_impacts}

## Published-Input Reference Quantities

Published-input-derived quantities are allowed only as external references with D21 independence labels. The rows below are examples from ALEPH Table 21, derived from published cross sections and not from local archived event counts.

| Year | sqrt(s) [GeV] | Reference R_l row ratio | D21 classification |
| --- | --- | --- | --- |
| 1992 | 91.28 | 20.595 | external_published_reference_derived_from_published_cross_sections_not_local_measurement |
| 1992 | 91.27 | 20.48 | external_published_reference_derived_from_published_cross_sections_not_local_measurement |
| 1993 | 91.3 | 20.641 | external_published_reference_derived_from_published_cross_sections_not_local_measurement |
| 1993 | 89.43 | 20.208 | external_published_reference_derived_from_published_cross_sections_not_local_measurement |
| 1993 | 91.19 | 20.624 | external_published_reference_derived_from_published_cross_sections_not_local_measurement |
| 1993 | 93.02 | 20.293 | external_published_reference_derived_from_published_cross_sections_not_local_measurement |

`published_reference_quantities.json` keeps local independent $N_\nu$ and $R_l$-based $\alpha_s(M_Z)$ blocked. The reference rows are context for future note prose, not Phase 4a expected results.

## Published Thrust Reference Recovery

The Phase 4a expected thrust distribution still lacks a numerical published-data overlay. `phase4_inference/4a_expected/outputs/results/published_thrust_reference_recovery.json` documents the recovery attempt: status `published_binned_values_not_recovered_in_this_environment`. The failure mode is: The session can verify that relevant published ALEPH event-shape data exist, but it did not recover a machine-readable binned thrust table with uncertainties suitable for a chi2 overlay. Same-MC validation truth is not an independent published comparison because it tests only the correction-chain closure on the local MC validation half.

## Commitment Status

| Commitment | Class | Status | Evidence |
| --- | --- | --- | --- |
| D1 | resolved | resolved_guard_no_count_derived_luminosity | phase4_inference/4a_expected/outputs/results/input_provenance.json |
| D2 | blocked | local_independent_N_nu_blocked_published_reference_only | phase4_inference/4a_expected/outputs/results/published_reference_quantities.json |
| D3 | downscoped | R_l_alpha_s_blocked_thrust_alpha_s_downscoped | phase3_selection/outputs/phase3_regression_d19_status_from_4a.json |
| D4 | resolved | validation_targets_loaded_as_references | phase4_inference/4a_expected/outputs/references.bib |
| D5 | resolved | four_channel_path_not_used_on_aftercut_files | phase4_inference/4a_expected/outputs/results/published_reference_quantities.json |
| D6 | not_applicable | four_channel_mva_infeasible_without_labels | phase3_selection/outputs/blocked_lepton_evidence_corrected_scope.json |
| D7 | blocked | local_R_l_blocked_external_R_l_labelled | phase4_inference/4a_expected/outputs/results/published_reference_quantities.json |
| D8 | blocked | lineshape_fit_blocked_preparation_active | phase4_inference/4a_expected/outputs/results/hadronic_lineshape_status.json |
| D9 | resolved | direct_missing_energy_N_nu_not_used | phase4_inference/4a_expected/outputs/results/published_reference_quantities.json |
| D10 | downscoped | thrust_alpha_s_downscoped_d19_unsupported | phase3_selection/outputs/phase3_regression_d19_status_from_4a.json |
| D11 | resolved_guard | no_arbitrary_systematic_variations_audit_only_for_thrust | phase4_inference/4a_expected/outputs/results/thrust_systematics.json |
| D12 | not_applicable | electron_channel_nominal_R_l_not_used | phase3_selection/outputs/blocked_lepton_evidence_corrected_scope.json |
| D13 | downscoped | archived_MC_response_audit_superseded_by_d19_downscope | phase3_selection/outputs/phase3_regression_d19_status_from_4a.json |
| D14 | blocked | machine_readable_inputs_partial_fit_covariance_not_active | phase4_inference/4a_expected/outputs/aleph_ep_99_104_inputs.json |
| D15 | downscoped | corrected_scope_thrust_branch_superseded_by_d19_downscope | phase3_selection/outputs/phase3_regression_d19_status_from_4a.json |
| D16 | resolved | input_provenance_table_written | phase4_inference/4a_expected/outputs/results/input_provenance.json |
| D17 | downscoped | unfolding_conventions_guard_retained_thrust_audit_superseded | phase3_selection/outputs/phase3_regression_d19_status_from_4a.json |
| D18 | resolved | published_R_l_N_nu_context_external_only | phase4_inference/4a_expected/outputs/results/published_reference_quantities.json |
| D19 | downscoped | unsupported_downscope_required | phase3_selection/outputs/phase3_regression_d19_status_from_4a.json |
| D20 | downscoped | method_parity_audit_only_d19_unsupported | phase3_selection/outputs/phase3_regression_d19_status_from_4a.json |
| D21 | resolved | published_input_anti_tautology_classification_present | phase4_inference/4a_expected/outputs/results/published_reference_quantities.json |

## Machine-Readable Outputs

- `phase4_inference/4a_expected/outputs/results/thrust_expected_result.json`: corrected MC-only expected thrust density, correction factors, covariance matrices, and response matrix.
- `phase4_inference/4a_expected/outputs/results/thrust_validation.json`: split closure, stress tests, alternative-method cross-check, truth-semantics comparison, and covariance diagnostics.
- `phase4_inference/4a_expected/outputs/results/thrust_systematics.json`: per-source systematic and validation impacts.
- `phase4_inference/4a_expected/outputs/results/thrust_response_diagnostics.json`: response semantics, particle-level definition audit, and bin-by-bin adequacy diagnostics.
- `phase4_inference/4a_expected/outputs/results/thrust_covariance_decomposition.json`: named covariance-source matrices, trace fractions, eigenmodes, and dominance audit.
- `phase4_inference/4a_expected/outputs/results/thrust_reduced_covariance_diagnostics.json`: drop-bin and sum-zero projection reduced-covariance checks.
- `phase4_inference/4a_expected/outputs/results/thrust_regression_audit_from_4b.json`: diagnostic-only 10% detector-level cascade assessment and no-tuning guard.
- `phase4_inference/4a_expected/outputs/results/hadronic_lineshape_status.json`: active vs blocked hadronic-lineshape readiness.
- `phase4_inference/4a_expected/outputs/results/published_reference_quantities.json`: labelled external reference quantities.
- `phase4_inference/4a_expected/outputs/results/input_provenance.json`: provenance classification for every Phase 4a input used by the corrected scope.
- `phase4_inference/4a_expected/outputs/results/commitment_status_phase4a.json`: machine-readable status of key corrected commitments.

## Open Issues

- Hadronic lineshape fitted values require exact local period mapping, active luminosity and beam-energy covariance, hadronic background inputs, off-peak detector acceptance, and an ISR-convoluted fit model.
- Local independent lepton channels, local $R_l$, local $N_\nu$, and local $R_l$-based $\alpha_s(M_Z)$ remain blocked by Phase 2/3 evidence.
- Thrust-based $\alpha_s(M_Z)$ is formally downscoped for the current local D19 path after the reviewed Phase 3 regression. The earlier Phase 4a correction, covariance, and method-parity outputs are audit history only.
- The Phase 3 cascade recommended by the Phase 4a regression audit has completed and been reviewed. Its machine-readable D19 status is `unsupported_downscope_required`, so D19-based Phase 4b human-gate approval and Phase 4c thrust remain blocked. Hadronic lineshape continuation remains active as preparation and needs non-circular input completion before any hadronic Phase 4b gate or Phase 4c result.

## Code Reference

- `pixi run p4a-thrust` writes the thrust expected JSON files.
- `pixi run p4a-status` writes lineshape/reference/provenance JSON files.
- `pixi run p4a-plots` writes Phase 4a figures and captions.
- `pixi run p4a-artifact` writes this artifact.
- `pixi run p4a` runs the corrected Phase 4a executor chain.
