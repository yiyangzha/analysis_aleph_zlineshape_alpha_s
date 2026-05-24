# Phase 4a v5 BibTeX Validation

Validator: Phase 4a v5 BibTeX validator  
Date: 2026-05-24  
Target note: `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v5.md`  
Target bibliography: `phase4_inference/4a_expected/outputs/references.bib`  
Compile log: `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v5.log`

## Verdict

PASS.

No Category A or Category B citation, metadata, DOI/arXiv, or citeproc-rendering issues were found. The only findings are Category C warnings for orphaned bibliography entries that are not cited by the v5 note.

## Limitations

- The orchestrator specification requests subagents with `model: "opus"`, but this validator session did not expose a spawn API or model override. I proceeded with the inherited model as instructed by the user prompt.
- The requested Read tool is not available in this environment. I used full-file shell/Python reads as a safe fallback and did not read executor artifacts in partial chunks for validation decisions.
- Direct `https://doi.org/10.1103/PhysRevLett.39.1587` retrieval returned HTTP 403 from the publisher path in the Python URL check. The Farhi entry was therefore validated through Crossref DOI metadata plus INSPIRE-HEP, which matches the BibTeX title, author, DOI, publication year, and journal coordinates.
- PDF URLs were checked for successful resolution and PDF-like content. I did not parse full PDF text for title matching because DOI/arXiv/INSPIRE metadata provided the bibliographic validation source.

## Checks Run

- Extracted every Markdown citation matching `[@key]` from the v5 note.
- Parsed every BibTeX entry and checked entry type, required fields, duplicate keys, locator fields, title math safety, and year plausibility.
- Compared cited keys against bibliography keys.
- Checked orphaned bibliography entries.
- Queried Crossref for every DOI-bearing entry.
- Queried arXiv for every `eprint` entry.
- Queried INSPIRE-HEP for the Farhi DOI title discrepancy.
- Checked URL resolution for non-arXiv URL-only/supporting URLs.
- Searched the compiled log for unresolved citations, citeproc failures, undefined citation warnings, and LaTeX citation errors.
- Cross-checked the Phase 1 reference-analysis set against the bibliography entries.

## Citation Coverage

Unique cited keys in `ANALYSIS_NOTE_4a_v5.md`:

| Key | Present in `references.bib` | Status |
|---|---:|---|
| `ALEPHQCD2004` | yes | PASS |
| `ALEPHZedometry1999` | yes | PASS |
| `Farhi1977Thrust` | yes | PASS |
| `LEPEWWG2006` | yes | PASS |
| `OPALEventShapes2005` | yes | PASS |
| `OPALEventShapesNNLO2011` | yes | PASS |
| `RivetMCLeadJetUEInfo` | yes | PASS |

No cited key is missing from the bibliography. The note contains 13 citation instances and 7 unique cited keys.

## Per-Entry Validation Table

