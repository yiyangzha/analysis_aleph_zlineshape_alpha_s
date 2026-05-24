# D22 Replacement Event-Shape Support Inventory

This artifact is support-only. It does not approve a replacement thrust, moment, restricted, calibrated, charged-only, or different event-shape measurement. It does not authorize Phase 4a use, the Phase 4b human gate, Phase 4c, full unblinding, final event-shape results, or alpha-s.

D22 status: `support_only_requires_new_phase1_addendum`. All event-shape measurement status remains `requires_new_phase1_addendum` until a future fully specified Phase 1 addendum and review approve a measurement.

## Current D19 Failure Summary

The reviewed D19 failure numbers are preserved exactly from `phase3_regression_d19_status_from_4a.json`.

| Partition | Status | chi2/ndf | p-value |
| --- | --- | --- | --- |
| nominal_peak | fail_chi2_alarm | 23.23012479024515 | 4.1419635703757814e-40 |
| 1994_near_peak | fail_chi2_alarm | 22.45166577685869 | 1.2225575164546584e-38 |

## Support Inventory

| Candidate | Class | Measurement definition | Approved for Phase 4a | Detector support | Decision |
| --- | --- | --- | --- | --- | --- |
| d22_support_inventory_no_replacement_measurement_approved | thrust_distribution | requires_new_phase1_addendum | False | support_failed_detector_alarm | support_only_no_replacement_measurement_approved |

## No-Tuning Guard

Branch, selection, binning, correction, covariance, systematic size, fit range, and method choices were not selected to improve existing or revised 10 percent residuals.

Source targets retained for future work: `aleph_2004_event_shapes`, `opal_2005_event_shape_distributions_moments`, `opal_2011_resummed_nnlo_event_shapes`.

## Machine-Readable Output

- `phase3_selection/outputs/replacement_event_shape_support.json`
