# Phase 4b BibTeX Validation

Role: BibTeX validator  
Artifact set: `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v1.md` and `phase4_inference/4b_partial/outputs/references.bib`  
Prior validation consulted: `phase4_inference/4a_expected/review/validation/phase4a_bibtex_validation_corrected_scope_rereview_v3_20260523T.md`  
Recommendation: **PASS**

## Compatibility Note

Repository instructions require analysis subagents to use `model: "opus"`. This tool environment exposes no `opus` model option, so this validation was performed with the available inherited model, as explicitly authorized by the user. This limitation is also recorded in the session log.

The local `rg` command is unavailable in this container, and this tool environment does not expose the subagent Read tool. Local citation extraction and BibTeX parsing therefore used standard shell/Python tooling through `pixi run py`. Network validation was available. APS/PRL publisher landing pages can return HTTP 403 to automated requests, but DOI content negotiation, Crossref, arXiv, INSPIRE, CERN CDS, PDG, and Rivet GitLab sources resolved sufficiently for this validation.

## Inputs Checked

- `/sandbox/work/jfc/src/agents/bibtex_validator.md`
- `/sandbox/work/jfc/src/methodology/analysis-note.md`
- `/sandbox/work/jfc/src/methodology/appendix-plotting.md`
- `phase4_inference/4b_partial/outputs/references.bib`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v1.md`
- `phase4_inference/4a_expected/review/validation/phase4a_bibtex_validation_corrected_scope_rereview_v3_20260523T.md`

## Local Consistency Checks

| Check | Result |
|---|---|
| BibTeX entries parsed | 12 |
| Duplicate keys | None |
| Real citation keys used in AN v1 | 7 unique keys |
| Cited key missing from `references.bib` | None |
| Orphaned bibliography entries | 5 warning-only entries: `BaikovChetyrkinKuehn2010`, `BaikovChetyrkinKuehnRittinger2012`, `L3ZPole2000`, `OPALZedometry2000`, `PDGQCD2025` |
| Title fields containing LaTeX math commands or `$...$` | None |
| Entries missing author/title/year | None |
| Entries missing at least one publication locator | None |
| Future years | None beyond current year; `RivetMCLeadJetUEInfo` uses 2026, matching the current calendar year |

The cited keys in AN v1 are `ALEPHQCD2004`, `ALEPHZedometry1999`, `Farhi1977Thrust`, `LEPEWWG2006`, `OPALEventShapes2005`, `OPALEventShapesNNLO2011`, and `RivetMCLeadJetUEInfo`.

Pandoc cross-references such as `@fig:...`, `@tbl:...`, and `@eq:...` were excluded from the citation-key check. One image caption contains `@fig:expected-thrust` inside a figure caption; this is a cross-reference, not a bibliography citation.

## Per-Entry Validation Table

| Key | DOI | arXiv/URL | Title match | Year | Status |
|---|---|---|---|---|---|
| `ALEPHZedometry1999` | `10.1007/s100520000319` | CERN CDS PDF resolves | Match to Crossref and INSPIRE | 2000 | PASS |
| `LEPEWWG2006` | `10.1016/j.physrep.2005.12.006` | `hep-ex/0509008` resolves | Match to Crossref, arXiv, and INSPIRE, modulo math-free `Z` rendering | 2006 | PASS |
| `OPALZedometry2000` | `10.1007/s100520100627` | `hep-ex/0012018` resolves | Match to Crossref, arXiv, and INSPIRE; quotation style around Zedometry is non-substantive | 2001 | PASS, orphan warning |
| `L3ZPole2000` | `10.1007/s100520050001` | `hep-ex/0002046` resolves | Match to Crossref, arXiv, and INSPIRE; hyphenation differences are non-substantive | 2000 | PASS, orphan warning |
| `BaikovChetyrkinKuehn2010` | `10.1103/PhysRevLett.104.132004` | `1001.3606` resolves | Plain-text title is a valid math-free rendering of Crossref, arXiv, and INSPIRE title | 2010 | PASS, orphan warning |
| `BaikovChetyrkinKuehnRittinger2012` | `10.1103/PhysRevLett.108.222003` | `1201.5804` resolves | Plain-text title is a valid math-free rendering of Crossref, arXiv, and INSPIRE title | 2012 | PASS, orphan warning |
| `PDGQCD2025` | none | PDG 2025 QCD PDF resolves | Title/source are consistent with the PDG QCD review | 2025 | PASS, orphan warning |
| `Farhi1977Thrust` | `10.1103/PhysRevLett.39.1587` | DOI/INSPIRE record resolves | INSPIRE title matches BibTeX; Crossref expands QCD as `Quantum Chromodynamics`, identifying the same DOI, author, journal, pages, and year | 1977 | PASS |
| `ALEPHQCD2004` | `10.1140/epjc/s2004-01891-4` | CERN CDS PDF resolves | Match to Crossref and INSPIRE; plain-text `e+e-` and GeV rendering acceptable | 2004 | PASS |
| `OPALEventShapes2005` | `10.1140/epjc/s2005-02120-6` | `hep-ex/0503051` resolves | Match to Crossref, arXiv, and INSPIRE; plain-text arrow, GeV, and alpha-s rendering acceptable | 2005 | PASS |
| `OPALEventShapesNNLO2011` | `10.1140/epjc/s10052-011-1733-z` | `1101.1470` resolves | Match to Crossref, arXiv, and INSPIRE; plain-text sqrt(s) and alpha-s rendering acceptable | 2011 | PASS |
| `RivetMCLeadJetUEInfo` | none | GitLab raw URL resolves | Source file title and cited stable-particle threshold verified | 2026 | PASS |

## Reference Cross-Validation

The Phase 4b AN cites the same seven bibliography keys as the final corrected-scope Phase 4a AN. Phase 4b therefore does not introduce new cited keys relative to the prior BibTeX validation, but all Phase 4b citations were still re-extracted and validated against the Phase 4b markdown.

The Z-pole validation references `ALEPHZedometry1999` and `LEPEWWG2006` both resolve through DOI and authoritative HEP metadata. The thrust and event-shape references `Farhi1977Thrust`, `ALEPHQCD2004`, `OPALEventShapes2005`, and `OPALEventShapesNNLO2011` resolve through DOI plus INSPIRE, arXiv, or CERN sources as applicable. `RivetMCLeadJetUEInfo` resolves to the Rivet raw metadata file and contains the cited stable-particle threshold statement.

The orphaned entries `OPALZedometry2000`, `L3ZPole2000`, `BaikovChetyrkinKuehn2010`, `BaikovChetyrkinKuehnRittinger2012`, and `PDGQCD2025` are real and validate against authoritative sources. They remain warning-only orphans under the role definition because Phase 4b does not cite them.

## External Validation Sources Queried

- DOI content negotiation and Crossref metadata for all DOI-bearing entries.
- arXiv API for `hep-ex/0509008`, `hep-ex/0012018`, `hep-ex/0002046`, `1001.3606`, `1201.5804`, `hep-ex/0503051`, and `1101.1470`.
- INSPIRE API DOI lookups for DOI-bearing HEP entries.
- CERN CDS PDF URLs for `ALEPHZedometry1999` and `ALEPHQCD2004`.
- PDG 2025 QCD review PDF at `https://pdg.lbl.gov/2025/reviews/rpp2025-rev-qcd.pdf`.
- Rivet raw metadata file at `https://gitlab.com/hepcedar/rivet/-/raw/release-4-1-x/analyses/pluginMC/MC_LEADJETUE.info`.

## Findings

No Category A findings.

No Category B findings.

Category C / warnings:

- Five validated entries are orphaned in `ANALYSIS_NOTE_4b_v1.md`: `BaikovChetyrkinKuehn2010`, `BaikovChetyrkinKuehnRittinger2012`, `L3ZPole2000`, `OPALZedometry2000`, and `PDGQCD2025`. The validator template marks orphaned entries as warning only.
- `RivetMCLeadJetUEInfo` cites a GitLab branch raw URL rather than a commit-pinned URL. The source resolves and supports the cited threshold statement, so this is not blocking, but a commit-pinned URL would be more reproducible if retained in the final AN.
- Several titles intentionally use plain-text math substitutions such as `alpha-s`, `sqrt(s)`, and `e+e-`. This follows the analysis-note rule forbidding LaTeX math commands in BibTeX titles.

## Final Recommendation

**PASS.** No Category A or Category B BibTeX issues were found.

Category counts:

- Category A: 0
- Category B: 0
- Category C: 3
