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

# Change Log {-}

**Phase 4c v1 (full-data reference-input check, 2026-05-25)**
- Adds the full-data selected-yield accounting for the approved
  reference-input hadronic path.
- Compares full selected yields to the fixed-seed 10 percent Phase 4b sample.
- Keeps the nominal line-shape fit as a published-reference closure rather
  than an independent archived-data cross-section measurement.
- Keeps strict independent reproduction, local lepton quantities, local
  alpha-s, D19 thrust, full final unblinding, and final physics results
  unauthorized.

# Scope And Authorization

Phase 4c proceeds under the recorded Phase 4b human-gate approval for the
reference-input hadronic path. This approval is narrow: it authorizes the
full-data selected-yield check and the corresponding published-reference
closure only. It does not authorize strict independent reproduction, local
e+e-, mu+mu-, or tau+tau- channels, local `R_l`, local `Gamma_l`, local `N_nu`,
local alpha-s, D19 thrust, or final physics results.

| Quantity | Provenance | Role |
|---|---|---|
| Full selected hadronic yields | archived data | Three scan-group data vector |
| Local generated-before MC candidate | MC | Cross-check of local correction support |
| Published luminosities and reference cross sections | published input | Reference-input normalization and closure |
| Fixed ALEPH $M_Z$ and $\Gamma_Z$ | published input | Fixed line-shape shape parameters |
| ISR-convolved Breit-Wigner template | theory | Closure model |
| CODATA 2018 constants | theory | Alpha(0) and electron mass in the leading-log radiator |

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

# Boundaries For Phase 5

Phase 4c establishes that the approved reference-input full-data selected-yield
check is internally consistent with the Phase 4b split and with the published
reference closure. It does not establish a strict independent ALEPH
reproduction. Phase 5 may document this result as a reference-input validation
only, with the strict-local blockers preserved as limitations and not silently
converted into final physics claims.

# Reproduction

```bash
pixi run p4c
pixi run lint-plots
```
