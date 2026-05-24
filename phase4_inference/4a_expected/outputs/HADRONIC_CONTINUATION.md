# Phase 4a Hadronic Lineshape Continuation Addendum

## Summary

This addendum corrects the downstream scope after the reviewed D19 regression.
The D19 status `unsupported_downscope_required` blocks the current thrust
alpha_s, observed thrust, D19-based Phase 4b approval, and Phase 4c thrust
paths. It does not block the hadronic archived-data lineshape preparation
branch. No physics result is quoted here: `M_Z`, `Gamma_Z`, `sigma0_had`,
local `R_l`, local `N_nu`, local `Gamma_l`, local `R_l` alpha_s, and full-data
results remain unquoted.

## Corrected Branch Status

| Branch | Status |
| --- | --- |
| Fully independent four-channel reproduction | blocked_for_current_aftercut_archive |
| Hadronic lineshape continuation | active_preparation_fit_not_quoted |
| Phase 4c hadronic | not_authorized_until_phase4b_hadronic_gate |
| D19 thrust | unsupported_downscope_required |
| Phase 4c thrust | blocked_by_phase3_d19_downscope |
| Local R_l/Gamma_l/N_nu/R_l alpha_s | blocked for current aftercut archive |
| Published-input-derived R_l/N_nu | external/reference-derived only |

The local e+e-, mu+mu-, and tau paths remain blocked by the archived
hadronic-aftercut ntuple content. Published-input-derived `R_l`, `N_nu`, and
alpha_s quantities may appear only as external/reference-derived quantities,
not as local archived-data measurements.

## Input Provenance

The continuation uses only the provenance classes required by the corrected
scope.

| Input | Provenance |
| --- | --- |
| archived selected hadronic yields | measured_from_archived_data |
| local MC hadronic efficiency candidate | measured_from_MC |
| ALEPH Table 4 energies and luminosities | published_external_input |
| ALEPH published hadronic correction candidates | published_external_input |
| ISR-convoluted Breit-Wigner model requirement | theory_input |

The anti-tautology guard is unchanged: no luminosity is derived from archived
counts. Published ALEPH Table 4 luminosities and energies are external inputs,
not fit outputs and not count-derived quantities.

## Published ALEPH Correction Candidates

This pass recovered citable hadronic correction candidates from ALEPH
CERN-EP-99-104. They are serialized in
`phase4_inference/4a_expected/outputs/hadronic_lineshape_input_table.json` separately from the local
MC efficiency candidate. Their status is
`published_candidates_not_activated_for_local_aftercut_selection`: none is activated as a final correction for the
local compact aftercut selection.

| Candidate | Source | Recovered values | Local status |
| --- | --- | --- | --- |
| Hadronic trigger | paper page 9 | >99.999% combined efficiency; <0.001% uncertainty | candidate only |
| Charged-track selection | Sections 8.1 and Table 9, pages 23-26 | 97.48% efficiency; tau 0.32%; two-photon 78±12 pb; total systematic 0.087% | candidate only |
| Calorimeter selection | Section 8.2 and Table 9, pages 26-28 | 99.07% efficiency; tau 0.44%; two-photon 48±9 pb; Bhabha 23±8 pb; total systematic 0.116% | candidate only |
| Combined hadronic selection | Section 8.3 and Table 9, pages 26 and 28-29 | 0.071% combined systematic; 96% event overlap; 68%/95% typical correlations | candidate only |
| Off-peak MC/acceptance | Sections 6.2 and 8.1, pages 12-13 and 23-24 | about 1,000,000 peak and 300,000 off-peak hadronic MC events; <0.1% off-peak efficiency decrease | source evidence only |
| ISR-convoluted fit contract | Section 13, pages 71-74 | radiator convolution, s-dependent-width Breit-Wigner, ZFITTER 6.10, full input error matrix | not implemented |

The limitation is explicit in the machine-readable output:
ALEPH Table 9 describes official ALEPH selections and combined cross sections. The local compact files are already hadronic aftercut ntuples, so these values are citable correction candidates only until the local selection equivalence, period mapping, and covariance treatment are reviewed. The recovered Section 13 fit contract
defines the future ISR-convoluted Breit-Wigner path, but this addendum still
does not implement or fit it.

## Hadronic Lineshape Data Product

The primary machine-readable product is
`phase4_inference/4a_expected/outputs/hadronic_lineshape_input_table.json`, with a CSV rendering at
`phase4_inference/4a_expected/outputs/hadronic_lineshape_input_table.csv`. It contains
27 ALEPH Table 4 scan rows, of which
12 have archived
selected-yield assignments from the local data energy metadata. The rows with
no archived assignment are retained so missing coverage is explicit rather
than hidden by a global stop.

