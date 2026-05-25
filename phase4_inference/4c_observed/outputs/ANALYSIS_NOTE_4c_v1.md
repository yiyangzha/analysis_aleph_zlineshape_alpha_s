---
title: "ALEPH Z Lineshape Phase 4c: Reference-Input Hadronic Full-Data Check"
author: "Phase 4c note writer"
date: "2026-05-25"
bibliography: ../../4b_partial/outputs/references.bib
link-citations: true
---

## Abstract {-}

This Phase 4c note updates the approved Phase 4b reference-input hadronic
check to the full archived-data selected-yield accounting. The strict
independent ALEPH reproduction remains blocked by missing exact local
denominator mapping, off-peak detector MC or acceptance, local full covariance,
and local lepton channels. Those strict-local blockers do not block this
reference-input path, which uses local archived data for selected hadronic
yields and published ALEPH inputs for luminosity and reference cross sections
[@ALEPHZedometry1999].

The full-data check contains 2,889,543 selected hadronic events across the
three scan aggregates: 123,613 in the low scan, 2,575,629 at the peak aggregate,
and 190,301 in the high scan. The fixed-seed 10 percent sample scales to these
full counts with split pulls of 0.775, 0.164, and 0.121 respectively. The
nominal line-shape fit remains a published-reference closure with
$\chi^2/\mathrm{ndf}=4.04865/2$ and $p=0.132083$; it is not an independent
archived-data cross-section validation and not an ALEPH official reproduction.
The corrected-scope Codex ref-method branch additionally fits locally
corrected hadronic cross sections and obtains
$M_Z=91.17942$ ± 0.00290 GeV, $\Gamma_Z=2.47105$ ± 0.00430 GeV, and
$\sigma^0_{had}=41.4817$ ± 0.0297 nb. The derived
$N_\nu=2.994$ ± 0.008 and nominal N4LO
$\alpha_s(M_Z)=0.1259$ ± 0.0061 use published $R_l$ inputs, not a local
lepton-channel measurement. The ref.pdf effective formula gives
$\alpha_s(M_Z)=0.1213$ ± 0.0064 as a method cross-check. The separate Codex
thrust-template result gives $\alpha_s(M_Z)=0.12556$ ± 0.00298.

# Change Log {-}

**Phase 4c v1 (full-data reference-input check, 2026-05-25)**
- Adds the full-data selected-yield accounting for the approved
  reference-input hadronic path.
- Compares full selected yields to the fixed-seed 10 percent Phase 4b sample.
- Keeps the nominal line-shape fit as a published-reference closure rather
  than an independent archived-data cross-section measurement.
- Adds the Codex ref-method hadronic lineshape result and its published-input
  derived $N_\nu$ and $R_l$ alpha-s values.
- Adds the Codex hadronic thrust-template alpha-s result from the reopened
  peak-partition unfolding.
- Keeps strict independent reproduction, local lepton quantities, independent
  local `R_l`, independent local `Gamma_l`, and official-style D19
  event-shape reproduction unauthorized.

# Scope And Authorization

Phase 4c proceeds under the recorded Phase 4b human-gate approval for the
reference-input hadronic path. This approval is narrow: it authorizes the
full-data selected-yield check and the corresponding published-reference
closure only. The corrected-scope continuation also records a Codex
ref-method hadronic measurement and a Codex thrust-template measurement. It
does not authorize strict independent reproduction, local e+e-, mu+mu-, or
tau+tau- channels, local `R_l`, local `Gamma_l`, local lepton-derived `N_nu`,
or independent local `R_l` alpha-s.

| Quantity | Provenance | Role |
|---|---|---|
| Full selected hadronic yields | measured_from_archived_data | Three scan-group data vector |
| Thrust detector-level distribution | measured_from_archived_data | Codex thrust-template input |
| Local generated-before MC candidate | measured_from_MC | Cross-check of local correction support |
| Local MC selection efficiency | measured_from_MC | Codex ref-method correction input |
| MC thrust response and model covariance | measured_from_MC | Codex thrust unfolding input |
| Published luminosities and reference cross sections | published_external_input | Reference-input normalization and closure |
| Published background and ISR-acceptance inputs | published_external_input | Codex ref-method correction input |
| Published $R_l$ and $R_\nu/R_l$ | published_external_input | Derived $N_\nu$ and $R_l$ alpha-s inputs |
| Fixed ALEPH $M_Z$ and $\Gamma_Z$ | published_external_input | Fixed line-shape closure parameters |
| ISR-convolved Breit-Wigner template | theory_input | Closure and Codex ref-method model |
| CODATA 2018 constants | theory_input | Alpha(0) and electron mass in the leading-log radiator |
| QCD $R_l$ inversion | theory_input | Published-input alpha-s transformation |

