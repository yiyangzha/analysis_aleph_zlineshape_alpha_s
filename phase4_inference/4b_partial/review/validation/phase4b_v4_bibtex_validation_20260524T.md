# Phase 4b v4 BibTeX Validation

Role: BibTeX validator  
Artifact set: `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v4.md` and `phase4_inference/4b_partial/outputs/references.bib`  
Prior validation consulted: `phase4_inference/4b_partial/review/validation/phase4b_bibtex_validation_v3_20260524T.md`  
Recommendation: **PASS**

## Compatibility Note

Repository process instructions require analysis subagents to use
`model: "opus"`. This spawn interface does not expose a model override, so
this validation was performed with the inherited available model, as stated in
the user invocation. This limitation is also recorded in the session log.

The local `rg` command and the subagent Read tool are not exposed in this
container. Local extraction and BibTeX checks therefore used targeted
filesystem reads through the repository pixi environment. The reviewed
analysis artifacts were not edited.

## Inputs Checked

- `/sandbox/work/jfc/src/agents/bibtex_validator.md`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v4.md`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v4.pdf`
- `phase4_inference/4b_partial/outputs/references.bib`
- `phase4_inference/4b_partial/review/validation/phase4b_bibtex_validation_v3_20260524T.md`

## Local Consistency Checks

| Check | Result |
|---|---|
| BibTeX entries parsed | 12 |
| Valid BibTeX entry types | All entries are `@article` or `@misc` |
| Duplicate keys | None |
| Real bibliography citation keys used in AN v4 | 0 unique keys |
| Cited key missing from `references.bib` | None |
| Orphaned bibliography entries | 12 warning-only entries: `ALEPHQCD2004`, `ALEPHZedometry1999`, `BaikovChetyrkinKuehn2010`, `BaikovChetyrkinKuehnRittinger2012`, `Farhi1977Thrust`, `L3ZPole2000`, `LEPEWWG2006`, `OPALEventShapes2005`, `OPALEventShapesNNLO2011`, `OPALZedometry2000`, `PDGQCD2025`, `RivetMCLeadJetUEInfo` |
| Title fields containing LaTeX math commands or `$...$` | None |
| Entries missing author/title/year | None |
| Entries missing at least one publication locator | None |
| Future years | None; `RivetMCLeadJetUEInfo` uses 2026, matching the current calendar year |

The v4 markdown contains figure/table cross-references such as `@tbl:...` and
`@fig:...`, but no bracketed Pandoc bibliography citations of the form
`[@key]`. Therefore there are no cited bibliography keys to validate for
missing-entry or cited-metadata failures. All entries in `references.bib` are
orphaned in v4 and are warning-only unless malformed enough to break citeproc.

## Per-Entry Validation Table

