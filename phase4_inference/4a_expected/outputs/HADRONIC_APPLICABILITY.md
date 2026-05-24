# Phase 4a Hadronic Applicability Diagnostic

## Summary

This artifact is a non-final diagnostic for the corrected-scope ALEPH
hadronic lineshape branch. It tests whether local selected hadronic yields,
published ALEPH Table 4 luminosities, and candidate efficiency semantics can
numerically resemble the published ALEPH Table 21 hadronic cross sections. It
does not calibrate to Table 21 and does not quote final `M_Z`, `Gamma_Z`, or
`sigma0_had`.

The diagnostic conclusion is
`no_local_candidate_clears_semantic_review`. This does not remove the remaining
blockers because `tgenBefore` semantics, exact local period mapping, active
covariance, local applicability of correction candidates, and the ISR fit
implementation are still unresolved.

## Method

For each local 1992-1995 row with archived selected hadronic events and a
published ALEPH Table 21 hadronic cross section, the raw selected rate is
computed as `sigma_raw_nb = N_selected / L_pub_nb_inv`. For each local MC
efficiency candidate, the candidate-corrected rate is computed as
`sigma_candidate_nb = N_selected / (L_pub_nb_inv * epsilon_candidate)`. The
published cross section is used only as an external validation/reference
target; no luminosity, efficiency, background, or scale factor is derived from
Table 21.

Rows where ALEPH marks the Table 21 cross-section row as
`ratio_only_due_luminosity` or where Table 4 marks the luminosity as
`indicative_from_selected_hadrons` are retained only as diagnostic rows. They
are excluded from the independent absolute compatibility summary because using
them would weaken the anti-tautology guard.

Uncertainties are diagonal diagnostics only. The local selected-yield
uncertainty uses sqrt(N), local MC efficiency uncertainty uses the serialized
binomial uncertainty, and the published luminosity statistical relative
uncertainty uses ALEPH Table 4 `stat_error_per_mil` where available. Rows
without a Table 4 row uncertainty are labelled
`missing_table4_stat_error_per_mil_diagnostic_only`; this diagnostic does not
silently set that term to zero. The Table 21 reference uncertainty uses the
quadrature of the published statistical and experimental systematic terms. No
full covariance is available here, so the pull summaries are not final chi2
values.

## Candidate Comparison

| Candidate | Independent rows | Mean ratio | Max |pull| | Status |
| --- | --- | --- | --- | --- |
| archive selection retention conditional on reconstructed t | 10 | 0.8742 | 156.70 | incompatible_or_requires_additional_acceptance_semantics |
| generated before to reconstructed selected efficiency candidate | 10 | 1.1032 | 102.05 | incompatible_or_requires_additional_acceptance_semantics |
| isr selected reconstructed candidate | 10 | 0.8742 | 156.70 | incompatible_or_requires_additional_acceptance_semantics |
| paired tgen to reconstructed selected efficiency candidate | 10 | 0.8742 | 156.70 | incompatible_or_requires_additional_acceptance_semantics |
| Raw selected rate | 10 | 0.8282 | 187.43 | incompatible_or_requires_additional_acceptance_semantics |

The generated-before-to-selected local MC candidate is the closest local-MC option by mean scale, but it still fails the diagonal residual/pull diagnostic. This supports the interpretation that the compact aftercut archive has additional acceptance, subsampling, period-mapping, or denominator-semantics effects that are not captured by a simple `N_selected / (L * epsilon)` correction. The archive-retention and paired-`tgen` options remain
lower than the Table 21 reference scale because their denominator is already
the compact aftercut archive, not a generated population.

## Published ALEPH Table 9 Candidates

| Candidate | Efficiency percent | Local use | Reason |
| --- | --- | --- | --- |
| charged track hadronic selection | 97.48 | reference_candidate_not_applied | ALEPH Table 9 efficiencies and backgrounds refer to official ALEPH generated-to-selected selection corrections. The local compact archive is already an aftercut hadronic sample, so applying these factors to N_selected/L would mix denominator semantics without a reviewed local selection-equivalence proof. |
| calorimeter hadronic selection | 99.07 | reference_candidate_not_applied | ALEPH Table 9 efficiencies and backgrounds refer to official ALEPH generated-to-selected selection corrections. The local compact archive is already an aftercut hadronic sample, so applying these factors to N_selected/L would mix denominator semantics without a reviewed local selection-equivalence proof. |

The charged-track and calorimeter efficiencies/backgrounds are not applied to
the local rate in this pass. The source values are explicit and citable, but
the formula would require knowing that the local compact aftercut denominator
matches ALEPH's official generated-to-selected denominator. That equivalence
is exactly one of the unresolved local-applicability blockers.

## Figure

![Hadronic selected-rate applicability diagnostic for the local ALEPH aftercut archive. The upper panel compares raw and local-MC-candidate corrected selected rates with ALEPH Table 21 cross sections used only as external references; the lower panel shows the candidate-to-Table-21 ratio for independent absolute-validation rows. The generated-before candidate is numerically closest, but it remains non-final because the `tgenBefore` denominator semantics and local period mapping are not reviewed.](figures/hadronic_applicability_cross_sections.pdf){#fig:hadronic-applicability}

## Machine-Readable Outputs

- `phase4_inference/4a_expected/outputs/hadronic_applicability_diagnostics.json`
- `phase4_inference/4a_expected/outputs/hadronic_applicability_diagnostics.csv`
- `phase4_inference/4a_expected/outputs/figures/hadronic_applicability_cross_sections.pdf`
- `phase4_inference/4a_expected/outputs/figures/hadronic_applicability_cross_sections.png`

## Remaining Blockers

| Blocker |
| --- |
| reviewed local applicability of source-specific hadronic background fractions and uncertainties |
| full generated-to-selected hadronic efficiency or reviewed acceptance of published ALEPH correction candidates for the local compact aftercut archive |
| off-peak acceptance-versus-energy correction or off-peak detector MC matched to the local compact aftercut archive |
| active beam-energy, luminosity, correction, and statistical covariance |
| ISR-convoluted Breit-Wigner implementation using the recovered cited correction convention |

Additional local blockers remain: semantic validation of `tgenBefore`, exact
period/run mapping to ALEPH Table 4 rows, active covariance for luminosity,
beam energy, corrections, and statistics, local applicability of the published
efficiency/background candidates, and implementation of the ISR-convoluted
Breit-Wigner model. No D19 thrust, observed thrust, Phase 4b/4c thrust, local
lepton-channel, local `R_l`, local `N_nu`, or local `R_l` alpha_s path is
revived by this diagnostic.

## Reproduction

```bash
pixi run p4a-hadronic-applicability
```
