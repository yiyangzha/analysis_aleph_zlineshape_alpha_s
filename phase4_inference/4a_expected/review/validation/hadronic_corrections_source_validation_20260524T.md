# Hadronic Corrections Source Validation

Reviewer: BibTeX/Source Validator  
Scope: targeted Phase 4a hadronic lineshape correction-candidate addendum at commit `e216f4b`  
Verdict: PASS for this addendum only

## Files Checked

- `phase4_inference/input_recovery/outputs/hadronic_correction_candidates_ep_99_104.md`
- `phase4_inference/input_recovery/outputs/hadronic_correction_candidates_ep_99_104.json`
- `phase4_inference/4a_expected/outputs/HADRONIC_CONTINUATION.md`
- `phase4_inference/4a_expected/outputs/references.bib`
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v3.md`
- `phase4_inference/src/aleph_ep_99_104_inputs.py`

## Source Metadata Validation

| Local source key | DOI | URL | Title match | Year/pages | Status |
| --- | --- | --- | --- | --- | --- |
| `ALEPHZedometry1999` | `10.1007/s100520000319` | `https://cds.cern.ch/record/396345/files/ep-99-104.pdf` | Matches ALEPH paper `Measurement of the Z Resonance Parameters at LEP` | Matches EPJ C 14 (2000) 1-50 | PASS |

Public checks performed:

- DOI resolution: `https://doi.org/10.1007/s100520000319` resolves through Springer to the article page.
- DOI CSL metadata reports DOI `10.1007/s100520000319`, title `Measurement of the Z resonance parameters at LEP`, journal `The European Physical Journal C`, volume `14`, pages `1-50`, issued year `2000`.
- CERN CDS record `https://cds.cern.ch/record/396345` reports title `Measurement of the Z Resonance Parameters at LEP`, DOI `10.1007/s100520000319`, journal citation `Eur. Phys. J. C 14 (2000) 1-50`, and report number `CERN-EP-99-104`.
- Springer article page `https://link.springer.com/article/10.1007/s100520000319` reports the same DOI and title.
- The CERN PDF URL returns HTTP 200 with `Content-Type: application/pdf`.

The metadata in the addendum, JSON candidate file, source module, and existing BibTeX entry is therefore real and matched to the described ALEPH paper. I found no fabricated DOI, URL, report number, title, journal, year, or page metadata for the new hadronic correction candidates.

## Candidate Source-Location Spot Checks

I extracted the CERN PDF text using `pixi exec --spec poppler pdftotext -layout` into `/tmp` for validation only. Spot checks support the addendum's source-location claims:

- Trigger text contains combined hadronic trigger efficiency above `99.999%` with uncertainty below `0.001%`.
- Section 6.2 text contains DYMU/JETSET 7.3 and HERWIG 5.8 / ARIADNE 4.08 alternative samples.
- Section 8.1/Table 9 text contains `97.48%` charged-track efficiency and `78±12 pb` gamma-gamma background.
- Section 8.2/Table 9 text contains `99.07%` calorimeter efficiency, `48±9 pb` gamma-gamma background, and `23±8 pb` Bhabha background.
- Section 8.3 text contains the `72%`, `28%`, `68%`, and `95%` correlation statements.
- Section 13/13.1 text contains the radiator convolution, s-dependent-width Breit-Wigner, ZFITTER 6.10, TOPAZ0 4.4, and energy-spread effects cited by the addendum.

The non-active complementary covariance pointer in `aleph_ep_99_104_inputs.py` is also present in the ALEPH paper reference list as ALEPH 99-086 / PHYSIC 99-033 with the printed ALEPH URL. The module marks it `not_recovered`, so it is not presented as an independently validated source.

## AN/Bibliography Consistency Check

Latest Phase 4a note checked: `ANALYSIS_NOTE_4a_v3.md`.

Citation keys used in the latest note:

| Citation key | BibTeX entry present? | Addendum issue? |
| --- | --- | --- |
| `ALEPHQCD2004` | yes | no |
| `ALEPHZedometry1999` | yes | no |
| `Farhi1977Thrust` | yes | no |
| `LEPEWWG2006` | yes | no |
| `OPALEventShapes2005` | yes | no |
| `OPALEventShapesNNLO2011` | yes | no |
| `RivetMCLeadJetUEInfo` | yes | no |

The addendum did not update the AN bibliography, but no new unresolved citation was introduced. The ALEPH EP-99-104 source key already exists in `references.bib` and is cited in the latest Phase 4a note.

## Findings

No Category A findings.

No Category B findings.

No Category C findings for this addendum.

PASS for this addendum only.
