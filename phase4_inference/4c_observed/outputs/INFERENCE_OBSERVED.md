# Phase 4c Inference: Reference-Input Hadronic Full-Data Check

## Executive Summary

This Phase 4c artifact executes the human-approved full-data counterpart of
the Phase 4b reference-input hadronic path. The local full-data content is the
selected-yield accounting at three scan aggregates. The nominal
published-reference closure remains a cross-section/model-plumbing check. The
Codex ref-method branch also fits locally corrected hadronic cross sections
with a three-parameter ISR-convolved Breit-Wigner to extract `M_Z`, `Gamma_Z`,
and `sigma0_had`, and derives `N_nu` and `alpha_s(M_Z)` only from published
`R_l` inputs. The corrected-scope addendum also includes a full-data hadronic
thrust unfolding and thrust-template alpha-s estimate from the archived
hadronic data and MC response.

The strict independent ALEPH reproduction remains blocked. This artifact does
not quote independent local lepton-channel quantities, local `R_l`, local
`Gamma_l`, local lepton-derived `N_nu`, or independent local alpha-s from a
local `R_l` measurement. The quoted `R_l` alpha-s is published-input derived, and the quoted
thrust alpha-s is a separate hadronic event-shape/template result.

## Authorization And Scope

The human-gate approval for this scope is recorded in
`phase4_inference/4b_partial/outputs/REFERENCE_INPUT_HUMAN_GATE_APPROVAL_20260525T.md`. Full unblinding is limited to
the reference-input hadronic check described here; it is not a blanket
authorization for final results or strict independent reproduction.

| Guard | Value |
| --- | --- |
| final_physics_results_authorized | False |
| full_unblinding_limited_to_reference_input_hadronic_check | True |
| local_Gamma_l_authorized | False |
| local_N_nu_authorized | False |
| local_R_l_authorized | False |
| local_alpha_s_authorized | False |
| local_lepton_results_authorized | False |
| phase4c_reference_input_execution_authorized | True |

## Full-Data Selected Yields

The three scan aggregates reuse the reviewed scan grouping from Phase 4b. The
`peak` aggregate includes the near-peak side row, as in the approved
reference-input contract. The 10 percent selected-yield sample scales to the
full-data selected counts within the fixed-split binomial pulls shown below.

| Scan group | Full selected | 10 percent selected | Expected 10 percent | Split pull | Full/scaled partial |
| --- | --- | --- | --- | --- | --- |
| low_scan | 123613 | 12443 | 1.236e+04 | 0.77458 | 0.99343 |
| peak | 2575629 | 257642 | 2.576e+05 | 0.16429 | 0.99969 |
| high_scan | 190301 | 19046 | 1.903e+04 | 0.12149 | 0.99917 |

