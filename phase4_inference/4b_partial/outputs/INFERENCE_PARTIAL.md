# Phase 4b Inference: 10 Percent Data Validation

## Executive Summary

This Phase 4b artifact records the fixed-seed 10 percent archived-data validation for the corrected hadronic/thrust scope. The partial unblinding uses seed `2026052304`, fraction `0.1`, and hash method `blake2b_digest64_seed_file_entry_run_event`. It is a data-readiness diagnostic only and not a final observed result: no Phase 4c observed result, full-data corrected thrust distribution, local lepton-channel measurement, local `R_l`, local `N_nu`, local `R_l`-based alpha_s, or count-derived luminosity is produced.

The deterministic split scanned 3,050,610 entries and retained 305,413 entries, giving a fraction of 0.100115. The 10 percent selected hadronic diagnostic contains 289,131 selected events, with 289,131 selected events inside the tau binning used by the Phase 4a correction. The selected-key digest is `835d24b1caca6aa95fc5ad0ad5caa19c`, which is the reproducibility fingerprint for this partial-unblinding sample.

The corrected 10 percent thrust diagnostic compared with the Phase 4a expected particle-level truth reference gives full-covariance chi2/ndf = 34.801/9 = 3.867 with p = 6.461e-05. The maximum absolute pull is 2.96. The comparison status is `review_required_chi2_alarm`. Threshold crossings are validation findings for review, not tuning instructions.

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


## Thrust 10 Percent Data Diagnostic

The thrust observable is the same tau = 1 - T binning used in Phase 4a. The Phase 4a bin-by-bin correction factors are applied to the fixed-seed 10 percent detector-level distribution. The result is a normalized diagnostic shape, not a final observed particle-level measurement and not an alpha_s extraction.

| Bin | Tau low | Tau high | Reco count | Corrected density | Data minus expected | Pull |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0.02 | 6.369e+04 | 6.523 | -0.06266 | -0.6438 |
| 1 | 0.02 | 0.04 | 8.448e+04 | 15.88 | 0.2265 | 1.45 |
| 2 | 0.04 | 0.06 | 4.465e+04 | 8.629 | 0.1376 | 1.777 |
| 3 | 0.06 | 0.08 | 2.669e+04 | 5.2 | 0.01134 | 0.2097 |
| 4 | 0.08 | 0.1 | 1.81e+04 | 3.536 | -0.001652 | -0.03035 |
| 5 | 0.1 | 0.12 | 1.266e+04 | 2.472 | -0.08536 | -1.487 |
| 6 | 0.12 | 0.16 | 1.645e+04 | 1.629 | -0.02088 | -1.066 |
| 7 | 0.16 | 0.2 | 9613 | 0.9524 | -0.04894 | -2.96 |
| 8 | 0.2 | 0.3 | 1.11e+04 | 0.4446 | -0.01593 | -2.589 |
| 9 | 0.3 | 0.5 | 1702 | 0.03762 | -0.0006567 | -0.4815 |

![Detector-level thrust data and MC comparison. The upper panel compares the 10 percent selected data tau distribution with the Phase 4a validation-half reconstructed MC shape, and the lower panel shows the data-to-MC ratio. The MC is single-energy near-peak simulation, so off-peak interpretation remains limited.](figures/partial_detector_thrust_data_mc_ratio.pdf)


![Corrected 10 percent thrust diagnostic. The corrected partial-data normalized tau distribution is compared with the Phase 4a expected particle-level truth reference using the carried diagnostic covariance. This is a data-readiness check, not a final observed thrust result.](figures/partial_corrected_thrust_vs_expected.pdf)


![Corrected 10 percent thrust pulls. Pulls compare the corrected partial-data density with the Phase 4a expected truth reference using the total diagnostic covariance. Threshold lines mark the predeclared 3 sigma diagnostic warning level without implying any retuning of the correction.](figures/partial_corrected_thrust_pulls.pdf)


The primary comparison uses the Phase 4a validation truth density as the expected reference and the reduced full covariance with the final bin dropped because normalized densities have a unit-area constraint. The secondary comparison to the Phase 4a corrected expected density gives chi2/ndf = 43.046/9 = 4.783 with p = 2.114e-06.

## Covariance Diagnostics

The total diagnostic covariance is the sum of the 10 percent data statistical covariance after applying the Phase 4a correction factors and the Phase 4a expected-model covariance. This carries the approved Phase 4a uncertainty model into the partial data validation without resizing any systematic after seeing data.

| Matrix | Rank | Min eig. | Max eig. | Cond. | PSD |
| --- | --- | --- | --- | --- | --- |
| data_stat_density_covariance | 9 | -6.185e-20 | 0.002371 | 867.6 | 1 |
| phase4a_expected_model_covariance_density | 9 | -9.978e-20 | 0.0366 | 1.034e+04 | 1 |
| total_diagnostic_covariance_density | 9 | 1.487e-20 | 0.03847 | 6113 | 1 |
| total_diagnostic_covariance_reduced_drop_last_bin | 9 | 4.531e-06 | 0.03847 | 8492 | 1 |

