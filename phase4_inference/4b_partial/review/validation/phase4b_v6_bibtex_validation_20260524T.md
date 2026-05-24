# Phase 4b v6 BibTeX Validation

Role: BibTeX validator  
Artifact set: `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v6.md` and `phase4_inference/4b_partial/outputs/references.bib`  
Prior validation consulted: `phase4_inference/4b_partial/review/validation/phase4b_v5_bibtex_validation_20260524T.md`  
Verdict: **PASS** for citation integrity only

## Compatibility and Process Notes

Repository process instructions require analysis subagents to be spawned with
`model: "opus"`. This interface does not expose an opus model override, so this
validation used the inherited available model, as instructed by the user.

This interface also does not expose the subagent Read tool, and `rg` is not
installed in the container. I therefore used full-file local reads/parsers and
`pixi run py` standard-library checks. The local `agents/` directory is empty,
so I read the governing role template from
`/sandbox/work/jfc/src/agents/bibtex_validator.md`.

The reviewed analysis artifacts were not edited. This report and the matching
session log are the only files written.

## Inputs Checked

- `/sandbox/work/jfc/src/agents/bibtex_validator.md`
- `methodology/analysis-note.md`
- `phase4_inference/4b_partial/outputs/references.bib`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v6.md`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v6.pdf` existence checked; PDF was not needed for citation-key extraction
- `phase4_inference/4b_partial/review/validation/phase4b_v5_bibtex_validation_20260524T.md`

## Local Consistency Checks

| Check | Result |
|---|---|
| v6 markdown SHA256 | `375279d930a7769a42a884223586cf2fafc6b3634e9f36c9a0f836d080941a66` |
| `references.bib` SHA256 | `40a73e7ecb30a8da23d6cfd258b1a1bdfcd33cbb5ea5ff6cec3a41f1c274a4c6` |
| BibTeX entries parsed | 12 |
| Valid BibTeX entry types | All entries are `@article` or `@misc` |
| Duplicate keys | None |
| Literal `[@` bibliography citations in AN v6 | 0 |
| `nocite` declarations | 0 |
| Real bibliography citation keys used in AN v6 | 0 unique keys |
| Cited keys missing from `references.bib` | None |
| Orphaned bibliography entries | 12 warning-only entries |
| Entries missing `author`, `title`, or `year` | None |
| Entries missing all publication locators | None |
| Title fields containing LaTeX math commands or `$...$` | None |
| Future years | None; `RivetMCLeadJetUEInfo` uses 2026, matching the current calendar year |

`ANALYSIS_NOTE_4b_v6.md` declares `bibliography: references.bib` but contains
no bracketed Pandoc bibliography citations of the form `[@key]`. The only
`@...` occurrences in the markdown are table/figure cross-references such as
`@tbl:v6-global-guards`, `@tbl:v6-row-candidates`,
`@tbl:v6-covariance-diagnostics`, and `@tbl:v6-blocker-matrix`.

Because v6 cites no bibliography keys, all 12 BibTeX records are orphaned in
this note version. The validator prompt treats orphaned entries as warnings
only unless there is an actual citation-integrity failure.

## Per-Entry Validation Table

