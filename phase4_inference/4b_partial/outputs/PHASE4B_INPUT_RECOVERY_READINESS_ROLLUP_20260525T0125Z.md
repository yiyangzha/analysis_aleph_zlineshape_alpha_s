# Phase 4b Input-Recovery Readiness Rollup Refresh

Date: 2026-05-25 UTC  
Session: `input_recovery_readiness_rollup_20260525T0125Z`

This targeted refresh incorporates the newly reviewed ISR build/benchmark
evidence and the Ref. 41 covariance package recovery plus boundary-fix
re-review into the Phase 4b input-recovery readiness ledger. It is status
aggregation only. It does not run Phase 4b 10 percent validation, update
analysis-note or PDF files, run local fits, derive cross sections, prepare a
human-gate package, authorize Phase 4c or full unblinding, open an event-shape
or thrust path, authorize local lepton quantities, authorize local `R_l`,
`Gamma_l`, `N_nu`, or `alpha_s`, or quote any final physics result.

## Process Limitation

Repository instructions require subagents to use `model: "opus"`, but this
API does not expose `opus` to the orchestrator. This targeted executor refresh
therefore cannot claim opus-subagent compliance. The limitation is recorded in
the plan, session log, this artifact, the JSON sidecar, and
`experiment_log.md`; it does not soften readiness or review standards.

No local fits, cross sections, figures, analysis-note files, PDF files, final
physics results, or unblinding products were created for this rollup refresh.

## Readiness Verdict

`blocked_no_phase4b_execution_all_six_hadronic_lineshape_blockers_nonpassing`

`blockers_currently_passing_count = 0`

Phase 4b 10 percent validation remains unauthorized because zero of the six
hadronic lineshape blockers currently pass.

## What Improved

- Ref. 41 published fit/input correlation package recovery is now reviewed and
  boundary-fixed: the published external line-shape input data, systematic
  correlations, and final published fit correlations/errors were recovered.
  This improves provenance for the full-fit covariance blocker, but it does
  not construct a reviewed local covariance for compact-archive hadronic rows.
- ISR build evidence improved: DIZET v6.45 builds and shipped self-tests pass
  exact diff under the pixi-managed compiler environment. ZFITTER v6.42 builds
  only with modern-gfortran compatibility changes and fails its exact shipped
  benchmark diff, while TOPAZ0 v4.0 remains unbuilt. This is not suitable for
  integration into the local Phase 4b fit chain.

Despite those improvements, all six blockers remain nonpassing.

## Authorization Status

All authorization flags are false.

| Flag | Value |
| --- | --- |
| `phase4b_execution_authorized` | `false` |
| `phase4b_10_percent_validation_authorized` | `false` |
| `ten_percent_validation_authorized` | `false` |
| `ten_percent_validation_executed` | `false` |
| `analysis_note_update_authorized` | `false` |
| `analysis_note_updated` | `false` |
| `pdf_update_authorized` | `false` |
| `pdf_updated` | `false` |
| `human_gate_authorized` | `false` |
| `human_gate_package_ready` | `false` |
| `phase4b_human_gate_authorized` | `false` |
| `phase4c_authorized` | `false` |
| `full_unblinding_authorized` | `false` |
| `full_unblinding_performed` | `false` |
| `final_fits_authorized` | `false` |
| `fits_authorized` | `false` |
| `local_fit_executed` | `false` |
| `final_results_authorized` | `false` |
| `final_hadronic_lineshape_results_authorized` | `false` |
| `final_physics_results_quoted` | `false` |
| `cross_sections_authorized` | `false` |
| `cross_sections_derived` | `false` |
| `event_shape_measurement_path_open` | `false` |
| `event_shape_thrust_path_authorized` | `false` |
| `thrust_path_open` | `false` |
| `local_lepton_results_authorized` | `false` |
| `local_R_l_authorized` | `false` |
| `local_Gamma_l_authorized` | `false` |
| `local_N_nu_authorized` | `false` |
| `local_R_l_Gamma_l_N_nu_authorized` | `false` |
| `local_R_l_N_nu_authorized` | `false` |
| `local_alpha_s_authorized` | `false` |
| `alpha_s_authorized` | `false` |
| `final_alpha_s_authorized` | `false` |

## Provenance and Table 21 Boundary

Allowed provenance labels remain exactly:

- `measured_from_archived_data`
- `measured_from_MC`
- `published_external_input`
- `theory_input`

EP-99-104 Table 21 remains validation-only. It is not used for tuning,
calibration, luminosity mapping, efficiency or correction choice, covariance
construction, benchmark selection, or fit input.

## Reviewed Evidence Incorporated