![Partial thrust covariance correlation. The matrix shows the total diagnostic correlation used for the 10 percent corrected-thrust comparison after adding data statistics and Phase 4a expected-model covariance. The unit-area normalization constraint is handled by dropping the final bin for chi2 calculations.](figures/partial_covariance_correlation.pdf)


## Hadronic Lineshape Readiness

Phase 4b adds split and yield diagnostics but does not resolve the input blockers for a non-circular hadronic lineshape fit. Exact local period mapping, source-specific background inputs, off-peak acceptance, ISR-convoluted fit model, and active covariance remain required before any hadronic lineshape parameter can be quoted.

| Requirement | Status | Evidence |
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

![Hadronic lineshape readiness at Phase 4b. The statuses carry forward the Phase 4a readiness assessment after adding 10 percent split diagnostics. Exact period mapping, backgrounds, off-peak acceptance, ISR modelling, and active covariance remain insufficient for a non-circular lineshape fit.](figures/partial_lineshape_readiness.pdf)


No luminosity is derived from selected counts. Published ALEPH luminosity and beam-energy inputs remain preparation inputs only until their covariance and local-period mapping are reviewed.

## Blocked And External-Reference Quantities

The independent local e+e-, mu+mu-, and tau+tau- paths remain blocked by the archived aftercut ntuple organization. Consequently, local `R_l`, local `N_nu`, local `R_l`-based alpha_s, and local lepton-channel covariance are not computed in Phase 4b.

Published-input-derived `R_l`, `N_nu`, and width quantities remain external references only. They can be cited for context in the analysis note, but this Phase 4b artifact does not turn them into archive-derived measurements.

## Commitment Status

| Commitment | Phase 4b status |
| --- | --- |
| D1 | Resolved guard remains active: no count-derived luminosity or absolute cross section is formed. |
| D10 | Thrust branch receives 10 percent data-readiness diagnostics; thrust alpha_s remains unquoted. |
| D11 | No systematic is resized after seeing 10 percent data; Phase 4a covariance is carried forward. |
| D15 | Corrected hadronic/thrust scope preserved without four-channel claims. |
| D17 | Unfolding/correction conventions carried into 10 percent data diagnostic with covariance and pulls. |
| D18 | Published R_l and N_nu remain external reference context only. |
| D21 | Published-input anti-tautology rule preserved. |
| D5 | Resolved guard remains active: no local four-channel classification is attempted. |
| D7 | Blocked guard remains active: no local R_l is formed from archived aftercut files. |
| D8 | Hadronic lineshape remains readiness-only; Phase 4b adds split diagnostics but no fit. |
| phase4b_validation_status | review_required_chi2_alarm |

## Machine-Readable Outputs

- `phase4_inference/4b_partial/outputs/results/partial_split_manifest.json`: deterministic split configuration, file counts, and selected-key digest.
- `phase4_inference/4b_partial/outputs/results/partial_hadronic_yields.json`: 10 percent selected yields by file, year, and scan group.
- `phase4_inference/4b_partial/outputs/results/partial_thrust_data_result.json`: corrected 10 percent thrust diagnostic and covariance arrays.
- `phase4_inference/4b_partial/outputs/results/partial_validation_comparisons.json`: pulls and full-covariance chi2 comparisons to Phase 4a expected references.
- `phase4_inference/4b_partial/outputs/results/partial_covariance_diagnostics.json`: covariance matrices, correlations, eigenvalues, rank, and PSD checks.
- `phase4_inference/4b_partial/outputs/results/partial_input_provenance.json`: provenance labels for the inputs used here.
- `phase4_inference/4b_partial/outputs/results/partial_commitment_status.json`: commitment carry-forward for Phase 4b.
- `phase4_inference/4b_partial/outputs/results/blinding_guard.json`: fixed-seed partial-unblinding guard and forbidden-output checklist.
- `phase4_inference/4b_partial/outputs/arrays/partial_thrust_arrays.npz`: compact numerical arrays for the note writer and reviewers.

Reproduction commands:

```bash
pixi run p4b-partial
pixi run p4b-plots
pixi run p4b-artifact
pixi run p4b-check
```

The combined task is:

```bash
pixi run p4b
```

## Human Gate Status

This artifact is ready to hand to the Phase 4b note writer after executor verification. The note writer should update `ANALYSIS_NOTE_4a_v3.md` into `ANALYSIS_NOTE_4b_v1.md`, add the 10 percent diagnostics above, and preserve the statement that Phase 4c full-data results require explicit human approval after 4-bot+bib review.
