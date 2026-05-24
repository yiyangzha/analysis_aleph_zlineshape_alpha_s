---
title: "ALEPH Z Lineshape Hadronic Preparation: Phase 4b Status"
author: "Phase 4b v4 note writer"
date: "2026-05-24"
bibliography: references.bib
link-citations: true
---

## Abstract {-}

This Phase 4b v4 note is a **status-only** update for the archived ALEPH
Z-pole hadronic-preparation branch. It is **not** a Phase 4b human-gate
approval package, it does not request approval for full unblinding, and it
does not authorize Phase 4c. The current accepted scope is the Phase 4a v4
preparation PASS for hadronic selected-yield/source-contract preparation plus
the Phase 4b executor status guard added in commit `7c5f5e6`.

The only passing 10 percent data validation in this note is the deterministic
fixed-seed hadronic split/yield mechanics check. It verifies that the partial
sample covers the archived hadronic selected-yield inventory reproducibly; it
is not a cross-section validation, not a fit validation, and not a final
observed result. No final local $M_Z$, $\Gamma_Z$, or $\sigma^0_{had}$ is
quoted. No local e/mu/tau channels, local `R_l`, local `Gamma_l`, local
`N_nu`, local `R_l` alpha-s, or thrust alpha-s is quoted.

# Change Log {-}

**Phase 4b v4 (hadronic status guard, 2026-05-24)**
- Updates the Phase 4b status note after the Phase 4a v4 preparation PASS and
  the Phase 4b executor hadronic status guard added in commit `7c5f5e6`.
- Promotes `hadronic_phase4b_scope_status.json` to the controlling source for
  this note: the package is status-only, not human-gate ready, and Phase 4c is
  unauthorized.
- Keeps the fixed-seed 10 percent split/yield validation as a mechanics check
  only and carries D19 thrust only as legacy audit history with status
  `unsupported_downscope_required`.

**Phase 4b v3 (D19 downscope status, 2026-05-24)**
- Documented the reviewed D19 downscope and blocked the prior thrust-based
  human-gate narrative. That audit history remains preserved, but it is no
  longer the active Phase 4b scope.

# Current Scope

Phase 4a v4 passed only as a preparation artifact. Its arbiter explicitly did
not authorize Phase 4b approval, the human gate, Phase 4c, unblinding, final
local Z-lineshape parameters, local lepton-channel quantities, local `R_l`,
local `N_nu`, alpha-s, or D19 thrust continuation. Phase 4b v4 inherits that
boundary and adds one narrow observed-data mechanics check for the hadronic
selected-yield branch.

The current controlling status is serialized in
`phase4_inference/4b_partial/outputs/results/hadronic_phase4b_scope_status.json`.
The values in @tbl:v4-global-guards are guards, not optional prose. A later
typeset package must preserve these booleans unless a reviewed upstream
artifact changes them.

| Guard | Value |
|---|---:|
| derives_luminosity_from_counts | false |
| final_results_authorized | false |
| fixed_seed_10_percent_only | true |
| full_unblinding_performed | false |
| human_gate_package_ready | false |
| phase4c_authorized | false |
| quotes_alpha_s | false |
| quotes_final_mz_gamma_sigma0_had | false |
| quotes_local_leptonic_results | false |
| quotes_local_n_nu | false |
| quotes_local_r_l | false |
| uses_table21_or_archive_fraction_for_correction | false |

