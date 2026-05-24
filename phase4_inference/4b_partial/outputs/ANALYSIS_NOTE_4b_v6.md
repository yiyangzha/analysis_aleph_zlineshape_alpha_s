---
title: "ALEPH Z Lineshape Hadronic Preparation: Phase 4b v6 Status and Downscope Diagnostics"
author: "Phase 4b v6 note writer"
date: "2026-05-24"
bibliography: references.bib
link-citations: true
---

## Abstract {-}

This Phase 4b v6 note is a **status/downscope** update for the archived
ALEPH Z-pole hadronic-preparation branch. It is not a Phase 4b human-gate
approval package, it does not request full unblinding, it does not authorize
Phase 4c, and it does not authorize final results. The v6 executor commit
`d4e01a6` adds row-level hadronic lineshape diagnostics and an explicit
unblockability matrix, but the machine-readable gate status remains blocked:
`human_gate_package_ready=false`, `phase4c_authorized=false`,
`final_results_authorized=false`, and
`downscope_recommendation=formal_review_required`.

The v6 material extends v5 with twelve row-level candidate inputs, a
generated-before denominator semantics audit, row-level candidate covariance,
a reduced full-covariance toy-fit diagnostic, and a blocker matrix. These
objects are diagnostic only. No final local $M_Z$, $\Gamma_Z$,
$\sigma^0_{had}$, local e/mu/tau result, local `R_l`, local `Gamma_l`,
local `N_nu`, alpha-s, or D19 thrust result is quoted. Table 21 is used only
as a validation overlay and is not used for calibration, tuning, luminosity,
corrections, efficiency, or fit choices [@ALEPHZedometry1999].

# Change Log {-}

**Phase 4b v6 (row-level hadronic gate downscope, 2026-05-24)**
- Updates the Phase 4b v5 status note with the v6 hadronic lineshape gate
  artifacts from executor commit `d4e01a6`.
- Adds twelve row-level generated-before candidate inputs and Table 21
  validation-only ratio diagnostics with `table21_used_for_calibration=false`.
- Adds the generated-before denominator semantics audit: the near-peak
  generated-before candidate is documented, but scan-wide final-efficiency
  support remains false.
- Adds row-level candidate covariance and a reduced full-covariance toy-fit
  diagnostic. The diagnostic clears the v5 trivial-fit alarm for this reduced
  plumbing test, but its poor goodness of fit and non-ISR model keep the gate
  blocked.
- Adds the explicit unblockability/downscope matrix with
  `downscope_recommendation=formal_review_required`.
- Preserves every no-final-result guard from v5: no human gate, no Phase 4c,
  no full unblinding, no final local hadronic lineshape parameters, no local
  lepton-channel quantities, no local `R_l`, no local `Gamma_l`, no local
  `N_nu`, no alpha-s, and no D19 thrust revival.

**Phase 4b v5 (hadronic gate diagnostics, 2026-05-24)**
- Added the generated-before scan-aggregate candidate path and candidate
  covariance/fit plumbing diagnostics while preserving status-only guard
  language.

**Phase 4b v4 (hadronic status guard, 2026-05-24)**
- Established the status-only Phase 4b note after the Phase 4a v4 preparation
  PASS and the Phase 4b executor hadronic status guard.

# Current Scope

Phase 4b v6 remains status-only. The package now contains row-level candidate
cross-section inputs, a denominator semantics audit, a candidate covariance,
and a reduced toy-fit diagnostic. None of those artifacts resolves the physics
inputs required for a Phase 4b human-gate package.

The v6 blocker status is controlled by
`phase4_inference/4b_partial/outputs/results/hadronic_lineshape_gate_v6_status.json`.
The inherited
`phase4_inference/4b_partial/outputs/results/hadronic_phase4b_scope_status.json`
remains a scope-guard and split/yield-mechanics source, but it is not the
v6 blocker authority. The guard values in @tbl:v6-global-guards are binding
for this note.

