# Phase 4b v3 BibTeX Validation

Role: BibTeX validator  
Artifact set: `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v3.md` and `phase4_inference/4b_partial/outputs/references.bib`  
Previous validation consulted: `phase4_inference/4b_partial/review/validation/phase4b_bibtex_validation_v2_20260523T.md`  
Recommendation: **PASS**

## Compatibility Note

Repository process instructions require analysis subagents to use `model: "opus"`. This execution environment does not expose a model override, so this validation was performed with the inherited available model, as stated in the user invocation. This limitation is also recorded in the session log.

The local `rg` command is unavailable in this container, and the subagent Read tool is not exposed here. Local citation extraction and BibTeX parsing therefore used standard shell tooling and `pixi run py` with standard-library parsing/HTTP checks. The reviewed analysis artifacts were not edited.

## Inputs Checked

- `/sandbox/work/jfc/src/agents/bibtex_validator.md`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v3.md`
- `phase4_inference/4b_partial/outputs/references.bib`
- `phase4_inference/4b_partial/review/validation/phase4b_bibtex_validation_v2_20260523T.md`

## Local Consistency Checks

| Check | Result |
|---|---|
| BibTeX entries parsed | 12 |
| Valid BibTeX entry types | All entries are `@article` or `@misc` |
| Duplicate keys | None |
| Real bibliography citation keys used in AN v3 | 2 unique keys |
| Cited key missing from `references.bib` | None |
| Orphaned bibliography entries | 10 warning-only entries: `ALEPHQCD2004`, `ALEPHZedometry1999`, `BaikovChetyrkinKuehn2010`, `BaikovChetyrkinKuehnRittinger2012`, `L3ZPole2000`, `LEPEWWG2006`, `OPALEventShapes2005`, `OPALEventShapesNNLO2011`, `OPALZedometry2000`, `PDGQCD2025` |
| Title fields containing LaTeX math commands or `$...$` | None |
| Entries missing author/title/year | None |
| Entries missing at least one publication locator | None |
| Future years | None; `RivetMCLeadJetUEInfo` uses 2026, matching the current calendar year |

The only bracketed bibliography citation in AN v3 is on line 232:

`[@Farhi1977Thrust; @RivetMCLeadJetUEInfo]`

Pandoc figure/table/equation cross-references were excluded from the bibliography citation-key check. Relative to AN v2, AN v3 reduces the cited bibliography keys from seven to two. This is not a missing-entry failure, but it leaves ten valid bibliography entries orphaned.

## Per-Entry Validation Table

| Key | Cited in v3 | DOI | arXiv/URL | Title match | Year | Status |
|---|---:|---|---|---|---|---|
| `ALEPHZedometry1999` | No | `10.1007/s100520000319` | CERN CDS PDF resolves | Match to Crossref and INSPIRE | 2000 | PASS, orphan warning |
| `LEPEWWG2006` | No | `10.1016/j.physrep.2005.12.006` | `hep-ex/0509008` resolves | Match to Crossref, arXiv, and INSPIRE, modulo plain `Z` rendering | 2006 | PASS, orphan warning |
| `OPALZedometry2000` | No | `10.1007/s100520100627` | `hep-ex/0012018` resolves | Match to Crossref, arXiv, and INSPIRE; quotation style around Zedometry is non-substantive | 2001 | PASS, orphan warning |
| `L3ZPole2000` | No | `10.1007/s100520050001` | `hep-ex/0002046` resolves | Match to Crossref, arXiv, and INSPIRE; hyphenation and math rendering differences are non-substantive | 2000 | PASS, orphan warning |
| `BaikovChetyrkinKuehn2010` | No | `10.1103/PhysRevLett.104.132004` | `1001.3606` resolves | BibTeX title is a valid math-free rendering of the Crossref, arXiv, and INSPIRE title | 2010 | PASS, orphan warning |
| `BaikovChetyrkinKuehnRittinger2012` | No | `10.1103/PhysRevLett.108.222003` | `1201.5804` resolves | BibTeX title matches the DOI/INSPIRE record; arXiv uses a different word order for the same DOI and authors | 2012 | PASS, orphan warning |
| `PDGQCD2025` | No | none | PDG 2025 QCD PDF resolves | Title/source are consistent with the PDG QCD review URL | 2025 | PASS, orphan warning |
| `Farhi1977Thrust` | Yes | `10.1103/PhysRevLett.39.1587` | DOI and INSPIRE record resolve | INSPIRE title matches BibTeX; Crossref expands QCD in the title while identifying the same DOI, author, journal, pages, and year | 1977 | PASS |
| `ALEPHQCD2004` | No | `10.1140/epjc/s2004-01891-4` | CERN CDS PDF resolves | Match to Crossref and INSPIRE; plain-text `e+e-` and GeV rendering acceptable | 2004 | PASS, orphan warning |
| `OPALEventShapes2005` | No | `10.1140/epjc/s2005-02120-6` | `hep-ex/0503051` resolves | Match to Crossref, arXiv, and INSPIRE; plain-text arrow, GeV, and alpha-s rendering acceptable | 2005 | PASS, orphan warning |
| `OPALEventShapesNNLO2011` | No | `10.1140/epjc/s10052-011-1733-z` | `1101.1470` resolves | Match to Crossref, arXiv, and INSPIRE; plain-text `sqrt(s)` and alpha-s rendering acceptable | 2011 | PASS, orphan warning |
| `RivetMCLeadJetUEInfo` | Yes | none | GitLab raw URL resolves | Raw metadata source contains the cited stable-particle lifetime threshold information | 2026 | PASS |

## External Validation Sources Queried

- DOI/Crossref metadata through `https://api.crossref.org/works/{doi}` for all DOI-bearing entries.
- DOI landing records through `https://doi.org/{doi}` where applicable.
- INSPIRE-HEP DOI queries through `https://inspirehep.net/api/literature?size=1&q=doi:{doi}` for all DOI-bearing entries.
- arXiv abstract pages for `hep-ex/0509008`, `hep-ex/0012018`, `hep-ex/0002046`, `1001.3606`, `1201.5804`, `hep-ex/0503051`, and `1101.1470`.
- CERN CDS PDF URLs for `ALEPHZedometry1999` and `ALEPHQCD2004`.
- PDG 2025 QCD review PDF at `https://pdg.lbl.gov/2025/reviews/rpp2025-rev-qcd.pdf`.
- Rivet raw metadata at `https://gitlab.com/hepcedar/rivet/-/raw/release-4-1-x/analyses/pluginMC/MC_LEADJETUE.info`.

