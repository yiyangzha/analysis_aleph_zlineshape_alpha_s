# Phase 4a Hadronic Period Mapping Diagnostic

## Summary

This artifact is a non-final diagnostic for the corrected-scope ALEPH
hadronic lineshape preparation branch. It inspects local archived data ROOT
metadata, local energy clustering, ALEPH Table 4 nearest-period assignments,
and denominator/subsampling semantics. It does not quote final `M_Z`,
`Gamma_Z`, `sigma0_had`, local lepton-channel quantities, local `R_l`, local
`Gamma_l`, local `N_nu`, or local `R_l` alpha_s.

The diagnostic conclusion is `possible_groupwise_archive_fraction_hypothesis_requires_source_validation`. The local
files contain event and run identifiers, but no branch that proves an
ALEPH-publication period label, luminosity denominator, prescale correction,
or archive subsampling fraction. Diagnostic archive fractions inferred from
ALEPH Table 21 are external-reference checks only and are not corrections,
calibrations, or fit inputs.

## Branch Metadata

The scan enumerated scalar `t` tree branches in each local data file and
summarized branch titles, typenames, interpretations, finite counts, ranges,
and small unique-value samples in
`phase4_inference/4a_expected/outputs/hadronic_period_mapping_diagnostics.json`.
The branches relevant to period or denominator semantics are summarized here.

| File | Relevant scalar branches | Run or period branches | Denominator candidates |
| --- | --- | --- | --- |
| LEP1Data1992_recons_aftercut-MERGED.root | EventNo, RunNo, year, Energy, particleWeight, passesNTupleAfterCut, passesTotalChgEnergyMin, passesNTrkMin, passesSTheta, passesMissP, passesISR, passesWW, passesNeuNch, passesAll, passesLEP1TwoPC | RunNo | particleWeight, passesNTupleAfterCut, passesTotalChgEnergyMin, passesNTrkMin, passesSTheta, passesMissP, passesISR, passesWW, passesNeuNch, passesAll, passesLEP1TwoPC |
| LEP1Data1993_recons_aftercut-MERGED.root | EventNo, RunNo, year, Energy, particleWeight, passesNTupleAfterCut, passesTotalChgEnergyMin, passesNTrkMin, passesSTheta, passesMissP, passesISR, passesWW, passesNeuNch, passesAll, passesLEP1TwoPC | RunNo | particleWeight, passesNTupleAfterCut, passesTotalChgEnergyMin, passesNTrkMin, passesSTheta, passesMissP, passesISR, passesWW, passesNeuNch, passesAll, passesLEP1TwoPC |
| LEP1Data1994P1_recons_aftercut-MERGED.root | EventNo, RunNo, year, Energy, particleWeight, passesNTupleAfterCut, passesTotalChgEnergyMin, passesNTrkMin, passesSTheta, passesMissP, passesISR, passesWW, passesNeuNch, passesAll, passesLEP1TwoPC | RunNo | particleWeight, passesNTupleAfterCut, passesTotalChgEnergyMin, passesNTrkMin, passesSTheta, passesMissP, passesISR, passesWW, passesNeuNch, passesAll, passesLEP1TwoPC |
| LEP1Data1994P2_recons_aftercut-MERGED.root | EventNo, RunNo, year, Energy, particleWeight, passesNTupleAfterCut, passesTotalChgEnergyMin, passesNTrkMin, passesSTheta, passesMissP, passesISR, passesWW, passesNeuNch, passesAll, passesLEP1TwoPC | RunNo | particleWeight, passesNTupleAfterCut, passesTotalChgEnergyMin, passesNTrkMin, passesSTheta, passesMissP, passesISR, passesWW, passesNeuNch, passesAll, passesLEP1TwoPC |
| LEP1Data1994P3_recons_aftercut-MERGED.root | EventNo, RunNo, year, Energy, particleWeight, passesNTupleAfterCut, passesTotalChgEnergyMin, passesNTrkMin, passesSTheta, passesMissP, passesISR, passesWW, passesNeuNch, passesAll, passesLEP1TwoPC | RunNo | particleWeight, passesNTupleAfterCut, passesTotalChgEnergyMin, passesNTrkMin, passesSTheta, passesMissP, passesISR, passesWW, passesNeuNch, passesAll, passesLEP1TwoPC |
| LEP1Data1995_recons_aftercut-MERGED.root | EventNo, RunNo, year, Energy, particleWeight, passesNTupleAfterCut, passesTotalChgEnergyMin, passesNTrkMin, passesSTheta, passesMissP, passesISR, passesWW, passesNeuNch, passesAll, passesLEP1TwoPC | RunNo | particleWeight, passesNTupleAfterCut, passesTotalChgEnergyMin, passesNTrkMin, passesSTheta, passesMissP, passesISR, passesWW, passesNeuNch, passesAll, passesLEP1TwoPC |

`RunNo` and `EventNo` are present and usable as local identifiers. The only
energy-period information found in the compact archive is local `Energy`,
filename/year information, and the `year` branch where present. No scalar
branch with luminosity, prescale, or explicit ALEPH Table 4 period semantics
was found.

## Local To Published Mapping

Local energy groups were matched to ALEPH Table 4 using the published year and
nearest published centre-of-mass energy. This is the same external-input
direction as the existing hadronic continuation: local counts are assigned to
published periods, but no luminosity is derived from counts.

