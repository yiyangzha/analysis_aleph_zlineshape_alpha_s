# Phase 3 Regression From Phase 4a Audit

## Summary

This non-destructive Phase 3 regression artifact supersedes neither `SELECTION.md` nor `SELECTION_CORRECTED_SCOPE.md`; it adds a targeted audit package for the Phase 4a cascade. The trigger is the Phase 4a audit showing that the Phase 4b validation failure is already visible in detector-level thrust before correction. The 10 percent data are used only to diagnose the origin, not to tune Phase 3 or Phase 4 choices.

Final D19 status: **`unsupported_downscope_required`**. The nominal stored `passesAll` detector-level `Thrust` comparison fails the predeclared peak and/or response-matched 1994 near-peak detector gate. Alternative branches or selection intersections are not promoted without archive semantic documentation because that would tune the analysis to the 10 percent validation failure.

| Partition | Status | chi2 | ndf | chi2/ndf | p-value | Ratio 0.16-0.20 | Ratio 0.20-0.30 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| peak | fail_chi2_alarm | 209.1 | 9 | 23.23 | 4.14e-40 | 0.9508 | 0.9651 |
| 1994_near_peak | fail_chi2_alarm | 202.1 | 9 | 22.45 | 1.22e-38 | 0.949 | 0.9605 |

Because the status is `unsupported_downscope_required`, the D19/thrust portions of Phase 4a and Phase 4b must not be rerun as a narrow technical fix. This D19 finding does not block the hadronic lineshape continuation branch; it blocks thrust alpha_s, observed thrust, D19-based human-gate approval, and Phase 4c thrust use.

## No-Tuning Guard

The Phase 4b 10 percent data are used only to diagnose the failure origin. They are not used to tune Phase 3 selection, branch choice, binning, correction factors, covariance sizes, systematic magnitudes, fit ranges, or method choice.

Allowed inputs for this decision were archive branch mechanics, stored and component-flag semantics, existing Phase 3 detector-level data/MC diagnostics, MC-only response evidence, and predeclared Phase 3 alarm criteria. The Phase 4b 10 percent ratios appear only as origin-localization context in `phase3_regression_detector_tau_ratios_from_4a.json`.

## Branch Semantics

The detector-level `t/Thrust` branch remains mechanically consistent with recomputation from reconstructed three-momenta in a stratified file/scan-group check. This mechanical result does not validate selected detector-level data/MC modelling or truth-tree particle-level semantics.

| Sample | File | Scan group | Compared | Median abs delta | Max abs delta | Abs delta < 1e-3 |
| --- | --- | --- | --- | --- | --- | --- |
| data | LEP1Data1992_recons_aftercut-MERGED.root | peak | 25 | 9.18e-06 | 3.98e-05 | 100.000% |
| data | LEP1Data1993_recons_aftercut-MERGED.root | high_scan | 25 | 8.3e-06 | 3.87e-05 | 100.000% |
| data | LEP1Data1993_recons_aftercut-MERGED.root | low_scan | 25 | 1.45e-05 | 5.83e-05 | 100.000% |
| data | LEP1Data1993_recons_aftercut-MERGED.root | near_peak_side | 25 | 1.25e-05 | 5.62e-05 | 100.000% |
| data | LEP1Data1993_recons_aftercut-MERGED.root | peak | 25 | 8.62e-06 | 5.44e-05 | 100.000% |
| data | LEP1Data1994P1_recons_aftercut-MERGED.root | peak | 25 | 7.62e-06 | 3.08e-05 | 100.000% |
| data | LEP1Data1994P2_recons_aftercut-MERGED.root | peak | 25 | 7.55e-06 | 8.02e-05 | 100.000% |
| data | LEP1Data1994P3_recons_aftercut-MERGED.root | near_peak_side | 25 | 1.48e-05 | 6.66e-05 | 100.000% |
| data | LEP1Data1994P3_recons_aftercut-MERGED.root | peak | 25 | 9.87e-06 | 3.59e-05 | 100.000% |
| data | LEP1Data1995_recons_aftercut-MERGED.root | high_scan | 25 | 6.47e-06 | 0.000799 | 100.000% |
| data | LEP1Data1995_recons_aftercut-MERGED.root | low_scan | 25 | 7.64e-06 | 4.15e-05 | 100.000% |
| data | LEP1Data1995_recons_aftercut-MERGED.root | near_peak_side | 25 | 7.51e-06 | 2.7e-05 | 100.000% |
| data | LEP1Data1995_recons_aftercut-MERGED.root | peak | 25 | 1.07e-05 | 3.33e-05 | 100.000% |
| mc | LEP1MC1994_recons_aftercut-001.root | peak | 50 | 1.23e-05 | 6.84e-05 | 100.000% |
| mc | LEP1MC1994_recons_aftercut-010.root | peak | 50 | 1.54e-05 | 5.02e-05 | 100.000% |
| mc | LEP1MC1994_recons_aftercut-020.root | peak | 50 | 9.18e-06 | 9.59e-05 | 100.000% |

