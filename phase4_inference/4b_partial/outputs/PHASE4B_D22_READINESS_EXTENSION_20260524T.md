# Phase 4b D22 Readiness Extension

Date: 2026-05-24 UTC

This artifact incorporates the reviewed D22 replacement event-shape support
scan into downstream Phase 4b readiness/status. It is a narrow readiness
extension only. It does not execute Phase 4b 10 percent validation, does not
prepare or present a human-gate package, does not authorize Phase 4c or full
unblinding, and does not quote any final local lineshape, leptonic, `R_l`,
`Gamma_l`, `N_nu`, or alpha-s result.

## Process Limitation

The repository instructions require subagents to be spawned with
`model: "opus"`, but the available spawn API for this session does not expose
an opus model option. This session therefore cannot claim opus compliance. The
limitation is also recorded in
`phase4_inference/4b_partial/logs/executor_phase4b_d22_readiness_extension_20260524T.md`.

## Authorization Status

| Flag | Value |
| --- | --- |
| `phase4b_execution_authorized` | `false` |
| `ten_percent_validation_executed` | `false` |
| `human_gate_package_ready` | `false` |
| `phase4b_human_gate_authorized` | `false` |
| `phase4c_authorized` | `false` |
| `event_shape_measurement_path_open` | `false` |
| `alpha_s_authorized` | `false` |
| `final_results_authorized` | `false` |
| `full_unblinding_performed` | `false` |

The downstream status remains blocked for Phase 4b execution. No human gate is
authorized by this extension.

## Reviewed D22 Evidence

The D22 support scan was reviewed as support-only evidence. The critical
review passed the scoped Phase 3 D22 support scan only and explicitly did not
authorize Phase 4a, Phase 4b, Phase 4c, a human gate, full unblinding,
alpha-s, or any final event-shape result. The plot validator found no Category
A or B plot issues and noted that the D22 extension did not create figures.

Evidence incorporated here:

- `phase3_selection/outputs/REPLACEMENT_EVENT_SHAPE_SUPPORT_SCAN_20260524T.md`
- `phase3_selection/outputs/replacement_event_shape_support_scan_20260524T.json`
- `phase3_selection/review/critical/phase3_d22_support_scan_critical_review_20260524T.md`
- `phase3_selection/review/validation/phase3_d22_support_scan_plot_validation_20260524T.md`
- `phase1_strategy/outputs/STRATEGY_SCOPE_REOPEN_20260524T.md`
- `phase4_inference/4a_expected/review/arbiter/analysis_note_4a_v5_arbiter_20260524T.md`
- `phase4_inference/4b_partial/outputs/PHASE4B_SCOPE_REOPEN_READINESS_20260524T.md`
- `phase4_inference/4b_partial/outputs/results/phase4b_scope_reopen_readiness_20260524T.json`

## D22 Support-Scan Outcome

The predeclared D22 detector-support gate required both `peak` and
`1994_near_peak` partitions to satisfy chi2/ndf <= 3, p >= 0.05, and maximum
single-bin pull <= 5. No candidate branch passed that gate in both required
partitions.

| Candidate branch | Support status | Peak status | 1994 near-peak status |
| --- | --- | --- | --- |
| `Thrust` | `support_failed_detector_alarm` | chi2/ndf 23.230, p 4.14e-40, max pull 8.678 | chi2/ndf 22.452, p 1.22e-38, max pull 8.092 |
| `ThrustCorr` | `support_failed_detector_alarm` | chi2/ndf 24.779, p 4.88e-43, max pull 9.107 | chi2/ndf 23.467, p 1.48e-40, max pull 8.368 |
| `ThrustCorrInverse` | `support_failed_detector_alarm` | chi2/ndf 22.611, p 6.13e-39, max pull 8.096 | chi2/ndf 21.734, p 2.76e-37, max pull 7.574 |
| `ThrustWithMissP` | `support_failed_detector_alarm` | chi2/ndf 22.904, p 1.71e-39, max pull 7.539 | chi2/ndf 22.100, p 5.64e-38, max pull 7.158 |
| `Thrust_charged` | `support_failed_detector_alarm` | chi2/ndf 41.066, p 4.16e-74, max pull 14.292 | chi2/ndf 36.220, p 7.96e-65, max pull 13.138 |
| `Thrust_neutral` | `support_failed_detector_alarm` | chi2/ndf 111.664, p 1.46e-210, max pull 24.154 | chi2/ndf 120.704, p 4.12e-228, max pull 25.056 |
| `nChargedHadrons_GT0p4Thrust` | `support_failed_detector_alarm` | `insufficient_populated_bins` | `insufficient_populated_bins` |

This closes the current replacement event-shape support scan as an approval
path: no replacement event-shape measurement path is open downstream of the
reviewed D22 evidence. Even a passing support scan would have remained
support-only pending a future fully specified Phase 1 addendum and review; the
reviewed scan did not reach that support threshold.

## D19 And Event-Shape Status

D19 remains `unsupported_downscope_required`. The nominal stored `passesAll`
plus `t/Thrust` path remains blocker evidence only and cannot be revived as an
observed thrust result, event-shape result, Phase 4b gate input, Phase 4c
input, or alpha-s input.

D22 remains support-only. The reviewed D22 scan found no event-shape candidate
passing the detector-support gates in both required partitions, so it provides
no replacement event-shape route for Phase 4b execution or later phases.

## Hadronic Lineshape Readiness

The Phase 4b scope-reopen readiness package remains the controlling downstream
contract. Its six hadronic lineshape blockers all remain non-passing:

- `exact_local_period_and_luminosity_denominator_mapping`
- `correction_background_applicability`
- `full_generated_to_selected_efficiency`
- `offpeak_acceptance_or_detector_mc`
- `full_fit_covariance`
- `isr_convoluted_fit_implementation`

The reviewed D22 support scan does not resolve any of these blockers. Phase 4b
execution remains blocked until all six pass in reviewed machine-readable
evidence, the analysis note and compiled PDF are updated, the full Phase 4b
4-bot+bib review passes with no unresolved Category A or B findings, and the
human explicitly approves the gate.

## Next Action

`pause_for_external_inputs_or_targeted_blocker_resolution`

The next useful work is targeted hadronic lineshape blocker resolution or
external input recovery. This extension does not authorize 10 percent data
validation, human-gate presentation, Phase 4c, full unblinding, final
hadronic lineshape results, event-shape results, local lepton results, local
`R_l`, local `Gamma_l`, local `N_nu`, or alpha-s.

## Machine-Readable Output

- `phase4_inference/4b_partial/outputs/results/phase4b_d22_readiness_extension_20260524T.json`
