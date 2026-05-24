# BibTeX Validator Session Log: Phase 4a v4

Session: `bibtex_validator_4a_v4_20260524T`  
Role: BibTeX validator  
Artifacts: `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v4.md`, `phase4_inference/4a_expected/outputs/references.bib`, `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v4.log`

## Process Notes

- Read `/sandbox/work/jfc/src/agents/bibtex_validator.md` and followed the BibTeX validator role template.
- Repository instructions request `model: "opus"` for analysis subagents, but this spawn interface exposes no opus override. Validation proceeded with the available inherited model and this limitation is recorded here and in the review artifact.
- Confirmed the working tree was initially clean from `git status --short`.
- `rg` is unavailable in this container, so local extraction used Pixi-backed Python and standard shell tools.
- Did not modify files outside the requested write scope.

## Local Checks Run

- Parsed `references.bib`: 12 entries, no duplicate keys.
- Extracted true citation keys from `ANALYSIS_NOTE_4a_v4.md`, excluding Pandoc cross-references with prefixes such as `fig:`, `tbl:`, and `eq:`.
- Found seven real cited keys: `ALEPHQCD2004`, `ALEPHZedometry1999`, `Farhi1977Thrust`, `LEPEWWG2006`, `OPALEventShapes2005`, `OPALEventShapesNNLO2011`, and `RivetMCLeadJetUEInfo`.
- Found no missing cited keys.
- Found five orphaned entries: `BaikovChetyrkinKuehn2010`, `BaikovChetyrkinKuehnRittinger2012`, `L3ZPole2000`, `OPALZedometry2000`, and `PDGQCD2025`.
- Checked title fields for `$...$`, LaTeX commands, and obvious citeproc-breaking math: none found.
- Checked required BibTeX fields: no entries missing author/title/year or all locator fields.
- Grepped the AN v4 compile log for citation/undefined-reference warnings: none found.

## External Checks Run

- Queried Crossref DOI metadata for all DOI-bearing entries.
- Queried arXiv abstract pages for `hep-ex/0509008`, `hep-ex/0012018`, `hep-ex/0002046`, `1001.3606`, `1201.5804`, `hep-ex/0503051`, and `1101.1470`.
- Checked CERN CDS pages and PDFs for ALEPH Zedometry and ALEPH QCD entries.
- Checked the PDG 2025 QCD review PDF URL.
- Checked the Rivet `MC_LEADJETUE.info` raw GitLab URL and verified the file contains the stable-particle threshold context.
- Performed a sampled INSPIRE DOI API lookup for `10.1007/s100520000319`, which matched the ALEPH Z-resonance record. A bulk INSPIRE API query was slow and was stopped; no BibTeX entry contains an INSPIRE URL requiring URL-field validation.

## Outcome

Wrote `phase4_inference/4a_expected/review/validation/analysis_note_4a_v4_bibtex_validation_20260524T.md`.

Recommendation: PASS for citation integrity only. No Category A or Category B BibTeX blockers remain. Category C warnings are orphaned valid entries, non-pinned Rivet branch URL, and intentional plain-text math in titles.
