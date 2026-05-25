# Phase 4b v7 Focused BibTeX Validation Re-Review

Role: BibTeX validator  
Artifact set: `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v7.md` and `phase4_inference/4b_partial/outputs/references.bib`  
Package commit under review: `165cde5`  
Verdict: **PASS** for focused citation and BibTeX validation

## Scope

This re-review follows `agents/bibtex_validator.md`. It checks the cited keys
in `ANALYSIS_NOTE_4b_v7.md`, the full `references.bib` file, the prior
`Farhi1977Thrust` title-mismatch concern, and the new
`CODATA2018Constants` entry. It does not review physics content, PDF
typesetting, plot rendering, or the Phase 4b human-gate decision.

## Process Notes

- `rg` is not installed in this container, so citation extraction used local
  full-file parser checks and `grep`.
- The interface does not expose a separate subagent/model selection control;
  this report applies the BibTeX validator role definition directly.
- No analysis note, bibliography, PDF, TeX, figure, result, or source file was
  modified by this review.

## Inputs Read

- `agents/bibtex_validator.md`
- `methodology/analysis-note.md`, bibliography requirements
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v7.md`
- `phase4_inference/4b_partial/outputs/references.bib`

## Citation Extraction

Literal Pandoc bibliography citations in `ANALYSIS_NOTE_4b_v7.md`:

| Key | AN locations | Present in `references.bib` |
|---|---:|---|
| `ALEPHZedometry1999` | lines 18 and 111 | Yes |
| `CODATA2018Constants` | line 113 | Yes |

Parser checks found:

| Check | Result |
|---|---:|
| Cited BibTeX keys | 2 |
| Bibliography entries | 13 |
| Missing cited keys | 0 |
| Duplicate BibTeX keys | 0 |
| Orphaned entries | 11 |
| Entries missing `author`, `title`, or `year` | 0 |
| Entries missing all of `journal`, `booktitle`, `eprint`, `doi`, `url` | 0 |
| Title fields containing `$...$` or LaTeX math commands | 0 |

The 11 orphaned entries are warnings only under the BibTeX validator role.

## Per-Entry Validation Table

| Key | DOI | arXiv | Title match | Year | Status |
|---|---|---|---|---:|---|
| `ALEPHZedometry1999` | `10.1007/s100520000319` | None | Match against DOI metadata and CERN CDS record title `Measurement of the Z Resonance Parameters at LEP` | 2000 | PASS, cited |
| `LEPEWWG2006` | `10.1016/j.physrep.2005.12.006` | `hep-ex/0509008` | Match against arXiv title `Precision Electroweak Measurements on the Z Resonance`; DOI resolves to Physics Reports 427, 257-454 | 2006 | PASS, orphan warning |
| `OPALZedometry2000` | `10.1007/s100520100627` | `hep-ex/0012018` | Match against DOI/arXiv title `Precise Determination of the Z Resonance Parameters at LEP : Zedometry` after punctuation normalization | 2001 | PASS, orphan warning |
| `L3ZPole2000` | `10.1007/s100520050001` | `hep-ex/0002046` | Match against DOI/arXiv title `Measurements of Cross Sections and Forward-Backward Asymmetries at the Z Resonance and Determination of Electroweak Parameters` | 2000 | PASS, orphan warning |
| `BaikovChetyrkinKuehn2010` | `10.1103/PhysRevLett.104.132004` | `1001.3606` | Normalized match; BibTeX uses citeproc-safe `alpha-s-four` for source title `alpha_s^4` | 2010 | PASS, orphan warning |
| `BaikovChetyrkinKuehnRittinger2012` | `10.1103/PhysRevLett.108.222003` | `1201.5804` | Normalized match; BibTeX uses citeproc-safe `O(alpha-s-four)` for source title with math | 2012 | PASS, orphan warning |
| `PDGQCD2025` | None | None | URL resolves to PDG 2025 QCD review PDF | 2025 | PASS, orphan warning |
| `Farhi1977Thrust` | `10.1103/PhysRevLett.39.1587` | None | Exact DOI metadata match: `Quantum Chromodynamics Test for Jets` | 1977 | PASS, orphan warning |
| `CODATA2018Constants` | `10.1103/RevModPhys.93.025010` | None | Exact DOI/NIST match: `CODATA recommended values of the fundamental physical constants: 2018` | 2021 | PASS, cited |
| `ALEPHQCD2004` | `10.1140/epjc/s2004-01891-4` | None | Match against CERN CDS title after `e+e-` and energy-format normalization | 2004 | PASS, orphan warning |
| `OPALEventShapes2005` | `10.1140/epjc/s2005-02120-6` | `hep-ex/0503051` | Match against arXiv title after `e+e- -> hadrons`, `91-209 GeV`, and `alpha_s` normalization | 2005 | PASS, orphan warning |
| `OPALEventShapesNNLO2011` | `10.1140/epjc/s10052-011-1733-z` | `1101.1470` | Match against DOI/arXiv title after alpha and sqrt notation normalization | 2011 | PASS, orphan warning |
| `RivetMCLeadJetUEInfo` | None | None | URL resolves to `MC_LEADJETUE` info file with matching name, status, and lifetime-threshold text | 2026 | PASS, orphan warning |

## Focused Checks

### `Farhi1977Thrust`

The prior failure does not reproduce. DOI content negotiation for
`https://doi.org/10.1103/PhysRevLett.39.1587` returns the title
`Quantum Chromodynamics Test for Jets`, author Edward Farhi, year 1977,
journal Physical Review Letters, volume 39, pages 1587-1588. The local
BibTeX entry title is exactly `Quantum Chromodynamics Test for Jets`.

