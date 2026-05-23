# External Source Recovery

## Summary

This pass recovered additional citable source context, but it does not unblock
Phase 4a for a local measurement. No LEP corpus/RAG interface was exposed in
this environment, so the fallback was authoritative public sources: CERN CDS,
arXiv/LEP EWWG, PDG, CERN/Indico preservation material, CERN Open Data
documentation, and HEPData/public search results. No physics result was
produced and Phase 4b was not advanced.

The most useful new recovery item is the 2024 ALEPH-to-EDM4hep DPHEP material.
It documents the ALEPH Mini-DST/DST preservation path, the ALPHA conversion
workflow, and the "MIT format" as hadronic events with at least five charged
particles. That supports the existing Phase 2/3 conclusion that the local
ROOT files are a hadronic subset, not an inclusive four-channel sample.

## Corpus Interface Status

No `search_lep_corpus`, `get_paper`, `compare_measurements`, MCP, RAG, or
equivalent local LEP corpus interface was exposed to this session. I checked
local filesystem names under `/sandbox` and relevant environment variables.
This repeats the limitation already recorded in `retrieval_log.md`.

## Recovered Source Evidence

### ALEPH final Z-resonance paper

Primary source: ALEPH Collaboration, "Measurement of the Z Resonance Parameters
at LEP", CERN-EP-99-104, Eur. Phys. J. C 14 (2000) 1-50,
DOI `10.1007/s100520000319`, CERN CDS record
`https://cds.cern.ch/record/396345`, PDF
`https://cds.cern.ch/record/396345/files/ep-99-104.pdf`.

Recovered or confirmed:

- The official record quotes the ALEPH validation values for $M_Z$,
  $\Gamma_Z$, $\sigma^0_{had}$, $R_l$, $N_\nu$, and $\alpha_s(M_Z)$.
- Table 2 gives centre-of-mass-energy covariance content for 1993-1995 scan
  points.
- Table 4 gives luminosity-weighted energies and integrated luminosities by
  ALEPH period. It also flags the 1994 `peak-no-sical` and 1995
  `peak-pre-scan` luminosities as indicative values estimated from selected
  hadronic events.
- Tables 5-7 give luminosity systematic uncertainties and correlations.
- Table 21 gives hadronic and leptonic cross sections by energy point, with
  statistical and experimental systematic uncertainties.
- The paper states that the full set of cross-section and lepton
  forward-backward asymmetry measurements, including systematic errors and
  correlation matrices, is available in Ref. 41. That complementary material
  remains unrecovered.

### ALEPH complementary covariance material

Target: ALEPH Collaboration, "Complementary information on the paper
Measurement of the Z Resonance Parameters at LEP", ALEPH 99-086,
PHYSIC 99-033, printed URL
`http://alephwww.cern.ch/ALPUB/paper/paper 99.html`.

Status: not recovered. Prior attempts recorded DNS failure, TLS mismatch, and
HTTP 403 outcomes. This pass found no public indexed copy. This remains the
largest source gap for full cross-section/asymmetry covariance.

### LEP EWWG pseudo-observable contract

Source: LEP/SLD Electroweak Working Groups, "Precision Electroweak
Measurements on the Z Resonance", arXiv `hep-ex/0509008`,
`https://arxiv.org/pdf/hep-ex/0509008`.

Recovered or confirmed:

- Definitions of $\sigma^0_{ff}$, $\sigma^0_{had}$, and $R^0_l$ in terms of
  partial widths.
- Invisible-width relation through $R^0_{inv}=\Gamma_{inv}/\Gamma_{ll}$ and
  $N_\nu$.
- Combined LEP/SLD validation values and covariance context.

This source is a usable pseudo-observable definition and validation source,
but it does not supply ALEPH local-event schema mapping or the unrecovered
ALEPH Ref. 41 covariance package.

### ALEPH data preservation and local schema context

Source: Jacopo Fanini, "ALEPH DATA IN EDM4HEP", DPHEP Workshop,
2024-10-02,
`https://indico.cern.ch/event/1432766/contributions/6096160/attachments/2939068/5162972/ALEPH2EDM4hep_DPHEP.pdf`.

Recovered or confirmed:

- LEP1 ALEPH Mini-DST is described as high-level analysis results, scaled,
  integerized, and compressed.
