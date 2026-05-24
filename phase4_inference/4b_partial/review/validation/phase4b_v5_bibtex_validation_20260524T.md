# Phase 4b v5 BibTeX Validation

Role: BibTeX validator  
Artifact set: `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v5.md` and `phase4_inference/4b_partial/outputs/references.bib`  
Prior validation consulted: `phase4_inference/4b_partial/review/validation/phase4b_v4_bibtex_validation_20260524T.md`  
Recommendation: **PASS** for citation integrity only

## Compatibility Note

Repository process instructions require analysis subagents to use
`model: "opus"`. This spawn interface does not expose a model override, so
this validation was performed with the inherited available model, as stated in
the user invocation. This limitation is also recorded in the session log.

The reviewed analysis artifacts were not edited. Local extraction used `grep`
and `pixi run py` because this interface does not expose the subagent Read tool
and `rg` is not installed in the container.

## Inputs Checked

- `/sandbox/work/jfc/src/agents/bibtex_validator.md`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v5.md`
- `phase4_inference/4b_partial/outputs/references.bib`
- `phase4_inference/4b_partial/review/validation/phase4b_v4_bibtex_validation_20260524T.md`

## Local Consistency Checks

| Check | Result |
|---|---|
| BibTeX entries parsed | 12 |
| Valid BibTeX entry types | All entries are `@article` or `@misc` |
| Duplicate keys | None |
| Real bibliography citation keys used in AN v5 | 0 unique keys |
| Cited key missing from `references.bib` | None |
| Orphaned bibliography entries | 12 warning-only entries: `ALEPHQCD2004`, `ALEPHZedometry1999`, `BaikovChetyrkinKuehn2010`, `BaikovChetyrkinKuehnRittinger2012`, `Farhi1977Thrust`, `L3ZPole2000`, `LEPEWWG2006`, `OPALEventShapes2005`, `OPALEventShapesNNLO2011`, `OPALZedometry2000`, `PDGQCD2025`, `RivetMCLeadJetUEInfo` |
| Title fields containing LaTeX math commands or `$...$` | None |
| Entries missing author/title/year | None |
| Entries missing at least one publication locator | None |
| Future years | None; `RivetMCLeadJetUEInfo` uses 2026, matching the current calendar year |

The v5 markdown contains figure/table cross-references such as `@tbl:...`, but
no bracketed Pandoc bibliography citations of the form `[@key]`. Therefore
there are no cited bibliography keys to validate for missing-entry or
cited-metadata failures. All entries in `references.bib` are orphaned in v5 and
are warning-only unless malformed enough to break citeproc.

## Per-Entry Validation Table

| Key | Cited in v5 | DOI | arXiv/URL | Title match | Year | Status |
|---|---:|---|---|---|---|---|
| `ALEPHZedometry1999` | No | `10.1007/s100520000319` resolves through DOI and Crossref | CERN CDS PDF resolves | Match to Crossref | 2000 | PASS, orphan warning |
| `LEPEWWG2006` | No | `10.1016/j.physrep.2005.12.006` resolves through DOI and Crossref | `hep-ex/0509008` abstract page resolves; arXiv export API timed out once | Match to Crossref | 2006 | PASS, orphan warning |
| `OPALZedometry2000` | No | `10.1007/s100520100627` resolves through DOI and Crossref | `hep-ex/0012018` resolves | Match to Crossref and arXiv; quotation/capitalization differences are non-substantive | 2001 | PASS, orphan warning |
| `L3ZPole2000` | No | `10.1007/s100520050001` resolves through DOI and Crossref | `hep-ex/0002046` resolves | Match to Crossref and arXiv | 2000 | PASS, orphan warning |
| `BaikovChetyrkinKuehn2010` | No | `10.1103/PhysRevLett.104.132004` resolves in Crossref; APS landing page returned HTTP 403 | `1001.3606` resolves | Same record; BibTeX title is a citeproc-safe plain-text rendering of the math title | 2010 | PASS, orphan warning |
| `BaikovChetyrkinKuehnRittinger2012` | No | `10.1103/PhysRevLett.108.222003` resolves in Crossref; APS landing page returned HTTP 403 | `1201.5804` resolves | Same record; BibTeX title is a citeproc-safe plain-text rendering of the math title | 2012 | PASS, orphan warning |
| `PDGQCD2025` | No | none | PDG 2025 QCD PDF resolves | URL/source are consistent with the PDG QCD review entry | 2025 | PASS, orphan warning |
| `Farhi1977Thrust` | No | `10.1103/PhysRevLett.39.1587` resolves in Crossref; APS landing page returned HTTP 403 | DOI URL final page returned HTTP 403 | Crossref identifies the same author, journal, pages, and year; title expansion to "Quantum Chromodynamics Test for Jets" is a non-blocking orphan-entry warning | 1977 | PASS, orphan warning |
| `ALEPHQCD2004` | No | `10.1140/epjc/s2004-01891-4` resolves through DOI and Crossref | CERN CDS PDF resolves | Same record; BibTeX title is a citeproc-safe plain-text rendering | 2004 | PASS, orphan warning |
| `OPALEventShapes2005` | No | `10.1140/epjc/s2005-02120-6` resolves through DOI and Crossref | `hep-ex/0503051` resolves | Same record; BibTeX title is a citeproc-safe plain-text rendering | 2005 | PASS, orphan warning |
| `OPALEventShapesNNLO2011` | No | `10.1140/epjc/s10052-011-1733-z` resolves through DOI and Crossref | `1101.1470` resolves | Same record; BibTeX title is a citeproc-safe plain-text rendering | 2011 | PASS, orphan warning |
| `RivetMCLeadJetUEInfo` | No | none | GitLab raw URL resolves | Raw metadata source supports the cited analysis-info-file entry | 2026 | PASS, orphan warning |

## External Validation Sources Queried

Crossref DOI metadata:

- `https://api.crossref.org/works/10.1007%2Fs100520000319`
- `https://api.crossref.org/works/10.1016%2Fj.physrep.2005.12.006`
- `https://api.crossref.org/works/10.1007%2Fs100520100627`
- `https://api.crossref.org/works/10.1007%2Fs100520050001`
- `https://api.crossref.org/works/10.1103%2FPhysRevLett.104.132004`
- `https://api.crossref.org/works/10.1103%2FPhysRevLett.108.222003`
- `https://api.crossref.org/works/10.1103%2FPhysRevLett.39.1587`
- `https://api.crossref.org/works/10.1140%2Fepjc%2Fs2004-01891-4`
- `https://api.crossref.org/works/10.1140%2Fepjc%2Fs2005-02120-6`
- `https://api.crossref.org/works/10.1140%2Fepjc%2Fs10052-011-1733-z`

