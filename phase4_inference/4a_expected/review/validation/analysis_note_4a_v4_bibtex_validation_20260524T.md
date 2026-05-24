# Phase 4a v4 BibTeX Validation

Role: BibTeX validator  
Artifact set: `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v4.md`, `phase4_inference/4a_expected/outputs/references.bib`, and compile log `ANALYSIS_NOTE_4a_v4.log`  
Recommendation: **PASS for citation integrity only**

## Scope and Process Notes

This validation checks citation and bibliography integrity only. It does not approve the final physics results, method choices, systematic model, or numerical conclusions.

Repository instructions request `model: "opus"` for analysis subagents. This spawn interface exposes no opus override, so this validation was performed with the available inherited model. The same limitation is recorded in the session log.

The local `rg` command is unavailable in this container. Citation extraction and BibTeX checks used Pixi-backed Python plus standard shell tools. External metadata checks used public DOI/Crossref, arXiv, CERN CDS/PDF, PDG, and GitLab raw sources. A sampled INSPIRE DOI lookup for the ALEPH Z-resonance paper matched the DOI record; no BibTeX entry has an INSPIRE URL field that requires URL-specific INSPIRE validation.

## Inputs Checked

- `/sandbox/work/jfc/src/agents/bibtex_validator.md`
- `/sandbox/work/jfc/src/methodology/analysis-note.md`
- `/sandbox/work/jfc/src/methodology/appendix-plotting.md`
- `phase4_inference/4a_expected/outputs/references.bib`
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v4.md`
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v4.log`
- `phase1_strategy/outputs/STRATEGY.md`

## Local Consistency Checks

| Check | Result |
|---|---|
| BibTeX entries parsed | 12 |
| Duplicate keys | None |
| Real citation keys used in AN v4 | 7 unique keys |
| Cited key missing from `references.bib` | None |
| Orphaned bibliography entries | 5 warning-only entries: `BaikovChetyrkinKuehn2010`, `BaikovChetyrkinKuehnRittinger2012`, `L3ZPole2000`, `OPALZedometry2000`, `PDGQCD2025` |
| Invalid BibTeX entry types | None |
| Entries missing author/title/year | None |
| Entries missing all locator fields from journal/booktitle/eprint/doi/url | None |
| Title fields containing `$...$`, LaTeX commands, or obvious citeproc-breaking math | None |
| AN compile log citation/undefined-reference warnings | None found by citation/undefined-reference grep |

The real citation keys in AN v4 are `ALEPHQCD2004`, `ALEPHZedometry1999`, `Farhi1977Thrust`, `LEPEWWG2006`, `OPALEventShapes2005`, `OPALEventShapesNNLO2011`, and `RivetMCLeadJetUEInfo`.

Pandoc cross-references such as `@tbl:input-provenance`, `@eq:stress-weight`, and `@fig:expected-thrust` were excluded from the citation-key check.

## Per-Entry Validation Table

| Key | DOI | arXiv/URL | Title match | Year | Status |
|---|---|---|---|---|---|
| `ALEPHZedometry1999` | `10.1007/s100520000319` | CERN CDS PDF resolves | Crossref title, journal, volume, pages, and year match; sampled INSPIRE DOI lookup also matched | 2000 | PASS |
| `LEPEWWG2006` | `10.1016/j.physrep.2005.12.006` | `hep-ex/0509008` resolves | Crossref and arXiv title match modulo capitalization | 2006 | PASS |
| `OPALZedometry2000` | `10.1007/s100520100627` | `hep-ex/0012018` resolves | Crossref/arXiv title match; quotation style around Zedometry is non-substantive | 2001 | PASS, orphan warning |
| `L3ZPole2000` | `10.1007/s100520050001` | `hep-ex/0002046` resolves | Crossref/arXiv title match modulo capitalization and hyphenation | 2000 | PASS, orphan warning |
| `BaikovChetyrkinKuehn2010` | `10.1103/PhysRevLett.104.132004` | `1001.3606` resolves | Crossref/arXiv title match; BibTeX title intentionally renders alpha-s math as plain text | 2010 | PASS, orphan warning |
| `BaikovChetyrkinKuehnRittinger2012` | `10.1103/PhysRevLett.108.222003` | `1201.5804` resolves | Crossref/arXiv title match; BibTeX title intentionally renders O(alpha-s-four) and Z as plain text | 2012 | PASS, orphan warning |
| `PDGQCD2025` | none | PDG 2025 QCD review PDF resolves | URL and title identify the PDG Quantum Chromodynamics review | 2025 | PASS, orphan warning |
| `Farhi1977Thrust` | `10.1103/PhysRevLett.39.1587` | DOI URL resolves through DOI/Crossref metadata | DOI, author, journal, volume, pages, and year match; Crossref expands QCD to Quantum Chromodynamics, identifying the same paper | 1977 | PASS |
| `ALEPHQCD2004` | `10.1140/epjc/s2004-01891-4` | CERN CDS PDF resolves | Crossref title matches with plain-text rendering of e+e- and energy range | 2004 | PASS |
| `OPALEventShapes2005` | `10.1140/epjc/s2005-02120-6` | `hep-ex/0503051` resolves | Crossref/arXiv title match with plain-text rendering of e+e-, hadrons, and alpha-s | 2005 | PASS |
| `OPALEventShapesNNLO2011` | `10.1140/epjc/s10052-011-1733-z` | `1101.1470` resolves | Crossref/arXiv title match with plain-text rendering of alpha-s and sqrt(s) | 2011 | PASS |
| `RivetMCLeadJetUEInfo` | none | GitLab raw URL resolves | Source file identifies MC_LEADJETUE and contains the cited stable-particle threshold context | 2026 | PASS |