| Guard | Value |
|---|---:|
| phase4b_gate_attempt_status | `v6_row_level_diagnostics_downscope_package` |
| downscope_recommendation | `formal_review_required` |
| final_results_authorized | false |
| full_unblinding_performed | false |
| human_gate_package_ready | false |
| phase4c_authorized | false |
| fixed_seed_10_percent_only | true |
| derives_luminosity_from_counts | false |
| uses Table 21 or archive fraction for correction | false |
| quotes_final_mz_gamma_sigma0_had | false |
| quotes_local_leptonic_results | false |
| quotes_local_r_l | false |
| quotes_local_n_nu | false |
| quotes_alpha_s | false |
| d19_thrust_revived | false |

: Global status guards from `hadronic_lineshape_gate_v6_status.json`, with
scope-guard continuity from `hadronic_phase4b_scope_status.json`. These values
define v6 as a diagnostic status/downscope note and prevent use as approval
material. {#tbl:v6-global-guards}

The active hadronic branch remains preparation-only. D19 thrust remains
`unsupported_downscope_required` and legacy audit only. The local lepton,
local `R_l`, local `Gamma_l`, local `N_nu`, and alpha-s branches remain
blocked by the hadronic-aftercut archive and missing local lepton-channel
inputs.

| Branch | Status | Guard |
|---|---|---|
| hadronic lineshape | `active_preparation_only` | final fit unauthorized; Phase 4c unauthorized |
| local lepton channels | `blocked_by_hadronic_aftercut_archive` | no local e/mu/tau yields quoted |
| local `R_l` | `blocked_by_missing_local_lepton_channels` | no local ratio formed |
| local `Gamma_l` | blocked with local lepton-channel extraction | no local leptonic width quoted |
| local `N_nu` | `blocked_by_missing_local_widths_and_r_l` | no local invisible-width result |
| alpha-s | `blocked_for_local_extraction` | no `R_l` alpha-s or thrust alpha-s quoted |
| D19 thrust | `unsupported_downscope_required` | forbidden for Phase 4b gate use; legacy audit only |

: Branch status summary from `hadronic_phase4b_scope_status.json`, with the
local `Gamma_l` guard stated explicitly from the same blocked lepton-width
scope. The D19 row is retained only to prevent accidental revival of the
unsupported thrust path. {#tbl:v6-branch-status}

# Fixed-Seed 10 Percent Mechanics

The only passing 10 percent validation remains the deterministic hadronic
split/yield mechanics check. It scanned 3,050,610 archived entries, retained
305,413 partial entries, and selected 289,131 hadronic events under the stored
`passesAll` selection with finite `Energy`, `Thrust`, `nParticle`, and
`nChargedHadrons`. The retained entry fraction is 0.100115 for the
predeclared 0.10 split, using seed 2,026,052,304 and hash method
`blake2b_digest64_seed_file_entry_run_event`.

This remains a mechanics check only. It is not a cross-section validation,
not a fit validation, not a final observed result, and not a route to Phase 4c
or full unblinding.

| Quantity | Value |
|---|---:|
| entries scanned | 3,050,610 |
| partial entries | 305,413 |
| partial entry fraction | 0.100115 |
| partial selected count | 289,131 |
| selected split pull | 0.346 |
| max split/yield pull | 1.683 |
| selected-key digest | `835d24b1caca6aa95fc5ad0ad5caa19c` |
| validation type | `split_and_selected_yield_mechanics_only` |

: Fixed-seed split summary from `hadronic_phase4b_scope_status.json`. The
digest is the reproducibility contract for rerunning the same partial split.
{#tbl:v6-split-summary}

![Partial split fraction by file. The points show the deterministic fixed-seed
10 percent data fraction in each archived data file with binomial
uncertainties around the target fraction. The figure validates only split
mechanics and does not validate cross sections, fitted Z parameters, or
full-data unblinding.](figures/partial_split_fraction_by_file.pdf){#fig:v6-partial-split-fraction}

The scan-group selected-yield mechanics rows remain consistent with the Phase
3 handoff scaled by 0.10. The largest absolute scan-group split/yield pull is
1.647, so the partial sample covers the local scan groups as expected. This
statement is limited to selected-yield mechanics and does not validate
detector corrections, luminosity normalization, or lineshape fitting.

| Local scan group | Partial total | Partial selected | Expected selected | Selected pull |
|---|---:|---:|---:|---:|
| high_scan | 20,143 | 19,046 | 19,030.1 | 0.121 |
| low_scan | 13,139 | 12,443 | 12,361.3 | 0.775 |
| near_peak_side | 13,724 | 12,960 | 13,139.1 | −1.647 |
| peak | 258,407 | 244,682 | 244,423.8 | 0.551 |

: Fixed-seed 10 percent selected-yield rows from
`hadronic_phase4b_scope_status.json.hadronic_10_percent_validation.scan_group_rows`.
The expected selected column is the Phase 3 selected-yield handoff multiplied
by the predeclared split fraction. {#tbl:v6-scan-groups}

![Partial hadronic yields by scan group. The 10 percent selected yields are
compared with the Phase 3 full-data selected-yield handoff scaled by the
predeclared split fraction. The figure confirms scan-group coverage of the
partial sample, but it does not form absolute cross sections, luminosities, or
lineshape parameters.](figures/partial_hadronic_yields_by_scan_group.pdf){#fig:v6-partial-hadronic-yields}

# V6 Row-Level Candidate Inputs

The v6 executor serializes twelve row-level candidate inputs. The selected
yields are the fixed-seed 10 percent archived hadronic split, and the
luminosities are published ALEPH Table 4 external inputs scaled by the split
fraction [@ALEPHZedometry1999]. The generated-before MC efficiency remains
candidate-only and is not promoted to a final scan-wide correction.

The Table 21 columns in @tbl:v6-row-candidates are validation-only. They are
not calibration inputs, not luminosity inputs, not correction inputs, not
efficiency inputs, and not fit targets. Large validation pulls therefore flag
the diagnostic scale problem; they do not define a correction
[@ALEPHZedometry1999].

| Row | sqrt(s) [GeV] | Selected | 10% lumi [nb^-1] | Candidate sigma [nb] | T21 ratio | T21 pull | Fit use |
|---|---:|---:|---:|---:|---:|---:|---|
| 1992:lcal | 91.276 | 32,379 | 1,229.75 | 35.074 ± 0.206 | 1.1412 | 19.82 | yes |
| 1992:sical | 91.270 | 19,701 | 874.90 | 29.996 ± 0.217 | 0.9792 | −2.77 | yes |
| 1993:peak-pre-scan | 91.303 | 13,557 | 531.36 | 33.987 ± 0.297 | 1.1090 | 10.75 | yes |
| 1993:peak-2 | 89.432 | 6,386 | 806.96 | 10.542 ± 0.133 | 1.0658 | 4.71 | yes |
| 1993:peak | 91.187 | 22,011 | 913.54 | 32.096 ± 0.220 | 1.0534 | 7.04 | yes |
| 1993:peak+2 | 93.015 | 9,381 | 869.03 | 14.380 ± 0.150 | 1.0248 | 2.22 | yes |
| 1994:peak-no-sical | 91.219 | 36,251 | 1,243.95 | 38.820 ± 0.205 | 1.2747 | 38.34 | no |
| 1994:peak | 91.197 | 93,395 | 4,269.52 | 29.139 ± 0.098 | 0.9588 | −11.90 | yes |
| 1995:peak-pre-scan | 91.293 | 20,617 | 1,239.60 | 22.155 ± 0.155 | 0.7224 | −49.57 | no |
| 1995:peak-2 | 89.440 | 6,057 | 812.14 | 9.935 ± 0.129 | 0.9957 | −0.32 | yes |
| 1995:peak | 91.282 | 19,731 | 487.25 | 53.943 ± 0.412 | 1.7669 | 54.51 | yes |
| 1995:peak+2 | 92.968 | 9,665 | 937.25 | 13.737 ± 0.143 | 0.9608 | −3.70 | yes |

: Row-level generated-before candidate inputs from
`hadronic_lineshape_row_inputs_v6.json`. Rows marked "no" in the fit-use
column are excluded from the reduced toy diagnostic because their luminosity
status is not an independent measured published luminosity. {#tbl:v6-row-candidates}

<!-- COMPOSE: side-by-side -->

![V6 row-level candidate hadronic cross sections. The points use fixed-seed
10 percent selected archived hadronic yields, published ALEPH Table 4
luminosities, and the generated-before MC efficiency candidate. Published
Table 21 cross sections are drawn only as validation references and are not
used to choose, tune, or calibrate the candidate inputs. The spread of the row
points is therefore a diagnostic blocker, not a local lineshape
measurement.](figures/hadronic_lineshape_v6_row_cross_sections.pdf){#fig:v6-row-cross-sections}

![V6 Table 21 validation ratios. The ratios localize which row-level
candidate inputs differ most strongly from the published validation table.
This diagnostic does not define any correction, scale factor, luminosity,
efficiency, or fit target. The large excursions reinforce that the package is
a downscope/unblockability artifact, not a human-gate approval
package.](figures/hadronic_lineshape_v6_table21_ratios.pdf){#fig:v6-table21-ratios}

# Generated-Before Denominator Semantics Audit

The v6 generated-before audit is improved relative to v5 because it records
the denominator evidence explicitly. The local MC tree `tgenBefore` has more
entries than the reconstructed tree `t`, which supports a generated-before
interpretation for a near-peak candidate. That evidence is insufficient for a
scan-wide final efficiency because the local detector MC is at one near-peak
energy only and the official selection-equivalence semantics remain
unrecovered.

| Item | Value |
|---|---|
| executive status | `near_peak_generated_before_candidate_audited_not_scan_wide_final` |
| human gate blocker | true |
| supports near-peak denominator candidate | true |
| supports scan-wide final efficiency | false |
| generated-before numerator | 731,006 |
| generated-before denominator | 973,769 |
| generated-before candidate efficiency | 0.750698 ± 0.000438 |
| aftercut-retention numerator | 731,006 |
| aftercut-retention denominator | 771,597 |
| aftercut-retention efficiency | 0.947394 ± 0.000254 |
| MC energy coverage | local MC reconstructed `Energy` is 91.199997 GeV only |

: Generated-before denominator semantics from
`hadronic_lineshape_generated_before_semantics_v6.json`. The
generated-before row is a candidate denominator audit, while the
aftercut-retention row is conditional on events already present in the
reconstructed aftercut ntuples. {#tbl:v6-generated-before-semantics}

The limitations serialized in the JSON are binding. `tgenBefore` having more
entries than `t` does not prove final denominator semantics; it also does not
provide off-peak acceptance, selected-data period mapping, or equivalence
between local `passesAll` and the official ALEPH Table 9 denominator. The
candidate efficiency therefore remains a blocker rather than an activated
correction.

# Covariance And Reduced-Fit Diagnostic

The v6 covariance is row-level and positive semidefinite in the serialized
diagnostic. It includes selected-count statistics, published luminosity
statistical terms, a common generated-before MC-efficiency candidate term, and
source-backed ALEPH Tables 5 and 7 luminosity systematic candidates where the
luminosity row is measured [@ALEPHZedometry1999]. It is still not the final
fit covariance.

| Diagnostic | Value |
|---|---:|
| covariance status | `row_level_candidate_covariance_not_final_fit_covariance` |
| rank | 12 |
| min eigenvalue | 0.010262 |
| max eigenvalue | 0.172758 |
| condition number | 16.834 |
| finite | true |
| symmetric | true |
| PSD with tolerance | true |
| full covariance used in reduced fit | true |
| rows in covariance | 12 |
| rows used in reduced fit | 10 |

: Candidate covariance diagnostics from
`hadronic_lineshape_covariance_v6.json`. These checks support only the
diagnostic gate status and do not make the covariance fit-ready for a final
hadronic lineshape extraction. {#tbl:v6-covariance-diagnostics}

The final-covariance blockers remain explicit in the JSON: official local
period/run-boundary and luminosity denominator mapping; correction/background
covariance for the local compact aftercut denominator; off-peak acceptance
covariance matched to the local archive; resolved ALEPH Table 2 beam-energy
covariance convention; ALEPH Ref. 41 or equivalent full covariance package;
and reviewed final corrected-cross-section covariance. These missing terms
are not optional refinements for a final fit. No separate BibTeX key for
ALEPH Ref. 41 is present in this note's bibliography, so the Ref. 41-equivalent
requirement is cited through the ALEPH zedometry paper and the upstream
covariance artifact source trail [@ALEPHZedometry1999].

<!-- COMPOSE: side-by-side -->

![V6 row-level candidate covariance correlation. The matrix shows
correlations among the twelve row-level generated-before candidate inputs,
including common candidate-efficiency and candidate luminosity systematic
components. This is a diagnostic covariance only, not the final hadronic
lineshape fit covariance. The missing final covariance terms listed in
@tbl:v6-covariance-diagnostics prevent human-gate use.](figures/hadronic_lineshape_v6_covariance_correlation.pdf){#fig:v6-covariance-correlation}

The reduced fit is a non-final diagnostic only. It fixes external ALEPH
reference resonance parameters from the strategy/source artifacts, fits only a
toy amplitude, and uses a non-ISR Lorentzian model. The diagnostic has
positive degrees of freedom and clears the trivial-fit alarm that blocked the
three-point v5 toy fit, but its goodness of fit is poor and it is not a
ZFITTER-, TOPAZ0-, or MIZA-equivalent implementation [@ALEPHZedometry1999;
@LEPEWWG2006].

| Item | Value |
|---|---:|
| fit status | `computed_reduced_diagnostic_not_final` |
| input granularity | `row_level_10_percent_candidate` |
| n points | 10 |
| n parameters | 1 |
| ndf | 9 |
| chi2 | 5,327.12 |
| p-value | 0.0 |
| fit triviality alarm | false |
| full covariance used | true |
| max absolute diagonal residual pull | 54.02 |
| validation use | `nonfinal_row_level_scale_and_residual_diagnostic_only` |

: Reduced toy-fit diagnostic from `hadronic_lineshape_reduced_fit_v6.json`.
The table intentionally omits the toy fitted amplitude and any external
resonance-parameter numbers because this note does not quote local or final
lineshape parameters. {#tbl:v6-reduced-fit}

![V6 reduced fit residuals. The residuals compare row-level candidate inputs
to a non-final toy Lorentzian with fixed external reference resonance
parameters. This figure is a scale and residual diagnostic only and does not
authorize final local resonance-parameter results. The large residual pulls
are part of the downscope evidence, not a calibration target.](figures/hadronic_lineshape_v6_reduced_fit_residuals.pdf){#fig:v6-reduced-fit-residuals}

# Blocker And Downscope Status

The v6 package remains blocked for Phase 4b human-gate approval because the
inputs required for a non-circular local hadronic lineshape result are still
unavailable. The machine-readable downscope recommendation is
`formal_review_required`, and the recommended action is
`reviewed_downscope_or_pause_for_external_inputs`. The next valid analysis
action is formal review of the downscope package or recovery of the external
inputs, not Phase 4c authorization.

| Criterion | Status | Passes? | Needed? | Required external input or action |
|---|---|---:|---:|---|
| exact local period and luminosity denominator mapping | `blocked_exact_mapping_not_recovered` | false | true | Official ALEPH run-period and local archive denominator mapping |
| correction/background applicability | `candidate_only_not_activated` | false | true | Selection-equivalence and source-specific correction/background applicability for local compact aftercut files |
| full generated-to-selected efficiency | `near_peak_generated_before_candidate_audited_not_scan_wide_final` | false | true | Validate generated-before denominator semantics and scan-wide applicability, or formally downscope |
| off-peak acceptance or detector MC | `STILL BLOCKED` | false | true | Off-peak detector-level MC or citable schema-matched acceptance-versus-energy correction with covariance |
| full fit covariance | `row_level_candidate_covariance_not_final_fit_covariance` | false | true | ALEPH Ref. 41 or equivalent covariance package, resolved Table 2 beam-energy convention, and final corrected-cross-section covariance |
| ISR-convoluted fit implementation | `reduced_toy_diagnostic_not_zfitter_equivalent` | false | true | ZFITTER/TOPAZ0-equivalent ISR/EW model implementation or reviewed maintained equivalent |
| fit triviality alarm for diagnostic | `cleared_for_reduced_diagnostic` | true | false | No external input required for this diagnostic-only item; it does not unblock the human gate |

: Unblockability matrix from `hadronic_lineshape_unblockability_matrix_v6.json`.
The first six rows remain blockers before any Phase 4b human-gate package;
the final row says only that the reduced diagnostic is no longer algebraically
trivial. {#tbl:v6-blocker-matrix}

![V6 blocker matrix. The matrix summarizes which human-gate criteria are
still failed, partially improved, or diagnostic-only. Its purpose is to make
the downscope/unblocking decision reviewable without quoting any final physics
result. The figure should be read together with @tbl:v6-blocker-matrix: the
single passing diagnostic row does not authorize Phase 4c.](figures/hadronic_lineshape_v6_blocker_matrix.pdf){#fig:v6-blocker-matrix}

# D19 And Forbidden Outputs

D19 thrust remains `unsupported_downscope_required`. Existing 10 percent
thrust JSONs and figures are retained as pre-downscope audit history only and
cannot be used for a human gate, Phase 4c, observed thrust, or thrust alpha-s.
This v6 note does not tune, bypass, or revive the failed D19 path.

The forbidden-output boundary is unchanged. This note contains no final local
$M_Z$, $\Gamma_Z$, or $\sigma^0_{had}$; no local e/mu/tau channel result; no
local `R_l`; no local `Gamma_l`; no local `N_nu`; no local `R_l` alpha-s; and
no thrust alpha-s. It also contains no count-derived luminosity and no
Table-21-derived correction. Phase 4c and full unblinding remain unauthorized.

# Machine-Readable Sources

This note was written from artifacts, JSON files, reviews, and the figure
inventory only. It does not read ROOT data files and does not write analysis
code. JSON files are the source of truth for the numbers in this note.

| Source | Role in v6 |
|---|---|
| `hadronic_lineshape_gate_v6_status.json` | v6 gate status, global guards, row count, validation flags, remaining blockers |
| `hadronic_lineshape_row_inputs_v6.json` | twelve row-level candidate inputs, Table 21 validation-only ratios and pulls, fit exclusions |
| `hadronic_lineshape_period_mapping_v6.json` | period/luminosity mapping status and official-run-boundary blocker |
| `hadronic_lineshape_generated_before_semantics_v6.json` | generated-before denominator evidence, aftercut-retention comparison, near-peak-only limitation |
| `hadronic_lineshape_covariance_v6.json` | row-level candidate covariance diagnostics, source basis, missing final covariance terms |
| `hadronic_lineshape_reduced_fit_v6.json` | reduced full-covariance toy-fit diagnostic and final-result authorization guards |
| `hadronic_lineshape_unblockability_matrix_v6.json` | blocker matrix, required external inputs, formal-review-required downscope recommendation |
| `partial_commitment_status_v6.json` | v6 D8 commitment overlay distinguishing the reduced non-final toy diagnostic from a final hadronic lineshape fit |
| `hadronic_phase4b_scope_status.json` | inherited global scope guards, branch statuses, and fixed-seed 10 percent split/yield mechanics; not the v6 blocker-status authority |
| `HADRONIC_LINESHAPE_GATE_v6.md` | focused prose artifact for the v6 hadronic gate |
| `ANALYSIS_NOTE_4b_v5.md` | source status-note structure and continuity |

: Machine-readable and continuity source inventory for Phase 4b v6.
{#tbl:v6-sources}

# Reproduction And Handoff

The v6 hadronic gate artifacts are reproduced by the v6 Phase 4b tasks. The
status note itself is a handoff to review and possible formal downscope, not a
request to approve human-gate unblinding.

```bash
pixi run p4b-hadronic-lineshape-gate-v6
pixi run p4b-hadronic-lineshape-plots-v6
pixi run p4b-check
```

The typesetter should compile this as a status/downscope Phase 4b v6 note.
Do not add approval language, unblinding language, final-result wording, or a
human-gate checklist. A future approval package must first resolve the six
remaining hadronic blockers with reviewed, non-circular inputs and then pass
the required Phase 4b review and human gate.