- Mini-DST event records include tracks, vertices, calorimetric objects,
  energy flow and jets, photon/electron/muon identification, HV detector
  status, and trigger.
- Mini-DST and DST are described as available on EOS at
  `/eos/experiment/aleph`; the historical computing environment is available
  at `/cvmfs/aleph.cern.ch`.
- The conversion path uses ALPHA, an exchange text file, and EDM4hep/ROOT.
- The "MIT format" is described as hadronic events with at least five charged
  particles and high-level reconstructed-particle information.

This is strong evidence that the local files are not an inclusive lepton
sample, but it does not map the compact local ROOT `pid` integer values or
recover event-level `process` labels.

### Off-peak detector modelling

The ALEPH paper states that MC samples were generated at peak and off-peak
energies and processed through the full detector simulation and event
reconstruction chain. It also describes channel-specific acceptance and
energy-dependence checks. However, no off-peak detector-level MC files are
available in `/sandbox/work/mc`, and no citable correction was recovered that
is matched to the local compact `aftercut` schema and selection. Therefore
this is partial source context, not an active correction model.

### $R_l \to \alpha_s(M_Z)$ theory

Source: Baikov, Chetyrkin, Kuehn, and Rittinger, "Complete QCD Corrections to
Hadronic Z-Decays in Order alpha_s^4", Phys. Rev. Lett. 108, 222003 (2012),
DOI `10.1103/PhysRevLett.108.222003`, arXiv `1201.5804`.

Recovered or confirmed:

- The paper supplies the complete $O(\alpha_s^4)$ QCD correction source for
  hadronic Z decays, including non-singlet and singlet terms.
- The source is only conditionally usable here. It cannot be activated until
  an $R_l$ input exists and the electroweak normalization, mass terms, singlet
  terms, mixed EW-QCD corrections, uncertainties, and independent numerical
  inversion validation are specified.

PDG QCD 2025 remains a context/check source:
`https://pdg.lbl.gov/2025/reviews/rpp2025-rev-qcd.pdf`.

## Blocker Classification

| Blocker | Status | Evidence | Missing |
| --- | --- | --- | --- |
| Inclusive/leptonic samples or per-channel counts | PARTIAL | ALEPH Table 21 gives cross sections by energy point; ALEPH Ref. 41 is the stated source for full systematic/correlation material; DPHEP material describes the MIT format as hadronic events with at least five charged particles. | Raw/corrected per-energy/per-period counts, efficiencies, backgrounds, selection definitions, and covariance, or accessible inclusive/leptonic event records. |
| Valid q qbar/e/mu/tau labels or PID mapping | PARTIAL | ALEPH paper documents official PID algorithms and lepton selections; DPHEP material documents Mini-DST PID content and ALPHA conversion. | Compact local ROOT `pid` mapping, event-level process labels, and local purity validation. |
| Independent luminosity and beam-energy table | PARTIAL | ALEPH Tables 2, 4, 5-7 are published and already transcribed locally. | Full Ref. 41 covariance, exact RunNo/local-file to ALEPH-period mapping, and treatment of indicative luminosity rows. |
| Off-peak detector MC or acceptance-vs-energy correction | PARTIAL | ALEPH paper documents full-simulation peak/off-peak MC and energy-dependence checks; DPHEP material documents preserved EOS/CVMFS path. | Accessible off-peak detector MC or a correction matched to the local compact schema with closure evidence. |
| Exact $R_l \to \alpha_s(M_Z)$ contract | PARTIAL, not usable now | Baikov et al. 2012 supplies the N4LO QCD source; LEP EWWG supplies the pseudo-observable definition. | A usable $R_l$ input and complete EW/QCD correction/inversion contract. |

## Final Status

- Inclusive/leptonic event samples or published per-channel counts:
  **PARTIAL**.
- Validated q qbar/e/mu/tau labels or authoritative PID/lepton-ID mapping:
  **PARTIAL**.
- Independent luminosity and beam-energy table with uncertainties/correlations:
  **PARTIAL**.
- Off-peak detector-level MC or validated acceptance-versus-energy correction:
  **PARTIAL**.
- Exact $R_l \to \alpha_s(M_Z)$ theory contract:
  **PARTIAL**, but **not usable until $R_l$ is available**.

Overall: **PARTIAL**. The recovered sources improve traceability and explain
the local-data limitations, but no blocker is fully recovered for a reviewed
local measurement. Phase 4b must not advance.
