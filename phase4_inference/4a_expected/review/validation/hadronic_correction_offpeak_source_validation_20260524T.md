# Hadronic Correction/Off-Peak Source Validation

Date: 2026-05-24 UTC

Scope:

- `phase4_inference/4a_expected/outputs/HADRONIC_CORRECTION_CONTRACT.md`
- `phase4_inference/4a_expected/outputs/hadronic_correction_contract.json`
- `phase4_inference/4a_expected/outputs/HADRONIC_OFFPEAK_ACCEPTANCE.md`
- `phase4_inference/4a_expected/outputs/hadronic_offpeak_acceptance.json`

This validation checks source/provenance claims only. It does not approve final cross sections, final fit inputs, or final lineshape results.

## Verdict

PASS for these preparation contracts.

No Category A or Category B blockers remain in the source/provenance handling of the targeted artifacts. EP-99-104 values are supported as published ALEPH correction/background/off-peak candidates, and the artifacts do not activate them for the local compact aftercut archive. Local denominator equivalence, off-peak schema-matched acceptance, and covariance/source packages remain explicitly blocked.

## Sources Checked

| Source | Link | Validation use |
| --- | --- | --- |
| ALEPH Collaboration, `Measurement of the Z Resonance Parameters at LEP`, CERN-EP-99-104 / EPJ C 14 (2000) 1-50 | https://cds.cern.ch/record/396345 and https://cds.cern.ch/record/396345/files/ep-99-104.pdf | Primary source for Table 4, hadronic trigger, Sections 6.2 and 8.1-8.3, Table 9, Table 21 context, Section 13 fit contract, and Ref. 41 pointer. |
| ALEPH Ref. 41 public pointer, ALEPH 99-086 / PHYSIC 99-033 | https://aleph.web.cern.ch/ALPUB/paper/paper99.html | Checked as unrecovered complementary covariance/source material; target returned HTTP 403 on 2026-05-24. |
| HEPData ALEPH search page | https://www.hepdata.net/search/?collaboration=ALEPH&observables=SIG&page=1&q=&sort_by=title&sort_order=&subject_areas=hep-ex | Negative evidence for a recovered machine-readable final ALEPH 1999 Zedometry covariance/period package. |
| Jacopo Fanini, `ALEPH DATA IN EDM4HEP`, DPHEP Workshop 2024 | https://indico.cern.ch/event/1432766/contributions/6096160/attachments/2939068/5162972/ALEPH2EDM4hep_DPHEP.pdf | Context only for preservation/MIT-format/CLAS 16 semantics; not used to prove local compact archive period mapping or correction applicability. |

## Findings

### Category A

None.

The targeted artifacts avoid unsupported activation of published corrections. They state that official trigger, charged-track, calorimeter, combined-selection, off-peak MC/acceptance, and fit-model quantities are candidates or context only. All final corrected cross sections and fitted `M_Z`, `Gamma_Z`, and `sigma0_had` remain blocked.

### Category B

None.

The local compact archive applicability limitations are consistently preserved:

- local generated-to-selected denominator equivalence is labelled `local_denominator_not_proven`;
- source-specific local background labels/yields are labelled `missing_background_channel_labels`;
- off-peak detector MC or schema-matched acceptance is labelled `missing_local_offpeak_mc` / `missing_schema_matched_acceptance_model`;
- covariance remains linked to unrecovered Ref. 41/equivalent source material.

### Category C

None required for PASS.

Future note-writing should keep the same distinction between "official ALEPH source context" and "activated local correction"; that distinction is correct and important.

## Numerical Provenance Checks

EP-99-104 public PDF text extraction supports the candidate numbers copied into `phase4_inference/src/aleph_ep_99_104_inputs.py`, `aleph_ep_99_104_inputs.json`, and `hadronic_correction_candidates_ep_99_104.json`:

| Quantity group | Validation result |
| --- | --- |
| Hadronic trigger | Supported by EP-99-104 trigger discussion: each relevant trigger is above 99.7%, combined efficiency exceeds 99.999%, uncertainty below 0.001%. |
| Charged-track selection | Supported by Section 8.1/Table 9: efficiency 97.48%, tau background 0.32%, two-photon background 78 +/- 12 pb and 0.26% of peak, Bhabha and muon backgrounds negligible, total systematic 0.087%. |
| Calorimeter selection | Supported by Section 8.2/Table 9: efficiency 99.07%, tau background 0.44%, two-photon background 48 +/- 9 pb and 0.16%, Bhabha background 23 +/- 8 pb and 0.08%, muon background negligible, total systematic 0.116%. |
| Combined hadronic selection | Supported by Section 8.3/Table 9 text: 96% overlap, 72% tau-background systematic correlation, 28% non-resonant-background correlation, 0.071% combined systematic, typical 68%/95% correlations. |
| Off-peak MC/acceptance context | Supported by Section 6.2 and Section 8.1/Fig. 5 context: DYMU/JETSET 7.3, about 1,000,000 peak events, about 300,000 off-peak events, HERWIG 5.8 and ARIADNE 4.08 alternatives of about 200,000 events each, and off-peak charged-track efficiency decrease below 0.1%. |
| Table 4 rows and special luminosity status | Supported by Table 4 text: local 1992-1995 energies/luminosities are transcribed, and `1994:peak-no-sical` plus `1995:peak-pre-scan` are indicative luminosity rows. |
| Fit/model contract | Supported by Section 13/13.1/13.1.1: ZFITTER 6.10, TOPAZ0 4.4 cross-check, input error matrix concept, energy-spread cross-section change 0.16%, and about 5 MeV `Gamma_Z` decrease. |

Local coverage numbers in `hadronic_offpeak_acceptance.json` trace to local metadata, not to a fitted result:

- Data energy metadata: 89.37799835205078 to 93.04399871826172 GeV, 301 rounded values, 3,050,610 `t` entries.
- MC energy metadata: 91.19999694824219 to 91.19999694824219 GeV, one rounded value, 771,597 `t` entries.
- Local Table 4 candidate rows: 12 of 27, with 4 local off-peak candidate rows.
- Local off-peak candidates remain `missing_local_offpeak_mc`: `1993:peak-2`, `1993:peak+2`, `1995:peak-2`, and `1995:peak+2`.

These values match `phase4_inference/input_recovery/outputs/local_recoverability.json` and `phase4_inference/input_recovery/outputs/run_period_local_metadata.json`.

## Overclaim Checks

No source overclaim was found in the targeted artifacts.

- EP-99-104 is used as the official ALEPH publication source for correction/background/off-peak candidates, not as proof that the local compact `recons_aftercut` archive has the same denominator.
- DPHEP/ALEPH-to-EDM4hep material is not used to claim a local ROOT `RunNo` namespace, official Table 4 row mapping, archive fraction, or local correction applicability.
- Table 21 agreement, implied archive fractions, and selected-rate ratios are explicitly diagnostic only and are not used to infer a correction, luminosity, acceptance model, or fit result.
- Ref. 41/equivalent covariance material remains unrecovered and blocked.

## PASS Basis

PASS is limited to preparation-contract source/provenance handling because:

1. Published EP-99-104 numbers are traceable to the local source transcription and public PDF checks.
2. Local metadata numbers are traceable to local recovery artifacts.
3. No unsupported numerical constant is promoted into an active final correction.
4. The required blockers remain labelled blocked: local denominator equivalence, off-peak schema-matched acceptance, background applicability, and covariance.