![Full selected hadronic yields by scan group. The full archived-data selected counts are compared with the fixed-seed 10 percent selected counts scaled by the split fraction. The comparison verifies that the Phase 4c full-data accounting is the expected continuation of the approved Phase 4b partial sample.](figures/full_hadronic_yields_by_scan_group.pdf){#fig:full-hadronic-yields-by-scan-group}

![Full over scaled-partial selected-yield ratio. Ratios near one show that the fixed-seed 10 percent sample scaled to full data is consistent with the full selected-yield accounting. The square markers show the same split pulls mapped onto the ratio scale for compact display.](figures/full_vs_partial_hadronic_yield_ratio.pdf){#fig:full-vs-partial-hadronic-yield-ratio}

## Local Candidate Cross-Check

The generated-before MC candidate is recomputed with the full selected yields
and full published ALEPH luminosities. It remains a cross-check only; it is
not promoted to a detector correction, final cross section, or independent
archive-derived validation.

| Scan group | sqrt(s) GeV | Full lumi nb^-1 | Local candidate nb | Table-21/reference nb | Local-reference pull |
| --- | --- | --- | --- | --- | --- |
| low_scan | 89.436 | 1.619e+04 | 10.17 | 9.9346 | 5.4858 |
| peak | 91.234 | 1.079e+05 | 31.798 | 30.514 | 35.568 |
| high_scan | 92.991 | 1.806e+04 | 14.034 | 14.17 | -2.6831 |

## Published-Reference Closure Fit

The nominal fit is unchanged in interpretation from Phase 4b. It uses the
published Table-21/reference cross sections as the fitted vector with diagonal
published-reference uncertainties. Agreement of this fit checks the
ISR-template implementation against the published reference vector; it does
not validate the local generated-before candidate or an independent archived
data cross-section extraction.

| Item | Value |
| --- | --- |
| published-reference closure chi2/ndf | 4.0487/2 |
| published-reference closure p-value | 0.13208 |
| ISR-template amplitude nb | 44.091 |
| amplitude uncertainty nb | 0.031693 |
| nominal covariance | diagonal published-reference cross-section uncertainties |
| local generated-before cross-check chi2/ndf | 481.61/2 |
| local generated-before cross-check p-value | 2.633e-105 |

![Full-data reference-input hadronic lineshape closure. The fitted points remain the published Table-21/reference cross sections, while the open squares show the full-data local generated-before candidate as a cross-check only. The fit is a published-reference model-plumbing closure, not an independent archived-data cross-section validation or final ALEPH reproduction.](figures/reference_input_hadronic_lineshape_fit_full.pdf){#fig:reference-input-hadronic-lineshape-fit-full}


## Codex Ref-Method Hadronic Measurement

Codex also applies the method specified in `ref.pdf` to the local selected
hadronic yields. Claude denotes the results transcribed from `ref.pdf`; Codex
denotes the results computed here. This branch uses archived selected hadronic
counts and the local MC selection-retention efficiency, with published
luminosities, background fractions, ISR-acceptance convention, and `R_l` inputs.
It is therefore a reference-input hadronic measurement, not a strict
independent ALEPH four-channel reproduction.

| Scan group | sqrt(s) GeV | Selected | L nb^-1 | Efficiency | Background | Sigma nb | Stat unc nb |
| --- | --- | --- | --- | --- | --- | --- | --- |
| low_scan | 89.436 | 123613 | 1.619e+04 | 0.85419 | 0.0083 | 8.8637 | 0.025211 |
| peak | 91.234 | 2575629 | 9.546e+04 | 0.97893 | 0.0027 | 27.488 | 0.017128 |
| high_scan | 92.991 | 190301 | 1.806e+04 | 0.80929 | 0.0037 | 12.97 | 0.029732 |

The three-parameter ISR-convolved Breit-Wigner fit has three data points and
three floating parameters, so `ndf = 0` and the fit has no goodness-of-fit
degree of freedom. The parameter values are still the Codex method-matched
lineshape extraction from the corrected cross-section vector.

| Quantity | Codex value |
| --- | --- |
| M_Z | 91.179 +/- 0.0028954 GeV |
| Gamma_Z | 2.4711 +/- 0.0043011 GeV |
| sigma0_had | 41.482 +/- 0.029748 nb |
| N_nu published-input derived | 2.9941 +/- 0.0078688 |
| alpha_s(M_Z) from published R_l, N4LO | 0.12592 +/- 0.0061458 |
| alpha_s(M_Z) ref.pdf effective cross-check | 0.12126 +/- 0.0064198 |

The `N_nu` and nominal `alpha_s(M_Z)` rows are derived quantities using
published `R_l` and related electroweak/QCD inputs. The nominal `R_l`
alpha-s row uses the N4LO massless non-singlet QCD coefficients recorded in
the machine-readable payload; the ref.pdf effective formula is retained as a
method-comparison cross-check. Neither row is an independent local lepton,
`R_l`, or `Gamma_l` measurement.



## Observed Hadronic Thrust Reopening

The user-corrected scope reopens the hadronic event-shape branch without
fabricating lepton channels. The observed thrust result uses only archived
hadronic data, the Phase 4a MC detector-to-particle response, and stated
theory/published inputs. It does not revive an independent local `R_l`,
`Gamma_l`, lepton-channel, or official ALEPH event-shape reproduction claim.

The primary result is the peak-partition normalized distribution in
`tau = 1 - T`, unfolded with four iterations of iterative Bayesian unfolding.
The OPAL-style bin-by-bin correction is retained as the method cross-check. A
linearized thrust-template alpha-s estimate is quoted from the unfolded mean
tau; it is a local hadronic thrust-template measurement, not an NNLO+NLLA
event-shape fit.

| Item | Value |
| --- | --- |
| primary partition | peak |
| selected thrust entries | 2444238 |
| IBU iterations | 4 |
| unfolded mean tau | 0.06869 |
| MC truth mean tau | 0.069479 |
| alpha_s(M_Z) thrust template | 0.12556 +/- 0.0029804 |
| stat component | 2.430e-04 |
| unfolding-method component | 1.635e-04 |
| template-alpha_s component | 0.0029659 |

![Full-data observed thrust unfolding. The detector-level peak-partition distribution from archived ALEPH data is unfolded with the Phase 4a MC response using four iterations of iterative Bayesian unfolding. The bin-by-bin corrected curve is shown as a method cross-check, and the ratio panel displays the IBU-to-bin-by-bin comparison.](figures/observed_thrust_unfolded_distribution.pdf){#fig:observed-thrust-unfolded-distribution}

![Observed thrust unfolding method shift. Points show the difference between the IBU unfolded density and the OPAL-style bin-by-bin corrected density in each tau bin. The uncertainties are the total covariance diagonal from data unfolding toys plus the carried Phase 4a MC model covariance.](figures/observed_thrust_unfolding_method_shift.pdf){#fig:observed-thrust-unfolding-method-shift}

![Thrust-template alpha-s context. The first row is Codex's linearized template estimate from the unfolded mean tau using local archived data and local MC. The remaining rows are published external comparison values and are not used as Codex fitted inputs.](figures/observed_thrust_alpha_s_context.pdf){#fig:observed-thrust-alpha-s-context}


## Machine-Readable Outputs

- `phase4_inference/4c_observed/outputs/results/reference_input_observed_hadronic.json`: full-data
  reference-input payload, guards, fit, covariance, and selected-yield
  accounting.
- `phase4_inference/4c_observed/outputs/results/full_hadronic_scan_group_inputs.json`: full selected
  yields and local candidate cross-check inputs by scan group.
- `phase4_inference/4c_observed/outputs/results/full_hadronic_candidate_covariance.json`: candidate
  covariance for the local generated-before cross-check only.
- `phase4_inference/4c_observed/outputs/results/reference_input_observed_hadronic.csv`: compact review
  table.
- `phase4_inference/4c_observed/outputs/results/codex_ref_method_measurement.json`: Codex ref-method
  hadronic lineshape measurement plus published-input-derived `N_nu` and
  `alpha_s(M_Z)`.
- `phase4_inference/4c_observed/outputs/results/observed_thrust_result.json`: full-data observed
  hadronic thrust unfolding and thrust-template alpha-s payload.

## Residual Limitations

Strict independent reproduction still requires the missing local denominator
mapping, off-peak detector MC or acceptance, full local covariance, and local
lepton-channel information. The current result is therefore a reference-input
hadronic lineshape and local hadronic thrust-template measurement, not an official
ALEPH reproduction.

## Reproduction

```bash
pixi run p4c
pixi run lint-plots
```
