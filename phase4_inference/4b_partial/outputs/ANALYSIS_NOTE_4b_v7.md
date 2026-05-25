---
title: "ALEPH Z Lineshape Phase 4b: Reference-Input Hadronic Validation"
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

The reference-input validation fits three reference-corrected scan points with
a leading-log ISR-convolved Breit-Wigner template. Published ALEPH $M_Z$ and
$\Gamma_Z$ are fixed external inputs, so the fit floats only an ISR-template
normalization. The nominal fit gives $\chi^2/\mathrm{ndf}=4.04865/2$ with
$p=0.132083$. The fitted normalization is not the deconvolved LEP
$\sigma^0_{had}$ pseudo-observable and is not an independent ALEPH official
reproduction.

# Change Log {-}

**Phase 4b v7 (reference-input hadronic validation, 2026-05-25)**
- Replaces the previous global blocker framing with two ledgers: strict
  independent reproduction and reference-input hadronic validation.
- Retires the v6 row-level candidate fit from the active Phase 4b path because
  its row-level mapping is not validated and shows large Table 21 pulls.
- Adds the three-energy-point reference-input validation fit and its figure.
- Keeps local lepton channels, local `R_l`, local `Gamma_l`, local `N_nu`,
  local alpha-s, Phase 4c, full unblinding, and final results unauthorized.

# Scope And Provenance

The active Phase 4b path is a reference-input validation, not a strict
independent reproduction of the ALEPH final Z-resonance measurement. The
selected hadronic yields are measured from archived local data. Local MC is
used only for hadronic selection and generated-before candidate checks.
Published ALEPH inputs provide the luminosity and effective correction scale
for the downscoped validation. The ISR/Breit-Wigner model is a theory input.

| Quantity | Provenance | Role |
|---|---|---|
| Fixed-seed selected hadronic yields | `measured_from_archived_data` | Three scan-group data vector |
| Local generated-before MC candidate | `measured_from_MC` | Cross-check of local correction support |
| Published luminosities and effective corrections | `published_external_input` | Reference-input normalization and correction |
| Fixed ALEPH $M_Z$ and $\Gamma_Z$ | `published_external_input` | Fixed lineshape shape parameters |
| ISR-convolved Breit-Wigner template | `theory_input` | Validation model |

: Provenance ledger for the Phase 4b v7 reference-input validation. The labels
are the machine-readable provenance classes required by the analysis contract.
{#tbl:v7-provenance}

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
| near_peak_side | 13,724 | 12,960 | 13,139.1 | −1.647 |
| peak | 258,407 | 244,682 | 244,423.8 | 0.551 |

: Fixed-seed selected-yield validation by local scan group. These rows validate
the 10 percent split mechanics and selected-yield accounting; they are not by
themselves absolute cross sections. {#tbl:v7-split}

![Partial split fraction by file. The points show the fixed-seed 10 percent
entry fraction in each archived data file with binomial uncertainties around
the target fraction. This validates split reproducibility and does not
authorize full unblinding.](figures/partial_split_fraction_by_file.pdf){#fig:v7-split-fraction}

![Partial hadronic yields by scan group. The selected yields in the 10 percent
split are compared with the Phase 3 full selected-yield handoff scaled by the
predeclared split fraction. The agreement establishes that the partial sample
covers the local scan groups used in the reference-input validation.](figures/partial_hadronic_yields_by_scan_group.pdf){#fig:v7-hadronic-yields}

# Reference-Input Lineshape Validation

The nominal validation applies published effective correction/coverage factors
to the local generated-before candidate and fits the three reference-corrected
scan points. This is the corrected user-requested path: local archived data
provide selected hadronic yields, and published ALEPH reference inputs provide
the missing correction and normalization information [@ALEPHZedometry1999].

| Item | Value |
|---|---:|
| Nominal fit status | `computed` |
| ISR-template amplitude [nb] | 44.0908 |
| ISR-template amplitude uncertainty [nb] | 0.0316931 |
| Fixed $M_Z$ [GeV] | 91.1885 |
| Fixed $\Gamma_Z$ [GeV] | 2.4951 |
| $\chi^2/\mathrm{ndf}$ | 4.04865/2 |
| p-value | 0.132083 |

: Reference-input three-point fit summary from
`reference_input_hadronic_lineshape_fit.json`. The ISR-template amplitude is
not the LEP pseudo-observable sigma0_had. {#tbl:v7-fit}

| Scan group | Published correction factor | Reference uncertainty | Local-reference pull |
|---|---:|---:|---:|
| low_scan | 0.970433 | 0.002813 | 3.264 |
| peak | 0.959312 | 0.000748 | 19.801 |
| high_scan | 1.00879 | 0.002424 | −1.193 |

: Effective published correction factors applied to the local generated-before
candidate for the reference-input validation. The large peak pull shows why
the local-MC candidate alone is not promoted to a final efficiency; published
reference correction inputs are part of the active contract. {#tbl:v7-corrections}

![Reference-input hadronic lineshape validation. The points are the three
fixed-seed archived-data hadronic cross sections after applying explicit
published reference correction inputs, and the curve is the leading-log
ISR-convolved Breit-Wigner shape with published ALEPH $M_Z$ and $\Gamma_Z$
fixed. The fitted normalization is an ISR-template amplitude for validation,
not the deconvolved LEP $\sigma^0_{had}$ pseudo-observable and not an
independent ALEPH official reproduction.](figures/reference_input_hadronic_lineshape_fit.pdf){#fig:v7-reference-input-lineshape}

Before applying published effective correction factors, the local
generated-before candidate gives $\chi^2/\mathrm{ndf}=55.8236/2$ with
$p=7.55\times 10^{-13}$. This is not treated as a failure of file recovery.
It is the quantitative reason the downscoped validation uses published
reference correction inputs rather than claiming a fully local efficiency.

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

The human-gate question is therefore narrow: whether the reference-input
hadronic validation contract is acceptable for proceeding to the corresponding
Phase 4c full-data reference-input validation. If approved, Phase 4c must keep
the same provenance labels and must not turn published external inputs into
independent local measurements.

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