Automated DOI landing checks for the APS/Physical Review Letters entries returned HTTP 403 from the final publisher landing page after resolver/publisher redirection. I did not classify those as unresolved DOI records because Crossref, INSPIRE, and arXiv where available all identify the same DOI, title, authors, journal/page or article number, and year.

## Findings

No Category A findings.

No Category B findings.

Category C / warnings:

- Ten validated entries are orphaned in `ANALYSIS_NOTE_4b_v3.md`: `ALEPHQCD2004`, `ALEPHZedometry1999`, `BaikovChetyrkinKuehn2010`, `BaikovChetyrkinKuehnRittinger2012`, `L3ZPole2000`, `LEPEWWG2006`, `OPALEventShapes2005`, `OPALEventShapesNNLO2011`, `OPALZedometry2000`, and `PDGQCD2025`. The validator template marks orphaned entries as warning only.
- `RivetMCLeadJetUEInfo` cites a GitLab branch raw URL rather than a commit-pinned URL. The source resolves and supports the cited threshold statement, so this is not blocking, but a commit-pinned URL would be more reproducible if retained in the final AN.
- AN v3 contains reference-context prose while citing only two bibliography keys. This validator did not classify that as a BibTeX failure because every explicit `[@key]` citation resolves, but content reviewers should separately assess whether all source-dependent claims in the note remain adequately cited after the v3 downscope.

## Final Recommendation

**PASS.** No Category A or Category B BibTeX issues were found.

Category counts:

- Category A: 0
- Category B: 0
- Category C: 3