DOI resolver checks:

- `https://doi.org/10.1007/s100520000319`
- `https://doi.org/10.1016/j.physrep.2005.12.006`
- `https://doi.org/10.1007/s100520100627`
- `https://doi.org/10.1007/s100520050001`
- `https://doi.org/10.1103/PhysRevLett.104.132004`
- `https://doi.org/10.1103/PhysRevLett.108.222003`
- `https://doi.org/10.1103/PhysRevLett.39.1587`
- `https://doi.org/10.1140/epjc/s2004-01891-4`
- `https://doi.org/10.1140/epjc/s2005-02120-6`
- `https://doi.org/10.1140/epjc/s10052-011-1733-z`

arXiv pages and export metadata:

- `https://arxiv.org/abs/hep-ex/0509008`
- `https://export.arxiv.org/api/query?id_list=hep-ex/0509008`
- `https://arxiv.org/abs/hep-ex/0012018`
- `https://export.arxiv.org/api/query?id_list=hep-ex/0012018`
- `https://arxiv.org/abs/hep-ex/0002046`
- `https://export.arxiv.org/api/query?id_list=hep-ex/0002046`
- `https://arxiv.org/abs/1001.3606`
- `https://export.arxiv.org/api/query?id_list=1001.3606`
- `https://arxiv.org/abs/1201.5804`
- `https://export.arxiv.org/api/query?id_list=1201.5804`
- `https://arxiv.org/abs/hep-ex/0503051`
- `https://export.arxiv.org/api/query?id_list=hep-ex/0503051`
- `https://arxiv.org/abs/1101.1470`
- `https://export.arxiv.org/api/query?id_list=1101.1470`

Publisher, CDS, PDG, and Rivet URLs:

- `https://cds.cern.ch/record/396345/files/ep-99-104.pdf`
- `https://pdg.lbl.gov/2025/reviews/rpp2025-rev-qcd.pdf`
- `https://cds.cern.ch/record/690637/files/ep-2003-084.pdf`
- `https://gitlab.com/hepcedar/rivet/-/raw/release-4-1-x/analyses/pluginMC/MC_LEADJETUE.info`

## Findings

No Category A findings.

No Category B findings.

Category C / warnings:

- All 12 entries in `references.bib` are orphaned in
  `ANALYSIS_NOTE_4b_v5.md`. The validator template marks orphaned entries as
  warning only.
- `ANALYSIS_NOTE_4b_v5.md` contains no bracketed bibliography citations
  despite declaring `bibliography: references.bib`. This is not a
  missing-entry failure, but content reviewers should separately assess whether
  the status-only v5 note intentionally has no bibliography citations.
- `RivetMCLeadJetUEInfo` cites a GitLab branch raw URL rather than a
  commit-pinned URL. The source resolves, so this is not blocking, but a
  commit-pinned URL would be more reproducible if retained in a future note.
- The APS/Physical Review Letters DOI resolver path returned HTTP 403 to this
  validator user agent for the PRL entries. Crossref metadata and arXiv pages
  validate the affected records where arXiv IDs are present, and all affected
  entries are orphaned in v5, so this is recorded as non-blocking.
- The arXiv export API request for `hep-ex/0509008` timed out once, but the
  arXiv abstract page resolved and the DOI/Crossref metadata validate the same
  record. Because the entry is orphaned, this is warning-only.

## Final Recommendation

**PASS.** No Category A or Category B citation-integrity issues were found.

Category counts:

- Category A: 0
- Category B: 0
- Category C: 5
