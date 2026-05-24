# Hadronic Correction And Background Applicability Contract

## Executive Status

`nonfinal_applicability_contract_source_traced`.

This contract inventories official ALEPH hadronic correction/background candidates and tests whether current local compact-archive sources prove their applicability. They do not. Every published correction/background component remains candidate-only for local final corrected cross sections. No final corrected cross sections are quoted, and no `M_Z`, `Gamma_Z`, or `sigma0_had` fit is performed.

Process limitation: repository instructions request subagents with `model: "opus"`, but this spawn interface exposes no model override. Tooling limitation: no dedicated Read tool is exposed here, and `rg` is unavailable locally.

## Source Basis

| Path | Role | Status |
| --- | --- | --- |
| phase4_inference/input_recovery/outputs/hadronic_correction_candidates_ep_99_104.json | official ALEPH hadronic correction/background candidates | published_candidates_not_activated_for_local_aftercut_selection |
| phase4_inference/input_recovery/outputs/run_period_source_recovery.json | external source recovery for period and correction applicability | partial_source_found |
| phase4_inference/input_recovery/outputs/run_period_local_metadata.json | local compact archive field inventory | local_metadata_insufficient |
| phase4_inference/4a_expected/outputs/hadronic_covariance_contract.json | correction/background covariance readiness | partial_covariance_contract_recovered_not_fit_ready |
| phase4_inference/src/aleph_ep_99_104_inputs.py | transcribed EP-99-104 Tables 4, 9, and fit/covariance source inputs | published_external_input_transcription |

## Official Published Candidates Versus Local Applicability

| Component | Published status | Local denominator | Background labels | Final cross sections |
| --- | --- | --- | --- | --- |
| hadronic_trigger_efficiency | published_candidate_only | local_denominator_not_proven | not_background_component | blocked_for_final_cross_sections |
| charged_track_hadronic_selection | published_candidate_only | local_denominator_not_proven | missing_background_channel_labels | blocked_for_final_cross_sections |
| calorimeter_hadronic_selection | published_candidate_only | local_denominator_not_proven | missing_background_channel_labels | blocked_for_final_cross_sections |
| combined_hadronic_selection_systematics | published_candidate_only | local_denominator_not_proven | missing_background_channel_labels | blocked_for_final_cross_sections |
| offpeak_acceptance_and_detector_mc | source_evidence_only | local_denominator_not_proven | not_background_component | blocked_for_final_cross_sections |
| isr_convoluted_breit_wigner_fit_contract | future_model_contract_only | local_denominator_not_proven | not_background_component | blocked_for_final_cross_sections |

The trigger, charged-track, calorimeter, combined-selection, off-peak-acceptance, and fit-contract items are valid published ALEPH candidates or source evidence. They are not activated as local corrections because the local compact archive is already an aftercut hadronic archive and no current source proves the official generated-to-selected denominator equivalence.

## Local Field Inventory For Equivalence

