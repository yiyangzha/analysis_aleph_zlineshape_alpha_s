# Phase 5 Figure Inventory

This inventory aggregates existing PDF figures from Phases 2, 3, 4a, 4b, and 4c for the final analysis note. Phase 5 figure paths are relative to `phase5_documentation/outputs/`, so markdown should reference them as `figures/<asset>.pdf`.

The active result is a reference-input hadronic validation/check. It uses local archived data for selected hadronic yields and published ALEPH/reference inputs for luminosity, correction, background, acceptance, and nominal reference cross sections. It is not an independent ALEPH official reproduction.

## Contract Notes

- Strict independent ALEPH reproduction remains blocked; those blockers should be documented as limitations/provenance notes, not as blockers for the reference-input path.
- The v6 row-level period/luminosity mapping is retired because it is not validated and gives large Table 21 pulls. v6 figures may be used only in a limitation/audit appendix, not as main-result figures.
- The older D19 official-style thrust route remains a blocked audit branch. The reopened Codex thrust-template figures are active local template results, not precision NNLO+NLLA event-shape results.
- Duplicate Phase 4 copies of Phase 2/3 figures are retained in the asset pool for provenance, but the recommended main-text references use original Phase 2/3 assets where possible.

## Summary

- Total Phase 5 PDF assets: 121
- Required main: 27
- Required limitation/audit appendix: 42
- Optional appendix: 52

By source phase:

| Phase | Assets |
|---|---:|
| phase2 | 9 |
| phase3 | 16 |
| phase4a | 35 |
| phase4b | 51 |
| phase4c | 6 |
| phase5 | 4 |

## Required Main-Text Candidates

These figures should be considered required for the final AN figure story, usually with composition annotations to reduce standalone figure count.

