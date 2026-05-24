# Hadronic Period Mapping Source Validation

Validator: BibTeX/Source Validator adapted for targeted Phase 4a hadronic period-mapping diagnostic

Scope: commit `6f8889a feat(phase4): add hadronic period mapping diagnostics`

## Verdict

PASS for this diagnostic only.

No Category A or Category B source/citation issues were found. The diagnostic does not introduce new bibliographic entries, DOI metadata, arXiv metadata, or analysis-note citation keys. Its ALEPH Table 4 and Table 21 inputs trace to the existing local transcription of ALEPH CERN-EP-99-104 and the existing `ALEPHZedometry1999` bibliography entry. Its branch metadata comes from local ROOT files and does not create an external bibliographic obligation.

## Files Reviewed

| File | Source/citation result |
| --- | --- |
| `phase4_inference/4a_expected/outputs/HADRONIC_PERIOD_MAPPING.md` | References ALEPH Table 4 and Table 21 as diagnostic inputs; no new citation key or bibliographic metadata introduced. |
| `phase4_inference/4a_expected/outputs/hadronic_period_mapping_diagnostics.json` | Records the diagnostic as non-final, identifies `phase4_inference/src/aleph_ep_99_104_inputs.py` as the Table 4/Table 21 source path, and labels Table 21 cross sections as external-reference-only. |
| `phase4_inference/src/aleph_ep_99_104_inputs.py` | Existing source metadata gives key `ALEPHZedometry1999`, title, collaboration, report number `CERN-EP-99-104`, DOI `10.1007/s100520000319`, and CDS PDF URL. |
| `phase4_inference/4a_expected/outputs/references.bib` | Existing `ALEPHZedometry1999` entry is present and was not modified by the reviewed commit. |
| `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v3.md` | Latest AN cites `[@ALEPHZedometry1999]`; the reviewed diagnostic commit does not add AN citation keys. |

## ALEPH CERN-EP-99-104 Metadata Check

| Field | Local metadata | Public validation | Status |
| --- | --- | --- | --- |
| Title | Measurement of the Z Resonance Parameters at LEP | Crossref, DOI/Springer, and CDS resolve to the same title, differing only in title case. | PASS |
| Collaboration/author | ALEPH Collaboration | CDS lists the ALEPH Collaboration; Crossref identifies the ALEPH paper record and `R. Barate et al.`. | PASS |
| Report number | CERN-EP-99-104 | CDS record 396345 includes `CERN-EP-99-104`. | PASS |
| DOI | `10.1007/s100520000319` | DOI resolves through doi.org to Springer; Crossref metadata match this DOI. | PASS |
| Journal/year/pages | European Physical Journal C, 14, 1--50, 2000 | Crossref lists The European Physical Journal C, volume 14, pages 1-50, publication date 2000/05. CDS lists Eur. Phys. J. C 14 (2000) 1-50. | PASS |
| CDS URL | `https://cds.cern.ch/record/396345/files/ep-99-104.pdf` | CDS record 396345 is the matching CERN record and provides `ep-99-104.pdf`. | PASS |

Public records checked:

- DOI resolver: `https://doi.org/10.1007/s100520000319`
- Springer article page: `https://link.springer.com/article/10.1007/s100520000319`
- CERN CDS record: `https://cds.cern.ch/record/396345`
- Crossref work metadata: `https://api.crossref.org/works/10.1007/s100520000319`

## Diagnostic Source Trail

The reviewed commit adds the period-mapping diagnostic markdown, JSON/CSV, plotting outputs, and generator scripts. It does not modify `references.bib`, `ANALYSIS_NOTE_4a_v3.md`, or `phase4_inference/src/aleph_ep_99_104_inputs.py`.

The diagnostic uses two source classes:

- Published ALEPH external inputs: Table 4 luminosity and energy rows and Table 21 hadronic cross sections from the existing CERN-EP-99-104 transcription.
- Local archive metadata: branch names, branch summaries, local `Energy`, `RunNo`, `EventNo`, `year`, and selection counters read from local ROOT files listed in `phase2_exploration/outputs/sample_inventory.json`.

The JSON explicitly guards against treating Table 21 as a calibration or fit input: `published_cross_sections_use` is `external_reference_for_diagnostic_archive_fraction_only`, `archive_fraction_used_as_correction` is `false`, and `calibration_from_table21` is `false`. The markdown repeats that the diagnostic archive fractions are hypotheses requiring source validation, not corrections.

The latest AN already cites `[@ALEPHZedometry1999]` where ALEPH Table 4 mapping and ALEPH/LEP lineshape inputs are discussed. The standalone diagnostic artifact does not add markdown citation keys, so there are no unmatched citation keys to resolve.

## Citation-Key Cross-Check

Latest AN citation keys found in `ANALYSIS_NOTE_4a_v3.md`:

| Key | Present in `references.bib` | Relevant to this diagnostic |
| --- | --- | --- |
| `ALEPHZedometry1999` | yes | yes |
| `LEPEWWG2006` | yes | no |
| `ALEPHQCD2004` | yes | no |
| `OPALEventShapes2005` | yes | no |
| `OPALEventShapesNNLO2011` | yes | no |
| `Farhi1977Thrust` | yes | no |
| `RivetMCLeadJetUEInfo` | yes | no |

No citation keys used by the latest AN are missing from `references.bib`. The extra bibliography entries not cited by the latest AN are outside this targeted diagnostic review.

## Findings

No Category A findings.

No Category B findings.

No Category C findings.

## Carry-Forward Note

If the standalone diagnostic markdown is later incorporated into analysis-note prose, cite `[@ALEPHZedometry1999]` near the first mention of ALEPH Table 4/Table 21 in that AN text. This is not a finding for the reviewed commit because the diagnostic source trail points to the existing local transcription and bibliography entry, and the commit does not modify the AN.
