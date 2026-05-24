# Run-Period Recovery Source Validation

Date: 2026-05-24 UTC  
Validator: ad-hoc source/provenance validator  
Scope: targeted Phase 4a input-recovery diagnostic only. This validation does not approve final `M_Z`, `Gamma_Z`, or `sigma0_had`.

## Verdict

**FAIL / Category A present.** The diagnostic conclusion that run-period/source recovery remains insufficient is broadly honest, but `run_period_source_recovery.md/json` contains unsupported DPHEP-derived 1995 run ranges and event counts. Those values are source metadata claims and must be removed or replaced before the diagnostic can PASS.

## Sources Checked

- ALEPH Collaboration, "Measurement of the Z Resonance Parameters at LEP", CERN-EP-99-104 / EPJ C 14 (2000) 1-50: <https://cds.cern.ch/record/396345> and <https://cds.cern.ch/record/396345/files/ep-99-104.pdf>.
- Jacopo Fanini, "ALEPH DATA IN EDM4HEP", DPHEP Workshop, 2024-10-02: <https://indico.cern.ch/event/1432766/contributions/6096160/attachments/2939068/5162972/ALEPH2EDM4hep_DPHEP.pdf>.
- ALEPH Ref. 41 printed target from EP-99-104: `http://alephwww.cern.ch/ALPUB/paper/paper 99.html`, plus encoded/no-space variants now resolving through `aleph.web.cern.ch`.
- HEPData ALEPH search page cited by the recovery artifact: <https://www.hepdata.net/search/?collaboration=ALEPH&observables=SIG&page=1&q=&sort_by=title&sort_order=&subject_areas=hep-ex>.

## Findings

### A1. Unsupported DPHEP 1995 run ranges and event counts

**Category A.** `phase4_inference/input_recovery/outputs/run_period_source_recovery.md` claims the 2024 DPHEP slides give:

| Label | Claimed run range | Claimed event count |
| --- | ---: | ---: |
| low | `41600-41750` | `10440` |
| peak | `41751-41950` | `53977` |
| high | `41951-42499` | `13572` |

The same unsupported ranges appear in `run_period_source_recovery.json` under `sources[2].result` and `recovered_semantics.limited_1995_run_ranges`.

I checked the public DPHEP PDF. Its visible 1995 example slide instead shows limited subsets around runs `37202-37211`, `37223-37230`, `37272-37275`, and `37196-37199` plus additional listed runs, with event counts `57069`, `34327`, and `105146` before the simple-cut exercise. The simple-cut exercise then shows event counts `4606`, `6230`, and `11269` with approximate luminosities, not the artifact's `10440`, `53977`, or `13572`. The strings `41600`, `41750`, `41751`, `41950`, `41951`, and `42499` were not found in the extracted DPHEP text.

Impact: these are invented or transcribed-from-the-wrong-source metadata claims. Because the task is specifically a source/provenance diagnostic, this blocks PASS even though the artifact labels the ranges as partial context rather than final inputs.

Required fix: replace the claimed DPHEP run ranges/event counts with the values actually present in the slide deck, or remove the table entirely and state only that the DPHEP deck provides limited 1995 example subsets that are not an official Table 4 map.

### A2. Over-specific CLAS 16 description

**Category A, coupled to A1.** The artifact says CLAS 16 uses "charged particles, charged energy, and thrust-axis energy." The DPHEP slide supports a CLAS 16 hadronic-cut context based on at least five TPC tracks satisfying track-quality and angular cuts, plus total TPC-track energy above `0.1 ECM`. I found no "thrust" occurrence in the extracted DPHEP text.

Required fix: phrase the CLAS 16 source claim as track-count/track-quality/angular/total-charged-energy context only, unless another citable source is added for a thrust-axis condition.

## Confirmed Claims

- **EP-99-104 Table 4:** confirmed. The paper provides year/name rows, luminosity-weighted centre-of-mass energies, integrated luminosities, and luminosity statistical uncertainties for 1990-1995. It explicitly marks the 1994 `peak-no-sical` and 1995 `peak-pre-scan` luminosities as indicative estimates from selected hadronic events.
- **EP-99-104 Table 9:** confirmed. The paper provides hadronic charged-track and calorimeter selection efficiencies, background estimates, and systematic uncertainties; the artifact correctly treats these as official correction candidates only.
- **EP-99-104 Table 21 and Ref. 41 pointer:** confirmed. The paper provides hadronic/leptonic cross sections by energy point and states that the full cross-section/asymmetry measurements with systematic errors and correlation matrices are in Ref. 41. Ref. 41 is listed as ALEPH 99-086 / PHYSIC 99-033 at the old ALEPH ALPUB URL.
- **Ref. 41 unrecovered:** confirmed by negative evidence. URL checks on 2026-05-24 redirected to `aleph.web.cern.ch` and returned HTTP 403. Public searches for ALEPH 99-086 / PHYSIC 99-033 did not recover the complementary covariance package in this validation pass.
- **No recovered archive sampling/prescale/subsample semantics:** confirmed as an honest source limitation. I found no public-source support in the reviewed artifacts for treating local selected counts or Table 21 ratios as archive fractions, prescales, skims, or correction factors.
- **No recovered proof that EP-99-104 Table 9 corrections apply directly to compact aftercut yields:** confirmed. The artifact correctly keeps Table 9 values as candidates and states that denominator equivalence for the local compact aftercut archive is not established.
- **Local metadata diagnostic limitations:** confirmed at the source-claim level. `run_period_local_metadata.md/json` states that local `RunNo`, `EventNo`, `year`, `Energy`, `passesAll`, selection flags, and weights are provenance diagnostics, not official period labels, luminosity denominators, or archive-fraction semantics.

## Hypotheses That Must Stay Non-Final

- DPHEP 1995 examples may be useful cross-check context, but they are not an official ALEPH Table 4 mapping and cannot define luminosity denominators or archive fractions.
- Local `N_selected/(L_Table4*sigma_Table21)` patterns remain archive-fraction hypotheses only. Treating them as source evidence would be circular.
- Table 9 charged-track/calorimeter efficiencies and backgrounds remain official publication candidates, not activated corrections for the compact local archive.

## Minor Note

`run_period_local_metadata.json` contains 47 file records, including a zero-entry `Something.root`, while the markdown inventory table only lists the nonzero data files plus MC files. This does not change the source conclusion, but a short note in the markdown would make the JSON/markdown correspondence clearer.

## Final Classification

- Category A: DPHEP run ranges/event counts and over-specific CLAS 16/thrust wording.
- Category B: none found beyond the A-blocker.
- Category C: optional note explaining the zero-entry `Something.root` entry in the JSON.

Overall: **do not PASS this diagnostic until A1/A2 are corrected and the source-recovery artifact is rechecked.**