: Global status guards from `hadronic_phase4b_scope_status.json`. These guards
define v4 as status-only and prevent it from being used as approval material.
{#tbl:v4-global-guards}

The branch statuses in @tbl:v4-branch-status preserve the corrected-scope
separation among archived data, MC, published external inputs, and theory
inputs. The active branch is still preparation-only hadronic lineshape work.
All local lepton and alpha-s extraction branches remain blocked or downscoped.

| Branch | Status | Guard |
|---|---|---|
| hadronic lineshape | `active_preparation_only` | final fit unauthorized; Phase 4c unauthorized |
| local lepton channels | `blocked_by_hadronic_aftercut_archive` | no local e/mu/tau yields quoted |
| local `R_l` | `blocked_by_missing_local_lepton_channels` | no local ratio formed |
| local `N_nu` | `blocked_by_missing_local_widths_and_r_l` | no local invisible-width result |
| alpha-s | `blocked_for_local_extraction` | no `R_l` alpha-s or thrust alpha-s quoted |
| D19 thrust | `unsupported_downscope_required` | forbidden for Phase 4b gate use; legacy audit only |

: Branch status summary from `hadronic_phase4b_scope_status.json`. The D19
row is retained only to prevent accidental revival of the unsupported thrust
path. {#tbl:v4-branch-status}

# Input Provenance

The v4 note uses four provenance categories. Archived data provide selected
hadronic counts and the fixed-seed 10 percent mechanics split. MC products
remain candidate inputs or legacy audit material. Published external inputs
provide ALEPH luminosity, beam-energy, correction, background, and reference
context. Theory inputs provide the ISR-convoluted lineshape contract and QCD
context. No category is promoted into another category by agreement with a
published cross section or by back-calculating luminosity from counts.

| Provenance class | Current role | Status in v4 |
|---|---|---|
| archived data | selected hadronic inventory and fixed-seed 10 percent mechanics | usable for status diagnostics only |
| MC | candidate efficiency/acceptance material and legacy thrust audit | not sufficient for final off-peak correction |
| published external input | ALEPH luminosity, beam energy, correction/background candidates, reference quantities | source-traced but not activated for local final cross sections |
| theory input | ISR-convoluted Breit-Wigner and QCD context | contract/reference only; no local fit or alpha-s extraction |

: Provenance categories preserved from the corrected-scope Phase 4a and Phase
4b status guards. This table is an anti-tautology guard, not a result table.
{#tbl:v4-provenance}

# Fixed-Seed 10 Percent Hadronic Mechanics

The valid Phase 4b observed-data check is the deterministic split/yield
mechanics validation. It scanned 3,050,610 archived entries, retained 305,413
partial entries, and selected 289,131 hadronic events under the stored
`passesAll` selection with finite `Energy`, `Thrust`, `nParticle`, and
`nChargedHadrons`. The retained entry fraction is 0.100115 for the predeclared
0.10 split, using seed 2,026,052,304 and hash method
`blake2b_digest64_seed_file_entry_run_event`.

This check passes only as mechanics. It does not form absolute cross sections,
does not derive luminosity, does not apply final background or efficiency
corrections, does not fit the lineshape, and does not validate final local
$M_Z$, $\Gamma_Z$, or $\sigma^0_{had}$.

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

: Fixed-seed split summary from `partial_split_manifest.json`,
`partial_hadronic_yields.json`, and `hadronic_phase4b_scope_status.json`.
The digest is the reproducibility contract for rerunning the same split.
{#tbl:v4-split-summary}

![Partial split fraction by file. The points show the deterministic fixed-seed
10 percent data fraction in each archived data file with binomial uncertainties
around the target fraction. The figure validates only split mechanics and does
not validate cross sections, fitted Z parameters, or full-data unblinding.](figures/partial_split_fraction_by_file.pdf){#fig:v4-partial-split-fraction}

The scan-group rows in @tbl:v4-scan-groups compare the fixed-seed partial
selected counts with the Phase 3 corrected-scope selected-yield handoff scaled
by 0.10. The largest scan-group pull is 1.647 in absolute value, so the scan
coverage check is consistent with the declared split. This statement is
limited to selected-yield mechanics; it is not a detector-correction, luminosity
normalization, or lineshape-fit validation.

| Local scan group | Partial total | Partial selected | Expected selected | Selected pull |
|---|---:|---:|---:|---:|
| high_scan | 20,143 | 19,046 | 19,030.1 | 0.121 |
| low_scan | 13,139 | 12,443 | 12,361.3 | 0.775 |
| near_peak_side | 13,724 | 12,960 | 13,139.1 | -1.647 |
| peak | 258,407 | 244,682 | 244,423.8 | 0.551 |

: Fixed-seed 10 percent selected-yield rows from
`partial_hadronic_yields.json.scan_group_rows`. The expected selected column is
the Phase 3 selected-yield handoff multiplied by the predeclared split fraction.
{#tbl:v4-scan-groups}

![Partial hadronic yields by scan group. The 10 percent selected yields are
compared with the Phase 3 full-data selected-yield handoff scaled by the
predeclared split fraction. The figure confirms scan-group coverage of the
partial sample, but it does not form absolute cross sections, luminosities, or
lineshape parameters.](figures/partial_hadronic_yields_by_scan_group.pdf){#fig:v4-partial-hadronic-yields}

# Hadronic Lineshape Guard

The hadronic lineshape branch remains active only as preparation. Phase 4a v4
source-traced the ALEPH input contracts and Phase 4b adds the 10 percent
selected-yield mechanics check, but final corrected cross sections and final
fit parameters are still blocked. The current Phase 4b status is
`requires_reviewed_non_circular_inputs_before_human_gate`.

| Requirement | Status | Evidence |
|---|---|---|
| published luminosity | `partial` | ALEPH Table 4 rows are transcribed; rows marked indicative from selected hadrons are not independent luminosity inputs. |
| published beam energy | `partial` | ALEPH Table 4 energies are transcribed; Table 2 covariance is not activated numerically. |
| archived selected hadronic yields | `active` | Phase 3 corrected-scope selected yields are assigned to Table 4 rows by same-year nearest energy. |
| hadronic backgrounds | `partial_candidate_not_activated` | ALEPH Section 8 and Table 9 provide published background candidates, but local aftercut applicability and covariance are not reviewed. |
| hadronic efficiency and acceptance | `partial` | Local MC provides candidate aftercut-retention efficiency only; published ALEPH candidates are not activated as compact-aftercut corrections. |
| off-peak detector modelling | `partial_candidate_not_activated` | ALEPH documents full detector-simulation samples at peak and off-peak, but accessible local detector MC remains single-energy near-peak MC. |
| ISR-convoluted fit model | `contract_recovered_not_implemented` | The fit contract is recovered, but no non-circular corrected-cross-section fit is implemented. |
| full fit covariance | `blocked` | Beam-energy, luminosity, background, efficiency, and statistical covariance are not activated in one reviewed fit covariance. |

: Hadronic lineshape requirements from `hadronic_lineshape_status.json` and
the embedded contract summary in `hadronic_phase4b_scope_status.json`. These
rows are blockers for final fitted Z parameters. {#tbl:v4-lineshape-requirements}

The correction, off-peak, covariance, and ISR contract guards all agree on the
same phase-transition status: source preparation only is allowed, while human
gate, Phase 4c, final results, and unblinding are not authorized. The executor
status records `final_corrected_cross_sections_quoted=false`,
`final_lineshape_parameters_quoted=false`, and `fit_performed=false`.

# Remaining Blockers

The remaining blockers in @tbl:v4-blockers are the current handoff for any
future work. Every row is required before the Phase 4b package could become a
human-gate approval package. This v4 note does not resolve these blockers.

| Blocker | Status | Needed before human gate | Evidence |
|---|---|---:|---|
| exact local period and luminosity denominator mapping | `blocked` | true | Local year/energy nearest matching exists, but official run boundaries, period labels, and archive denominator semantics remain unrecovered. |
| hadronic correction and background applicability | `nonfinal_applicability_contract_source_traced` | true | Published ALEPH correction/background candidates are source-traced but not activated for the local compact aftercut archive. |
| off-peak acceptance or detector MC | `STILL BLOCKED` | true | Local detector MC is peak-only while archived data include off-peak scan points; no schema-matched acceptance correction is active. |
| full fit covariance | `partial_covariance_contract_recovered_not_fit_ready` | true | Correction/background covariance, ALEPH Ref. 41, and final corrected-cross-section covariance remain missing or inactive. |
| ISR-convoluted fit implementation | `contract_recovered_fit_blocked` | true | The ISR/Breit-Wigner contract is recovered, but the model is not implemented against non-circular corrected cross sections. |

: Remaining blockers from `hadronic_phase4b_scope_status.json`. The note is
status-only because every row remains unresolved for human-gate purposes.
{#tbl:v4-blockers}

# D19 And Forbidden Outputs

D19 thrust remains `unsupported_downscope_required`. The prior Phase 4a thrust
correction products and Phase 4b 10 percent thrust diagnostics are legacy audit
history only. They must not be used for a Phase 4b human gate, Phase 4c,
observed thrust, or thrust alpha-s without a separate reviewed scope change.

The forbidden-output boundary is unchanged: this note contains no final local
$M_Z$, $\Gamma_Z$, or $\sigma^0_{had}$; no local e/mu/tau channel result; no
local `R_l`; no local `Gamma_l`; no local `N_nu`; no local `R_l` alpha-s; and
no thrust alpha-s. It also contains no count-derived luminosity and no
Table-21-derived correction. Phase 4c and full unblinding remain unauthorized.

| Commitment/status key | v4 status |
|---|---|
| D1 | Resolved guard remains active: no count-derived luminosity or absolute cross section is formed. |
| D5 | Resolved guard remains active: no local four-channel classification is attempted. |
| D7 | Blocked guard remains active: no local `R_l` is formed from archived aftercut files. |
| D8 | Hadronic lineshape remains readiness-only; Phase 4b adds split diagnostics but no fit. |
| D10 | The 10 percent thrust diagnostic is retained as audit history only; thrust alpha-s is downscoped because D19 is unsupported for the current local archive. |
| D11 | No systematic is resized after seeing 10 percent data; Phase 4a covariance is carried forward. |
| D18 | Published `R_l` and `N_nu` remain external reference context only. |
| D19 | `unsupported_downscope_required`; D19-based human-gate and Phase 4c thrust use are blocked. |
| D21 | Published-input anti-tautology rule preserved. |
| Phase 4b human gate | `blocked_by_phase3_d19_downscope` and not ready under the hadronic guard. |
| Phase 4c hadronic | `not_authorized_until_phase4b_hadronic_gate` |
| Phase 4c thrust | `blocked_by_phase3_d19_downscope` |

: Commitment and downstream status summary from
`partial_commitment_status.json` plus the current hadronic guard. This table
preserves audit history without presenting v4 as approval material.
{#tbl:v4-commitments}

# Machine-Readable Sources

This note was written from artifacts, JSON files, reviews, and the figure
inventory only. It does not read ROOT data files and does not write analysis
code. JSON files are the source of truth for the numbers in this note.

| Source | Role in v4 |
|---|---|
| `hadronic_phase4b_scope_status.json` | controlling status guard, branch statuses, 10 percent mechanics verdict, remaining blockers |
| `partial_split_manifest.json` | fixed-seed split metadata, file rows, digest, total partial entries |
| `partial_hadronic_yields.json` | scan-group selected-yield mechanics rows |
| `partial_commitment_status.json` | D19 downscope, human-gate block, Phase 4c block, commitment status |
| `hadronic_lineshape_status.json` | Phase 4a v4 hadronic readiness requirements and null fitted-result fields |
| `ANALYSIS_NOTE_4a_v4.md` | accepted preparation-note narrative and provenance categories |
| `analysis_note_4a_v4_arbiter_20260524T.md` | preparation-only PASS boundary |
| `ANALYSIS_NOTE_4b_v3.md` | prior status-note structure and audit history |
| `phase4b_arbiter_v3_20260524T.md` | v3 blocked/downscope PASS boundary |

: Machine-readable and review source inventory for Phase 4b v4. The status
guard, not this prose, controls whether a later package may advance.
{#tbl:v4-sources}

# Handoff

The typesetter should compile this as a status-only Phase 4b v4 note. It should
not add approval language, unblinding language, final-result wording, or a
human-gate checklist. The two referenced figures are existing Phase 4b
mechanics figures, and no legacy D19 thrust figures are required for this
current-scope v4 note.

The next valid analysis action is not Phase 4c. A future approval package would
first need to resolve the remaining hadronic blockers with reviewed,
non-circular inputs and then undergo the required Phase 4b review and human
gate. Until that happens, the current state is status-only preparation.