| Branch | Data in [0,1] | MC in [0,1] | Peak status | Peak chi2/ndf | Peak ratio 0.16-0.20 |
| --- | --- | --- | --- | --- | --- |
| Thrust | 100.000% | 100.000% | fail_chi2_alarm | 23.23 | 0.9508 |
| ThrustCorr | 100.000% | 100.000% | fail_chi2_alarm | 24.78 | 0.9499 |
| ThrustCorrInverse | 100.000% | 100.000% | fail_chi2_alarm | 22.61 | 0.9508 |
| ThrustWithMissP | 100.000% | 100.000% | fail_chi2_alarm | 22.9 | 0.9568 |
| Thrust_charged | 100.000% | 100.000% | fail_chi2_alarm | 41.07 | 0.9751 |
| Thrust_neutral | 100.000% | 100.000% | fail_chi2_alarm | 111.7 | 0.9399 |
| nChargedHadrons_GT0p4Thrust | 0.968% | 0.801% | insufficient_populated_bins | n/a | n/a |

## Selection-Flag Audit

The stored `passesAll` definition and the component intersection excluding `passesNeuNch` are numerically identical for the nominal detector-level thrust gate. Adding `passesNeuNch` creates a stricter sample, and the loose/tight explicit selections remain diagnostics only. None provides a documented replacement for the archived selection contract.

| Selection | Status | chi2 | ndf | chi2/ndf | p-value | Ratio 0.16-0.20 | Ratio 0.20-0.30 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| stored `passesAll` | fail_chi2_alarm | 209.1 | 9 | 23.23 | 4.14e-40 | 0.9508 | 0.9651 |
| component intersection excluding `passesNeuNch` | fail_chi2_alarm | 209.1 | 9 | 23.23 | 4.14e-40 | 0.9508 | 0.9651 |
| component intersection including `passesNeuNch` | fail_chi2_alarm | 231 | 9 | 25.66 | 1.03e-44 | 0.9528 | 0.9672 |
| explicit loose diagnostic | fail_chi2_alarm | 225.5 | 9 | 25.05 | 1.49e-43 | 0.9567 | 0.9648 |
| explicit tight diagnostic | fail_chi2_alarm | 288 | 9 | 32 | 9.26e-57 | 0.9403 | 0.941 |

Selected data counts by audited definition: `{'archive_passes_all': 2889543, 'components_excluding_neu_nch': 2889543, 'components_including_neu_nch': 2876187, 'explicit_loose': 2855325, 'explicit_tight': 2179204}`. Selected MC counts by audited definition: `{'archive_passes_all': 731006, 'components_excluding_neu_nch': 731006, 'components_including_neu_nch': 729216, 'explicit_loose': 724091, 'explicit_tight': 557772}`.

## Composition Audit

The local data span 1992-1995 and scan groups beyond the available single-energy 1994 detector-level MC. The D19 nominal branch is peak-only, but the response-matched 1994 near-peak subset also fails the detector-level gate, so the failure is not cleared by file/year composition restriction.

| Partition | Selected | Status | chi2/ndf | Ratio 0.16-0.20 | Ratio 0.20-0.30 |
| --- | --- | --- | --- | --- | --- |
| 1994_near_peak | 1,286,773 | fail_chi2_alarm | 22.45 | 0.949 | 0.9605 |
| all_scan | 2,889,543 | fail_chi2_alarm | 23.57 | 0.9525 | 0.965 |
| high_scan | 190,301 | fail_chi2_alarm | 8.926 | 0.9831 | 0.9567 |
| low_scan | 123,613 | fail_chi2_alarm | 7.642 | 0.96 | 0.9731 |
| near_peak_side | 131,391 | fail_chi2_alarm | 4.959 | 0.9327 | 0.9659 |
| off_peak_sideband | 445,305 | fail_chi2_alarm | 14.02 | 0.9618 | 0.964 |
| peak | 2,444,238 | fail_chi2_alarm | 23.23 | 0.9508 | 0.9651 |

## Event-Shape And Selection Inputs

The selected peak sample still has poor detector-level modelling in several support inputs. These inputs are not tuned here; they are carried as support/downscope evidence for the D19 decision.