| Asset | Provenance | Recommended AN usage |
|---|---|---|
| `figures/phase2_charged_multiplicity.pdf` | `phase2_exploration/outputs/figures/charged_multiplicity.pdf` | Sample characterization and data-quality figure, preferably composed. |
| `figures/phase2_energy_coverage.pdf` | `phase2_exploration/outputs/figures/energy_coverage.pdf` | Sample characterization and data-quality figure, preferably composed. |
| `figures/phase2_missing_momentum.pdf` | `phase2_exploration/outputs/figures/missing_momentum.pdf` | Sample characterization and data-quality figure, preferably composed. |
| `figures/phase2_thrust.pdf` | `phase2_exploration/outputs/figures/thrust.pdf` | Sample characterization and data-quality figure, preferably composed. |
| `figures/phase2_visible_momentum.pdf` | `phase2_exploration/outputs/figures/visible_momentum.pdf` | Sample characterization and data-quality figure, preferably composed. |
| `figures/phase3_archive_cutflow.pdf` | `phase3_selection/outputs/figures/archive_cutflow.pdf` | Selection/cutflow and selected-sample validation figure, preferably composed. |
| `figures/phase3_nminus1_charged_multiplicity.pdf` | `phase3_selection/outputs/figures/nminus1_charged_multiplicity.pdf` | Selection/cutflow and selected-sample validation figure, preferably composed. |
| `figures/phase3_nminus1_visible_momentum.pdf` | `phase3_selection/outputs/figures/nminus1_visible_momentum.pdf` | Selection/cutflow and selected-sample validation figure, preferably composed. |
| `figures/phase3_selected_charged_multiplicity.pdf` | `phase3_selection/outputs/figures/selected_charged_multiplicity.pdf` | Selection/cutflow and selected-sample validation figure, preferably composed. |
| `figures/phase3_selected_thrust.pdf` | `phase3_selection/outputs/figures/selected_thrust.pdf` | Selection/cutflow and selected-sample validation figure, preferably composed. |
| `figures/phase3_selection_approach_comparison.pdf` | `phase3_selection/outputs/figures/selection_approach_comparison.pdf` | Selection/cutflow and selected-sample validation figure, preferably composed. |
| `figures/phase4a_hadronic_applicability_cross_sections.pdf` | `phase4_inference/4a_expected/outputs/figures/hadronic_applicability_cross_sections.pdf` | Expected/reference-input feasibility and provenance context. |
| `figures/phase4a_hadronic_lineshape_readiness.pdf` | `phase4_inference/4a_expected/outputs/figures/hadronic_lineshape_readiness.pdf` | Expected/reference-input feasibility and provenance context. |
| `figures/phase4a_hadronic_period_mapping_archive_fraction.pdf` | `phase4_inference/4a_expected/outputs/figures/hadronic_period_mapping_archive_fraction.pdf` | Expected/reference-input feasibility and provenance context. |
| `figures/phase4b_partial_hadronic_yields_by_scan_group.pdf` | `phase4_inference/4b_partial/outputs/figures/partial_hadronic_yields_by_scan_group.pdf` | 10 percent selected-yield/readiness validation context. |
| `figures/phase4b_partial_lineshape_readiness.pdf` | `phase4_inference/4b_partial/outputs/figures/partial_lineshape_readiness.pdf` | 10 percent selected-yield/readiness validation context. |
| `figures/phase4b_reference_input_hadronic_lineshape_fit.pdf` | `phase4_inference/4b_partial/outputs/figures/reference_input_hadronic_lineshape_fit.pdf` | 10 percent published-reference lineshape closure for validation narrative. |
| `figures/phase4c_full_hadronic_yields_by_scan_group.pdf` | `phase4_inference/4c_observed/outputs/figures/full_hadronic_yields_by_scan_group.pdf` | Full-data reference-input hadronic result/validation. |
| `figures/phase4c_full_vs_partial_hadronic_yield_ratio.pdf` | `phase4_inference/4c_observed/outputs/figures/full_vs_partial_hadronic_yield_ratio.pdf` | Full-data reference-input hadronic result/validation. |
| `figures/phase4c_reference_input_hadronic_lineshape_fit_full.pdf` | `phase4_inference/4c_observed/outputs/figures/reference_input_hadronic_lineshape_fit_full.pdf` | Full-data reference-input hadronic result/validation. |
| `figures/phase4c_observed_thrust_unfolded_distribution.pdf` | `phase4_inference/4c_observed/outputs/figures/observed_thrust_unfolded_distribution.pdf` | Codex full-data hadronic thrust-template result. |
| `figures/phase4c_observed_thrust_unfolding_method_shift.pdf` | `phase4_inference/4c_observed/outputs/figures/observed_thrust_unfolding_method_shift.pdf` | Codex full-data hadronic thrust-template method cross-check. |
| `figures/phase4c_observed_thrust_alpha_s_context.pdf` | `phase4_inference/4c_observed/outputs/figures/observed_thrust_alpha_s_context.pdf` | Codex thrust-template alpha-s comparison context. |
| `figures/ref_method_lineshape_fit.pdf` | `phase5_documentation/outputs/figures/ref_method_lineshape_fit.pdf` | User-requested `ref.pdf`-method local lineshape fit from local selected yields and local MC efficiency. |
| `figures/ref_style_pull_comparison.pdf` | `phase5_documentation/outputs/figures/ref_style_pull_comparison.pdf` | User-requested `ref.pdf`-style pull comparison using $\sigma^0_{had}$, $\Gamma_Z$, and $M_Z$. |
| `figures/ref_style_alpha_s_context.pdf` | `phase5_documentation/outputs/figures/ref_style_alpha_s_context.pdf` | User-requested `ref.pdf`-style alpha-s context plot with this work's computed $R_l$-inversion result. |
| `figures/ref_style_nnu_context.pdf` | `phase5_documentation/outputs/figures/ref_style_nnu_context.pdf` | User-requested `ref.pdf`-style Nnu context plot with this work's computed derived-width result. |

## Required Limitation/Audit Appendix Candidates

These figures are useful to document scope control, regression history, or blocked paths. They should not be presented as main results.