| Row | sqrt(s) GeV | Luminosity nb^-1 | Luminosity status | Archived selected | MC efficiency status | Fit input status |
| --- | --- | --- | --- | --- | --- | --- |
| 1990:peak-3 | 88.223 | 482.0 | measured | 0 | candidate_only_not_full_generated_to_selected_efficiency | blocked_for_final_fit |
| 1990:peak-2 | 89.217 | 520.1 | measured | 0 | candidate_only_not_full_generated_to_selected_efficiency | blocked_for_final_fit |
| 1990:peak-1 | 90.217 | 447.2 | measured | 0 | candidate_only_not_full_generated_to_selected_efficiency | blocked_for_final_fit |
| 1990:peak | 91.215 | 3624.0 | measured | 0 | candidate_only_not_full_generated_to_selected_efficiency | blocked_for_final_fit |
| 1990:peak+1 | 92.207 | 554.6 | measured | 0 | candidate_only_not_full_generated_to_selected_efficiency | blocked_for_final_fit |
| 1990:peak+2 | 93.209 | 597.2 | measured | 0 | candidate_only_not_full_generated_to_selected_efficiency | blocked_for_final_fit |
| 1990:peak+3 | 94.202 | 641.8 | measured | 0 | candidate_only_not_full_generated_to_selected_efficiency | blocked_for_final_fit |
| 1991:peak-pre-scan | 91.238 | 4609.2 | measured | 0 | candidate_only_not_full_generated_to_selected_efficiency | blocked_for_final_fit |
| 1991:peak-3 | 88.464 | 668.4 | measured | 0 | candidate_only_not_full_generated_to_selected_efficiency | blocked_for_final_fit |
| 1991:peak-2 | 89.455 | 796.8 | measured | 0 | candidate_only_not_full_generated_to_selected_efficiency | blocked_for_final_fit |
| 1991:peak-1 | 90.212 | 753.2 | measured | 0 | candidate_only_not_full_generated_to_selected_efficiency | blocked_for_final_fit |
| 1991:peak | 91.207 | 2937.3 | measured | 0 | candidate_only_not_full_generated_to_selected_efficiency | blocked_for_final_fit |
| 1991:peak+1 | 91.952 | 693.2 | measured | 0 | candidate_only_not_full_generated_to_selected_efficiency | blocked_for_final_fit |
| 1991:peak+2 | 92.952 | 677.3 | measured | 0 | candidate_only_not_full_generated_to_selected_efficiency | blocked_for_final_fit |
| 1991:peak+3 | 93.701 | 796.6 | measured | 0 | candidate_only_not_full_generated_to_selected_efficiency | blocked_for_final_fit |
| 1992:lcal | 91.276 | 12297.5 | measured | 324135 | candidate_only_not_full_generated_to_selected_efficiency | blocked_for_final_fit |
| 1992:sical | 91.27 | 8749.0 | measured | 198391 | candidate_only_not_full_generated_to_selected_efficiency | blocked_for_final_fit |
| 1993:peak-pre-scan | 91.303 | 5313.6 | measured | 135619 | candidate_only_not_full_generated_to_selected_efficiency | blocked_for_final_fit |
| 1993:peak-2 | 89.432 | 8069.6 | measured | 62981 | candidate_only_not_full_generated_to_selected_efficiency | blocked_for_final_fit |
| 1993:peak | 91.187 | 9135.4 | measured | 218880 | candidate_only_not_full_generated_to_selected_efficiency | blocked_for_final_fit |
| 1993:peak+2 | 93.015 | 8690.3 | measured | 92576 | candidate_only_not_full_generated_to_selected_efficiency | blocked_for_final_fit |
| 1994:peak-no-sical | 91.219 | 12439.5 | indicative_from_selected_hadrons | 360292 | candidate_only_not_full_generated_to_selected_efficiency | blocked_for_final_fit |
| 1994:peak | 91.197 | 42695.2 | measured | 932875 | candidate_only_not_full_generated_to_selected_efficiency | blocked_for_final_fit |
| 1995:peak-pre-scan | 91.293 | 12396.0 | indicative_from_selected_hadrons | 209082 | candidate_only_not_full_generated_to_selected_efficiency | blocked_for_final_fit |
| 1995:peak-2 | 89.44 | 8121.4 | measured | 60632 | candidate_only_not_full_generated_to_selected_efficiency | blocked_for_final_fit |
| 1995:peak | 91.282 | 4872.5 | measured | 196355 | candidate_only_not_full_generated_to_selected_efficiency | blocked_for_final_fit |
| 1995:peak+2 | 92.968 | 9372.5 | measured | 97725 | candidate_only_not_full_generated_to_selected_efficiency | blocked_for_final_fit |

Every row serializes its own cross-section and fit blocking reasons. This is
deliberate: a non-circular cross-section cannot yet be quoted because the
required correction and covariance inputs are incomplete row by row.

## Remaining Non-Circular Input Gaps

| Required input before final hadronic fit |
| --- |
| reviewed local applicability of source-specific hadronic background fractions and uncertainties |
| full generated-to-selected hadronic efficiency or reviewed acceptance of published ALEPH correction candidates for the local compact aftercut archive |
| off-peak acceptance-versus-energy correction or off-peak detector MC matched to the local compact aftercut archive |
| active beam-energy, luminosity, correction, and statistical covariance |
| ISR-convoluted Breit-Wigner implementation using the recovered cited correction convention |

The current MC efficiency value is a candidate measured from MC, but it is
conditional on events already present in reconstructed aftercut ntuples. It is
not a full generated-to-selected efficiency. The newly recovered published
ALEPH values are official correction candidates, but they are not yet
demonstrated to apply to the compact local aftercut selection. The published
ALEPH luminosity rows are available from the transcribed source module, but
exact local period mapping, reviewed background applicability, off-peak
acceptance, and active covariance remain unresolved before an ISR-convoluted
Breit-Wigner fit can quote `M_Z`, `Gamma_Z`, or `sigma0_had`.

## Machine-Readable Outputs

- `phase4_inference/4a_expected/outputs/hadronic_lineshape_input_table.json`
- `phase4_inference/4a_expected/outputs/hadronic_lineshape_input_table.csv`
- `phase4_inference/4a_expected/outputs/results/hadronic_lineshape_status.json`
- `phase4_inference/4a_expected/outputs/results/d19_thrust_status.json`
- `phase4_inference/4a_expected/outputs/results/phase4c_hadronic_status.json`
- `phase4_inference/4a_expected/outputs/results/phase4c_thrust_status.json`
- `phase4_inference/4a_expected/outputs/results/corrected_scope_branch_status.json`

## Reproduction

```bash
pixi run p4a-hadronic-continuation
pixi run p4a-hadronic-artifact
pixi run p4a-check
```
