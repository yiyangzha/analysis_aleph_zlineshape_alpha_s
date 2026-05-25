---
title: "ALEPH Z Lineshape Phase 4b: Reference-Input Hadronic Check"
author: "Phase 4b note writer"
date: "2026-05-25"
bibliography: references.bib
link-citations: true
---

## Abstract {-}

This Phase 4b note supersedes the earlier v6 status/downscope note for the
active hadronic lineshape path. The strict independent ALEPH reproduction
ledger remains blocked by missing exact local denominator mapping, off-peak
detector MC, locally constructable full covariance, and local lepton channels.
The corrected reference-input hadronic archived-data ledger is not blocked by
those strict-local criteria. It uses fixed-seed 10 percent local archived
hadronic yields together with published ALEPH luminosity, correction,
background, acceptance, and reference cross-section inputs [@ALEPHZedometry1999].

The selected-yield part of the check is local. The nominal lineshape fit is a
published-reference closure: it fits the published Table-21/reference hadronic
cross sections with a leading-log ISR-convolved Breit-Wigner template.
Published ALEPH $M_Z$ and $\Gamma_Z$ are fixed external inputs, so the fit
floats only an ISR-template normalization. The closure gives
$\chi^2/\mathrm{ndf}=4.04865/2$ with $p=0.132083$ using diagonal
published-reference uncertainties. The fitted normalization is not the
deconvolved LEP $\sigma^0_{had}$ pseudo-observable, not an independent archived
data cross-section validation, and not an independent ALEPH official
reproduction.

# Change Log {-}

**Phase 4b v7 (reference-input hadronic validation, 2026-05-25)**
- Replaces the previous global blocker framing with two ledgers: strict
  independent reproduction and reference-input hadronic validation.
- Retires the v6 row-level candidate fit from the active Phase 4b path because
  its row-level mapping is not validated and shows large Table 21 pulls.
- Adds the three-energy-point published-reference closure fit and its figure.
- Keeps local lepton channels, local `R_l`, local `Gamma_l`, local `N_nu`,
  local alpha-s, Phase 4c, full unblinding, and final results unauthorized.

# Scope And Provenance

The active Phase 4b path is a reference-input validation, not a strict
independent reproduction of the ALEPH final Z-resonance measurement. The
selected hadronic yields are measured from archived local data. Local MC is
used only for hadronic selection and generated-before candidate checks.
Published ALEPH inputs provide the luminosity and the reference cross-section
scale for the downscoped closure. The ISR/Breit-Wigner model is a theory input.

| Quantity | Provenance | Role |
|---|---|---|
| Fixed-seed selected hadronic yields | archived data | Three scan-group data vector |
| Local generated-before MC candidate | MC | Cross-check of local correction support |
| Published luminosities and reference cross sections | published input | Reference-input normalization and closure |
| Fixed ALEPH $M_Z$ and $\Gamma_Z$ | published input | Fixed lineshape shape parameters |
| ISR-convolved Breit-Wigner template | theory | Validation model |
| CODATA 2018 constants | theory | Alpha(0) and electron mass in the leading-log radiator |