| Evidence | Reviewed status used here |
| --- | --- |
| `phase4_inference/4b_partial/outputs/PHASE4B_INPUT_RECOVERY_READINESS_ROLLUP_20260525T001341Z.md` and `phase4_inference/4b_partial/review/critical/phase4b_input_recovery_readiness_rollup_critical_review_20260525T001341Z.md` | Prior rollup passed only as scoped readiness; all six blockers remained nonpassing. |
| `phase4_inference/input_recovery/outputs/period_luminosity_mapping_source_extension_20260524T224955Z.md` and `phase4_inference/input_recovery/review/critical/period_luminosity_mapping_source_extension_critical_review_20260524T224955Z.md` | Exact local period/luminosity-denominator mapping remains blocked. |
| `phase4_inference/input_recovery/outputs/correction_background_applicability_extension_20260524T231945Z.md` and `phase4_inference/input_recovery/review/critical/correction_background_applicability_extension_critical_review_20260524T231945Z.md` | Correction/background inputs remain candidate-only and not activated. |
| `phase4_inference/input_recovery/outputs/generated_efficiency_semantics_extension_20260524T232113Z.md` and `phase4_inference/input_recovery/review/critical/generated_efficiency_semantics_extension_critical_review_20260524T232113Z.md` | Local MC supports only a near-peak generated-before candidate; scan-wide final efficiency remains blocked. |
| `phase4_inference/input_recovery/outputs/offpeak_acceptance_extension_20260525T000000Z.md` and `phase4_inference/input_recovery/review/critical/offpeak_acceptance_extension_critical_review_20260525T000000Z.md` | Off-peak acceptance or detector MC remains `STILL BLOCKED`; no schema-matched off-peak detector MC or acceptance correction was recovered. |
| `phase4_inference/input_recovery/outputs/ref41_covariance_package_recovery_20260525T.md`, `phase4_inference/input_recovery/logs/fixer_ref41_covariance_package_boundary_20260525T.md`, and `phase4_inference/input_recovery/review/critical/ref41_covariance_package_recovery_rereview_critical_review_20260525T.md` | Ref. 41 published fit/input correlation package is recovered and boundary-fixed, but local compact-archive covariance remains not constructable. |
| `phase4_inference/input_recovery/outputs/isr_activation_build_benchmark_20260525T.md` and `phase4_inference/input_recovery/review/critical/isr_activation_build_benchmark_critical_review_20260525T.md` | DIZET self-tests pass, ZFITTER exact diff fails, and TOPAZ0 remains unbuilt; ISR implementation remains nonpassing and not integration-ready. |

## Hadronic Lineshape Blocker Ledger

| Blocker | Current status | Current passes | Source/review basis |
| --- | --- | --- | --- |
| `exact_local_period_and_luminosity_denominator_mapping` | `blocked_exact_mapping_not_recovered` | `false` | Period/luminosity extension and critical review. |
| `correction_background_applicability` | `candidate_only_not_activated` | `false` | Correction/background applicability extension and critical review. |
| `full_generated_to_selected_efficiency` | `still_blocked_near_peak_candidate_only` | `false` | Generated-efficiency semantics extension and critical review. |
| `offpeak_acceptance_or_detector_mc` | `STILL BLOCKED` | `false` | Off-peak acceptance extension and critical review. |
| `full_fit_covariance` | `ref41_published_fit_and_input_correlation_package_recovered_local_covariance_not_constructable` | `false` | Ref. 41 covariance package recovery, boundary fixer, and passing re-review. |
| `isr_convoluted_fit_implementation` | `partial_builds_dizet_selftest_pass_zfitter_diff_fail_topaz0_unbuilt` | `false` | ISR activation build/benchmark artifact and critical review. |

The Ref. 41 and ISR rows have improved evidence states, not passing states.
They do not clear either blocker and do not change the nonpassing status of the
other four blockers.

## Scope Boundary

This rollup does not produce or authorize:

- Phase 4b execution or 10 percent validation.
- Analysis-note or PDF update.
- Human-gate package or human-gate presentation.
- Phase 4c or full unblinding.
- Local fits, final fits, final results, final physics results, cross
  sections, or hadronic lineshape results.
- Event-shape or thrust measurement path.
- Local lepton results, local `R_l`, `Gamma_l`, `N_nu`, local `alpha_s`, or
  `alpha_s`.

## Next Action

`pause_for_external_inputs_or_targeted_blocker_resolution`

Future work must resolve the nonpassing blockers with reviewed
machine-readable evidence before any Phase 4b 10 percent validation package,
analysis-note/PDF update, Phase 4b review panel, or human-gate presentation can
proceed.

## Machine-Readable Output

- `phase4_inference/4b_partial/outputs/results/phase4b_input_recovery_readiness_rollup_20260525T0125Z.json`