| Asset | Provenance | Recommended AN usage |
|---|---|---|
| `figures/phase3_phase3_regression_branch_tail_ratios.pdf` | `phase3_selection/outputs/figures/phase3_regression_branch_tail_ratios.pdf` | Regression/audit diagnostic; include only in limitation appendix if discussed. |
| `figures/phase3_phase3_regression_composition_tail_ratios.pdf` | `phase3_selection/outputs/figures/phase3_regression_composition_tail_ratios.pdf` | Regression/audit diagnostic; include only in limitation appendix if discussed. |
| `figures/phase3_phase3_regression_nominal_tau_ratio.pdf` | `phase3_selection/outputs/figures/phase3_regression_nominal_tau_ratio.pdf` | Regression/audit diagnostic; include only in limitation appendix if discussed. |
| `figures/phase3_phase3_regression_selection_tail_ratios.pdf` | `phase3_selection/outputs/figures/phase3_regression_selection_tail_ratios.pdf` | Regression/audit diagnostic; include only in limitation appendix if discussed. |
| `figures/phase3_phase3_regression_variable_quality.pdf` | `phase3_selection/outputs/figures/phase3_regression_variable_quality.pdf` | Regression/audit diagnostic; include only in limitation appendix if discussed. |
| `figures/phase4a_selected_thrust.pdf` | `phase4_inference/4a_expected/outputs/figures/selected_thrust.pdf` | Blocked D19 thrust methodology/diagnostic material; do not present as final result. |
| `figures/phase4a_thrust.pdf` | `phase4_inference/4a_expected/outputs/figures/thrust.pdf` | Blocked D19 thrust methodology/diagnostic material; do not present as final result. |
| `figures/phase4a_thrust_closure_pulls.pdf` | `phase4_inference/4a_expected/outputs/figures/thrust_closure_pulls.pdf` | Blocked D19 thrust methodology/diagnostic material; do not present as final result. |
| `figures/phase4a_thrust_correction_factors.pdf` | `phase4_inference/4a_expected/outputs/figures/thrust_correction_factors.pdf` | Blocked D19 thrust methodology/diagnostic material; do not present as final result. |
| `figures/phase4a_thrust_covariance_correlation.pdf` | `phase4_inference/4a_expected/outputs/figures/thrust_covariance_correlation.pdf` | Blocked D19 thrust methodology/diagnostic material; do not present as final result. |
| `figures/phase4a_thrust_covariance_source_trace.pdf` | `phase4_inference/4a_expected/outputs/figures/thrust_covariance_source_trace.pdf` | Blocked D19 thrust methodology/diagnostic material; do not present as final result. |
| `figures/phase4a_thrust_detector_cascade_diagnostic.pdf` | `phase4_inference/4a_expected/outputs/figures/thrust_detector_cascade_diagnostic.pdf` | Blocked D19 thrust methodology/diagnostic material; do not present as final result. |
| `figures/phase4a_thrust_expected_distribution.pdf` | `phase4_inference/4a_expected/outputs/figures/thrust_expected_distribution.pdf` | Blocked D19 thrust methodology/diagnostic material; do not present as final result. |
| `figures/phase4a_thrust_method_comparison.pdf` | `phase4_inference/4a_expected/outputs/figures/thrust_method_comparison.pdf` | Blocked D19 thrust methodology/diagnostic material; do not present as final result. |
| `figures/phase4a_thrust_reduced_covariance_basis.pdf` | `phase4_inference/4a_expected/outputs/figures/thrust_reduced_covariance_basis.pdf` | Blocked D19 thrust methodology/diagnostic material; do not present as final result. |
| `figures/phase4a_thrust_response_matrix.pdf` | `phase4_inference/4a_expected/outputs/figures/thrust_response_matrix.pdf` | Blocked D19 thrust methodology/diagnostic material; do not present as final result. |
| `figures/phase4a_thrust_response_semantics.pdf` | `phase4_inference/4a_expected/outputs/figures/thrust_response_semantics.pdf` | Blocked D19 thrust methodology/diagnostic material; do not present as final result. |
| `figures/phase4a_thrust_stress_tests.pdf` | `phase4_inference/4a_expected/outputs/figures/thrust_stress_tests.pdf` | Blocked D19 thrust methodology/diagnostic material; do not present as final result. |
| `figures/phase4a_thrust_systematic_impacts.pdf` | `phase4_inference/4a_expected/outputs/figures/thrust_systematic_impacts.pdf` | Blocked D19 thrust methodology/diagnostic material; do not present as final result. |
| `figures/phase4b_candidate_hadronic_covariance_correlation.pdf` | `phase4_inference/4b_partial/outputs/figures/candidate_hadronic_covariance_correlation.pdf` | Retired local row-level/candidate path; document limitation only, not main result. |
| `figures/phase4b_candidate_hadronic_cross_sections.pdf` | `phase4_inference/4b_partial/outputs/figures/candidate_hadronic_cross_sections.pdf` | Retired local row-level/candidate path; document limitation only, not main result. |
| `figures/phase4b_candidate_hadronic_fit_residuals.pdf` | `phase4_inference/4b_partial/outputs/figures/candidate_hadronic_fit_residuals.pdf` | Retired local row-level/candidate path; document limitation only, not main result. |
| `figures/phase4b_candidate_hadronic_scan_group_cross_sections.pdf` | `phase4_inference/4b_partial/outputs/figures/candidate_hadronic_scan_group_cross_sections.pdf` | Retired local row-level/candidate path; document limitation only, not main result. |
| `figures/phase4b_hadronic_lineshape_v6_blocker_matrix.pdf` | `phase4_inference/4b_partial/outputs/figures/hadronic_lineshape_v6_blocker_matrix.pdf` | Retired local row-level/candidate path; document limitation only, not main result. |
| `figures/phase4b_hadronic_lineshape_v6_covariance_correlation.pdf` | `phase4_inference/4b_partial/outputs/figures/hadronic_lineshape_v6_covariance_correlation.pdf` | Retired local row-level/candidate path; document limitation only, not main result. |
| `figures/phase4b_hadronic_lineshape_v6_reduced_fit_residuals.pdf` | `phase4_inference/4b_partial/outputs/figures/hadronic_lineshape_v6_reduced_fit_residuals.pdf` | Retired local row-level/candidate path; document limitation only, not main result. |
| `figures/phase4b_hadronic_lineshape_v6_row_cross_sections.pdf` | `phase4_inference/4b_partial/outputs/figures/hadronic_lineshape_v6_row_cross_sections.pdf` | Retired local row-level/candidate path; document limitation only, not main result. |
| `figures/phase4b_hadronic_lineshape_v6_table21_ratios.pdf` | `phase4_inference/4b_partial/outputs/figures/hadronic_lineshape_v6_table21_ratios.pdf` | Retired local row-level/candidate path; document limitation only, not main result. |
| `figures/phase4b_partial_all_scan_corrected_thrust_pulls.pdf` | `phase4_inference/4b_partial/outputs/figures/partial_all_scan_corrected_thrust_pulls.pdf` | Blocked D19 thrust methodology/diagnostic material; do not present as final result. |
| `figures/phase4b_partial_all_scan_corrected_thrust_vs_expected.pdf` | `phase4_inference/4b_partial/outputs/figures/partial_all_scan_corrected_thrust_vs_expected.pdf` | Blocked D19 thrust methodology/diagnostic material; do not present as final result. |
| `figures/phase4b_partial_all_scan_detector_thrust_data_mc_ratio.pdf` | `phase4_inference/4b_partial/outputs/figures/partial_all_scan_detector_thrust_data_mc_ratio.pdf` | Blocked D19 thrust methodology/diagnostic material; do not present as final result. |
| `figures/phase4b_partial_corrected_thrust_pulls.pdf` | `phase4_inference/4b_partial/outputs/figures/partial_corrected_thrust_pulls.pdf` | Blocked D19 thrust methodology/diagnostic material; do not present as final result. |
| `figures/phase4b_partial_corrected_thrust_vs_expected.pdf` | `phase4_inference/4b_partial/outputs/figures/partial_corrected_thrust_vs_expected.pdf` | Blocked D19 thrust methodology/diagnostic material; do not present as final result. |
| `figures/phase4b_partial_detector_thrust_data_mc_ratio.pdf` | `phase4_inference/4b_partial/outputs/figures/partial_detector_thrust_data_mc_ratio.pdf` | Blocked D19 thrust methodology/diagnostic material; do not present as final result. |
| `figures/phase4b_thrust.pdf` | `phase4_inference/4b_partial/outputs/figures/thrust.pdf` | Blocked D19 thrust methodology/diagnostic material; do not present as final result. |
| `figures/phase4b_thrust_closure_pulls.pdf` | `phase4_inference/4b_partial/outputs/figures/thrust_closure_pulls.pdf` | Blocked D19 thrust methodology/diagnostic material; do not present as final result. |
| `figures/phase4b_thrust_correction_factors.pdf` | `phase4_inference/4b_partial/outputs/figures/thrust_correction_factors.pdf` | Blocked D19 thrust methodology/diagnostic material; do not present as final result. |
| `figures/phase4b_thrust_covariance_correlation.pdf` | `phase4_inference/4b_partial/outputs/figures/thrust_covariance_correlation.pdf` | Blocked D19 thrust methodology/diagnostic material; do not present as final result. |
| `figures/phase4b_thrust_expected_distribution.pdf` | `phase4_inference/4b_partial/outputs/figures/thrust_expected_distribution.pdf` | Blocked D19 thrust methodology/diagnostic material; do not present as final result. |
| `figures/phase4b_thrust_response_matrix.pdf` | `phase4_inference/4b_partial/outputs/figures/thrust_response_matrix.pdf` | Blocked D19 thrust methodology/diagnostic material; do not present as final result. |
| `figures/phase4b_thrust_stress_tests.pdf` | `phase4_inference/4b_partial/outputs/figures/thrust_stress_tests.pdf` | Blocked D19 thrust methodology/diagnostic material; do not present as final result. |
| `figures/phase4b_thrust_systematic_impacts.pdf` | `phase4_inference/4b_partial/outputs/figures/thrust_systematic_impacts.pdf` | Blocked D19 thrust methodology/diagnostic material; do not present as final result. |