Status: **PASS**.

### `CODATA2018Constants`

The entry is a real CODATA 2018 constants reference. NIST lists the paper as
`CODATA Recommended Values of the Fundamental Physical Constants: 2018`,
authors Eite Tiesinga, Peter Mohr, David B. Newell, and Barry Taylor, journal
Reviews of Modern Physics, DOI `10.1103/RevModPhys.93.025010`. DOI content
negotiation resolves the same title, author list, journal, volume 93, article
025010, and year 2021.

The reference supports the alpha(0)/electron-mass provenance used in the note:
NIST's CODATA 2018 archive lists the fine-structure constant, inverse
fine-structure constant, electron mass, and electron mass energy equivalent.
The checked archive rows include inverse fine-structure constant
`137.035 999 084`, electron mass `9.109 383 7015 e-31 kg`, and electron mass
energy equivalent `0.510 998 950 00 MeV`.

Status: **PASS**.

## Link Sources Checked

- DOI resolver content negotiation for all DOI-bearing entries:
  `https://doi.org/{doi}`
- arXiv API for `hep-ex/0509008`, `hep-ex/0012018`, `hep-ex/0002046`,
  `1001.3606`, `1201.5804`, `hep-ex/0503051`, and `1101.1470`
- CERN CDS records:
  `https://cds.cern.ch/record/396345` and
  `https://cds.cern.ch/record/690637`
- NIST CODATA publication page:
  `https://www.nist.gov/publications/codata-recommended-values-fundamental-physical-constants-2018`
- NIST CODATA 2018 constants archive:
  `https://physics.nist.gov/cuu/Constants/ArchiveASCII/allascii_2018.txt`
- PDG 2025 QCD review PDF:
  `https://pdg.lbl.gov/2025/reviews/rpp2025-rev-qcd.pdf`
- Rivet raw info file:
  `https://gitlab.com/hepcedar/rivet/-/raw/release-4-1-x/analyses/pluginMC/MC_LEADJETUE.info`

## Findings

### Category A

None.

### Category B

None.

### Category C

1. The v7 bibliography contains 11 orphaned entries not cited by
   `ANALYSIS_NOTE_4b_v7.md`: `ALEPHQCD2004`,
   `BaikovChetyrkinKuehn2010`, `BaikovChetyrkinKuehnRittinger2012`,
   `Farhi1977Thrust`, `L3ZPole2000`, `LEPEWWG2006`,
   `OPALEventShapes2005`, `OPALEventShapesNNLO2011`,
   `OPALZedometry2000`, `PDGQCD2025`, and `RivetMCLeadJetUEInfo`.
   This is a warning only; it does not block Phase 4b v7 because every cited
   key is present and valid.

## Final Recommendation

**PASS** for the focused Phase 4b v7 BibTeX validation re-review.

This pass is limited to citation integrity and bibliography metadata. It does
not authorize the human gate, full unblinding, Phase 4c, or final physics
results.
