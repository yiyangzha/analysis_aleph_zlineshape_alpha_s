---
title: "ALEPH Z Lineshape Hadronic Preparation: Phase 4b v5 Status Diagnostics"
author: "Phase 4b v5 note writer"
date: "2026-05-24"
bibliography: references.bib
link-citations: true
---

## Abstract {-}

This Phase 4b v5 note is a **status/diagnostic** update for the archived
ALEPH Z-pole hadronic-preparation branch. It is **not** a Phase 4b human-gate
approval package, it does not request approval for full unblinding, and it
does not authorize Phase 4c. It updates the Phase 4b v4 status note with the
hadronic lineshape gate diagnostics added in commits `5d12f0e` and `d7deb40`.

The new material is a candidate-only generated-before scan-aggregate path. It
uses fixed-seed 10 percent selected archived hadronic yields, scaled published
ALEPH Table 4 luminosities, and a local MC generated-before efficiency
candidate. The path is useful for scale diagnostics, but it is not a final
activated efficiency and not a final corrected cross-section measurement
because the generated-before denominator semantics still require review.
No final local $M_Z$, $\Gamma_Z$, or $\sigma^0_{had}$ is quoted. No local
e/mu/tau channels, local `R_l`, local `Gamma_l`, local `N_nu`, local `R_l`
alpha-s, or thrust alpha-s is quoted.

# Change Log {-}

**Phase 4b v5 (hadronic gate diagnostics, 2026-05-24)**
- Updates the Phase 4b v4 status note with the hadronic lineshape gate
  diagnostics from commits `5d12f0e` and `d7deb40`.
- Adds the generated-before scan-aggregate candidate path for `low_scan`,
  `peak`, and `high_scan`, including Table 21 validation-only ratios and pulls
  with `table21_used_for_calibration=false`.
- Adds the candidate covariance and toy-fit plumbing diagnostics while
  preserving the `fit_triviality_alarm=true` guard: the three-scan-group,
  three-parameter toy fit is underconstrained and is not validation.
- Preserves every no-final-result guard from v4: no human gate, no Phase 4c,
  no full unblinding, no final local hadronic lineshape parameters, no local
  lepton-channel quantities, no local `R_l`, no local `N_nu`, no alpha-s, and
  no D19 thrust revival.

**Phase 4b v4 (hadronic status guard, 2026-05-24)**
- Established the status-only Phase 4b note after the Phase 4a v4 preparation
  PASS and the Phase 4b executor hadronic status guard.
- Kept the fixed-seed 10 percent split/yield validation as a mechanics check
  only and carried D19 thrust only as legacy audit history with status
  `unsupported_downscope_required`.

**Phase 4b v3 (D19 downscope status, 2026-05-24)**
- Documented the reviewed D19 downscope and blocked the prior thrust-based
  human-gate narrative. That audit history remains preserved, but it is no
  longer the active Phase 4b scope.

# Current Scope

Phase 4b v5 remains status-only. The package now moves beyond the previous
status-only table by serializing candidate hadronic cross-section inputs,
candidate covariance components, and a toy fit diagnostic, but the current
gate status is still `candidate_diagnostics_human_gate_blocked`. The active
hadronic lineshape branch remains preparation-only until reviewed,
non-circular inputs are available.

The controlling status is serialized in
`phase4_inference/4b_partial/outputs/results/hadronic_lineshape_gate_status.json`
and `phase4_inference/4b_partial/outputs/results/hadronic_phase4b_scope_status.json`.
The guard values in @tbl:v5-global-guards are binding for this note.

| Guard | Value |
|---|---:|
| final_results_authorized | false |
| full_unblinding_performed | false |
| human_gate_package_ready | false |
| phase4c_authorized | false |
| fixed_seed_10_percent_only | true |
| derives_luminosity_from_counts | false |
| uses_table21_or_archive_fraction_for_correction | false |
| quotes_final_mz_gamma_sigma0_had | false |
| quotes_local_leptonic_results | false |
| quotes_local_r_l | false |
| quotes_local_n_nu | false |
| quotes_alpha_s | false |
| d19_thrust_revived | false |