| Table 4 row | Selected | Local energies | Max residual GeV | Category |
| --- | --- | --- | --- | --- |
| 1992:lcal | 324135 | 1 | 0.000001 | independent_absolute_validation |
| 1992:sical | 198391 | 1 | 0.000003 | independent_absolute_validation |
| 1993:peak | 218880 | 61 | 0.043003 | independent_absolute_validation |
| 1993:peak+2 | 92576 | 54 | 0.051003 | independent_absolute_validation |
| 1993:peak-2 | 62981 | 54 | 0.054002 | independent_absolute_validation |
| 1993:peak-pre-scan | 135619 | 44 | 0.027002 | independent_absolute_validation |
| 1994:peak | 932875 | 39 | 0.053003 | independent_absolute_validation |
| 1994:peak-no-sical | 360292 | 41 | 0.209001 | diagnostic_only_table21_ratio_only_due_luminosity |
| 1995:peak | 196355 | 24 | 0.121996 | independent_absolute_validation |
| 1995:peak+2 | 97725 | 33 | 0.019003 | independent_absolute_validation |
| 1995:peak-2 | 60632 | 30 | 0.022001 | independent_absolute_validation |
| 1995:peak-pre-scan | 209082 | 37 | 0.489997 | diagnostic_only_table21_ratio_only_due_luminosity |

Rows with no local coverage remain explicit in the JSON output under
`table4_rows_with_no_local_coverage` and `table21_rows_with_no_local_coverage`.
Many-to-one assignments are common because several local `Energy` values
cluster around one published Table 4 row, especially in scan files. This
supports using local energy clustering as diagnostic metadata, but it does not
supply reviewed run-period boundaries or covariance.

## Denominator Semantics

For independent rows with archived selected counts and ALEPH Table 21 hadronic
cross sections, the script computes
`diagnostic_implied_archive_fraction_from_external_reference =
N_selected / (L_Table4 * sigma_Table21)`. This quantity is deliberately named
as an archive-fraction diagnostic from an external reference. It is not a
correction, not a calibration, and not a fit input.

| Row | Scan group | Diagnostic archive fraction | Category |
| --- | --- | --- | --- |
| 1992:lcal | peak | 0.8576 | independent_absolute_validation |
| 1992:sical | peak | 0.7403 | independent_absolute_validation |
| 1993:peak | peak | 0.7864 | independent_absolute_validation |
| 1993:peak+2 | high_scan | 0.7592 | independent_absolute_validation |
| 1993:peak-2 | low_scan | 0.7891 | independent_absolute_validation |
| 1993:peak-pre-scan | peak | 0.8329 | independent_absolute_validation |
| 1994:peak | peak | 0.7190 | independent_absolute_validation |
| 1994:peak-no-sical | peak | 0.9511 | diagnostic_only_table21_ratio_only_due_luminosity |
| 1995:peak | peak | 1.3200 | independent_absolute_validation |
| 1995:peak+2 | high_scan | 0.7293 | independent_absolute_validation |
| 1995:peak-2 | low_scan | 0.7482 | independent_absolute_validation |
| 1995:peak-pre-scan | peak | 0.5500 | diagnostic_only_table21_ratio_only_due_luminosity |

The spread summary is serialized by year and scan group. The global
coefficient of variation for independent rows is
`0.20441694505644586`.

- `approximately_constant_diagnostic_archive_fraction` for `scan_group:low_scan`: requires_source_validation_not_a_correction.
- `approximately_constant_diagnostic_archive_fraction` for `scan_group:high_scan`: requires_source_validation_not_a_correction.

Three-scan aggregation is also serialized. It can reduce row-to-row scatter
for visualization, but it cannot replace period-level luminosity, correction,
or covariance inputs.

## Figure

![Diagnostic implied archive fraction for local ALEPH hadronic aftercut rows. The points show `N_selected / (L_Table4 * sigma_Table21)` for Table 21-matched rows, with uncertainties from selected-count statistics only; ALEPH Table 21 is used only as an external reference. The large row-to-row spread and sparse group-level stability mean the inferred fractions remain denominator/subsampling hypotheses requiring source validation, not corrections.](figures/hadronic_period_mapping_archive_fraction.pdf){#fig:hadronic-period-mapping}

## Machine-Readable Outputs

- `phase4_inference/4a_expected/outputs/hadronic_period_mapping_diagnostics.json`
- `phase4_inference/4a_expected/outputs/hadronic_period_mapping_diagnostics.csv`
- `phase4_inference/4a_expected/outputs/figures/hadronic_period_mapping_archive_fraction.pdf`
- `phase4_inference/4a_expected/outputs/figures/hadronic_period_mapping_archive_fraction.png`

## Remaining Blockers

| Blocker |
| --- |
| reviewed local applicability of source-specific hadronic background fractions and uncertainties |
| full generated-to-selected hadronic efficiency or reviewed acceptance of published ALEPH correction candidates for the local compact aftercut archive |
| off-peak acceptance-versus-energy correction or off-peak detector MC matched to the local compact aftercut archive |
| active beam-energy, luminosity, correction, and statistical covariance |
| ISR-convoluted Breit-Wigner implementation using the recovered cited correction convention |

Additional blockers remain: source validation of any archive fraction or
subsampling hypothesis, reviewed run-period boundaries, active beam-energy and
luminosity covariance, local correction applicability, source-specific
background inputs, off-peak acceptance, and an ISR-convoluted Breit-Wigner
implementation. D19 thrust remains `unsupported_downscope_required` and is not
revived by this diagnostic.

## Reproduction

```bash
pixi run p4a-hadronic-period-mapping
```