| Key | Cited in v4 | DOI | arXiv/URL | Title match | Year | Status |
|---|---:|---|---|---|---|---|
| `ALEPHZedometry1999` | No | `10.1007/s100520000319` | CERN CDS PDF resolves | Match to Crossref | 2000 | PASS, orphan warning |
| `LEPEWWG2006` | No | `10.1016/j.physrep.2005.12.006` | `hep-ex/0509008` resolves | Match to Crossref | 2006 | PASS, orphan warning |
| `OPALZedometry2000` | No | `10.1007/s100520100627` | `hep-ex/0012018` resolves | Match to Crossref; quotation style around Zedometry is non-substantive | 2001 | PASS, orphan warning |
| `L3ZPole2000` | No | `10.1007/s100520050001` | `hep-ex/0002046` resolves | Match to Crossref | 2000 | PASS, orphan warning |
| `BaikovChetyrkinKuehn2010` | No | `10.1103/PhysRevLett.104.132004` | `1001.3606` resolves | Crossref title is the same record with MathML; BibTeX title is a citeproc-safe plain-text rendering | 2010 | PASS, orphan warning |
| `BaikovChetyrkinKuehnRittinger2012` | No | `10.1103/PhysRevLett.108.222003` | `1201.5804` resolves | Crossref title is the same record with MathML; BibTeX title is a citeproc-safe plain-text rendering | 2012 | PASS, orphan warning |
| `PDGQCD2025` | No | none | PDG 2025 QCD PDF resolves | URL/source are consistent with the PDG QCD review entry | 2025 | PASS, orphan warning |
| `Farhi1977Thrust` | No | `10.1103/PhysRevLett.39.1587` | DOI URL redirects to APS publisher, which returned HTTP 403 to the validator user agent | Crossref identifies the DOI as the same author, journal, pages, and year; Crossref expands the title to "Quantum Chromodynamics Test for Jets" | 1977 | PASS, orphan warning |
| `ALEPHQCD2004` | No | `10.1140/epjc/s2004-01891-4` | CERN CDS PDF resolves | Crossref title is the same record with rendered math; BibTeX title is a citeproc-safe plain-text rendering | 2004 | PASS, orphan warning |
| `OPALEventShapes2005` | No | `10.1140/epjc/s2005-02120-6` | `hep-ex/0503051` resolves | Crossref title is the same record with rendered math; BibTeX title is a citeproc-safe plain-text rendering | 2005 | PASS, orphan warning |
| `OPALEventShapesNNLO2011` | No | `10.1140/epjc/s10052-011-1733-z` | `1101.1470` resolves | Crossref title is the same record with rendered math; BibTeX title is a citeproc-safe plain-text rendering | 2011 | PASS, orphan warning |
| `RivetMCLeadJetUEInfo` | No | none | GitLab raw URL resolves | Raw metadata source supports the cited analysis-info-file entry | 2026 | PASS, orphan warning |

## External Validation Sources Queried

- Crossref DOI metadata:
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
- arXiv abstract pages:
  - `https://arxiv.org/abs/hep-ex/0509008`
  - `https://arxiv.org/abs/hep-ex/0012018`
  - `https://arxiv.org/abs/hep-ex/0002046`
  - `https://arxiv.org/abs/1001.3606`
  - `https://arxiv.org/abs/1201.5804`
  - `https://arxiv.org/abs/hep-ex/0503051`
  - `https://arxiv.org/abs/1101.1470`
- Publisher, CDS, PDG, and Rivet URLs:
  - `https://cds.cern.ch/record/396345/files/ep-99-104.pdf`
  - `https://pdg.lbl.gov/2025/reviews/rpp2025-rev-qcd.pdf`
  - `https://doi.org/10.1103/PhysRevLett.39.1587`
  - `https://cds.cern.ch/record/690637/files/ep-2003-084.pdf`
  - `https://gitlab.com/hepcedar/rivet/-/raw/release-4-1-x/analyses/pluginMC/MC_LEADJETUE.info`

The APS/Physical Review Letters DOI URL for `Farhi1977Thrust` returned HTTP
403 from the final publisher landing page to this validator user agent. I did
not classify this as an unresolved DOI because Crossref resolves the DOI to
the expected author, journal, pages, and year, and the entry is orphaned in the
v4 note.

## Findings

No Category A findings.

No Category B findings.

Category C / warnings:

- All 12 entries in `references.bib` are orphaned in
  `ANALYSIS_NOTE_4b_v4.md`. The validator template marks orphaned entries as
  warning only.
- `ANALYSIS_NOTE_4b_v4.md` contains no bracketed bibliography citations. This
  is not a missing-entry failure, but content reviewers should separately
  assess whether the status-only v4 note intentionally has no bibliography
  citations.
- `RivetMCLeadJetUEInfo` cites a GitLab branch raw URL rather than a
  commit-pinned URL. The source resolves, so this is not blocking, but a
  commit-pinned URL would be more reproducible if retained in a future note.
- The `Farhi1977Thrust` DOI resolver path reaches the correct DOI metadata in
  Crossref, but the APS landing page returned HTTP 403 to this validator user
  agent. Because the entry is orphaned and Crossref validates the DOI metadata,
  this is recorded as a non-blocking warning only.

## Final Recommendation

**PASS.** No Category A or Category B citation-integrity issues were found.

Category counts:

- Category A: 0
- Category B: 0
- Category C: 4