| Field | Trees | Assessment | Sufficient |
| --- | --- | --- | --- |
| Energy | t, tgen, tgenBefore | Local centre-of-mass energy metadata. It supports nearest-energy candidate matching to transcribed Table 4 rows, but the matching is diagnostic without official run/period boundaries. | no |
| EventNo | t, tgen, tgenBefore | Local event identifier. Useful for deduplication/provenance, but it does not encode period, luminosity, prescale, or archive-fraction semantics. | no |
| RunNo | t, tgen, tgenBefore | Local run identifier. Useful for provenance, but no local or transcribed official ALEPH Table 4 run-boundary table is available, so it does not establish official period labels. | no |
| artificAcceptEffCorrection | t, tgen, tgenBefore | Local acceptance flag/correction candidate. No recovered source ties it to official Table 4 periods or compact-archive sampling semantics. | no |
| isMC | t, tgen, tgenBefore | Data/MC flag only. It does not establish period, luminosity, or subsample semantics. | no |
| nChargedHadrons | t, tgen, tgenBefore | Event-content diagnostic. It supports hadronic-aftercut interpretation but does not provide period/luminosity/subsample semantics. | no |
| particleWeight | BoostedWTAR8Evt, BoostedWTAktN2Evt, genBoostedWTAR8BeforeEvt, genBoostedWTAR8Evt, genBoostedWTAktN2BeforeEvt, genBoostedWTAktN2Evt, t, tgen, tgenBefore | Per-event scalar weight field. Local summaries do not identify it as an archive sampling, luminosity, or prescale correction. | no |
| passesAll | t, tgen, tgenBefore | Local selection flag. It can define selected-event subsets inside the compact archive, but it does not establish official ALEPH luminosity denominators, period labels, or archive sampling fractions. | no |
| passesISR | t, tgen, tgenBefore | Local selection flag. It can define selected-event subsets inside the compact archive, but it does not establish official ALEPH luminosity denominators, period labels, or archive sampling fractions. | no |
| passesLEP1TwoPC | t, tgen, tgenBefore | Local selection flag. It can define selected-event subsets inside the compact archive, but it does not establish official ALEPH luminosity denominators, period labels, or archive sampling fractions. | no |
| passesMissP | t, tgen, tgenBefore | Local selection flag. It can define selected-event subsets inside the compact archive, but it does not establish official ALEPH luminosity denominators, period labels, or archive sampling fractions. | no |
| passesNTrkMin | t, tgen, tgenBefore | Local selection flag. It can define selected-event subsets inside the compact archive, but it does not establish official ALEPH luminosity denominators, period labels, or archive sampling fractions. | no |
| passesNTupleAfterCut | t, tgen, tgenBefore | Local selection flag. It can define selected-event subsets inside the compact archive, but it does not establish official ALEPH luminosity denominators, period labels, or archive sampling fractions. | no |
| passesNeuNch | t, tgen, tgenBefore | Local selection flag. It can define selected-event subsets inside the compact archive, but it does not establish official ALEPH luminosity denominators, period labels, or archive sampling fractions. | no |
| passesSTheta | t, tgen, tgenBefore | Local selection flag. It can define selected-event subsets inside the compact archive, but it does not establish official ALEPH luminosity denominators, period labels, or archive sampling fractions. | no |
| passesTotalChgEnergyMin | t, tgen, tgenBefore | Local selection flag. It can define selected-event subsets inside the compact archive, but it does not establish official ALEPH luminosity denominators, period labels, or archive sampling fractions. | no |
| passesWW | t, tgen, tgenBefore | Local selection flag. It can define selected-event subsets inside the compact archive, but it does not establish official ALEPH luminosity denominators, period labels, or archive sampling fractions. | no |
| process | t, tgen, tgenBefore | Local process field is not a usable channel/sample label in prior recovery; observed values do not encode official periods or subsampling. | no |
| subDir | t, tgen, tgenBefore | Local production/subdirectory code candidate. No local source maps it to official ALEPH periods, luminosity rows, or archive sampling fractions. | no |
| year | t, tgen, tgenBefore | Local year metadata. It narrows candidate Table 4 rows but does not split same-year periods or define luminosity denominators. | no |

The local fields are useful for provenance and diagnostic grouping. They are not sufficient to prove selection equivalence because none establishes an official ALEPH Table 4 period label, luminosity denominator, prescale/archive fraction, or Table 9 generated-to-selected denominator.

## Denominator Equivalence Checks

| Check | Current capability | Status | Finding |
| --- | --- | --- | --- |
| official_selection_definition_match | partial_semantic_inventory_only | missing_selection_equivalence_source | Local flags resemble a hadronic aftercut chain, but no source maps them one-to-one to the official ALEPH charged-track or calorimeter selections. |
| complete_generated_to_selected_denominator | False | local_denominator_not_proven | The local compact files are aftercut ntuples. They do not supply a full generated event denominator for data or a source proving selected-event completeness. |
| period_luminosity_denominator_match | nearest_energy_candidate_only | local_denominator_not_proven | Local year and energy metadata support diagnostic nearest-energy grouping, but no official run-boundary or luminosity-denominator mapping is recovered. |
| background_denominator_match | False | missing_background_channel_labels | The current local metadata do not provide source-specific background channel labels or local background yields. |
| offpeak_acceptance_match | False | missing_offpeak_detector_mc_or_closure | EP-99-104 documents official off-peak MC/acceptance treatment, but local detector-level MC is not matched to the full off-peak scan archive. |

