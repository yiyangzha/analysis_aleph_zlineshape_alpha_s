# ALEPH EP-99-104 Hadronic Correction Candidates

## Status

This recovery pass found citable hadronic correction candidates in the ALEPH
final Z paper, CERN-EP-99-104 / EPJ C 14 (2000) 1-50 / DOI
`10.1007/s100520000319`. These values are not activated as final corrections
for the local compact aftercut archive. They document the official ALEPH
selection and fit treatment, while local selection equivalence, exact period
mapping, background applicability, and covariance remain unresolved.

## Candidate Values

| Candidate | Source location | Values | Local status |
| --- | --- | --- | --- |
| Hadronic trigger | Trigger discussion, paper page 9 | Each basic hadronic trigger is >99.7% efficient; combined efficiency >99.999% with <0.001% uncertainty. | Candidate only |
| Charged-track selection | Sections 8.1 and Table 9, paper pages 23-26 | Efficiency 97.48%; tau background 0.32%; two-photon background 78 ± 12 pb, 0.26% of the peak hadronic cross section; Bhabha and muon backgrounds negligible; total systematic 0.087%. | Candidate only |
| Calorimeter selection | Section 8.2 and Table 9, paper pages 26-28 | Efficiency 99.07%; tau background 0.44%; two-photon background 48 ± 9 pb, 0.16%; Bhabha background 23 ± 8 pb, 0.08%; muon background negligible; total systematic 0.116%. | Candidate only |
| Combined hadronic selection | Section 8.3 and Table 9, paper pages 26 and 28-29 | Combined systematic 0.071%; 96% event overlap; tau-background systematic correlation 72%; non-resonant-background correlation 28%; typical systematic correlations 68% between peak points from different years and 95% between points from the same year. | Candidate only |
| Off-peak MC and acceptance | Sections 6.2 and 8.1, paper pages 12-13 and 23-24 | Hadronic MC used DYMU plus JETSET 7.3, with about 1,000,000 peak events and about 300,000 off-peak events; HERWIG 5.8 and ARIADNE 4.08 alternatives had about 200,000 events each; off-peak efficiency decrease was less than 0.1%. | Source evidence only |
| Fit/model contract | Section 13 and 13.1, paper pages 71-74 | Cross sections use ISR convolution with a radiator function, an s-dependent-width Breit-Wigner in the improved Born approximation, ZFITTER 6.10 with TOPAZ0 4.4 and MIZA cross-checks, and a full input error matrix. Energy spread changes the cross section at `sqrt(s)=M_Z` by 0.16% and decreases `Gamma_Z` by about 5 MeV. | Future model contract only |

## Blockers Retained

- These values are published ALEPH correction candidates, not demonstrated
  corrections for the compact local aftercut ntuples.
- Full generated-to-selected local efficiency remains unavailable.
- Exact local period mapping and the treatment of luminosity rows marked
  indicative from selected hadrons remain unresolved.
- Active background, efficiency, acceptance, luminosity, beam-energy, and
  statistical covariance are not implemented.
- No ISR-convoluted Breit-Wigner fit is implemented against non-circular
  corrected local cross sections.

No blocker is removed by this recovery pass.
