# Phase 3 Selection/Processing: Corrected Hadronic and Thrust Scope

## Summary

This corrected-scope Phase 3 artifact supersedes the stale Phase 3 framing that treated the local archive as diagnostics only. The independent four-channel path remains blocked, but the archived hadronic branch is active: Phase 3 now provides selected hadronic yields, near-peak MC efficiency inputs, thrust branch-validation inputs, and preparation-level comparison results for Phase 4a. No final $M_Z$, $\Gamma_Z$, $\sigma^0_\mathrm{had}$, $R_l$, $N_\nu$, or $\alpha_s(M_Z)$ result is quoted here.

The archived-data selected-yield total is 2,889,543 selected events out of 3,050,610 reconstructed data events using the stored `passesAll` hadronic archive selection with finite event-level checks. These are counts before luminosity, beam-energy, efficiency, background, covariance, ISR, and Breit-Wigner corrections. Luminosity is not derived from these counts.

## Input Provenance

| Input | Provenance class | Phase 3 status | Phase 4a handoff |
| --- | --- | --- | --- |
| Hadronic selected yields | measured from archived data | prepared | `hadronic_yields_corrected_scope.json` gives file, year, local-energy, and scan-group counts. |
| Hadronic efficiency inputs | measured from MC | prepared near peak | `hadronic_efficiency_inputs_corrected_scope.json` gives numerator/denominator definitions and MC limitations. |
| Published luminosities and beam energies | published external input | available_for_preparation_only | Nearest published mapping is preparation-only from `/sandbox/work/jfc/analyses/aleph_zlineshape_alpha_s/phase4_inference/4a_expected/outputs/aleph_ep_99_104_mapping.json`; no count-derived luminosity is used. |
| Hadronic backgrounds | published external input or MC/control input | not estimated in Phase 3 | Phase 4a must use documented/published fractions or measured control inputs with uncertainties. |
| ISR-convoluted Breit-Wigner and thrust theory | theory input | not fit in Phase 3 | Phase 4a must cite and implement the theory inputs before quoting parameters. |
| Published-input-derived `R_l` and `N_nu` | published external plus theory input | allowed only as labelled reference quantities | Use D21 independence classification; not a local independent measurement. |

## Hadronic Selected Yields

The selected yield definition is the stored reconstructed `t/passesAll` archive flag plus finite `Energy`, `Thrust`, `nParticle`, and `nChargedHadrons` checks. This uses the existing archived hadronic ntuple semantics rather than a newly tuned cut; explicit loose and tight selections from the previous Phase 3 remain cross-check diagnostics only.

| File | Entries | Selected | Unselected | Provenance |
| --- | --- | --- | --- | --- |
| LEP1Data1992_recons_aftercut-MERGED.root | 551,474 | 522,526 | 28,948 | measured_from_archived_data |
| LEP1Data1993_recons_aftercut-MERGED.root | 538,601 | 510,056 | 28,545 | measured_from_archived_data |
| LEP1Data1994P1_recons_aftercut-MERGED.root | 433,947 | 411,001 | 22,946 | measured_from_archived_data |
| LEP1Data1994P2_recons_aftercut-MERGED.root | 447,844 | 424,139 | 23,705 | measured_from_archived_data |
| LEP1Data1994P3_recons_aftercut-MERGED.root | 483,649 | 458,027 | 25,622 | measured_from_archived_data |
| LEP1Data1995_recons_aftercut-MERGED.root | 595,095 | 563,794 | 31,301 | measured_from_archived_data |

For scan preparation, the same counts are also grouped by local energy and by a coarse local scan label. The full exact-energy table is machine-readable in `hadronic_yields_corrected_scope.json`; the coarse grouping below is only an inventory summary and is not a final lineshape binning.

| Local scan group | Selected | Unselected | Total | Provenance |
| --- | --- | --- | --- | --- |
| high_scan | 190,301 | 11,234 | 201,535 | measured_from_archived_data |
| low_scan | 123,613 | 6,917 | 130,530 | measured_from_archived_data |
| near_peak_side | 131,391 | 7,360 | 138,751 | measured_from_archived_data |
| peak | 2,444,238 | 135,556 | 2,579,794 | measured_from_archived_data |

## MC Hadronic Efficiency Inputs

The local detector-level MC is single-energy 1994 MC: local MC reconstructed `Energy` is 91.199997 GeV only. The efficiency options below are preparation inputs, not final detector corrections across the off-peak scan. The nominal Phase 4 use must remain near-peak unless a published/cited acceptance-versus-energy correction, off-peak MC, or reviewed reweighting uncertainty is activated.

