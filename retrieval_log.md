# Retrieval Log

## 2026-05-22 16:34 UTC — Phase 1 retrieval setup

- Requested RAG tools `search_lep_corpus`, `get_paper`, and `compare_measurements` are not exposed to this executor session.
- Fallback plan: use web retrieval and cite public sources for ALEPH/LEP Z lineshape, invisible width, `R_l`, `N_nu`, and QCD corrections for `alpha_s(M_Z)`.
- All numeric constants in `phase1_strategy/outputs/STRATEGY.md` must come from cited sources or be explicitly flagged as unresolved.

## 2026-05-22 16:52 UTC — Web retrieval used for Phase 1

- Query: "ALEPH precise electroweak measurements on the Z resonance lineshape invisible width R_l alpha_s".
  Source used: ALEPH, "Precise determination of the Z resonance parameters at LEP: Zedometry", CERN-EP-99-104, PDF at https://cds.cern.ch/record/396345/files/ep-99-104.pdf.
- Query: "LEP Electroweak Working Group Precision electroweak measurements on the Z resonance 2006 M_Z Gamma_Z sigma_had^0 R_l N_nu".
  Source used: LEP/SLD Electroweak Working Group, "Precision electroweak measurements on the Z resonance", arXiv:hep-ex/0509008, https://arxiv.org/pdf/hep-ex/0509008.
- Query: "OPAL Precise Determination of the Z Resonance Parameters at LEP Zedometry systematics lineshape selection".
  Source used: OPAL, "Precise Determination of the Z Resonance Parameters at LEP: Zedometry", arXiv:hep-ex/0012018, https://arxiv.org/abs/hep-ex/0012018.
- Query: "L3 measurements cross sections leptonic forward-backward asymmetries at Z pole final 1990 1995".
  Source used: L3, "Measurements of cross sections and forward-backward asymmetries at the Z resonance and determination of electroweak parameters", arXiv:hep-ex/0002046, https://arxiv.org/abs/hep-ex/0002046.
- Query: "PDG Z boson mass width number of neutrino species R_l".
  Source used: PDG live Z-boson listing, https://pdgprod.lbl.gov/pdgprod/pdgLive/Particle.action?init=0&node=S044.
- Query: "QCD corrections hadronic Z width alpha_s R_l N4LO Baikov Chetyrkin Kuehn".
  Sources used: Baikov, Chetyrkin, Kuehn, "Adler Function, Bjorken Sum Rule, and the Crewther Relation to Order alpha_s^4 in a General Gauge Theory", Phys. Rev. Lett. 104, 132004, arXiv:1001.3606; Baikov, Chetyrkin, Kuehn, Rittinger, "Complete O(alpha_s^4) QCD Corrections to Hadronic Z-Decays", arXiv:1201.5804.

## 2026-05-22 18:05 UTC — Phase 1 fixer source checks