: Global status guards from `hadronic_lineshape_gate_status.json` and
`hadronic_phase4b_scope_status.json`. These values define v5 as a diagnostic
status note and prevent use as approval material. {#tbl:v5-global-guards}

The branch status remains unchanged from v4. D19 thrust is
`unsupported_downscope_required` and legacy audit only. The local lepton,
local `R_l`, local `N_nu`, and alpha-s branches remain blocked by the
hadronic-aftercut archive and must not be fabricated.

| Branch | Status | Guard |
|---|---|---|
| hadronic lineshape | `active_preparation_only` | final fit unauthorized; Phase 4c unauthorized |
| local lepton channels | `blocked_by_hadronic_aftercut_archive` | no local e/mu/tau yields quoted |
| local `R_l` | `blocked_by_missing_local_lepton_channels` | no local ratio formed |
| local `N_nu` | `blocked_by_missing_local_widths_and_r_l` | no local invisible-width result |
| alpha-s | `blocked_for_local_extraction` | no `R_l` alpha-s or thrust alpha-s quoted |
| D19 thrust | `unsupported_downscope_required` | forbidden for Phase 4b gate use; legacy audit only |

: Branch status summary from `hadronic_phase4b_scope_status.json`. The D19 row
is retained only to prevent accidental revival of the unsupported thrust path.
{#tbl:v5-branch-status}

# Fixed-Seed 10 Percent Mechanics

The only passing 10 percent validation remains the deterministic hadronic
split/yield mechanics check. It scanned 3,050,610 archived entries, retained
305,413 partial entries, and selected 289,131 hadronic events under the stored
`passesAll` selection with finite `Energy`, `Thrust`, `nParticle`, and
`nChargedHadrons`. The retained entry fraction is 0.100115 for the predeclared
0.10 split, using seed 2,026,052,304 and hash method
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
{#tbl:v5-split-summary}

![Partial split fraction by file. The points show the deterministic fixed-seed
10 percent data fraction in each archived data file with binomial uncertainties
around the target fraction. The figure validates only split mechanics and does
not validate cross sections, fitted Z parameters, or full-data unblinding.](figures/partial_split_fraction_by_file.pdf){#fig:v5-partial-split-fraction}

The scan-group selected-yield mechanics rows remain consistent with the Phase 3
handoff scaled by 0.10. The largest absolute scan-group split/yield pull is
1.647, so the partial sample covers the local scan groups as expected. This
statement is limited to selected-yield mechanics and does not validate detector
corrections, luminosity normalization, or lineshape fitting.

| Local scan group | Partial total | Partial selected | Expected selected | Selected pull |
|---|---:|---:|---:|---:|
| high_scan | 20,143 | 19,046 | 19,030.1 | 0.121 |
| low_scan | 13,139 | 12,443 | 12,361.3 | 0.775 |
| near_peak_side | 13,724 | 12,960 | 13,139.1 | −1.647 |
| peak | 258,407 | 244,682 | 244,423.8 | 0.551 |

: Fixed-seed 10 percent selected-yield rows from
`hadronic_phase4b_scope_status.json.hadronic_10_percent_validation.scan_group_rows`.
The expected selected column is the Phase 3 selected-yield handoff multiplied
by the predeclared split fraction. {#tbl:v5-scan-groups}

![Partial hadronic yields by scan group. The 10 percent selected yields are
compared with the Phase 3 full-data selected-yield handoff scaled by the
predeclared split fraction. The figure confirms scan-group coverage of the
partial sample, but it does not form absolute cross sections, luminosities, or
lineshape parameters.](figures/partial_hadronic_yields_by_scan_group.pdf){#fig:v5-partial-hadronic-yields}

# Generated-Before Scan Aggregate

The v5 diagnostic adds the user-requested generated-before scan-aggregate
candidate path. The rows in @tbl:v5-generated-before-scan aggregate fixed-seed
10 percent selected yields and scaled published ALEPH Table 4 luminosities
into `low_scan`, `peak`, and `high_scan`. The candidate scenario is
`generated_before_to_reconstructed_selected_efficiency_candidate`, with
efficiency 0.750697547 and efficiency uncertainty 0.000438397 from
`hadronic_lineshape_scan_group_inputs.json`.

This is candidate-only pending semantic review. The JSON limitation says
`tgenBefore` has more entries than `t` and must be semantically validated as a
generated-before denominator for the local reconstructed selected numerator
before it can be treated as a nominal efficiency. Therefore the candidate
cross sections below are not final corrected cross sections.

| Scan group | sqrt(s) [GeV] | Selected | 10% lumi [nb^-1] | Candidate sigma [nb] | Table 21 ref. [nb] | Ratio | Pull | Provenance |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| low_scan | 89.4360 | 12,443 | 1,619.10 | 10.2373 ± 0.0927 | 9.9346 ± 0.0288 | 1.03047 | 3.1169 | archived selected + published lumi + MC efficiency |
| peak | 91.2337 | 257,642 | 10,789.87 | 31.8079 ± 0.0654 | 30.5137 ± 0.0238 | 1.04241 | 18.6053 | archived selected + published lumi + MC efficiency |
| high_scan | 92.9906 | 19,046 | 1,806.28 | 14.0460 ± 0.1035 | 14.1695 ± 0.0340 | 0.991286 | −1.1336 | archived selected + published lumi + MC efficiency |

: Generated-before scan-aggregate candidates from
`hadronic_lineshape_scan_group_inputs.json`. Table 21 is validation-only:
`table21_used_for_calibration=false` for every comparison, and the reference is
not used to tune, choose, or calibrate the generated-before efficiency.
{#tbl:v5-generated-before-scan}

The Table 21 comparison is a scale diagnostic only. The large peak pull is not
evidence for a validated local lineshape measurement because the uncertainty
model is a diagonal validation overlay and the candidate efficiency,
correction/background applicability, off-peak acceptance, and final covariance
remain unreviewed or incomplete. The comparison must not be used as a
calibration target.

![Scan-aggregate generated-before hadronic cross sections. The markers show
the three scan-group candidate inputs built from summed fixed-seed selected
yields and summed scaled published ALEPH Table 4 luminosities. Published Table
21 hadronic cross sections are overlaid only as validation references and are
not used to choose, tune, or calibrate the generated-before efficiency.](figures/candidate_hadronic_scan_group_cross_sections.pdf){#fig:v5-candidate-hadronic-scan-group-cross-sections}

# Candidate Covariance And Fit Diagnostic

The candidate covariance includes selected-count statistics, published
luminosity statistical errors where available, and the candidate
correction/background uncertainty for the generated-before diagnostic scenario.
It is positive semidefinite in the current diagnostic check, but it is not the
final fit covariance. Missing final components include correlated luminosity
systematics, beam-energy covariance semantics, correction/background covariance
for the local compact aftercut denominator, off-peak acceptance covariance, and
reviewed final corrected-cross-section covariance.

| Diagnostic | Value |
|---|---:|
| covariance PSD with tolerance | true |
| primary diagnostic scenario | `generated_before_to_reconstructed_selected_efficiency_candidate` |
| scan groups available for primary scenario | true |
| row-level full rescan matches Phase 4a assignments | true |
| Table 21 used for calibration | false |

: Candidate covariance validation flags from
`hadronic_lineshape_gate_status.json.validation`. These checks support only the
diagnostic gate status, not a final fit. {#tbl:v5-covariance-flags}

![Candidate covariance correlation. The matrix visualizes the current
scan-aggregate candidate covariance for the generated-before scenario,
including the common candidate-efficiency component. The matrix is diagnostic
only and is not the final hadronic lineshape fit covariance.](figures/candidate_hadronic_covariance_correlation.pdf){#fig:v5-candidate-hadronic-covariance-correlation}

The fit diagnostic uses a toy Lorentzian in `sqrt(s)`, not the ALEPH
ISR-convoluted Breit-Wigner with ZFITTER-equivalent electroweak corrections.
It has three scan-group points and three toy parameters, so the fit is
algebraically underconstrained. The serialized `fit_triviality_alarm=true`
guard prevents treating the numerically exact fit as validation.

| Item | Value |
|---|---|
| fit status | `computed_diagnostic_not_final` |
| input granularity | `scan_group_aggregate` |
| scenario | `generated_before_to_reconstructed_selected_efficiency_candidate` |
| n points | 3 |
| n parameters | 3 |
| chi2 | 6.925e-25 |
| ndf | 0 |
| p-value | null |
| fit triviality alarm | true |
| validation use | `not_validation_underconstrained` |
| final results authorized | false |
| human gate package ready | false |
| Phase 4c authorized | false |

: Toy fit diagnostic from `hadronic_lineshape_fit_diagnostic.json`. The
diagnostic is a plumbing check only and must not be read as a measurement of
local $M_Z$, $\Gamma_Z$, or $\sigma^0_{had}$. {#tbl:v5-fit-diagnostic}

![Candidate fit residuals. The residuals compare candidate cross-section
inputs to the non-final toy diagnostic fit and are shown only to test plumbing
and identify scale problems. The three-scan-group, three-parameter toy fit is
underconstrained by construction and does not authorize final resonance
parameter results.](figures/candidate_hadronic_fit_residuals.pdf){#fig:v5-candidate-hadronic-fit-residuals}

# Remaining Blockers

The hadronic gate remains human-gate blocked. Commit `5d12f0e` added the
candidate row-level gate diagnostics, and commit `d7deb40` added the
generated-before scan aggregate, but neither commit resolves the physics inputs
needed for an approval package. Every blocker in @tbl:v5-blockers is required
before Phase 4b could be presented as a human-gate package.

| Blocker | Status | Needed before human gate | Missing or limiting component |
|---|---|---:|---|
| exact local period and luminosity denominator mapping | `blocked` | true | official run boundaries, period labels, and local denominator semantics |
| correction/background applicability | `candidate_only_not_activated` | true | reviewed applicability of corrections/backgrounds to the compact aftercut archive |
| full generated-to-selected efficiency | `candidate_serialized_generated_before_semantics_require_review` | true | semantic review of `tgenBefore` as the generated-before denominator |
| off-peak acceptance or detector MC | `blocked` | true | schema-matched off-peak detector acceptance correction and covariance |
| full fit covariance | `incomplete` | true | correlated luminosity, beam energy, correction/background, off-peak acceptance, and final corrected-cross-section covariance |
| ISR-convoluted fit implementation | `toy_diagnostic_only_not_zfitter_equivalent` | true | ZFITTER-equivalent ISR-convoluted Breit-Wigner implementation against non-circular corrected cross sections |

: Remaining blockers from `hadronic_lineshape_gate_status.json`. These rows
are unresolved for human-gate purposes. {#tbl:v5-blockers}

The gate-status JSON records four blockers removed relative to a pure
status-only package: a candidate cross-section input table now exists,
row-level candidate covariance serialization exists, a non-final fit-plumbing
diagnostic exists, and the generated-before MC efficiency candidate is
serialized and scan-aggregate validated as candidate-only. These are
diagnostic improvements, not final-analysis authorizations.

# D19 And Forbidden Outputs

D19 thrust remains `unsupported_downscope_required`. Existing 10 percent
thrust JSONs and figures are retained as pre-downscope audit history only and
cannot be used for a human gate, Phase 4c, observed thrust, or thrust alpha-s.
This v5 note does not tune, bypass, or revive the failed D19 path.

The forbidden-output boundary is unchanged: this note contains no final local
$M_Z$, $\Gamma_Z$, or $\sigma^0_{had}$; no local e/mu/tau channel result; no
local `R_l`; no local `Gamma_l`; no local `N_nu`; no local `R_l` alpha-s; and
no thrust alpha-s. It also contains no count-derived luminosity and no
Table-21-derived correction. Phase 4c and full unblinding remain unauthorized.

# Machine-Readable Sources

This note was written from artifacts, JSON files, reviews, and the figure
inventory only. It does not read ROOT data files and does not write analysis
code. JSON files are the source of truth for the numbers in this note.

| Source | Role in v5 |
|---|---|
| `hadronic_lineshape_gate_status.json` | gate status, remaining blockers, Table 21 validation-only flags, final-result guards |
| `hadronic_lineshape_scan_group_inputs.json` | generated-before scan aggregates, candidate cross sections, Table 21 references, ratios, pulls, provenance |
| `hadronic_lineshape_fit_diagnostic.json` | non-final toy fit diagnostic and `fit_triviality_alarm=true` guard |
| `hadronic_phase4b_scope_status.json` | global guards, branch statuses, fixed-seed 10 percent split/yield mechanics |
| `HADRONIC_LINESHAPE_GATE.md` | focused prose artifact for the candidate gate |
| `INFERENCE_PARTIAL.md` | Phase 4b executor status artifact and legacy D19 audit boundary |
| `ANALYSIS_NOTE_4b_v4.md` | source status-note structure and continuity |
| `phase4b_v4_arbiter_20260524T.md` | v4 PASS boundary: status-only, not human-gate approval |

: Machine-readable and continuity source inventory for Phase 4b v5.
{#tbl:v5-sources}

# Handoff

The typesetter should compile this as a status/diagnostic Phase 4b v5 note.
Do not add approval language, unblinding language, final-result wording, or a
human-gate checklist. The figure set is intentionally narrow: the two
fixed-seed split/yield mechanics figures plus the three new candidate
hadronic-gate figures.

The next valid analysis action is not Phase 4c. A future approval package must
first resolve the remaining hadronic blockers with reviewed, non-circular
inputs and then undergo the required Phase 4b review and human gate. Until
that happens, the current state is diagnostic preparation only.