## Optional Appendix / Supporting Assets

These figures are available if the note writer needs additional supporting plots. Prefer composed groups over standalone placement.

| Asset | Provenance | Recommended AN usage |
|---|---|---|
| `figures/phase2_aplanarity.pdf` | `phase2_exploration/outputs/figures/aplanarity.pdf` | Additional exploration distribution if space permits. |
| `figures/phase2_missing_transverse_momentum.pdf` | `phase2_exploration/outputs/figures/missing_transverse_momentum.pdf` | Additional exploration distribution if space permits. |
| `figures/phase2_particle_multiplicity.pdf` | `phase2_exploration/outputs/figures/particle_multiplicity.pdf` | Additional exploration distribution if space permits. |
| `figures/phase2_sphericity.pdf` | `phase2_exploration/outputs/figures/sphericity.pdf` | Additional exploration distribution if space permits. |
| `figures/phase3_nminus1_missing_momentum.pdf` | `phase3_selection/outputs/figures/nminus1_missing_momentum.pdf` | Additional selection diagnostic if space permits. |
| `figures/phase3_nminus1_missing_transverse_momentum.pdf` | `phase3_selection/outputs/figures/nminus1_missing_transverse_momentum.pdf` | Additional selection diagnostic if space permits. |
| `figures/phase3_selected_missing_momentum.pdf` | `phase3_selection/outputs/figures/selected_missing_momentum.pdf` | Additional selection diagnostic if space permits. |
| `figures/phase3_selected_sphericity.pdf` | `phase3_selection/outputs/figures/selected_sphericity.pdf` | Additional selection diagnostic if space permits. |
| `figures/phase3_selected_visible_momentum.pdf` | `phase3_selection/outputs/figures/selected_visible_momentum.pdf` | Additional selection diagnostic if space permits. |
| `figures/phase4a_aplanarity.pdf` | `phase4_inference/4a_expected/outputs/figures/aplanarity.pdf` | Duplicate carried through Phase 4; prefer original Phase 2/3 asset for main text. |
| `figures/phase4a_archive_cutflow.pdf` | `phase4_inference/4a_expected/outputs/figures/archive_cutflow.pdf` | Duplicate carried through Phase 4; prefer original Phase 2/3 asset for main text. |
| `figures/phase4a_charged_multiplicity.pdf` | `phase4_inference/4a_expected/outputs/figures/charged_multiplicity.pdf` | Duplicate carried through Phase 4; prefer original Phase 2/3 asset for main text. |
| `figures/phase4a_energy_coverage.pdf` | `phase4_inference/4a_expected/outputs/figures/energy_coverage.pdf` | Duplicate carried through Phase 4; prefer original Phase 2/3 asset for main text. |
| `figures/phase4a_missing_momentum.pdf` | `phase4_inference/4a_expected/outputs/figures/missing_momentum.pdf` | Duplicate carried through Phase 4; prefer original Phase 2/3 asset for main text. |
| `figures/phase4a_missing_transverse_momentum.pdf` | `phase4_inference/4a_expected/outputs/figures/missing_transverse_momentum.pdf` | Duplicate carried through Phase 4; prefer original Phase 2/3 asset for main text. |
| `figures/phase4a_nminus1_charged_multiplicity.pdf` | `phase4_inference/4a_expected/outputs/figures/nminus1_charged_multiplicity.pdf` | Duplicate carried through Phase 4; prefer original Phase 2/3 asset for main text. |
| `figures/phase4a_nminus1_missing_momentum.pdf` | `phase4_inference/4a_expected/outputs/figures/nminus1_missing_momentum.pdf` | Duplicate carried through Phase 4; prefer original Phase 2/3 asset for main text. |
| `figures/phase4a_nminus1_missing_transverse_momentum.pdf` | `phase4_inference/4a_expected/outputs/figures/nminus1_missing_transverse_momentum.pdf` | Duplicate carried through Phase 4; prefer original Phase 2/3 asset for main text. |
| `figures/phase4a_nminus1_visible_momentum.pdf` | `phase4_inference/4a_expected/outputs/figures/nminus1_visible_momentum.pdf` | Duplicate carried through Phase 4; prefer original Phase 2/3 asset for main text. |
| `figures/phase4a_particle_multiplicity.pdf` | `phase4_inference/4a_expected/outputs/figures/particle_multiplicity.pdf` | Duplicate carried through Phase 4; prefer original Phase 2/3 asset for main text. |
| `figures/phase4a_selected_charged_multiplicity.pdf` | `phase4_inference/4a_expected/outputs/figures/selected_charged_multiplicity.pdf` | Duplicate carried through Phase 4; prefer original Phase 2/3 asset for main text. |
| `figures/phase4a_selected_missing_momentum.pdf` | `phase4_inference/4a_expected/outputs/figures/selected_missing_momentum.pdf` | Duplicate carried through Phase 4; prefer original Phase 2/3 asset for main text. |
| `figures/phase4a_selected_sphericity.pdf` | `phase4_inference/4a_expected/outputs/figures/selected_sphericity.pdf` | Duplicate carried through Phase 4; prefer original Phase 2/3 asset for main text. |
| `figures/phase4a_selected_visible_momentum.pdf` | `phase4_inference/4a_expected/outputs/figures/selected_visible_momentum.pdf` | Duplicate carried through Phase 4; prefer original Phase 2/3 asset for main text. |
| `figures/phase4a_selection_approach_comparison.pdf` | `phase4_inference/4a_expected/outputs/figures/selection_approach_comparison.pdf` | Duplicate carried through Phase 4; prefer original Phase 2/3 asset for main text. |
| `figures/phase4a_sphericity.pdf` | `phase4_inference/4a_expected/outputs/figures/sphericity.pdf` | Duplicate carried through Phase 4; prefer original Phase 2/3 asset for main text. |
| `figures/phase4a_visible_momentum.pdf` | `phase4_inference/4a_expected/outputs/figures/visible_momentum.pdf` | Duplicate carried through Phase 4; prefer original Phase 2/3 asset for main text. |
| `figures/phase4b_aplanarity.pdf` | `phase4_inference/4b_partial/outputs/figures/aplanarity.pdf` | Duplicate carried through Phase 4; prefer original Phase 2/3 asset for main text. |
| `figures/phase4b_archive_cutflow.pdf` | `phase4_inference/4b_partial/outputs/figures/archive_cutflow.pdf` | Duplicate carried through Phase 4; prefer original Phase 2/3 asset for main text. |
| `figures/phase4b_charged_multiplicity.pdf` | `phase4_inference/4b_partial/outputs/figures/charged_multiplicity.pdf` | Duplicate carried through Phase 4; prefer original Phase 2/3 asset for main text. |
| `figures/phase4b_energy_coverage.pdf` | `phase4_inference/4b_partial/outputs/figures/energy_coverage.pdf` | Duplicate carried through Phase 4; prefer original Phase 2/3 asset for main text. |
| `figures/phase4b_hadronic_lineshape_readiness.pdf` | `phase4_inference/4b_partial/outputs/figures/hadronic_lineshape_readiness.pdf` | Supporting Phase 4 diagnostic. |
| `figures/phase4b_missing_momentum.pdf` | `phase4_inference/4b_partial/outputs/figures/missing_momentum.pdf` | Duplicate carried through Phase 4; prefer original Phase 2/3 asset for main text. |
| `figures/phase4b_missing_transverse_momentum.pdf` | `phase4_inference/4b_partial/outputs/figures/missing_transverse_momentum.pdf` | Duplicate carried through Phase 4; prefer original Phase 2/3 asset for main text. |
| `figures/phase4b_nminus1_charged_multiplicity.pdf` | `phase4_inference/4b_partial/outputs/figures/nminus1_charged_multiplicity.pdf` | Duplicate carried through Phase 4; prefer original Phase 2/3 asset for main text. |
| `figures/phase4b_nminus1_missing_momentum.pdf` | `phase4_inference/4b_partial/outputs/figures/nminus1_missing_momentum.pdf` | Duplicate carried through Phase 4; prefer original Phase 2/3 asset for main text. |
| `figures/phase4b_nminus1_missing_transverse_momentum.pdf` | `phase4_inference/4b_partial/outputs/figures/nminus1_missing_transverse_momentum.pdf` | Duplicate carried through Phase 4; prefer original Phase 2/3 asset for main text. |
| `figures/phase4b_nminus1_visible_momentum.pdf` | `phase4_inference/4b_partial/outputs/figures/nminus1_visible_momentum.pdf` | Duplicate carried through Phase 4; prefer original Phase 2/3 asset for main text. |
| `figures/phase4b_partial_covariance_correlation.pdf` | `phase4_inference/4b_partial/outputs/figures/partial_covariance_correlation.pdf` | Partial-data diagnostic; include if needed to support validation chronology. |
| `figures/phase4b_partial_partition_chi2_summary.pdf` | `phase4_inference/4b_partial/outputs/figures/partial_partition_chi2_summary.pdf` | Partial-data diagnostic; include if needed to support validation chronology. |
| `figures/phase4b_partial_split_fraction_by_file.pdf` | `phase4_inference/4b_partial/outputs/figures/partial_split_fraction_by_file.pdf` | Partial-data diagnostic; include if needed to support validation chronology. |
| `figures/phase4b_partial_whitened_residuals_all_scan.pdf` | `phase4_inference/4b_partial/outputs/figures/partial_whitened_residuals_all_scan.pdf` | Partial-data diagnostic; include if needed to support validation chronology. |
| `figures/phase4b_partial_whitened_residuals_peak.pdf` | `phase4_inference/4b_partial/outputs/figures/partial_whitened_residuals_peak.pdf` | Partial-data diagnostic; include if needed to support validation chronology. |
| `figures/phase4b_particle_multiplicity.pdf` | `phase4_inference/4b_partial/outputs/figures/particle_multiplicity.pdf` | Duplicate carried through Phase 4; prefer original Phase 2/3 asset for main text. |
| `figures/phase4b_selected_charged_multiplicity.pdf` | `phase4_inference/4b_partial/outputs/figures/selected_charged_multiplicity.pdf` | Duplicate carried through Phase 4; prefer original Phase 2/3 asset for main text. |
| `figures/phase4b_selected_missing_momentum.pdf` | `phase4_inference/4b_partial/outputs/figures/selected_missing_momentum.pdf` | Duplicate carried through Phase 4; prefer original Phase 2/3 asset for main text. |
| `figures/phase4b_selected_sphericity.pdf` | `phase4_inference/4b_partial/outputs/figures/selected_sphericity.pdf` | Duplicate carried through Phase 4; prefer original Phase 2/3 asset for main text. |
| `figures/phase4b_selected_thrust.pdf` | `phase4_inference/4b_partial/outputs/figures/selected_thrust.pdf` | Duplicate carried through Phase 4; prefer original Phase 2/3 asset for main text. |
| `figures/phase4b_selected_visible_momentum.pdf` | `phase4_inference/4b_partial/outputs/figures/selected_visible_momentum.pdf` | Duplicate carried through Phase 4; prefer original Phase 2/3 asset for main text. |
| `figures/phase4b_selection_approach_comparison.pdf` | `phase4_inference/4b_partial/outputs/figures/selection_approach_comparison.pdf` | Duplicate carried through Phase 4; prefer original Phase 2/3 asset for main text. |
| `figures/phase4b_sphericity.pdf` | `phase4_inference/4b_partial/outputs/figures/sphericity.pdf` | Duplicate carried through Phase 4; prefer original Phase 2/3 asset for main text. |
| `figures/phase4b_visible_momentum.pdf` | `phase4_inference/4b_partial/outputs/figures/visible_momentum.pdf` | Duplicate carried through Phase 4; prefer original Phase 2/3 asset for main text. |

