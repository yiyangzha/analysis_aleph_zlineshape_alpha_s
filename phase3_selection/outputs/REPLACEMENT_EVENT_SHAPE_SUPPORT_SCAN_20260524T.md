# D22 Replacement Event-Shape Support Scan

This artifact is support-only. It does not select, tune, or approve a replacement event-shape measurement. It does not authorize Phase 4a, Phase 4b, Phase 4c, alpha-s, the human gate, full unblinding, or final results.

Created UTC: `2026-05-24T21:23:03+00:00`. Timestamp label: `20260524T`.

The scan uses the frozen D19 tau bins, the stored `passesAll` support selection, and the predeclared detector-level branch inventory. Phase 4b 10 percent residuals were not read or used to choose branches, binning, selections, covariances, fit ranges, or systematics.

## Guard Status

The required event-shape guard remains `approved_for_phase4a=false`; all other authorization guards remain false as listed below.

| Guard | Value |
| --- | --- |
| approved_for_phase4a | False |
| event_shape_measurement_approved | False |
| alpha_s_authorized | False |
| phase4c_authorized | False |
| human_gate_package_ready | False |
| final_results_authorized | False |
| full_unblinding_authorized | False |

## Preserved D19 Failure Numbers

These numbers are copied exactly from `phase3_selection/outputs/phase3_regression_d19_status_from_4a.json`.

| Partition | Status | chi2/ndf | p-value | max pull |
| --- | --- | --- | --- | --- |
| nominal_peak | fail_chi2_alarm | 23.23 | 4.1420e-40 | 8.678 |
| 1994_near_peak | fail_chi2_alarm | 22.45 | 1.2226e-38 | 8.092 |

## Candidate Support Outcomes

| Branch | Semantics | Detector support | Support status | Peak chi2/ndf | Peak p | Peak max pull | 1994 chi2/ndf | 1994 p | 1994 max pull |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Thrust | thrust_like_detector_branch_unapproved | support_failed_detector_alarm | support_failed_detector_alarm | 23.23 | 4.1420e-40 | 8.678 | 22.45 | 1.2226e-38 | 8.092 |
| ThrustCorr | semantics_not_measurement_ready | support_failed_detector_alarm | support_failed_detector_alarm | 24.78 | 4.8762e-43 | 9.107 | 23.47 | 1.4755e-40 | 8.368 |
| ThrustCorrInverse | semantics_not_measurement_ready | support_failed_detector_alarm | support_failed_detector_alarm | 22.61 | 6.1288e-39 | 8.096 | 21.73 | 2.7638e-37 | 7.574 |
| ThrustWithMissP | semantics_not_measurement_ready | support_failed_detector_alarm | support_failed_detector_alarm | 22.9 | 1.7116e-39 | 7.539 | 22.1 | 5.6447e-38 | 7.158 |
| Thrust_charged | semantics_not_measurement_ready | support_failed_detector_alarm | support_failed_detector_alarm | 41.07 | 4.1601e-74 | 14.29 | 36.22 | 7.9554e-65 | 13.14 |
| Thrust_neutral | semantics_not_measurement_ready | support_failed_detector_alarm | support_failed_detector_alarm | 111.7 | 1.4592e-210 | 24.15 | 120.7 | 4.1174e-228 | 25.06 |
| nChargedHadrons_GT0p4Thrust | semantics_not_measurement_ready | support_failed_detector_alarm | support_failed_detector_alarm | n/a | n/a | n/a | n/a | n/a | n/a |

Detector support passes only when both `peak` and `1994_near_peak` satisfy chi2/ndf <= 3, p >= 0.05, and max single pull <= 5. Branch semantics remain a separate guard: count-like, corrected/inverse, missing-momentum, charged-only, or neutral-only branches are reported as `semantics_not_measurement_ready` rather than as approved observables.

Detector-level support gate passing branches: none. Even a passing branch remains support-only and requires a future fully specified Phase 1 addendum and review before any Phase 4 use.

## Branch Range Diagnostics

| Branch | Data min | Data max | Data unit frac | MC min | MC max | MC unit frac |
| --- | --- | --- | --- | --- | --- | --- |
| Thrust | 0.5568 | 1 | 1 | 0.5678 | 0.9995 | 1 |
| ThrustCorr | 0.5607 | 1 | 1 | 0.5669 | 0.9995 | 1 |
| ThrustCorrInverse | 0.5536 | 1 | 1 | 0.5687 | 0.9997 | 1 |
| ThrustWithMissP | 0.5574 | 1 | 1 | 0.5688 | 0.9995 | 1 |
| Thrust_charged | 0.5718 | 1 | 1 | 0.5532 | 0.9998 | 1 |
| Thrust_neutral | 0 | 1 | 1 | 0 | 1 | 1 |
| nChargedHadrons_GT0p4Thrust | 0 | 40 | 0.009685 | 0 | 37 | 0.008007 |

## Machine-Readable Output

- `/sandbox/work/jfc/analyses/aleph_zlineshape_alpha_s/phase3_selection/outputs/replacement_event_shape_support_scan_20260524T.json`