| Option | Numerator | Denominator | n | N | Efficiency | Stat. unc. | Limitation |
| --- | --- | --- | --- | --- | --- | --- | --- |
| archive_selection_retention_conditional_on_reconstructed_t | reconstructed MC `t` entries passing stored `passesAll` | all reconstructed MC `t` entries in the aftercut archive | 731,006 | 771,597 | 94.739% | 0.000254 | conditional on events already present in reconstructed aftercut ntuples; not a full generated-to-selected efficiency |
| generated_before_to_reconstructed_selected_efficiency_candidate | reconstructed MC `t` entries passing stored `passesAll` | all MC `tgenBefore` entries, interpreted only as a pre-reconstruction/pre-selection generated population candidate | 731,006 | 973,769 | 75.070% | 0.000438 | `tgenBefore` has more entries than `t` and must be semantically validated before use as a nominal denominator |
| paired_tgen_to_reconstructed_selected_efficiency_candidate | reconstructed MC `t` entries passing stored `passesAll` | MC `tgen` entries; entry count matches reconstructed `t` in the local MC | 731,006 | 771,597 | 94.739% | 0.000254 | not a generated-before-selection efficiency because `tgen` already has the reconstructed-entry count |
| isr_selected_reconstructed_candidate | reconstructed MC `t` entries passing both `passesAll` and `passesISR` | all reconstructed MC `t` entries in the aftercut archive | 731,006 | 771,597 | 94.739% | 0.000254 | selection-level ISR flag accounting only; not a radiative-correction model |

No published cross-section back-substitution is used as a nominal efficiency calibration. Comparing counts to published luminosity times a published cross section may be a diagnostic in Phase 4, but it cannot set the central correction for a quoted measurement because that would assume the target cross section.

## Thrust Branch Validation

Corrected Phase 1 decision [D19] defines the active event-shape observable as `tau = 1 - Thrust`. Phase 3 validates only the branch mechanics and response preparation; it does not quote unfolded thrust or thrust-based $\alpha_s(M_Z)$.

| Level | Thrust-like branches |
| --- | --- |
| reconstructed data `t` | Thrust, ThrustCorr, ThrustCorrInverse, ThrustWithMissP, Thrust_charged, Thrust_neutral, nChargedHadrons_GT0p4Thrust |
| reconstructed MC `t` | Thrust, ThrustCorr, ThrustCorrInverse, ThrustWithMissP, Thrust_charged, Thrust_neutral, nChargedHadrons_GT0p4Thrust |
| truth MC `tgen` | Thrust, ThrustCorr, ThrustCorrInverse, ThrustWithGenIneff, ThrustWithGenIneffFake, ThrustWithMissP, ThrustWithReco, ThrustWithRecoAndMissP, ThrustWithRecoCorr, ThrustWithRecoCorrInverse, Thrust_charged, Thrust_neutral, nChargedHadrons_GT0p4Thrust |
| truth MC `tgenBefore` | Thrust, ThrustCorr, ThrustCorrInverse, ThrustWithMissP, Thrust_charged, Thrust_neutral, nChargedHadrons_GT0p4Thrust |

Detector-level thrust was recomputed on 1,000 events per documented slice using reconstructed `px`, `py`, and `pz` arrays. The iterative multi-start calculation is a branch-semantics validation, not a replacement for the archived branch.

| Sample | File | Compared | Median abs delta | RMS delta | Max abs delta | Abs delta < 1e-3 | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| data | LEP1Data1992_recons_aftercut-MERGED.root | 952 | 1.03e-05 | 1.93e-05 | 0.000108 | 100.000% | pass_slice |
| mc | LEP1MC1994_recons_aftercut-001.root | 954 | 1.08e-05 | 2.77e-05 | 0.000571 | 100.000% | pass_slice |

The `t -> tgen` preparation uses same-file entry-order pairing because local MC `t` and `tgen` entry counts match. With the current tau binning, the selected finite-pair response has 731,006 in-bin entries and diagonal fraction 0.589, giving preparation status `usable_for_phase4_closure_tests`. The `tgenBefore` tree has more entries than `t`; Phase 3 therefore keeps it as a candidate generated-before denominator or unmatched truth population, with status `candidate_efficiency_denominator_or_unmatched_truth_population; do not use as nominal response without semantic review`.

Branch presence and numerical recomputation do not prove neutrino, ISR, FSR, or lifetime-threshold semantics. Phase 4a must either validate those semantics from archive documentation or carry explicit systematics/cross-checks before using a truth tree as the nominal D19 particle-level definition.

## Active Phase 3 Comparisons

The corrected strategy requires preparation-level comparisons rather than final inference in Phase 3. These comparisons are summarized below and fully serialized in `phase3_comparison_corrected_scope.json`.

| Scan grouping option | Status | Rows | Strength | Limitation |
| --- | --- | --- | --- | --- |
| exact_local_energy_by_year_file | prepared | 506 | maximally faithful to local metadata | many local energy values must be matched to reviewed luminosity/beam-energy inputs before cross sections |
| coarse_local_scan_groups | prepared | 4 | useful for stability and off-peak inventory | too coarse for final lineshape fit without published point mapping |
| nearest_published_ALEPH_table4_assignment | available_for_preparation_only | n/a | prepares period/energy matching against recovered ALEPH PDF transcription | Published ALEPH luminosity and beam-energy inputs are recovered from the PDF and can be nearest-assigned by year/energy to the local Energy metadata, but the mapping is not yet a complete measurement input. Residuals in merged 1994 and 1995 files show that exact period labels are still needed, 1994 and 1995 include indicative luminosity rows, the Ref. 41 full covariance material was not recovered, lepton-channel inputs are still absent, and off-peak detector-level modelling remains blocked. |

