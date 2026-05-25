# Phase 4b BibTeX Validation: ANALYSIS_NOTE_4b_v7

Session: `20260525T`

Validator role definition: `/sandbox/work/jfc/src/agents/bibtex_validator.md`

Model limitation: repository instructions require `model: "opus"` for review agents. This API invocation does not expose model selection to the validator; standards were not relaxed.

Inputs:
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v7.md`
- `phase4_inference/4b_partial/outputs/references.bib`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v7.pdf`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v7.log`

## Verdict

**FAIL for bibliography validation until Category A issue A1 is fixed.**

The active citations in `ANALYSIS_NOTE_4b_v7.md` are internally consistent: the note cites only `ALEPHZedometry1999`, that key exists in `references.bib`, and its DOI metadata matches the ALEPH Z lineshape record.

The full bibliography still contains one incorrect uncited entry. The validator role requires every `.bib` entry to be checked, so this remains a blocking bibliography issue even though it does not affect the currently rendered v7 note text.

## Category A Findings

### A1. `Farhi1977Thrust` title does not match DOI metadata

The BibTeX entry says:

`title = "A QCD Test for Jets"`

The DOI `10.1103/PhysRevLett.39.1587` resolves through Crossref to the official title:

`Quantum Chromodynamics Test for Jets`

This is a title mismatch for an identified DOI record, which is an automatic Category A red flag under the BibTeX validator prompt. Fix by either correcting the title in `references.bib` or removing the orphaned entry if it is not needed by the note.

## Category B Findings

None.

## Category C Findings

### C1. Orphaned bibliography entries

The note cites only `ALEPHZedometry1999`. The following entries are present in `references.bib` but are not cited in `ANALYSIS_NOTE_4b_v7.md`:

`LEPEWWG2006`, `OPALZedometry2000`, `L3ZPole2000`, `BaikovChetyrkinKuehn2010`, `BaikovChetyrkinKuehnRittinger2012`, `PDGQCD2025`, `Farhi1977Thrust`, `ALEPHQCD2004`, `OPALEventShapes2005`, `OPALEventShapesNNLO2011`, `RivetMCLeadJetUEInfo`.

Orphans are warning-only under the role definition. This warning does not replace A1, because A1 is a metadata mismatch in one of the orphaned entries.

## Checks Performed

- Citation extraction from markdown found only `ALEPHZedometry1999`.
- Every cited key has a matching BibTeX entry.
- No duplicate BibTeX keys were found.
- All entries have a valid BibTeX type and include author, title, year, and at least one journal, DOI, arXiv eprint, or URL field.
- No BibTeX title fields contain `$...$` math or LaTeX commands such as `\alpha`, `\sqrt`, or `\mathrm`.
- `ANALYSIS_NOTE_4b_v7.log` contains no citation warnings, undefined references, LaTeX errors, or fatal errors matching the validation grep.
- `ANALYSIS_NOTE_4b_v7.pdf` exists and is recognized as a PDF document.

## Per-Entry Validation Table

| Key | DOI | arXiv | Title match | Year | Status |
|---|---|---|---|---|---|
| `ALEPHZedometry1999` | `10.1007/s100520000319` | none | Yes. Crossref title matches after capitalization normalization. | 2000 | PASS; cited by v7 note. |
| `LEPEWWG2006` | `10.1016/j.physrep.2005.12.006` | `hep-ex/0509008` | Yes. DOI and arXiv records match. | 2006 | C: orphan only. |
| `OPALZedometry2000` | `10.1007/s100520100627` | `hep-ex/0012018` | Yes. DOI/arXiv title matches after quote and capitalization normalization. | 2001 | C: orphan only. |
| `L3ZPole2000` | `10.1007/s100520050001` | `hep-ex/0002046` | Yes. DOI and arXiv records match. | 2000 | C: orphan only. |
| `BaikovChetyrkinKuehn2010` | `10.1103/PhysRevLett.104.132004` | `1001.3606` | Yes after math-to-plain-text normalization. | 2010 | C: orphan only. |
| `BaikovChetyrkinKuehnRittinger2012` | `10.1103/PhysRevLett.108.222003` | `1201.5804` | Yes after math-to-plain-text normalization. | 2012 | C: orphan only. |
| `PDGQCD2025` | none | none | URL resolves to a PDF; title is plausible for the PDG QCD review. | 2025 | C: orphan only. |
| `Farhi1977Thrust` | `10.1103/PhysRevLett.39.1587` | none | **No. DOI title is `Quantum Chromodynamics Test for Jets`; BibTeX says `A QCD Test for Jets`.** | 1977 | **A: fix title or remove entry.** |
| `ALEPHQCD2004` | `10.1140/epjc/s2004-01891-4` | none | Yes after math-to-plain-text normalization. | 2004 | C: orphan only. |
| `OPALEventShapes2005` | `10.1140/epjc/s2005-02120-6` | `hep-ex/0503051` | Yes after math-to-plain-text normalization. | 2005 | C: orphan only. |
| `OPALEventShapesNNLO2011` | `10.1140/epjc/s10052-011-1733-z` | `1101.1470` | Yes after math-to-plain-text normalization. | 2011 | C: orphan only. |
| `RivetMCLeadJetUEInfo` | none | none | URL resolves and page content matches Rivet MC_LEADJETUE metadata. | 2026 | C: orphan only. |

## External Resolution Notes

DOI metadata was checked through Crossref and `doi.org` redirects. Springer and Elsevier DOI redirects returned HTTP 200 publisher pages. APS DOI redirects reached the correct APS DOI URLs but automated HTTP returned 403 from the publisher; Crossref metadata and arXiv records, where present, were used to verify the APS entries.

URL-only entries were checked by direct HTTP GET:
- `https://pdg.lbl.gov/2025/reviews/rpp2025-rev-qcd.pdf` returned HTTP 200 and PDF content.
- `https://gitlab.com/hepcedar/rivet/-/raw/release-4-1-x/analyses/pluginMC/MC_LEADJETUE.info` returned HTTP 200 and MC_LEADJETUE metadata.
