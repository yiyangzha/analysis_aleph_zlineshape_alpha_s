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
