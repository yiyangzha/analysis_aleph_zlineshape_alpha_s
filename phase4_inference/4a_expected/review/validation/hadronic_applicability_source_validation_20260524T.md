# Hadronic Applicability Source Validation

Validator: BibTeX/Source Validator adapted for targeted Phase 4a hadronic applicability diagnostic

Scope: commit `bfacd73 feat(phase4): add hadronic applicability diagnostics`

## Verdict

PASS for this diagnostic only.

No Category A or Category B source/citation issues were found. The commit does not introduce new bibliographic entries, DOI metadata, arXiv metadata, or analysis-note citation keys. The new diagnostic source references point back to the existing local transcription of ALEPH CERN-EP-99-104 and the existing `ALEPHZedometry1999` bibliography entry.

## Files Reviewed

| File | Source/citation result |
| --- | --- |
| `phase4_inference/4a_expected/outputs/HADRONIC_APPLICABILITY.md` | References ALEPH Table 4, Table 9, and Table 21 as diagnostic inputs; no new citation key or bibliographic metadata introduced. |
| `phase4_inference/4a_expected/outputs/hadronic_applicability_diagnostics.json` | Source trail identifies Table 21 as "ALEPH CERN-EP-99-104 Table 21 transcribed in phase4_inference/src/aleph_ep_99_104_inputs.py"; Table 9 candidates include source-location strings. |
| `phase4_inference/src/aleph_ep_99_104_inputs.py` | Existing source metadata gives key `ALEPHZedometry1999`, title, collaboration, report number `CERN-EP-99-104`, DOI `10.1007/s100520000319`, and CDS PDF URL. |
| `phase4_inference/4a_expected/outputs/references.bib` | Existing `ALEPHZedometry1999` entry is present and not modified by the reviewed commit. |
| `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v3.md` | Latest AN cites `[@ALEPHZedometry1999]`; no new citation keys were introduced by the diagnostic commit. |

## ALEPH CERN-EP-99-104 Metadata Check

| Field | Local metadata | Public validation | Status |
| --- | --- | --- | --- |
| Title | Measurement of the Z Resonance Parameters at LEP | Springer, CDS, and Crossref resolve to the same title, differing only in title case. | PASS |
| Collaboration/author | ALEPH Collaboration | CDS lists ALEPH Collaboration; Springer/Crossref identify the ALEPH paper record. | PASS |
| Report number | CERN-EP-99-104 | CDS record includes `CERN-EP-99-104`. | PASS |
| DOI | `10.1007/s100520000319` | DOI resolves through doi.org to Springer; Springer, CDS, and Crossref metadata match this DOI. | PASS |
| Journal/year/pages | European Physical Journal C, 14, 1--50, 2000 | Springer and Crossref list The European Physical Journal C, volume 14, pages 1-50, publication date 2000/05. CDS lists Eur. Phys. J. C 14 (2000) 1-50. | PASS |
| CDS URL | `https://cds.cern.ch/record/396345/files/ep-99-104.pdf` | CDS record 396345 is the matching CERN record for the paper. | PASS |

Public records checked:

- DOI resolver: `https://doi.org/10.1007/s100520000319`
- Springer article page: `https://link.springer.com/article/10.1007/s100520000319`
- CERN CDS record: `https://cds.cern.ch/record/396345`
- Crossref work metadata: `https://api.crossref.org/works/10.1007/s100520000319`

## Diagnostic Source Trail

The reviewed commit adds only:

- `phase4_inference/4a_expected/outputs/HADRONIC_APPLICABILITY.md`
- `phase4_inference/4a_expected/outputs/hadronic_applicability_diagnostics.json`

It does not change `references.bib`, `ANALYSIS_NOTE_4a_v3.md`, or `phase4_inference/src/aleph_ep_99_104_inputs.py`.

The diagnostic uses ALEPH Table 4 luminosities, Table 21 cross sections, and Table 9 correction candidates as source-context inputs. The machine-readable JSON identifies the Table 21 origin and gives Table 9 source locations. The local Table 9 candidate values in the diagnostic match the existing source transcription for the charged-track efficiency `97.48` percent and calorimeter efficiency `99.07` percent.

The latest AN already cites `[@ALEPHZedometry1999]` where it discusses ALEPH Table 4 mapping and ALEPH/LEP lineshape input classes. The new standalone diagnostic artifact does not add markdown citation keys, so there are no unmatched citation keys to resolve.

## Findings

No Category A findings.

No Category B findings.

No Category C findings.

## Carry-Forward Note

If the standalone diagnostic markdown is later incorporated into the analysis note prose, cite `[@ALEPHZedometry1999]` near the first mention of ALEPH Table 4/Table 9/Table 21 in that AN text. This is not a finding for the reviewed commit because the diagnostic already traces the source through the existing local transcription and bibliography entry, and the commit does not modify the AN.
