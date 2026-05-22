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