: Provenance ledger for the Phase 4c reference-input full-data check. The
machine-readable labels are `measured_from_archived_data`, `measured_from_MC`,
`published_external_input`, and `theory_input`. {#tbl:p4c-provenance}

# Full-Data Selected Yields

The full-data selected-yield accounting uses the same scan-group aggregation
as the approved Phase 4b package. The peak aggregate includes the near-peak
side row. The fixed-seed 10 percent sample remains a validation sample: its
selected counts are scaled by the split fraction and compared to the full-data
selected counts without changing the scan grouping, correction candidate, or
reference inputs.

| Scan group | Full selected | 10 percent selected | Expected 10 percent | Split pull | Full/scaled partial |
|---|---:|---:|---:|---:|---:|
| low scan | 123,613 | 12,443 | 12,361.3 | 0.775 | 0.9935 |
| peak | 2,575,629 | 257,642 | 257,562.9 | 0.164 | 0.9997 |
| high scan | 190,301 | 19,046 | 19,030.1 | 0.121 | 0.9992 |

: Full-data selected-yield accounting by scan aggregate. The split pulls use
the fixed 10 percent binomial split expectation and show that the approved
partial sample scales consistently to full data. {#tbl:p4c-yields}

![Full selected hadronic yields by scan group. The full archived-data selected
counts are compared with the fixed-seed 10 percent selected counts scaled by
the split fraction. The comparison verifies that the Phase 4c full-data
accounting is the expected continuation of the approved Phase 4b partial
sample.](figures/full_hadronic_yields_by_scan_group.pdf){#fig:p4c-full-yields}

![Full over scaled-partial selected-yield ratio. Ratios near one show that the
fixed-seed 10 percent sample scaled to full data is consistent with the full
selected-yield accounting. The square markers show the same split pulls mapped
onto the ratio scale for compact display.](figures/full_vs_partial_hadronic_yield_ratio.pdf){#fig:p4c-yield-ratio}

# Local Candidate Cross-Check

The generated-before MC candidate is recomputed with the full selected yields
and full published ALEPH luminosities. It remains a cross-check only. The
candidate is not promoted to a detector correction, final cross section, or
independent archive-derived line-shape validation.

| Scan group | sqrt(s) GeV | Full lumi nb^-1 | Local candidate nb | Table-21/ref nb | Local-ref pull |
|---|---:|---:|---:|---:|---:|
| low scan | 89.436 | 1.6191e+04 | 10.170 | 9.9346 | 5.49 |
| peak | 91.234 | 1.0790e+05 | 31.798 | 30.514 | 35.57 |
| high scan | 92.991 | 1.8063e+04 | 14.034 | 14.170 | −2.68 |

: Full-data local generated-before candidate cross-check. The large low-scan
and peak pulls are consistent with the Phase 4b conclusion that the local
generated-before candidate cannot be promoted to an independent cross-section
extraction.
{#tbl:p4c-local-candidate}

# Published-Reference Closure

The nominal Phase 4c line-shape fit is a published-reference closure. It uses
the published Table-21/reference cross sections as the fitted vector with
diagonal published-reference uncertainties. It floats only the ISR-template
normalization while fixing published ALEPH $M_Z$ and $\Gamma_Z$. The
leading-log radiator constants use the CODATA 2018 values for alpha(0) and the
electron mass [@CODATA2018Constants].

| Item | Value |
|---|---:|
| ISR-template amplitude [nb] | 44.0908 |
| ISR-template amplitude uncertainty [nb] | 0.0316931 |
| Fixed $M_Z$ [GeV] | 91.1885 |
| Fixed $\Gamma_Z$ [GeV] | 2.4951 |
| $\chi^2/\mathrm{ndf}$ | 4.04865/2 |
| p-value | 0.132083 |
| Covariance | diagonal reference uncertainties |
| Fit role | published-reference closure |

: Published-reference closure fit summary. The ISR-template amplitude is not
the LEP pseudo-observable sigma0_had, and the fit is not an independent
archived-data cross-section validation. {#tbl:p4c-fit}

![Full-data reference-input hadronic lineshape closure. The fitted points
remain the published Table-21/reference cross sections, while the open squares
show the full-data local generated-before candidate as a cross-check only. The
fit is a published-reference model-plumbing closure, not an independent
archived-data cross-section validation or final ALEPH
reproduction.](figures/reference_input_hadronic_lineshape_fit_full.pdf){#fig:p4c-lineshape}

# Codex Ref-Method Hadronic Measurement

The Codex ref-method branch applies the method specified in `ref.pdf` to local
selected hadronic yields. Claude denotes the result transcribed from `ref.pdf`;
Codex denotes the result computed in this analysis. This branch uses local
selected counts and local MC selection efficiency, with published luminosities,
background fractions, ISR-acceptance convention, and $R_l$ inputs.

| Scan group | $\sqrt{s}$ GeV | Selected | $\sigma_{had}$ nb |
|---|---:|---:|---:|
| low scan | 89.436 | 123,613 | 8.86372 ± 0.02521 |
| peak | 91.234 | 2,575,629 | 27.48787 ± 0.01713 |
| high scan | 92.991 | 190,301 | 12.97012 ± 0.02973 |

: Codex corrected cross sections using the method specified in `ref.pdf`.
The selected counts are measured from archived data; luminosities,
backgrounds, and ISR-acceptance factors are published external inputs.
{#tbl:p4c-codex-cross-sections}

| Quantity | Codex value |
|---|---:|
| $M_Z$ | 91.17942 ± 0.00290 GeV |
| $\Gamma_Z$ | 2.47105 ± 0.00430 GeV |
| $\sigma^0_{had}$ | 41.4817 ± 0.0297 nb |
| $N_\nu$ | 2.994 ± 0.008 |
| $\alpha_s(M_Z)$ from $R_l$, N4LO | 0.1259 ± 0.0061 |
| $\alpha_s(M_Z)$ ref.pdf effective cross-check | 0.1213 ± 0.0064 |

: Codex ref-method lineshape and derived quantities. The three-parameter
lineshape fit has three points and three floating parameters, so it has
`ndf = 0`; the derived $N_\nu$ and $R_l$ alpha-s rows use published $R_l$
inputs and are not independent local lepton-channel results. The nominal
$R_l$ alpha-s row uses the N4LO massless non-singlet QCD coefficients, while
the ref.pdf effective row is retained for method comparison.
{#tbl:p4c-codex-ref-method}

# Codex Hadronic Thrust-Template Measurement

The reopened hadronic thrust path uses the peak-partition detector-level
$\tau=1-T$ distribution from archived data and the Phase 4a MC
detector-to-particle response. Four iterations of iterative Bayesian
unfolding define the nominal corrected shape, and an OPAL-style bin-by-bin
correction is retained as the method cross-check. The alpha-s result is a
linearized local thrust-template estimate, not an NNLO+NLLA precision
event-shape fit.

| Quantity | Codex value |
|---|---:|
| selected peak thrust entries | 2,444,238 |
| unfolded mean $\tau$ | 0.06869 |
| MC truth reference mean $\tau$ | 0.06948 |
| bin-by-bin corrected mean $\tau$ | 0.06860 |
| $\alpha_s(M_Z)$ thrust template | 0.12556 ± 0.00298 |

: Codex observed thrust-template result. The dominant uncertainty is the
effective PYTHIA6/JETSET-like template alpha-s input, not the data-statistical
component. {#tbl:p4c-codex-thrust}

![Full-data observed thrust unfolding. The detector-level peak-partition
distribution from archived ALEPH data is unfolded with the Phase 4a MC
response using four iterations of iterative Bayesian unfolding. The bin-by-bin
corrected curve is shown as a method cross-check, and the ratio panel displays
the IBU-to-bin-by-bin comparison.](figures/observed_thrust_unfolded_distribution.pdf){#fig:p4c-observed-thrust-unfolded}

![Observed thrust unfolding method shift. Points show the difference between
the IBU unfolded density and the OPAL-style bin-by-bin corrected density in
each tau bin. The uncertainties are the total covariance diagonal from data
unfolding toys plus the carried Phase 4a MC model covariance.](figures/observed_thrust_unfolding_method_shift.pdf){#fig:p4c-observed-thrust-method}

![Thrust-template alpha-s context. The first row is Codex's linearized template
estimate from the unfolded mean tau using local archived data and local MC. The
remaining rows are published external comparison values and are not used as
Codex fitted inputs.](figures/observed_thrust_alpha_s_context.pdf){#fig:p4c-observed-thrust-alpha-s}

# Boundaries For Phase 5

Phase 4c establishes that the approved reference-input full-data selected-yield
check is internally consistent with the Phase 4b split and with the
published-reference closure. It also records the Codex ref-method hadronic
lineshape result, the published-input-derived $N_\nu$ and $R_l$ alpha-s rows,
and the Codex thrust-template alpha-s result. It does not establish a strict
independent ALEPH reproduction. Phase 5 may document these results only with
their provenance labels and strict-local blockers preserved as limitations.

# Reproduction

```bash
pixi run p4c
pixi run lint-plots
```