## Duplicate Basename Audit

The Phase 5 assets use phase-prefixed names, so no Phase 5 filename collision is present. The duplicate source basenames below are intentional carry-throughs from multiple phases; for the final AN, prefer the earliest authoritative phase for sample/selection figures and the latest Phase 4c figure for observed reference-input results.

| Source basename | Phase 5 assets |
|---|---|
| `aplanarity.pdf` | `figures/phase2_aplanarity.pdf`, `figures/phase4a_aplanarity.pdf`, `figures/phase4b_aplanarity.pdf` |
| `archive_cutflow.pdf` | `figures/phase3_archive_cutflow.pdf`, `figures/phase4a_archive_cutflow.pdf`, `figures/phase4b_archive_cutflow.pdf` |
| `charged_multiplicity.pdf` | `figures/phase2_charged_multiplicity.pdf`, `figures/phase4a_charged_multiplicity.pdf`, `figures/phase4b_charged_multiplicity.pdf` |
| `energy_coverage.pdf` | `figures/phase2_energy_coverage.pdf`, `figures/phase4a_energy_coverage.pdf`, `figures/phase4b_energy_coverage.pdf` |
| `hadronic_lineshape_readiness.pdf` | `figures/phase4a_hadronic_lineshape_readiness.pdf`, `figures/phase4b_hadronic_lineshape_readiness.pdf` |
| `missing_momentum.pdf` | `figures/phase2_missing_momentum.pdf`, `figures/phase4a_missing_momentum.pdf`, `figures/phase4b_missing_momentum.pdf` |
| `missing_transverse_momentum.pdf` | `figures/phase2_missing_transverse_momentum.pdf`, `figures/phase4a_missing_transverse_momentum.pdf`, `figures/phase4b_missing_transverse_momentum.pdf` |
| `nminus1_charged_multiplicity.pdf` | `figures/phase3_nminus1_charged_multiplicity.pdf`, `figures/phase4a_nminus1_charged_multiplicity.pdf`, `figures/phase4b_nminus1_charged_multiplicity.pdf` |
| `nminus1_missing_momentum.pdf` | `figures/phase3_nminus1_missing_momentum.pdf`, `figures/phase4a_nminus1_missing_momentum.pdf`, `figures/phase4b_nminus1_missing_momentum.pdf` |
| `nminus1_missing_transverse_momentum.pdf` | `figures/phase3_nminus1_missing_transverse_momentum.pdf`, `figures/phase4a_nminus1_missing_transverse_momentum.pdf`, `figures/phase4b_nminus1_missing_transverse_momentum.pdf` |
| `nminus1_visible_momentum.pdf` | `figures/phase3_nminus1_visible_momentum.pdf`, `figures/phase4a_nminus1_visible_momentum.pdf`, `figures/phase4b_nminus1_visible_momentum.pdf` |
| `particle_multiplicity.pdf` | `figures/phase2_particle_multiplicity.pdf`, `figures/phase4a_particle_multiplicity.pdf`, `figures/phase4b_particle_multiplicity.pdf` |
| `selected_charged_multiplicity.pdf` | `figures/phase3_selected_charged_multiplicity.pdf`, `figures/phase4a_selected_charged_multiplicity.pdf`, `figures/phase4b_selected_charged_multiplicity.pdf` |
| `selected_missing_momentum.pdf` | `figures/phase3_selected_missing_momentum.pdf`, `figures/phase4a_selected_missing_momentum.pdf`, `figures/phase4b_selected_missing_momentum.pdf` |
| `selected_sphericity.pdf` | `figures/phase3_selected_sphericity.pdf`, `figures/phase4a_selected_sphericity.pdf`, `figures/phase4b_selected_sphericity.pdf` |
| `selected_thrust.pdf` | `figures/phase3_selected_thrust.pdf`, `figures/phase4a_selected_thrust.pdf`, `figures/phase4b_selected_thrust.pdf` |
| `selected_visible_momentum.pdf` | `figures/phase3_selected_visible_momentum.pdf`, `figures/phase4a_selected_visible_momentum.pdf`, `figures/phase4b_selected_visible_momentum.pdf` |
| `selection_approach_comparison.pdf` | `figures/phase3_selection_approach_comparison.pdf`, `figures/phase4a_selection_approach_comparison.pdf`, `figures/phase4b_selection_approach_comparison.pdf` |
| `sphericity.pdf` | `figures/phase2_sphericity.pdf`, `figures/phase4a_sphericity.pdf`, `figures/phase4b_sphericity.pdf` |
| `thrust.pdf` | `figures/phase2_thrust.pdf`, `figures/phase4a_thrust.pdf`, `figures/phase4b_thrust.pdf` |
| `thrust_closure_pulls.pdf` | `figures/phase4a_thrust_closure_pulls.pdf`, `figures/phase4b_thrust_closure_pulls.pdf` |
| `thrust_correction_factors.pdf` | `figures/phase4a_thrust_correction_factors.pdf`, `figures/phase4b_thrust_correction_factors.pdf` |
| `thrust_covariance_correlation.pdf` | `figures/phase4a_thrust_covariance_correlation.pdf`, `figures/phase4b_thrust_covariance_correlation.pdf` |
| `thrust_expected_distribution.pdf` | `figures/phase4a_thrust_expected_distribution.pdf`, `figures/phase4b_thrust_expected_distribution.pdf` |
| `thrust_response_matrix.pdf` | `figures/phase4a_thrust_response_matrix.pdf`, `figures/phase4b_thrust_response_matrix.pdf` |
| `thrust_stress_tests.pdf` | `figures/phase4a_thrust_stress_tests.pdf`, `figures/phase4b_thrust_stress_tests.pdf` |
| `thrust_systematic_impacts.pdf` | `figures/phase4a_thrust_systematic_impacts.pdf`, `figures/phase4b_thrust_systematic_impacts.pdf` |
| `visible_momentum.pdf` | `figures/phase2_visible_momentum.pdf`, `figures/phase4a_visible_momentum.pdf`, `figures/phase4b_visible_momentum.pdf` |

## Checks

Checks are recorded in `phase5_documentation/logs/executor_5_figures_20260525T.md`.

- Symlink resolution: PASS, 121 Phase 5 PDF assets and 0 unresolved symlinks.
- Inventory asset references: PASS, 121 phase-prefixed figure references and 0 missing files.
- Phase 5 AN figure-reference check: deferred because `ANALYSIS_NOTE_5_v*.md` does not exist until Sub-task 2.
- Plot lint: PASS, `pixi run lint-plots` reported no plotting violations in 61 files.
- Whitespace check: PASS, `git diff --check` reported no issues.
