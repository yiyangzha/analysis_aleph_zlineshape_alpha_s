# Phase 4a Unblocking Request and Feasibility Status

Date: 2026-05-23 UTC

## Executive Status

Phase 4a remains a blocked-method expected-results artifact. No physics
results are produced here, and this artifact does not authorize Phase 4b data
validation or any 10% unblinding step.

The original scope is preserved:

- Extract Z lineshape parameters: `M_Z`, `Gamma_Z`, and `sigma0_had`.
- Extract `R_l`, `N_nu`, and `alpha_s(M_Z)`.
- Classify events into four channels: hadronic, e+e-, mu+mu-, and tau+tau-.
- Fit the scan lineshape if the required scan inputs and detector corrections
  are available.

The local archive and public-source recovery passes improved traceability but
did not fully recover any blocker. The local environment has no `/cvmfs`,
`/eos`, `/eos/experiment`, or `/eos/experiment/aleph` mount. The ALEPH Ref. 41
complementary covariance package remains unrecovered from public web searches
for ALEPH 99-086 / PHYSIC 99-033 and related identifiers.

## No-Proceed Criterion

Phase 4b data validation remains invalid until at least both of the following
conditions are satisfied:

1. Four-channel event-level inputs or citable per-period/per-energy counts
   exist for hadronic, e+e-, mu+mu-, and tau+tau- channels, with selection
   definitions, efficiencies, backgrounds, and covariances.
2. An active expected model exists for the original measurement scope, including
   non-circular luminosity/beam-energy inputs, detector acceptance corrections,
   and a reviewed statistical/covariance contract.

Hadronic-only diagnostics are not a valid redefinition of success for this
measurement.

## Decision Table

| Priority | Blocker | Status | Minimum unblocking evidence |
| --- | --- | --- | --- |
| P0 | Four-channel event or count input | STILL BLOCKED | Inclusive ALEPH Mini-DST/DST or EDM4hep files including leptonic channels, or citable per-period/per-energy counts for hadronic, e+e-, mu+mu-, and tau+tau- with selections, efficiencies, backgrounds, and covariance. |
| P1 | Compact PID/process mapping and channel validation | STILL BLOCKED | Authoritative ALPHA/CVMFS documentation or conversion metadata mapping local compact `pid` and `process` content to physics categories, plus purity/contamination validation. |
| P2 | ALEPH Ref. 41 covariance and exact period mapping | PARTIAL | ALEPH 99-086 / PHYSIC 99-033 complementary cross-section/asymmetry covariance package or equivalent published covariance, plus reviewed mapping from local files/RunNo ranges to ALEPH periods. |
| P3 | Off-peak detector correction model | STILL BLOCKED | Detector-level MC at scan energies, or citable acceptance-vs-energy corrections matched to the local schema with uncertainties and closure evidence. |
| P4 | R_l to alpha_s(M_Z) theory contract | PARTIAL | Complete cited EW/QCD correction and inversion package after a usable `R_l` input exists; current theory context is not usable without `R_l`. |

No blocker is RECOVERED for the reviewed local measurement.

## Detailed Blockers and Requests

### P0: Four-channel event or count input

Required external input:

- ALEPH inclusive Mini-DST/DST or EDM4hep files covering hadronic, e+e-, mu+mu-,
  and tau+tau- channels for the LEP1 scan periods; or
- Citable per-period/per-energy event counts for hadronic, e+e-, mu+mu-, and
  tau+tau-, with channel definitions, efficiencies, backgrounds, and covariance.

Why current evidence is insufficient:

- `phase4_inference/4a_expected/outputs/blocker_matrix.json` records the
  required input as missing for `R_l`, `N_nu`, and `alpha_s(M_Z)`.
- `phase4_inference/input_recovery/outputs/local_recoverability.json` reports
  3,050,610 data `t` entries, but `nChargedHadrons <= 2` totals 0 in data and
  no local filenames indicate e, mu, tau, Bhabha, or leptonic channel samples.
- `phase4_inference/input_recovery/outputs/source_recovery.json` classifies
  the source status as PARTIAL only: ALEPH Table 21 gives published cross
  sections, not the raw or corrected count/covariance input needed for this
  local measurement.
- The 2024 ALEPH-to-EDM4hep DPHEP source (`ALEPH2EDM4hep2024`) describes the
  MIT format as hadronic events with at least five charged particles, consistent
  with a hadronic subset rather than an inclusive four-channel sample.

Already tried:

- Local ROOT archive scan across `/sandbox/work/data` and `/sandbox/work/mc`:
  `phase4_inference/input_recovery/outputs/local_recoverability.md/json`.
- Public source recovery using CERN CDS, LEP EWWG, CERN/Indico DPHEP material,
  CERN Open Data searches, HEPData/public searches, and QCD references:
  `phase4_inference/input_recovery/outputs/source_recovery.md/json`.