| Variable | Label | Quality | Decision | chi2/ndf | p-value |
| --- | --- | --- | --- | --- | --- |
| Thrust | Thrust | poor detector-level modelling | reject as precision support input | 6.441 | 1e-36 |
| ThrustCorr | ThrustCorr | poor detector-level modelling | reject as precision support input | 6.854 | 2.98e-39 |
| ThrustCorrInverse | ThrustCorrInverse | poor detector-level modelling | reject as precision support input | 6.052 | 1.43e-33 |
| ThrustWithMissP | ThrustWithMissP | poor detector-level modelling | reject as precision support input | 6.132 | 3.24e-34 |
| Thrust_charged | Thrust_charged | poor detector-level modelling | reject as precision support input | 10.99 | 2.19e-75 |
| Thrust_neutral | Thrust_neutral | poor detector-level modelling | reject as precision support input | 31.64 | 3.76e-257 |
| aplanarity | Aplanarity | poor detector-level modelling | reject as precision support input | 13.57 | 9.98e-94 |
| miss_p | Missing momentum | poor detector-level modelling | reject as precision support input | 5.013 | 3.84e-12 |
| miss_pt | Missing transverse momentum | marginal detector-level modelling | diagnostic only unless restricted support is justified | 4.248 | 1.4e-09 |
| nChargedHadrons_GT0p4Thrust | nChargedHadrons_GT0p4Thrust | missing | not usable | n/a | n/a |
| n_charged | Charged hadron multiplicity | poor detector-level modelling | reject as precision support input | 24.22 | 1.08e-220 |
| n_particle | Particle multiplicity | poor detector-level modelling | reject as precision support input | 60.81 | 0 |
| sphericity | Sphericity | poor detector-level modelling | reject as precision support input | 5.114 | 9.14e-28 |
| visible_p | Scalar visible momentum | poor detector-level modelling | reject as precision support input | 83.52 | 0 |

## Figures

![Nominal detector-level thrust tau ratio in Phase 4 tau bins. The stored archive selection and `t/Thrust` branch fail the predeclared detector-level gate in both the full peak and 1994 near-peak partitions. The comparison is a Phase 3 modelling diagnostic and is not used to tune the Phase 4 correction.](figures/phase3_regression_nominal_tau_ratio.pdf){#fig:phase3-regression-nominal-tau-ratio}

![Tail-bin detector-level thrust ratios for audited selection definitions. Including `passesNeuNch` or switching to the explicit diagnostic selections does not provide a documented nominal support path. These rows audit selection semantics only and do not select a new operating point from the 10 percent validation residual.](figures/phase3_regression_selection_tail_ratios.pdf){#fig:phase3-regression-selection-tail-ratios}

![Tail-bin detector-level ratios for available reconstructed thrust-like branches. Alternative branches are shown to localize branch semantics and modelling effects, but none is promoted without archive documentation matching the D19 particle-level definition. The nominal branch remains `t/Thrust` until a formal strategy/regression revision changes it.](figures/phase3_regression_branch_tail_ratios.pdf){#fig:phase3-regression-branch-tail-ratios}

![File-year and scan-group composition of the nominal detector-level thrust tail. The tail deficit is compared to the same local 1994 MC reference used by the corrected-scope handoff. This figure diagnoses whether the deficit is localized in period or energy composition rather than applying an off-peak response correction.](figures/phase3_regression_composition_tail_ratios.pdf){#fig:phase3-regression-composition-tail-ratios}

![Selected event-shape and selection-input modelling quality for the peak partition. Variables above the chi2/ndf alarm line are poor detector-level support inputs for an unrestricted D19 thrust correction. The decisions are support/downscope diagnostics, not a retuning of the selected sample.](figures/phase3_regression_variable_quality.pdf){#fig:phase3-regression-variable-quality}

## Machine-Readable Outputs

- `phase3_regression_branch_semantics_from_4a.json`: reconstructed branch ranges, stratified thrust recomputation, and truth-branch caution.
- `phase3_regression_selection_flags_from_4a.json`: `passesAll`, component-flag, `passesNeuNch`, and explicit-selection counts.
- `phase3_regression_composition_from_4a.json`: file, year, scan-group, partition, and exact-energy detector-level tau composition.
- `phase3_regression_detector_tau_ratios_from_4a.json`: Phase 4 tau-bin detector-level ratios for branches, selections, and partitions.
- `phase3_regression_event_shape_diagnostics_from_4a.json`: selected event-shape and selection-input support diagnostics.
- `phase3_regression_d19_status_from_4a.json`: final D19 support/downscope decision and no-tuning metadata.
- `phase3_regression_figure_captions_from_4a.json`: Phase 3 regression figure index.

## Required Cascade

D19-based Phase 4b human-gate approval and Phase 4c thrust remain blocked. The hadronic lineshape branch remains active as preparation and must receive its own non-circular input completion, note-writing/typesetting path, and review before any hadronic downstream validation or full-data unblinding.