## Background Applicability

| Component | Published background fields | Local channel status | Final cross sections |
| --- | --- | --- | --- |
| charged_track_hadronic_selection | tau_pair_background_percent, two_photon_background_pb, two_photon_background_uncertainty_pb, two_photon_background_percent_of_peak, bhabha_background_status, mu_pair_background_status | missing_background_channel_labels | blocked_for_final_cross_sections |
| calorimeter_hadronic_selection | tau_pair_background_percent, two_photon_background_pb, two_photon_background_uncertainty_pb, two_photon_background_percent_of_peak, bhabha_background_pb, bhabha_background_uncertainty_pb, bhabha_background_percent_of_peak, mu_pair_background_status | missing_background_channel_labels | blocked_for_final_cross_sections |
| combined_hadronic_selection_systematics | tau_background_systematic_correlation_percent, non_resonant_background_systematic_correlation_percent | missing_background_channel_labels | blocked_for_final_cross_sections |

Published tau-pair, two-photon, Bhabha, muon, beam-gas, and cosmic-background statements are source candidates only. The local compact archive has no usable source-specific background channel labels or local background yields in the same denominator, so no background subtraction is activated.

## Anti-Circularity Guard

No correction factor, efficiency, background normalization, archive fraction, luminosity, or acceptance factor is derived from Table 21 agreement or from local implied archive fractions. Those diagnostics remain external consistency checks only. The contract also does not quote final corrected cross sections or fit `M_Z`, `Gamma_Z`, or `sigma0_had`.

## Phase Transition Guards

| Guard | Value |
| --- | --- |
| source_preparation_only | true |
| phase4b_authorized | false |
| phase4c_authorized | false |
| human_gate_package_ready | false |
| unblinding_authorized | false |
| final_results_authorized | false |

This contract is source preparation only; it authorizes no Phase 4b, no Phase 4c, no human-gate/unblinding package, and no final results. Guard summary: source_preparation_only = true; phase4b_authorized = false; phase4c_authorized = false; human_gate_package_ready = false; unblinding_authorized = false; final_results_authorized = false.

## External Source Request

> Please provide the official ALEPH 1990-1995 Z-scan run-period mapping and local archive metadata needed to connect `RunNo`, file names, and energy metadata in the archived selected hadronic ROOT files to ALEPH Table 4 period labels and luminosity denominators. The needed package should include run-number ranges for each Table 4 row, the run-number namespace or conversion needed to compare DPHEP run context with local ROOT `RunNo` values, any file-provenance mapping, any prescale/skim/archive sampling fraction or MIT-format subsample semantics, treatment of `peak-no-sical` and `peak-pre-scan` rows whose luminosities are indicative from selected hadrons, and the ALEPH Ref. 41 covariance/source package or equivalent correction and covariance metadata. If EP-99-104 Table 9 hadronic efficiency/background corrections are intended to apply to the archived aftercut ROOT files, please provide the selection-equivalence or closure documentation establishing that denominator match, including source-specific background applicability for tau-pair, two-photon, Bhabha, muon, beam-gas, and cosmic backgrounds and the uncertainty/correlation model for the local compact archive.

## Final Result Guard

No hadronic correction/background component is active for final local corrected cross sections. Final cross sections and fitted `M_Z`, `Gamma_Z`, and `sigma0_had` remain blocked until local selection-equivalence, denominator completeness, background applicability, off-peak acceptance, and covariance sources are recovered and reviewed.

## Machine-Readable Output

- `phase4_inference/4a_expected/outputs/hadronic_correction_contract.json`

## Reproduction

```bash
pixi run py phase4_inference/src/p4a_hadronic_correction_contract.py
```