- LEP RAG tools remain unavailable in this fixer session; web retrieval fallback was used.
- Rechecked ALEPH final Zedometry PDF at https://cds.cern.ch/record/396345/files/ep-99-104.pdf for same-experiment validation targets including $M_Z$, $\Gamma_Z$, $\sigma^0_\mathrm{had}$, $R_\ell$, $N_\nu$, and the ALEPH $R_\ell$-based alpha_s result.
- Rechecked LEP/SLD EWWG final combination at https://arxiv.org/pdf/hep-ex/0509008 for combined values of $M_Z$, $\Gamma_Z$, $\sigma^0_\mathrm{had}$, $R_\ell$, $N_\nu$, and $(\Gamma_{\nu\nu}/\Gamma_{\ell\ell})_\mathrm{SM}$.
- Rechecked PDG QCD 2025 review at https://pdg.lbl.gov/2025/reviews/rpp2025-rev-qcd.pdf for the electroweak-fit alpha_s value and the PDG world average.
- Added generator/model comparison references for PYTHIA Monash tune (https://arxiv.org/abs/1404.5630) and HERWIG 7 (https://arxiv.org/abs/1512.01178).
- Rechecked N4LO QCD source references https://arxiv.org/abs/1001.3606 and https://arxiv.org/abs/1201.5804 for the Phase 4 formula contract. Exact coefficients are intentionally left as Phase 4a retrieval inputs; no coefficient values were typed from memory.

## 2026-05-22 21:18 UTC — Phase 3 public-source recovery audit

- RAG tools remain unavailable in this fixer session. Public web searches were rerun for the Phase 3 recovery-status audit.
- Query: "HEPData ALEPH Precise determination Z resonance parameters LEP Zedometry luminosity table".
  Results checked: HEPData/Manchester mirror result for OPAL final Zedometry, https://research.manchester.ac.uk/en/datasets/precise-determination-of-the-z-resonance-parameters-at-lep-zedome/; LEP EWWG public records; CERN CDS records. Outcome: this did not recover an ALEPH final 1990-1995 per-energy/period luminosity and beam-energy table matching the local ALEPH files.
- Query: "site:hepdata.net ALEPH Z resonance parameters 1999 HEPData".
  Result checked: HEPData ALEPH search page, https://www.hepdata.net/search/?collaboration=ALEPH&observables=SIG&page=1&q=&sort_by=title&sort_order=&subject_areas=hep-ex. Outcome: returned older ALEPH Z-resonance HEPData records such as Z.Phys.C 53 (1992), not a machine-readable final ALEPH 1999 Zedometry per-period luminosity/beam-energy table for this archive.
- Query: "ALEPH open data LEP1 recons aftercut pid mapping particle ID" and "CERN ALEPH open data LEP1 recons aftercut pid mapping".
  Results checked: CERN ALEPH detector overview, https://home.cern/science/experiments/aleph/; CERN Open Data portal searches for ALEPH PID/reconstructed aftercut terms; CERN public note "Digital archaeology: new LEP data now available to all", https://home.cern/news/news/computing/digital-archaeology-new-lep-data-available-all. Outcome: public pages describe detector capabilities and open-data context but did not recover an authoritative mapping for the compact archive `pid` values in the local ROOT files.
- Query: "site:opendata.cern.ch ALEPH pid mapping recons aftercut", "site:opendata.cern.ch ALEPH LEP1 recons aftercut pid", and "site:opendata.cern.ch ALEPH particle ID pid".
  Outcome: no ALEPH-specific CERN Open Data result documenting the local compact `pid` schema was found; returned generic CERN Open Data pages and non-ALEPH documentation.
- Phase 3 recovery conclusion after this audit: the ALEPH final paper remains available as a cited reference, but the required machine-readable luminosity/beam-energy table and authoritative compact-`pid` mapping remain unrecovered.

## 2026-05-22 UTC — Phase 4a ALEPH luminosity/beam-energy PDF recovery

- Reopened the ALEPH final Z-resonance paper at https://cds.cern.ch/record/396345/files/ep-99-104.pdf and extracted table text with `pixi exec --spec poppler pdftotext -layout`.
- Transcribed Table 4 (PDF page 19) luminosity-weighted centre-of-mass energies and integrated luminosities for 1990-1995 into `phase4_inference/4a_expected/outputs/aleph_ep_99_104_inputs.json`.
- Transcribed Table 2 (PDF page 17) scan-point centre-of-mass-energy covariance content, preserving the printed superscript-square convention without applying covariance algebra.
- Transcribed Tables 5-7 (PDF pages 25-27) luminosity systematic uncertainties, correlated systematic uncertainties, and luminosity-error correlation coefficients.
- Transcribed Table 21 rows for the local 1992-1995 years (PDF page 75) for source context only. These cross sections are not used to fit a lineshape or derive luminosity from local event counts.
- Pursued the paper's Ref. 41 complementary information pointer from the reference list (PDF page 95): `http://alephwww.cern.ch/ALPUB/paper/paper 99.html`, URL-encoded variants, and HTTPS variants. Outcomes were redirects to `aleph.web.cern.ch` followed by DNS failure, TLS host-name mismatch, or HTTP 403. The complementary covariance material remains unrecovered.
- Phase 4a recovery conclusion: the luminosity/beam-energy source is now `published_pdf_inputs_transcribed_mapping_partial`, not `not recovered`; exact local period mapping, full covariance recovery, lepton-channel inputs, and off-peak detector modelling remain blockers.

## 2026-05-23 UTC — Phase 4a bibliography metadata repair

- Checked public metadata records for the ALEPH final Z-resonance paper after the Phase 4a BibTeX validation finding. CDS/INSPIRE-style records identify the official title as "Measurement of the Z Resonance Parameters at LEP", European Physical Journal C 14, pages 1-50, issued 2000, DOI `10.1007/s100520000319`.
- Used the arbiter-provided verified OPAL metadata: DOI `10.1007/s100520100627`, European Physical Journal C 19, pages 587-651, issued 2001.
- Used the arbiter-provided verified L3 metadata: DOI `10.1007/s100520050001`, European Physical Journal C 16, pages 1-40, issued 2000.

## 2026-05-23 UTC — Phase 4a external source recovery pass

- LEP RAG/corpus tools remain unavailable in this executor session; no local
  MCP/RAG/corpus interface was found under `/sandbox` or in environment
  variables. Public authoritative sources were used as fallback.
- Rechecked ALEPH CERN-EP-99-104 / EPJ C 14 (2000) 1-50 at
  https://cds.cern.ch/record/396345 and
  https://cds.cern.ch/record/396345/files/ep-99-104.pdf. Confirmed Table 2
  energy covariance, Table 4 luminosity/energy periods, Tables 5-7 luminosity
  systematic/correlation inputs, Table 21 cross sections, and the statement
  that the full measurements with systematic errors and correlation matrices
  are in Ref. 41.
- Searched for ALEPH Ref. 41, "Complementary information on the paper
  Measurement of the Z Resonance Parameters at LEP", ALEPH 99-086,
  PHYSIC 99-033. No public indexed copy was recovered; previous URL failures
  remain the current evidence.
- Rechecked LEP EWWG pseudo-observable definitions and invisible-width
  relations in https://arxiv.org/pdf/hep-ex/0509008.
- Recovered useful ALEPH data-preservation/schema context from Jacopo Fanini,
  "ALEPH DATA IN EDM4HEP", DPHEP Workshop 2024,
  https://indico.cern.ch/event/1432766/contributions/6096160/attachments/2939068/5162972/ALEPH2EDM4hep_DPHEP.pdf:
  Mini-DST/DST are described as available on EOS, Mini-DST event records
  include high-level objects and photon/electron/muon identification, and the
  "MIT format" is described as hadronic events with at least five charged
  particles.
- Rechecked N4LO QCD source status using Baikov, Chetyrkin, Kuehn, and
  Rittinger, https://arxiv.org/abs/1201.5804, and PDG QCD 2025
  https://pdg.lbl.gov/2025/reviews/rpp2025-rev-qcd.pdf. Classified the theory
  source as partial and not yet usable because `R_l` remains unavailable.

## 2026-05-23 UTC — Phase 4a unblocking request source status

- Compiled the formal unblocking request from existing local/source recovery
  artifacts; no new physics result was produced and Phase 4b was not advanced.
- Recorded the fresh access limitation that `/cvmfs`, `/eos`,
  `/eos/experiment`, and `/eos/experiment/aleph` are absent in this
  environment.
- Recorded that the current source state remains unchanged after the fresh
  orchestrator web search: ALEPH 99-086 / PHYSIC 99-033 / Ref. 41
  complementary cross-section/asymmetry covariance material remains
  unrecovered beyond public references already documented.
- Explicit external requests are now centralized in
  `phase4_inference/input_recovery/outputs/UNBLOCKING_REQUEST.md`: inclusive
  ALEPH Mini-DST/DST or EDM4hep including leptonic channels, ALPHA/CVMFS
  compact PID/process mapping, ALEPH Ref. 41 covariance package, off-peak
  detector-level MC or matched acceptance-vs-energy corrections, and
  per-period/channel counts/efficiencies/backgrounds/covariances if
  event-level data cannot be provided.

## 2026-05-24 UTC - Phase 4a hadronic correction candidates from ALEPH EP-99-104

- Re-extracted https://cds.cern.ch/record/396345/files/ep-99-104.pdf using
  `pixi exec --spec poppler pdftotext -layout`.
- Recovered citable hadronic trigger, selection, background, systematic,
  off-peak acceptance, and fit-contract candidates from the ALEPH final Z
  paper:
  - trigger discussion, paper page 9;
  - Section 6.2, paper pages 12-13;
  - Sections 8.1-8.3 and Table 9, paper pages 23-29;
  - Section 12/Table 21, paper pages 69-70;
  - Section 13/13.1, paper pages 71-74.
- Wrote focused recovery artifacts to
  `phase4_inference/input_recovery/outputs/hadronic_correction_candidates_ep_99_104.{json,md}`.
- Classification: published candidates only. They do not remove local
  compact-aftercut applicability, full generated-to-selected efficiency,
  off-peak local correction, or full covariance/model blockers.

## 2026-05-24 UTC - Run-period public source recovery for hadronic lineshape

- LEP RAG/corpus tools remain unavailable in this executor session, so public
  authoritative sources were used as fallback.
- Rechecked ALEPH CERN-EP-99-104 on CERN CDS:
  https://cds.cern.ch/record/396345 and
  https://cds.cern.ch/record/396345/files/ep-99-104.pdf. Confirmed that the
  source provides official Table 4 periods/luminosities, Table 9 hadronic
  correction candidates, Table 21 reference cross sections, and the Ref. 41
  pointer, but not a local ROOT archive period/sampling map.
- Rechecked Ref. 41 URL variants for ALEPH 99-086 / PHYSIC 99-033:
  `http://alephwww.cern.ch/ALPUB/paper/paper%2099.html`,
  `http://alephwww.cern.ch/ALPUB/paper/paper99.html`,
  `https://aleph.web.cern.ch/ALPUB/paper/paper%2099.html`, and
  `https://aleph.web.cern.ch/ALPUB/paper/paper99.html`. On 2026-05-24 the
  old URLs redirect to `aleph.web.cern.ch` and the target returns HTTP 403.
- Searched public web for ALEPH 99-086 / PHYSIC 99-033, complementary
  information, HEPData ALEPH final Zedometry covariance, ALEPH run-number
  ranges, Mini-DST/MIT-format sampling, and CLAS 16 terms. No public final
  Ref. 41 covariance package or full 1990-1995 run-period map was recovered.
- Recovered partial run-range context from Jacopo Fanini, "ALEPH DATA IN
  EDM4HEP", DPHEP Workshop 2024:
  https://indico.cern.ch/event/1432766/contributions/6096160/attachments/2939068/5162972/ALEPH2EDM4hep_DPHEP.pdf.
  The slides give 1995 low/peak/high run ranges and CLAS 16 hadronic-cut
  context, but do not define local archive sampling fractions or full ALEPH
  Table 4 mapping.

## 2026-05-24 UTC - Hadronic ISR model contract source check

- Re-opened the public CERN CDS record for ALEPH CERN-EP-99-104:
  https://cds.cern.ch/record/396345 and
  https://cds.cern.ch/record/396345/files/ep-99-104.pdf.
- Purpose: confirm the public source target for the Section 13 hadronic
  lineshape model contract already transcribed in
  `phase4_inference/src/aleph_ep_99_104_inputs.py` and
  `phase4_inference/4a_expected/outputs/aleph_ep_99_104_inputs.json`.
- No new numerical constants were taken from memory. No final lineshape,
  `R_l`, `N_nu`, or `alpha_s` values were recorded for this task.

## 2026-05-24 UTC - Hadronic off-peak acceptance coverage contract

- Rechecked the public CERN CDS record for ALEPH CERN-EP-99-104:
  https://cds.cern.ch/record/396345 and
  https://cds.cern.ch/record/396345/files/ep-99-104.pdf.
- Used the already-transcribed EP-99-104 source claims in
  `phase4_inference/src/aleph_ep_99_104_inputs.py` for official-analysis
  off-peak context: Section 6.2 MC generation/simulation scope and Section
  8.1/Fig. 5 energy-dependent charged-track efficiency context.
- Performed focused public searches for ALEPH Ref. 41 / ALEPH 99-086 /
  PHYSIC 99-033 complementary information, HEPData ALEPH Z-resonance records,
  and public ALEPH/open-data documentation for `recons_aftercut` off-peak
  detector MC or schema-matched acceptance-vs-energy corrections. No public
  source was recovered that connects off-peak detector-level MC or an
  acceptance-vs-energy correction to the local compact aftercut ROOT schema
  with uncertainties and covariance.
- Classification remains source context only:
  `published_offpeak_context_candidate`, `missing_local_offpeak_mc`,
  `missing_schema_matched_acceptance_model`, and
  `blocked_for_final_cross_sections`.

## 2026-05-25 UTC - N4LO R_l alpha-s coefficient check

- Rechecked the already-cited Baikov, Chetyrkin, Kuehn, and Rittinger
  N4LO source, arXiv:1201.5804, using `curl` plus
  `pixi exec --spec poppler pdftotext`.
- Extracted the published massless non-singlet coefficient line
  `r_NS = 1 + a_s + 1.4092 a_s^2 - 12.7671 a_s^3 - 79.9806 a_s^4`.
- The Codex nominal published-input-derived `R_l` alpha-s result now uses
  these N4LO coefficients. The ref.pdf effective coefficient formula is kept
  separately as a method cross-check because it uses a different
  electroweak-factorisation convention.
