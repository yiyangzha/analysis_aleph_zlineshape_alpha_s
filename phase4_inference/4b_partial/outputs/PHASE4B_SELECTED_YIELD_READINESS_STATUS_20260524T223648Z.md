# Phase 4b Selected-Yield Readiness Status

Date: 2026-05-24 UTC

This artifact promotes the reviewed Phase 3 archived-data hadronic selected
yields into the Phase 4b readiness chain. It is a readiness/status aggregation
only. It does not execute Phase 4b 10 percent validation, does not update the
analysis note or PDF, does not prepare or present a human-gate package, does
not authorize Phase 4c or full unblinding, and does not quote any cross
section, fit parameter, or final result.

## Process Limitations

- Repository instructions require subagents to be spawned with
  `model: "opus"`, but this session's API does not expose an opus model
  option. This execution cannot claim opus compliance.
- No dedicated Read tool is exposed in this interface. Required context was
  inspected with non-mutating full-file shell fallbacks.
- No scripts, figures, broad phase tasks, data rescans, or fits were run for
  this readiness/status aggregation.

## Authorization Status

| Flag | Value |
| --- | --- |
| `selected_yields_available_from_archived_data` | `true` |
| `cross_sections_authorized` | `false` |
| `fits_authorized` | `false` |
| `phase4b_execution_authorized` | `false` |
| `ten_percent_validation_executed` | `false` |
| `analysis_note_updated` | `false` |
| `pdf_updated` | `false` |
| `human_gate_package_ready` | `false` |
| `phase4b_human_gate_authorized` | `false` |
| `phase4c_authorized` | `false` |
| `full_unblinding_performed` | `false` |
| `final_results_authorized` | `false` |
| `event_shape_measurement_path_open` | `false` |
| `alpha_s_authorized` | `false` |

Selected-yield availability is narrower than cross-section or final-fit
readiness. The archived data provide selected hadronic counts by local scan
group, but luminosity denominator mapping, correction/background applicability,
generated-to-selected efficiency, off-peak acceptance, full covariance, and an
ISR-convoluted fit implementation remain blocked.

## Source Evidence

Full archived-data selected yields are taken from:

- `phase3_selection/outputs/hadronic_yields_corrected_scope.json`

The fixed-seed 10 percent diagnostic file is contrast-only:

- `phase4_inference/4b_partial/outputs/results/partial_hadronic_yields.json`

The fixed-seed provenance label is not used for the full-yield rows below.
Those rows use the exact full-data provenance label
`measured_from_archived_data`.

## Archived Selected Yields By Local Scan Group

| Local scan group | Selected count | Total count | Unselected count | Provenance |
| --- | ---: | ---: | ---: | --- |
| `low_scan` | 123613 | 130530 | 6917 | `measured_from_archived_data` |
| `peak` | 2444238 | 2579794 | 135556 | `measured_from_archived_data` |
| `high_scan` | 190301 | 201535 | 11234 | `measured_from_archived_data` |
| `near_peak_side` | 131391 | 138751 | 7360 | `measured_from_archived_data` |

For bookkeeping only, the off-peak sideband aggregation
`low_scan + near_peak_side + high_scan` contains 445305 selected events out of
470816 total events, with 25511 unselected events. This derived aggregation is
not a separate source row and does not define a luminosity denominator,
efficiency, correction, cross section, or fit input.

The full archived selected-yield total remains 2889543 selected events from
3050610 entries. These counts are event inventory and selected-yield evidence
only.

## Hadronic Lineshape Blocker Ledger

All six hadronic lineshape blockers remain non-passing.

| Blocker | Current status | Current passes |
| --- | --- | --- |
| `exact_local_period_and_luminosity_denominator_mapping` | `blocked_exact_mapping_not_recovered` | `false` |
| `correction_background_applicability` | `candidate_only_not_activated` | `false` |
| `full_generated_to_selected_efficiency` | `near_peak_generated_before_candidate_audited_not_scan_wide_final` | `false` |
| `offpeak_acceptance_or_detector_mc` | `STILL BLOCKED` | `false` |
| `full_fit_covariance` | `row_level_candidate_covariance_not_final_fit_covariance` | `false` |
| `isr_convoluted_fit_implementation` | `source_candidates_found_not_activated` | `false` |

The controlling future Phase 4b minimum bar is unchanged: all six blockers
must pass in reviewed machine-readable evidence before any 10 percent data
validation package, analysis-note/PDF update, Phase 4b review, or human-gate
presentation can proceed.

## Next Action

`pause_for_external_inputs_or_targeted_blocker_resolution`

The next useful work remains targeted blocker resolution or external input
recovery. This selected-yield readiness status does not authorize Phase 4b
execution, 10 percent validation, analysis-note/PDF updates, human-gate
presentation, Phase 4c, full unblinding, final hadronic lineshape results,
event-shape results, local lepton results, local `R_l`, local `Gamma_l`, local
`N_nu`, or alpha-s.

## Machine-Readable Output

- `phase4_inference/4b_partial/outputs/results/phase4b_selected_yield_readiness_status_20260524T223648Z.json`