| Thrust correction option | Status | Diagonal fraction | Phase 4 requirement |
| --- | --- | --- | --- |
| OPAL_style_bin_by_bin_t_to_tgen | usable_for_phase4_closure_tests | 0.589 | split-sample closure and stress tests before any corrected thrust or alpha_s quote |
| response_matrix_or_iterative_unfolding_t_to_tgen | prepared_as_mandatory_cross_check | n/a | build full response, covariance, closure, stress, and method comparison |
| moment_level_correction_cross_check | feasible_preparation_only | n/a | use only as cross-check unless distribution-level correction fails with documented remediation |
| t_to_tgenBefore_efficiency_or_unmatched_truth | candidate_efficiency_denominator_or_unmatched_truth_population; do not use as nominal response without semantic review | n/a | settle tree semantics before nominal use |

The efficiency and acceptance options are the MC rows in the previous section. For the hadronic lineshape branch, Phase 4a should compare at least the exact local-energy grouping, the coarse scan grouping as a stability diagnostic, and the nearest-published-point assignment after review of the published luminosity and beam-energy inputs.

## Blocked Independent Lepton Branch

The corrected scope does not remove the local lepton-channel blocker. It preserves the evidence so Phase 4a does not fabricate local e+e-, mu+mu-, tau+tau-, local `R_l`, local `Gamma_l`, local `N_nu`, or local `R_l`-based $\alpha_s(M_Z)$ measurements.

| Seed or label | Data | MC |
| --- | --- | --- |
| strict two charged | 0 | 19 |
| low multiplicity | 15 | 13 |
| electron PID diagnostic | 0 | 0 |
| muon PID diagnostic | 0 | 0 |
| tau topology diagnostic | 10,607 | 1,054 |

Blocked quantities: independent local e+e- selected yields, independent local mu+mu- selected yields, independent local tau+tau- selected yields, local event-count R_l, local Gamma_l, local invisible-width N_nu, local R_l-based alpha_s(M_Z). Published-input-derived `R_l` and `N_nu` may appear later only as labelled derived/reference quantities with provenance and D21 independence classification.

## Method Health Assessment

- Hadronic selected yields: **prepared** from archived data with explicit selected/unselected counts and provenance labels.
- Hadronic efficiency: **prepared near peak** from MC with numerator/denominator definitions and statistical uncertainties; off-peak use remains limited by single-energy MC.
- Thrust branch validation: **slice recomputation completed** and `t -> tgen` response preparation serialized; final unfolding, closure, stress tests, covariance, and alpha_s extraction remain Phase 4 work.
- Independent local lepton/R_l/Gamma_l branch: **blocked and preserved**.
- Tautology guard: **PASS for Phase 3**. No luminosity, cross section, or lineshape parameter is derived from local counts.
- Figures: no new figures were produced because the requested deliverables are machine-readable preparation inputs and no new visual-only validation failure was encountered. Existing Phase 2/3 plots remain the detector-level data/MC diagnostic evidence.

## Machine-Readable Outputs

- `phase3_selection/outputs/hadronic_yields_corrected_scope.json`: selected and unselected hadronic counts by file, year, exact local energy, and coarse scan group, with provenance labels.
- `phase3_selection/outputs/hadronic_efficiency_inputs_corrected_scope.json`: MC numerator/denominator efficiency candidates, binomial statistical uncertainties, tree summaries, and limitations.
- `phase3_selection/outputs/thrust_branch_validation_corrected_scope.json`: thrust-like branch lists, detector-level recomputation slice, `t -> tgen` migration preparation, and `tgenBefore` feasibility evidence.
- `phase3_selection/outputs/phase3_comparison_corrected_scope.json`: active Phase 3 comparison results for scan grouping, efficiency/acceptance, and thrust correction options.
- `phase3_selection/outputs/blocked_lepton_evidence_corrected_scope.json`: preserved independent lepton-channel blocker evidence.

## Code Reference

- `pixi run p3-corrected-scope` writes the corrected-scope machine-readable JSON outputs.
- `pixi run p3-corrected-artifact` writes this artifact.
- `pixi run p3` runs the existing Phase 3 chain and then the corrected-scope extension.
- `pixi run all` includes the corrected-scope Phase 3 extension before downstream Phase 4 tasks.

## Open Issues For Phase 4a

- Review and activate published ALEPH luminosity, beam-energy, and covariance inputs before any absolute hadronic cross section or lineshape fit.
- Supply documented/published hadronic background fractions or measured control estimates with uncertainties.
- Resolve whether `tgen` or `tgenBefore` best matches the D19 particle-level thrust definition, including ISR, FSR, neutrino inclusion, and stable-particle semantics.
- Run split-sample closure, stress tests, covariance construction, and an alternative correction method before quoting unfolded thrust or thrust-based $\alpha_s(M_Z)$.
- Keep the independent local lepton/R_l/Gamma_l branch blocked unless new inclusive/leptonic samples, per-channel counts, or validated labels/PID mappings are supplied.
