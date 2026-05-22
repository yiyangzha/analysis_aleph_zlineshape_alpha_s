# Phase 4a BibTeX Validation

Validator: Phase 4a BibTeX validator  
Timestamp: 2026-05-22T23:03:07Z  
Inputs:
- `phase4_inference/4a_expected/outputs/references.bib`
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v1.md`
- `phase1_strategy/outputs/STRATEGY.md`

## Verdict

**FAIL: not PASS.** The citation coverage checks pass, but the bibliography has one Category A metadata mismatch and two Category B metadata completeness issues.

## Citation Coverage

Extracted Pandoc bibliography citations from the AN markdown, excluding figure/table/equation cross-references inside image captions.

| Key | AN citation lines | Matching BibTeX entry | Status |
| --- | --- | --- | --- |
| `ALEPHZedometry1999` | 22, 284, 513 | yes | See A1 |
| `LEPEWWG2006` | 22, 149, 284, 513 | yes | OK |
| `BaikovChetyrkinKuehn2010` | 22, 182, 294, 513 | yes | OK |
| `BaikovChetyrkinKuehnRittinger2012` | 22, 182, 294, 513 | yes | OK |
| `PDGQCD2025` | 22, 182, 294, 513 | yes | OK |
| `OPALZedometry2000` | 513 | yes | See B1 |
| `L3ZPole2000` | 513 | yes | See B2 |

Coverage summary:
- 21 bibliography citation occurrences.
- 7 unique bibliography keys.
- 0 cited keys missing from `references.bib`.
- 0 orphaned BibTeX entries.
- 0 duplicate BibTeX keys.

## Formatting Checks

| Check | Result | Evidence |
| --- | --- | --- |
| Valid BibTeX entry type | PASS | Entries use `@techreport`, `@article`, and `@misc`. |
| Required fields present | PASS | Every entry has `author`, `title`, `year`, and at least one of `journal`, `booktitle`, `eprint`, `doi`, or `url`. |
| Duplicate keys | PASS | No duplicate key found. |
| AN keys present in BibTeX | PASS | All 7 unique AN citation keys have entries. |
| Orphaned entries | PASS | No orphaned entries found. |
| No LaTeX math in titles | PASS | No title contains `$...$`, `\alpha`, `\mathrm`, or similar LaTeX math commands. |
| Collaboration author field present where needed | PASS | ALEPH, LEP EWWG/SLD, OPAL, L3, and PDG entries use collaboration/group author fields. |

## Per-Entry External Validation

| Key | DOI | arXiv | URL/record checked | Title/year comparison | Status |
| --- | --- | --- | --- | --- | --- |
| `ALEPHZedometry1999` | Missing in BibTeX; published DOI verified as `10.1007/s100520000319` | none | `https://cds.cern.ch/record/396345`, `https://cds.cern.ch/record/396345/files/ep-99-104.pdf`, DOI metadata | BibTeX title is `Precise determination of the Z resonance parameters at LEP: Zedometry`; official CDS and DOI title is `Measurement of the Z Resonance Parameters at LEP`. BibTeX year 1999 matches the CERN report context; DOI publication metadata is 2000. | **A1** |
| `LEPEWWG2006` | `10.1016/j.physrep.2005.12.006` | `hep-ex/0509008` | `https://doi.org/10.1016/j.physrep.2005.12.006`, `https://arxiv.org/abs/hep-ex/0509008` | DOI metadata title `Precision electroweak measurements on the Z resonance`, journal `Physics Reports`, volume 427, pages 257-454, issued 2006. arXiv title and collaboration author list are consistent. | OK |
| `OPALZedometry2000` | Missing in BibTeX; published DOI verified as `10.1007/s100520100627` | `hep-ex/0012018` | `https://arxiv.org/abs/hep-ex/0012018`, DOI metadata | arXiv title matches the BibTeX title after normalizing quotation marks around `Zedometry`; arXiv year 2000 is plausible. DOI metadata gives published title `Precise determination of the Z resonance parameters at LEP: "Zedometry"`, EPJ C 19, pages 587-651, issued 2001. | **B1** |
| `L3ZPole2000` | Missing in BibTeX; published DOI verified as `10.1007/s100520050001` | `hep-ex/0002046` | `https://arxiv.org/abs/hep-ex/0002046`, DOI metadata | arXiv and DOI titles match the BibTeX title. DOI metadata gives EPJ C 16, pages 1-40, issued 2000. | **B2** |
| `BaikovChetyrkinKuehn2010` | `10.1103/PhysRevLett.104.132004` | `1001.3606` | DOI CSL metadata through `https://doi.org/10.1103/PhysRevLett.104.132004`, `https://arxiv.org/abs/1001.3606` | DOI and arXiv identify Baikov, Chetyrkin, and Kuehn, PRL 104, article 132004, 2010. BibTeX title is a plain-text normalized form of the DOI/arXiv title with `alpha-s-four` instead of math. | OK |
| `BaikovChetyrkinKuehnRittinger2012` | `10.1103/PhysRevLett.108.222003` | `1201.5804` | DOI CSL metadata through `https://doi.org/10.1103/PhysRevLett.108.222003`, `https://arxiv.org/abs/1201.5804` | DOI and arXiv identify Baikov, Chetyrkin, Kuehn, and Rittinger, PRL 108, article 222003, 2012. BibTeX title is a plain-text normalized form of the DOI/arXiv title with `O(alpha-s-four)` and `Z-Decays` instead of math. | OK |
| `PDGQCD2025` | none | none | `https://pdg.lbl.gov/2025/reviews/rpp2025-rev-qcd.pdf` | Official PDG 2025 review PDF title is `Quantum Chromodynamics`; BibTeX title and year match the cited PDG review URL. | OK |