| Key | Cited in v6 | DOI | arXiv/URL validation | Title/year validation | Status |
|---|---:|---|---|---|---|
| `ALEPHZedometry1999` | No | `10.1007/s100520000319` resolves through DOI and Crossref | CERN CDS PDF resolves | Crossref title and year match | PASS, orphan warning |
| `LEPEWWG2006` | No | `10.1016/j.physrep.2005.12.006` resolves through DOI and Crossref | `hep-ex/0509008` arXiv page resolves | Crossref title and year match | PASS, orphan warning |
| `OPALZedometry2000` | No | `10.1007/s100520100627` resolves through DOI and Crossref | `hep-ex/0012018` arXiv page resolves | Crossref title/year match; quotation styling differs only typographically | PASS, orphan warning |
| `L3ZPole2000` | No | `10.1007/s100520050001` resolves through DOI and Crossref | `hep-ex/0002046` arXiv page resolves | Crossref title and year match | PASS, orphan warning |
| `BaikovChetyrkinKuehn2010` | No | `10.1103/PhysRevLett.104.132004` resolves in Crossref; APS landing page returns HTTP 403 to this validator user agent | `1001.3606` arXiv page resolves | Same DOI/year; BibTeX uses citeproc-safe plain-text math rendering | PASS, orphan warning |
| `BaikovChetyrkinKuehnRittinger2012` | No | `10.1103/PhysRevLett.108.222003` resolves in Crossref; APS landing page returns HTTP 403 to this validator user agent | `1201.5804` arXiv page resolves | Same DOI/year; BibTeX uses citeproc-safe plain-text math rendering | PASS, orphan warning |
| `PDGQCD2025` | No | none | PDG 2025 QCD PDF resolves | URL/source are consistent with the PDG QCD review entry | PASS, orphan warning |
| `Farhi1977Thrust` | No | `10.1103/PhysRevLett.39.1587` resolves in Crossref; APS landing page returns HTTP 403 to this validator user agent | DOI URL redirects to APS, which returns HTTP 403 | Crossref identifies the same author, journal, pages, DOI, and year; title expansion from QCD to Quantum Chromodynamics is non-blocking for an orphaned entry | PASS, orphan warning |
| `ALEPHQCD2004` | No | `10.1140/epjc/s2004-01891-4` resolves through DOI and Crossref | CERN CDS PDF resolves | Same record; BibTeX uses citeproc-safe plain-text math rendering | PASS, orphan warning |
| `OPALEventShapes2005` | No | `10.1140/epjc/s2005-02120-6` resolves through DOI and Crossref | `hep-ex/0503051` arXiv page resolves | Same record; BibTeX uses citeproc-safe plain-text math rendering | PASS, orphan warning |
| `OPALEventShapesNNLO2011` | No | `10.1140/epjc/s10052-011-1733-z` resolves through DOI and Crossref | `1101.1470` arXiv page resolves | Same record; BibTeX uses citeproc-safe plain-text math rendering | PASS, orphan warning |
| `RivetMCLeadJetUEInfo` | No | none | GitLab raw URL resolves | Raw metadata source supports the analysis-info-file entry | PASS, orphan warning |

## External Validation Sources Queried

Crossref DOI metadata was queried for all DOI-bearing entries:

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

Additional source checks included DOI resolver URLs, arXiv abstract pages,
CERN CDS PDFs, the PDG 2025 QCD PDF, and the Rivet GitLab raw metadata URL
listed in the BibTeX entries.

## Findings

No Category A findings.

No Category B findings.

Category C / warnings:

- All 12 entries in `references.bib` are orphaned in
  `ANALYSIS_NOTE_4b_v6.md`. This is warning-only under the validator prompt.
- `ANALYSIS_NOTE_4b_v6.md` contains no bracketed bibliography citations
  despite declaring `bibliography: references.bib`. This is not a missing-key
  failure, but content reviewers should separately decide whether the
  status-only v6 note intentionally has no bibliography citations.
- `RivetMCLeadJetUEInfo` cites a GitLab branch raw URL rather than a
  commit-pinned URL. The source resolves, so this is not blocking.
- APS/Physical Review Letters DOI landing pages returned HTTP 403 to this
  validator user agent for PRL entries. Crossref metadata and arXiv pages
  validate the affected records where arXiv IDs are present, and all affected
  entries are orphaned in v6, so this is non-blocking.

## Final Recommendation

**PASS.** No Category A or Category B citation-integrity issues were found.

Category counts:

- Category A: 0
- Category B: 0
- Category C: 4

Human gate and Phase 4c remain blocked. This BibTeX validator report does not
authorize the human gate, does not authorize unblinding, and does not authorize
Phase 4c. Advancement requires the full Phase 4b v6 review/arbiter process and
explicit human approval where applicable.