| Key | Used in v5 | DOI | arXiv | Title match | Year | Status |
|---|---:|---|---|---|---:|---|
| `ALEPHZedometry1999` | yes | `10.1007/s100520000319` resolves in Crossref | none | Crossref title matches after case normalization | 2000 | PASS |
| `LEPEWWG2006` | yes | `10.1016/j.physrep.2005.12.006` resolves in Crossref | `hep-ex/0509008` resolves | Crossref and arXiv titles match | 2006 | PASS |
| `OPALZedometry2000` | no | `10.1007/s100520100627` resolves in Crossref | `hep-ex/0012018` resolves | Crossref and arXiv titles match, with punctuation normalization | 2001 | C: orphan only |
| `L3ZPole2000` | no | `10.1007/s100520050001` resolves in Crossref | `hep-ex/0002046` resolves | Crossref and arXiv titles match | 2000 | C: orphan only |
| `BaikovChetyrkinKuehn2010` | no | `10.1103/PhysRevLett.104.132004` resolves in Crossref | `1001.3606` resolves | Same paper; title uses citeproc-safe plain-text `alpha-s-four` instead of math notation | 2010 | C: orphan only |
| `BaikovChetyrkinKuehnRittinger2012` | no | `10.1103/PhysRevLett.108.222003` resolves in Crossref | `1201.5804` resolves | Same paper; title uses citeproc-safe plain-text `O(alpha-s-four)` and `Z-Decays` instead of math notation | 2012 | C: orphan only |
| `PDGQCD2025` | no | none | none | URL resolves to PDG 2025 QCD review PDF | 2025 | C: orphan only |
| `Farhi1977Thrust` | yes | `10.1103/PhysRevLett.39.1587` resolves in Crossref | none | INSPIRE title matches BibTeX; Crossref expands `QCD` to `Quantum Chromodynamics` | 1977 | PASS |
| `ALEPHQCD2004` | yes | `10.1140/epjc/s2004-01891-4` resolves in Crossref | none | Same paper; title uses citeproc-safe plain text for e+e- and energy range | 2004 | PASS |
| `OPALEventShapes2005` | yes | `10.1140/epjc/s2005-02120-6` resolves in Crossref | `hep-ex/0503051` resolves | Same paper; title uses citeproc-safe plain text for e+e-, hadrons, energy range, and alpha-s | 2005 | PASS |
| `OPALEventShapesNNLO2011` | yes | `10.1140/epjc/s10052-011-1733-z` resolves in Crossref | `1101.1470` resolves | Same paper; title uses citeproc-safe plain text for alpha-s and sqrt(s) | 2011 | PASS |
| `RivetMCLeadJetUEInfo` | yes | none | none | GitLab raw URL resolves to `MC_LEADJETUE.info`; metadata supports the cited stable-particle-threshold source | 2026 | PASS |

## Formatting Checks

| Check | Result |
|---|---|
| Valid BibTeX entry types | PASS: entries use `@article` or `@misc` |
| Required fields present | PASS: every entry has `author`, `title`, `year`, and at least one locator field |
| Duplicate keys | PASS: none found |
| Every cited key has an entry | PASS |
| Orphaned entries | C warnings listed below |
| Title fields citeproc-safe | PASS: no title contains `$...$`, `\alpha`, `\mathrm`, or other LaTeX math commands |
| Year plausibility | PASS: all years are between 1900 and the current date context |
| Journal names | PASS: journal names are recognizable; no build-impacting abbreviation problem found |
| Collaboration author fields | PASS for collaboration entries |

## Orphaned Entries

Category C warnings only:

- `OPALZedometry2000`
- `L3ZPole2000`
- `BaikovChetyrkinKuehn2010`
- `BaikovChetyrkinKuehnRittinger2012`
- `PDGQCD2025`

These entries are not cited by `ANALYSIS_NOTE_4a_v5.md`. They appear to be legitimate references retained from earlier/broader scope and did not cause build issues.

## Compile Log Check

The compiled log contains no unresolved citation messages, no citeproc failures, no undefined citation warnings, and no LaTeX citation errors. The output PDF exists at `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v5.pdf`.

## Phase 1 Reference Cross-Validation

The Phase 1 strategy identifies ALEPH Zedometry, LEP/SLD EWWG, OPAL Zedometry, L3 Z-pole, ALEPH 2004 QCD/event shapes, OPAL 2005 event shapes, OPAL 2011 NNLO event shapes, PDG QCD context, and Baikov/Chetyrkin/Kuehn QCD correction papers as reference or method-context sources. Matching bibliography entries exist for these sources. In v5, only the active corrected-scope note citations are used; the remaining Phase 1 references are orphaned in this note version and treated as warnings rather than blockers.

## Findings

### Category A

None.

### Category B

None.

### Category C

1. Five valid bibliography entries are orphaned in the v5 note: `OPALZedometry2000`, `L3ZPole2000`, `BaikovChetyrkinKuehn2010`, `BaikovChetyrkinKuehnRittinger2012`, and `PDGQCD2025`. They are legitimate and do not block review.