- Prior Phase 2 and Phase 3 lepton-channel recovery checks documented in
  `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED.md`.

Minimum evidence to unblock:

- Accessible inclusive event files containing leptonic channels with enough
  reconstruction/PID information to define the four channels; or
- A citable count-level replacement: counts, efficiencies, backgrounds,
  selection definitions, and covariances by channel and scan period/energy.

Explicit access request:

- Provide ALEPH inclusive Mini-DST/DST or EDM4hep files including leptonic
  channels, preferably with the associated run/period metadata.
- If event-level data cannot be provided, provide per-period/channel
  counts, efficiencies, backgrounds, and covariance matrices sufficient for the
  original lineshape, `R_l`, `N_nu`, and `alpha_s(M_Z)` extraction.

### P1: Compact PID/process mapping and channel validation

Required external input:

- Authoritative ALPHA/CVMFS documentation, conversion metadata, or schema notes
  mapping compact local `pid` values and `process` labels to q qbar, e+e-,
  mu+mu-, and tau+tau- categories.
- Validation material for channel purity, migration, and contamination.

Why current evidence is insufficient:

- `phase4_inference/4a_expected/outputs/blocker_matrix.json` records missing
  validated q qbar/e/mu/tau labels or authoritative PID/lepton-ID mapping.
- `phase4_inference/input_recovery/outputs/local_recoverability.json` reports
  `process` top values as `-1` only and reconstructed data `pid` dominated by
  placeholder/compact value `999`.
- Source recovery found official ALEPH PID descriptions and ALPHA conversion
  context, but not a compact local ROOT mapping or event-level process label
  contract.

Already tried:

- Archive-side auxiliary document search under `/sandbox/work`, excluding
  generated JFC analysis artifacts.
- Public searches for ALEPH open-data PID, reconstructed aftercut schema,
  process labels, and ALPHA conversion context.
- Review of recovered `ALEPH2EDM4hep2024` DPHEP material.

Minimum evidence to unblock:

- A citable or authoritative mapping document connecting the local compact
  schema to physics categories; and
- A validation path showing channel purity/contamination suitable for migration
  or efficiency corrections.

Explicit access request:

- Provide ALPHA/CVMFS documentation and compact PID/process mapping for the
  local ROOT schema, including any CLAS selection, lepton-ID, and conversion
  metadata needed to validate q qbar/e/mu/tau channel assignments.

### P2: ALEPH Ref. 41 covariance and exact period mapping

Required external input:

- ALEPH Ref. 41 complementary information package: ALEPH 99-086,
  PHYSIC 99-033, "Complementary information on the paper Measurement of the Z
  Resonance Parameters at LEP".
- Full cross-section/asymmetry systematic errors and correlation matrices, or
  an equivalent published covariance package.
- Exact mapping from local files or RunNo ranges to ALEPH scan periods,
  including treatment of periods whose luminosities are labelled indicative.

Why current evidence is insufficient:

- `phase4_inference/4a_expected/outputs/aleph_ep_99_104_inputs.json` recovered
  ALEPH CERN-EP-99-104 Tables 2, 4, 5-7, and local-year Table 21 rows.
- `phase4_inference/4a_expected/outputs/aleph_ep_99_104_mapping.json` maps
  local `Energy` metadata to ALEPH Table 4 rows, but the local files are merged
  and lack the exact period labels needed for a reviewed likelihood.
- The full covariance material is explicitly pointed to by ALEPH Ref. 41 and
  remains unrecovered.

Already tried:

- PDF transcription of ALEPH CERN-EP-99-104 tables into machine-readable local
  artifacts.
- URL and public search attempts for the Ref. 41 printed location and
  identifiers; failures are summarized in `retrieval_log.md` and
  `source_recovery.md/json`.
- Fresh orchestrator web search for ALEPH 99-086 / PHYSIC 99-033 and
  complementary information; no covariance package was recovered.

Minimum evidence to unblock:

- The Ref. 41 covariance package or equivalent published cross-section and
  asymmetry covariance material; and
- A reviewed period/run mapping that can be used without deriving luminosity
  from local event counts.

Explicit access request:

- Provide the ALEPH Ref. 41 complementary cross-section/asymmetry covariance
  package for ALEPH 99-086 / PHYSIC 99-033, or an equivalent official archive
  copy.
- Provide mapping documentation from local ROOT files/RunNo values to ALEPH
  data-taking periods and luminosity rows.
- Provide the run-number namespace or conversion needed to compare any DPHEP
  run context with local ROOT `RunNo` values, or a file-provenance mapping that
  proves whether the two use the same convention.

### P3: Off-peak detector correction model

Required external input:

- Detector-level MC at the scan energies for all relevant channels; or
- Citable acceptance-vs-energy corrections matched to the local schema, with
  uncertainties and closure/validation evidence.

Why current evidence is insufficient:

- `phase4_inference/input_recovery/outputs/local_recoverability.json` reports
  data `Energy` metadata spanning 89.37799835205078 to 93.04399871826172 GeV
  with 301 rounded values, while reconstructed MC `Energy` is fixed at
  91.19999694824219 GeV with one rounded value.
- Source recovery confirms ALEPH used peak and off-peak full detector
  simulation, but no off-peak detector-level MC is accessible in the local
  environment and no correction matched to the local compact schema was
  recovered.

Already tried:

- Local ROOT inventory across `/sandbox/work/data` and `/sandbox/work/mc`.
- Auxiliary local document search for generator, energy, period, and schema
  metadata.
- Public-source recovery of ALEPH detector simulation and energy-dependence
  context.

Minimum evidence to unblock:

- Accessible detector-level off-peak MC matching the local analysis schema; or
- A published correction table/model that maps acceptance and efficiency versus
  energy for this schema and selection, including uncertainties and closure.

Explicit access request:

- Provide off-peak detector-level MC for the ALEPH LEP1 scan, or provide
  citable acceptance-vs-energy corrections matched to the local schema and
  channel selection.

### P4: R_l to alpha_s(M_Z) theory contract

Required external input:

- Complete cited formulae and coefficients for the `R_l -> alpha_s(M_Z)`
  extraction, including EW normalization, quark-mass corrections, singlet
  terms, mixed EW-QCD effects, uncertainties, and independent numerical
  inversion checks.

Why current evidence is insufficient:

- `phase4_inference/input_recovery/outputs/source_recovery.json` records
  Baikov-Chetyrkin-Kuehn-Rittinger 2012, LEP EWWG, and PDG QCD context as
  PARTIAL theory sources.
- The theory contract is not usable until a valid `R_l` input exists from
  recovered four-channel event/count inputs.

Already tried:

- Phase 1 and input-recovery source checks for LEP EWWG, Baikov et al. 2012,
  and PDG QCD context.
- Phase 4a blocked-method review preserved the requirement that no event-shape
  `alpha_s` substitute be introduced.

Minimum evidence to unblock:

- A valid `R_l` input for this analysis; and
- A reviewed, citable theory/inversion contract with numerical validation.

Explicit access request:

- Provide or confirm the exact ALEPH/LEP convention used for `R_l` to
  `alpha_s(M_Z)` extraction once the `R_l` input is available, including the
  correction terms and uncertainty prescription.

## Source and Artifact Provenance

Local artifacts used:

- `prompt.md`
- `AGENTS.md`
- `agents/executor.md`
- `methodology/12-downscoping.md`
- `phase4_inference/4a_expected/outputs/blocker_matrix.json`
- `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED.md`
- `phase4_inference/4a_expected/review/arbiter/phase4a_arbiter_rereview_20260523T.md`
- `phase4_inference/input_recovery/outputs/source_recovery.md`
- `phase4_inference/input_recovery/outputs/source_recovery.json`
- `phase4_inference/input_recovery/outputs/local_recoverability.md`
- `phase4_inference/input_recovery/outputs/local_recoverability.json`
- `experiment_log.md`
- `retrieval_log.md`

Recovered source identifiers already documented:

- `ALEPHZedometry1999`: ALEPH Collaboration, CERN-EP-99-104, EPJ C 14 (2000)
  1-50, DOI `10.1007/s100520000319`, CDS
  `https://cds.cern.ch/record/396345`.
- `ALEPHComplementary1999`: ALEPH 99-086 / PHYSIC 99-033, not recovered.
- `LEPEWWG2006`: Precision Electroweak Measurements on the Z Resonance,
  arXiv `hep-ex/0509008`.
- `BaikovChetyrkinKuehnRittinger2012`: Complete QCD Corrections to Hadronic
  Z-Decays in Order alpha_s^4, DOI `10.1103/PhysRevLett.108.222003`, arXiv
  `1201.5804`.
- `PDGQCD2025`: PDG Quantum Chromodynamics review.
- `ALEPH2EDM4hep2024`: Jacopo Fanini, ALEPH DATA IN EDM4HEP, DPHEP Workshop
  2024-10-02.
- `CERNOpenDataAbout`: CERN Open Data Portal documentation.

## Feasibility Conclusion

The current best status is formal pause pending external input recovery. The
stronger method has been attempted through local archive scans and public
source recovery. The missing inputs are genuinely unavailable in this
environment, not merely inconvenient. Under `methodology/12-downscoping.md`,
the correct action is to document the constraint, preserve the original scope,
and request the minimum external evidence needed to resume.

No blocker became RECOVERED in this pass.
