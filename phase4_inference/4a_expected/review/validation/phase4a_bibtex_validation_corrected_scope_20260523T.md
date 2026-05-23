# Phase 4a BibTeX Validation: Corrected Scope

Role: BibTeX validator  
Artifact set: `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v2.md` and `phase4_inference/4a_expected/outputs/references.bib`  
Review target: Phase 4a corrected-scope expected-results note  
Recommendation: **PASS**

## Compatibility Note

Repository instructions request that analysis subagents be spawned with `model: "opus"`. This spawn environment exposed no `opus` override. I performed the validation with the available model and record that compatibility limitation here.

## Inputs Checked

- `/sandbox/work/jfc/src/agents/bibtex_validator.md`
- `/sandbox/work/jfc/src/methodology/analysis-note.md`
- `phase4_inference/4a_expected/outputs/references.bib`
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v2.md`
- `phase1_strategy/outputs/STRATEGY.md`

## Summary

All citation keys used in `ANALYSIS_NOTE_4a_v2.md` have matching BibTeX entries. All 12 BibTeX entries point to real bibliographic or source records. DOI, arXiv, CERN CDS, PDG, and Rivet/GitLab links resolve or are otherwise verified through authoritative metadata. No Category A or Category B issues were found.

The new event-shape/Rivet entries called out in the request are valid:

- `Farhi1977Thrust`: DOI exists; INSPIRE primary title matches the BibTeX title. Crossref/APS expands the title as `Quantum Chromodynamics Test for Jets`, but the DOI, author, journal, volume, pages, year, and INSPIRE primary title all identify the same paper.
- `ALEPHQCD2004`: DOI/CDS/INSPIRE metadata match the ALEPH QCD event-shape paper.
- `OPALEventShapes2005`: DOI/arXiv/INSPIRE metadata match the OPAL event-shape distributions and moments paper.
- `OPALEventShapesNNLO2011`: DOI/arXiv/INSPIRE metadata match the OPAL resummed NNLO alpha-s paper.
- `RivetMCLeadJetUEInfo`: GitLab raw URL resolves and the file contains the claimed stable-particle threshold statement, including `$c \tau > 10$ mm`.

## Local Consistency Checks

| Check | Result |
|---|---|
| BibTeX entries parsed | 12 |
| Duplicate keys | None |
| Real citation keys used in AN | 7 unique keys |
| Cited key missing from `references.bib` | None |
| Orphaned bibliography entries | 5 warning-only entries: `OPALZedometry2000`, `L3ZPole2000`, `BaikovChetyrkinKuehn2010`, `BaikovChetyrkinKuehnRittinger2012`, `PDGQCD2025` |
| Title fields containing LaTeX math commands or `$...$` | None |
| Entries missing author/title/year | None |
| Entries missing at least one publication locator | None |
| Future years | None beyond the current calendar year; `RivetMCLeadJetUEInfo` uses 2026, matching the current year |

The cited keys in the corrected-scope AN are:

`ALEPHQCD2004`, `ALEPHZedometry1999`, `Farhi1977Thrust`, `LEPEWWG2006`, `OPALEventShapes2005`, `OPALEventShapesNNLO2011`, `RivetMCLeadJetUEInfo`.

Pandoc cross-references such as `@fig:...`, `@tbl:...`, and `@eq:...` were excluded from the citation-key check.

## Per-Entry Validation Table

| Key | DOI | arXiv/URL | Title match | Year | Status |
|---|---|---|---|---|---|
| `ALEPHZedometry1999` | `10.1007/s100520000319` | CERN CDS PDF resolves | Match to DOI/Crossref/INSPIRE title | 2000 | PASS |
| `LEPEWWG2006` | `10.1016/j.physrep.2005.12.006` | `hep-ex/0509008` resolves | Match to DOI, arXiv, and INSPIRE title | 2006 | PASS |
| `OPALZedometry2000` | `10.1007/s100520100627` | `hep-ex/0012018` resolves | Match to DOI/arXiv title; quotation style around Zedometry is non-substantive | 2001 | PASS, orphan warning |
| `L3ZPole2000` | `10.1007/s100520050001` | `hep-ex/0002046` resolves | Match to DOI/arXiv title | 2000 | PASS, orphan warning |
| `BaikovChetyrkinKuehn2010` | `10.1103/PhysRevLett.104.132004` | `1001.3606` resolves | Plain-text title is a valid math-free rendering of the DOI/arXiv title | 2010 | PASS, orphan warning |
| `BaikovChetyrkinKuehnRittinger2012` | `10.1103/PhysRevLett.108.222003` | `1201.5804` resolves | Plain-text title is a valid math-free rendering of the DOI/arXiv title | 2012 | PASS, orphan warning |
| `PDGQCD2025` | none | PDG 2025 QCD PDF resolves | Title/source are consistent with the PDG QCD review | 2025 | PASS, orphan warning |
| `Farhi1977Thrust` | `10.1103/PhysRevLett.39.1587` | DOI URL resolves through registry; APS landing fetch returned client 403 | INSPIRE primary title matches BibTeX; Crossref/APS expands QCD in the title | 1977 | PASS |
| `ALEPHQCD2004` | `10.1140/epjc/s2004-01891-4` | CERN CDS PDF resolves | Match to DOI/INSPIRE; plain-text `e+e-` and GeV rendering acceptable | 2004 | PASS |
| `OPALEventShapes2005` | `10.1140/epjc/s2005-02120-6` | `hep-ex/0503051` resolves | Match to DOI/arXiv/INSPIRE; plain-text arrow and alpha-s rendering acceptable | 2005 | PASS |
| `OPALEventShapesNNLO2011` | `10.1140/epjc/s10052-011-1733-z` | `1101.1470` resolves | Match to DOI/arXiv/INSPIRE; plain-text sqrt(s) and alpha-s rendering acceptable | 2011 | PASS |
| `RivetMCLeadJetUEInfo` | none | GitLab raw URL resolves | Source metadata file title and cited stable-particle threshold verified | 2026 | PASS |

## Reference-Analysis Cross-Validation

The Phase 1 strategy identifies ALEPH 1999 and LEP EWWG 2006 as binding validation/method-parity targets, with OPAL 2000 and L3 2000 as method-context references. Matching BibTeX entries are present and validated for all four. The corrected-scope AN v2 cites ALEPH 1999 and LEP EWWG 2006 directly; OPAL 2000 and L3 2000 remain unused in this specific AN version and are therefore orphan warnings only.

The Phase 1 strategy also requires event-shape method context from ALEPH 2004, OPAL 2005, OPAL 2011, and the Rivet stable-particle threshold source. The corrected-scope AN v2 cites all four, and all four entries validate against the live DOI/arXiv/INSPIRE/GitLab records.

The Baikov 2010, Baikov-Rittinger 2012, and PDG QCD 2025 entries validate against DOI/arXiv/PDG records. They are not cited in AN v2 because the corrected-scope Phase 4a note does not quote an `R_l`-based or final thrust alpha-s result. This is an orphan warning only under the governing BibTeX validator prompt.

## External Validation Sources Queried

- Crossref API for all DOI-bearing entries.
- DOI resolver URLs, where publisher landing pages allowed automated access.
- arXiv API and arXiv abstract pages for `hep-ex/0509008`, `hep-ex/0012018`, `hep-ex/0002046`, `1001.3606`, `1201.5804`, `hep-ex/0503051`, and `1101.1470`.
- INSPIRE API DOI lookups for the ALEPH, LEP EWWG, OPAL event-shape, and Farhi records.
- CERN CDS PDFs for `ALEPHZedometry1999` and `ALEPHQCD2004`.
- PDG 2025 QCD review PDF at `https://pdg.lbl.gov/2025/reviews/rpp2025-rev-qcd.pdf`.
- Rivet raw metadata file at `https://gitlab.com/hepcedar/rivet/-/raw/release-4-1-x/analyses/pluginMC/MC_LEADJETUE.info`.

## Findings

No Category A findings.

No Category B findings.

Category C / warnings:

- Five validated entries are orphaned in `ANALYSIS_NOTE_4a_v2.md`: `OPALZedometry2000`, `L3ZPole2000`, `BaikovChetyrkinKuehn2010`, `BaikovChetyrkinKuehnRittinger2012`, and `PDGQCD2025`. The governing validator template marks orphaned entries as warning only. These entries are consistent with Phase 1 strategy context and may remain if the bibliography is intentionally shared across corrected-scope variants.
- `RivetMCLeadJetUEInfo` cites a GitLab branch raw URL rather than a commit-pinned URL. The source resolves and supports the threshold statement, so this is not blocking, but a commit-pinned URL would be more reproducible if this source remains part of the final AN.
- Some event-shape/theory titles use plain-text math substitutions (`alpha-s`, `sqrt(s)`, `e+e-`). This is consistent with the analysis-note rule forbidding LaTeX math commands in BibTeX titles.

## Final Recommendation

**PASS.** No Category A or B BibTeX issues were found.