Notes on DOI validation:
- Elsevier DOI `10.1016/j.physrep.2005.12.006` resolved through `doi.org` to the Elsevier record with HTTP 200 and matching metadata.
- APS DOI content negotiation returned matching CSL metadata for both PRL entries. Direct non-browser `curl -L` requests reached `link.aps.org` but returned HTTP 403, which is an access/bot response after successful DOI resolution, not a nonexistent DOI. The corresponding arXiv records also list the same DOI metadata.
- Springer DOI metadata was used to verify the published OPAL, L3, and ALEPH records.

## Findings

### A1 - `ALEPHZedometry1999` title does not match the official record

Category: **A - Must resolve**

The BibTeX key, author, report number, and URL identify the ALEPH CERN report `CERN-EP-99-104`, but the title in `references.bib` is `Precise determination of the Z resonance parameters at LEP: Zedometry`. The official CERN Document Server record at `https://cds.cern.ch/record/396345` and the published DOI metadata for `10.1007/s100520000319` give the title as `Measurement of the Z Resonance Parameters at LEP`.

This is an automatic Category A under the validator prompt because the BibTeX title does not match the paper at the URL/official record. It also appears to duplicate the OPAL Zedometry title.

### B1 - `OPALZedometry2000` omits published DOI and journal metadata

Category: **B - Should address**

The arXiv record `https://arxiv.org/abs/hep-ex/0012018` resolves and matches the cited OPAL paper. However, a published DOI exists: `10.1007/s100520100627`. DOI metadata gives EPJ C 19, pages 587-651, issued 2001. The current `@article` entry has no `doi`, `journal`, `volume`, or `pages`.

The entry is not fabricated and the arXiv link is valid, but the missing published metadata is a Category B issue under the validator prompt's `missing DOI when one exists` rule.

### B2 - `L3ZPole2000` omits published DOI and journal metadata

Category: **B - Should address**

The arXiv record `https://arxiv.org/abs/hep-ex/0002046` resolves and matches the cited L3 paper. However, a published DOI exists: `10.1007/s100520050001`. DOI metadata gives EPJ C 16, pages 1-40, issued 2000. The current `@article` entry has no `doi`, `journal`, `volume`, or `pages`.

The entry is not fabricated and the arXiv link is valid, but the missing published metadata is a Category B issue under the validator prompt's `missing DOI when one exists` rule.

## Strategy Cross-Check

The Phase 1 strategy cites the same source set used in the Phase 4a AN:
- ALEPH same-experiment Z-resonance result.
- LEP EWWG/SLD precision electroweak Z-resonance combination.
- OPAL final Zedometry method-context reference.
- L3 Z cross-section and forward-backward-asymmetry reference.
- Baikov, Chetyrkin, Kuehn 2010 QCD correction source.
- Baikov, Chetyrkin, Kuehn, Rittinger 2012 hadronic Z-decay QCD correction source.
- PDG QCD 2025 review.

The Phase 4a bibliography covers all of these strategy references, but the ALEPH entry must be repaired before the bibliography can pass.