: Provenance ledger for the Phase 4b v7 reference-input validation. The labels
are the machine-readable provenance classes required by the analysis contract.
{#tbl:v7-provenance}

The exact machine-readable labels are `measured_from_archived_data`,
`measured_from_MC`, `published_external_input`, and `theory_input`.

The strict independent reproduction blockers remain real in their own ledger.
They are no longer allowed to block the corrected reference-input 4b package.
The v6 row-level path is retained only as audit history and is not part of the
active `pixi run p4b` chain.

# Fixed-Seed 10 Percent Data

The deterministic split scanned 3,050,610 archived entries and retained
305,413 entries, giving a fraction of 0.100115. The selected hadronic 10
percent sample contains 289,131 events. The split uses seed 2,026,052,304 and
the BLAKE2b event-key method recorded in `partial_split_manifest.json`.

| Scan group | Partial total | Partial selected | Expected selected | Selected pull |
|---|---:|---:|---:|---:|
| high_scan | 20,143 | 19,046 | 19,030.1 | 0.121 |
| low_scan | 13,139 | 12,443 | 12,361.3 | 0.775 |
| near peak side | 13,724 | 12,960 | 13,139.1 | −1.647 |
| peak | 258,407 | 244,682 | 244,423.8 | 0.551 |

: Fixed-seed selected-yield validation by local scan group. These rows validate
the 10 percent split mechanics and selected-yield accounting; they are not by
themselves absolute cross sections. {#tbl:v7-split}

For the three-point reference-input path, the near-peak side row is folded into
the peak aggregate. The selected-count arithmetic is 244,682 + 12,960 =
257,642.

![Partial split fraction by file. The points show the fixed-seed 10 percent
entry fraction in each archived data file with binomial uncertainties around
the target fraction. This validates split reproducibility and does not
authorize full unblinding.](figures/partial_split_fraction_by_file.pdf){#fig:v7-split-fraction}

![Partial hadronic yields by scan group. The selected yields in the 10 percent
split are compared with the Phase 3 full selected-yield handoff scaled by the
predeclared split fraction. The agreement establishes that the partial sample
covers the local scan groups used in the reference-input validation.](figures/partial_hadronic_yields_by_scan_group.pdf){#fig:v7-hadronic-yields}

# Reference-Input Lineshape Closure

The nominal line-shape exercise is a published-reference closure, not an
independent local cross-section validation. Local archived data provide the
fixed-seed selected hadronic yields and the failed generated-before candidate
cross-check. The fitted vector itself is the published ALEPH Table-21/reference
hadronic cross sections associated with the three scan aggregates
[@ALEPHZedometry1999]. The leading-log radiator uses CODATA 2018 values for
the inverse fine-structure constant and the electron mass
[@CODATA2018Constants].

| Item | Value |
|---|---:|
| Nominal fit status | `computed` |
| ISR-template amplitude [nb] | 44.0908 |
| ISR-template amplitude uncertainty [nb] | 0.0316931 |
| Fixed $M_Z$ [GeV] | 91.1885 |
| Fixed $\Gamma_Z$ [GeV] | 2.4951 |
| $\chi^2/\mathrm{ndf}$ | 4.04865/2 |
| p-value | 0.132083 |
| Covariance | diagonal ref. uncertainties |
| Fit role | reference closure |

: Reference-input three-point closure summary from
`reference_input_hadronic_lineshape_fit.json`. The ISR-template amplitude is
not the LEP pseudo-observable sigma0_had, and the fit is not an independent
archived-data cross-section validation. {#tbl:v7-fit}

| Scan group | Scale factor | Ref-only unc. | Local-ref pull |
|---|---:|---:|---:|
| low scan | 0.970433 | 0.002813 | 3.264 |
| peak | 0.959312 | 0.000748 | 19.801 |
| high scan | 1.00879 | 0.002424 | −1.193 |

: Effective Table-21/reference scale factors between the local generated-before
candidate and the published reference cross sections. These factors are not
reusable detector corrections and do not validate the local generated-before
efficiency. The large peak pull shows why the local-MC candidate alone is not
promoted to a final efficiency. {#tbl:v7-corrections}

![Reference-input hadronic lineshape closure. The fitted points are the three
published Table-21/reference hadronic cross sections associated with the
fixed-seed selected-yield rows, and the curve is the leading-log ISR-convolved
Breit-Wigner shape with published ALEPH $M_Z$ and $\Gamma_Z$ fixed. The open
squares show the local generated-before candidate as a cross-check only; the
fitted normalization is not the deconvolved LEP $\sigma^0_{had}$
pseudo-observable and not an independent ALEPH official
reproduction.](figures/reference_input_hadronic_lineshape_fit.pdf){#fig:v7-reference-input-lineshape}

Before applying published effective correction factors, the local
generated-before candidate gives $\chi^2/\mathrm{ndf}=55.8236/2$ with
$p=7.55\times 10^{-13}$. This is not treated as a failure of file recovery.
It is the quantitative reason the downscoped validation uses published
reference correction inputs rather than claiming a fully local efficiency.
Because the closure factors are derived from the same published reference cross
sections used in the nominal fit, the nominal fit cannot distinguish a local
normalization bias absorbed by those factors.

# D19 And Thrust Boundary

D19 thrust remains `unsupported_downscope_required`. Existing 10 percent thrust
diagnostics are retained as audit history only. They are not an observed thrust
measurement, not a thrust alpha-s result, and not a route to Phase 4c. A future
thrust or event-shape result still needs its own reviewed support path,
particle-level definition, covariance, closure, and theory treatment.

# Human Gate Boundary

This v7 note is ready for the Phase 4b review panel as a **reference-input**
human-gate package after PDF compilation. It is not a request to approve a
strict independent ALEPH reproduction. It does not authorize Phase 4c, full
unblinding, local lepton results, local `R_l`, local `Gamma_l`, local `N_nu`,
local alpha-s, or final physics results.

The human-gate question is therefore narrow: whether the selected-yield
accounting, published-reference closure, and provenance contract are acceptable
for proceeding to the corresponding Phase 4c full-data reference-input check.
If approved, Phase 4c must keep the same provenance labels and must not turn
published external inputs into independent local measurements.

# Reproduction

The active Phase 4b chain is:

```bash
pixi run p4b
```

The focused reference-input products are reproduced by:

```bash
pixi run p4b-reference-input-lineshape
pixi run p4b-reference-input-lineshape-plots
pixi run p4b-artifact
pixi run p4b-check
```