## Reference-Analysis Cross-Validation

The Phase 1 strategy identifies ALEPH 1999 and LEP EWWG 2006 as binding Z-pole validation targets. AN v4 cites both directly, and the BibTeX records validate against DOI/Crossref plus CERN or arXiv public records.

The strategy lists OPAL 2000 and L3 2000 as method-context references. Their BibTeX entries validate, but AN v4 does not cite them, so they remain warning-only orphans.

For the retained thrust audit branch, AN v4 cites Farhi 1977, ALEPH 2004, OPAL 2005, OPAL 2011, and Rivet MC_LEADJETUE metadata. These records validate against DOI/Crossref, arXiv, CERN, or GitLab sources as applicable.

The Baikov 2010, Baikov-Rittinger 2012, and PDG QCD 2025 records validate, but AN v4 does not cite them because Phase 4a does not quote a local `R_l`-based or final thrust alpha-s result. This is an orphan warning only under the validator template.

## External Sources Checked

- Crossref DOI API for all DOI-bearing entries: `https://api.crossref.org/works/{doi}`
- DOI resolver pattern for DOI-bearing entries: `https://doi.org/{doi}`
- arXiv abstracts: `https://arxiv.org/abs/hep-ex/0509008`, `https://arxiv.org/abs/hep-ex/0012018`, `https://arxiv.org/abs/hep-ex/0002046`, `https://arxiv.org/abs/1001.3606`, `https://arxiv.org/abs/1201.5804`, `https://arxiv.org/abs/hep-ex/0503051`, `https://arxiv.org/abs/1101.1470`
- CERN CDS/PDF records: `https://cds.cern.ch/record/396345`, `https://cds.cern.ch/record/396345/files/ep-99-104.pdf`, `https://cds.cern.ch/record/690637`, `https://cds.cern.ch/record/690637/files/ep-2003-084.pdf`
- PDG QCD review: `https://pdg.lbl.gov/2025/reviews/rpp2025-rev-qcd.pdf`
- Rivet metadata: `https://gitlab.com/hepcedar/rivet/-/raw/release-4-1-x/analyses/pluginMC/MC_LEADJETUE.info`
- Sampled INSPIRE DOI lookup: `https://inspirehep.net/api/literature?q=doi:10.1007/s100520000319&size=1`

## Findings

No Category A findings.

No Category B findings.

Category C / warnings:

- Five valid entries are orphaned in AN v4: `BaikovChetyrkinKuehn2010`, `BaikovChetyrkinKuehnRittinger2012`, `L3ZPole2000`, `OPALZedometry2000`, and `PDGQCD2025`. The validator template classifies orphaned entries as warning only.
- `RivetMCLeadJetUEInfo` cites a release-branch GitLab raw URL rather than a commit-pinned URL. The URL resolves and supports the cited metadata, but a commit-pinned URL would be more reproducible in a final note.
- Several titles intentionally use plain-text math substitutions such as `alpha-s`, `sqrt(s)`, and `e+e-`. This follows the AN rule forbidding LaTeX math in BibTeX titles and is not a blocker.

## Final Recommendation

**PASS.** No Category A or Category B citation/BibTeX blockers were found. This pass is limited to bibliography integrity and does not approve the physics content or final results.
