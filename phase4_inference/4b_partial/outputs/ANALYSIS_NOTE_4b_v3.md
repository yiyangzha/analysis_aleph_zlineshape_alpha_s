---
title: "ALEPH Z Lineshape Scope Status After Phase 3 D19 Downscope"
author: "Phase 4b v3 note writer"
date: "2026-05-24"
bibliography: references.bib
link-citations: true
---

## Abstract {-}

This Phase 4b v3 analysis note supersedes Phase 4b v2 for the human-facing
status of the archived ALEPH Z-pole analysis. It is blocked-status and
downscope documentation, not a Phase 4b approval package. The reviewed Phase 3
regression sets the current local D19 thrust support path to
`unsupported_downscope_required`: nominal peak detector-level `Thrust` fails
with chi2/ndf = 23.2301 and p = 4.14e-40, while the response-matched
`1994_near_peak` subset fails with chi2/ndf = 22.4517 and p = 1.22e-38. The
Phase 4b human gate is therefore blocked by the reviewed Phase 3 D19 downscope,
and Phase 4c is not authorized.

The coherent current scope is narrower than the original objective. The local
archive remains useful for hadronic selected-yield accounting, local scan-group
readiness diagnostics, published-input context, and audit records of the
fixed-seed 10 percent validation attempt. It does not currently support an
independent four-channel measurement, local `R_l`, local `N_nu`, local
`R_l`-based alpha_s, local D19 thrust alpha_s, full-data observed thrust
results, count-derived luminosity, or Phase 4c outputs.

# Change Log {-}

**Phase 4b v3 (D19 downscope status, 2026-05-24)**
- Supersedes Phase 4b v2 after the reviewed Phase 3 regression establishes
  D19 support status `unsupported_downscope_required` for the current archived
  local thrust path.
- Reclassifies Phase 4a thrust correction products and Phase 4b fixed-seed 10
  percent thrust diagnostics as audit history only, not as support for thrust
  alpha_s, observed thrust, the Phase 4b human gate, or Phase 4c.
- Keeps hadronic selected-yield/readiness material and published-input
  reference context, with explicit archived-data, MC, published-input, and
  theory-input provenance categories.
- Adds a clear human-gate status: blocked by reviewed Phase 3 D19 downscope;
  Phase 4c is not authorized.

**Phase 4b v2 (regression partition diagnostics, 2026-05-23)**
- Added D19-aligned fixed-seed 10 percent partition diagnostics for `peak`,
  `1994_near_peak`, scan-side partitions, and `all_scan`.
- Recorded the pre-downscope 10 percent corrected-thrust alarm:
  peak chi2/ndf = 35.5490/9 = 3.9499, p = 4.77e-05, maximum absolute pull =
  3.018, pull RMS = 1.618, and status `review_required_chi2_alarm`.

**Phase 4b v1 (fixed-seed 10 percent validation, 2026-05-23)**
- Added deterministic 10 percent partial-unblinding metadata from Phase 4b JSON:
  seed `2026052304`, selected-key digest, split counts, selected hadronic
  count, and blinding guard.
- Preserved corrected scope: no full-data observed result, local lepton-channel
  result, local `R_l`, local `N_nu`, local `R_l`-based alpha_s, or
  count-derived luminosity was quoted.

**Phase 4a v3 (corrected-scope review fixes, 2026-05-23)**
- Documented the MC-only thrust correction, covariance, closure, stress-test,
  method-comparison, and hadronic-lineshape-readiness products that are now
  retained as audit history after the D19 downscope.

# Introduction

The original analysis goal was to measure the Z lineshape parameters, the
invisible-width neutrino count, and alpha_s at the Z pole from archived ALEPH
data. The current local archive cannot support the full independent goal. The
available files are reconstructed hadronic aftercut ntuples, not inclusive
samples with independently selectable e+e-, mu+mu-, tau+tau-, and hadronic
channels.

That archive fact has two consequences. First, the independent four-channel
path remains blocked: local lepton-channel event counts, local `R_l`, local
`Gamma_l`, local `N_nu`, and local `R_l`-based alpha_s are not measured here.
Second, the hadronic archive remains useful for selected-yield accounting and
readiness studies, provided the note keeps a strict provenance boundary between
archived data, MC, published external input, and theory input.

Phase 4b v2 still carried a conditional thrust-support story: the Phase 4a
MC-only correction was applied to a fixed-seed 10 percent data split and then
sent through review/regression. The reviewed Phase 3 regression now supersedes
that story. Selected detector-level D19 thrust does not pass the predeclared
support gates under the nominal archive-selection and branch contract, so the
local D19 thrust alpha_s path is unsupported until a separate scope-change note
and review validate a replacement path.

# Current Scope And Provenance

The analysis now has four explicitly separated input classes. The categories
below are part of the measurement definition, not presentation labels.

| Input class | Current role | Status |
|---|---|---|
| archived data | hadronic selected-yield and fixed-seed audit diagnostics | usable for readiness/accounting only |
| MC | hadronic efficiency candidates and superseded thrust response audit | usable as audit/context; not support for current D19 thrust result |
| published external input | ALEPH luminosity, beam energy, cross-section, `R_l`, and reference context | context/readiness only until active covariance and mapping are complete |
| theory input | thrust definition references, QCD/event-shape method context, alpha_s formula context | cited context only; no local alpha_s extraction |

: Input provenance categories preserved in v3. The table prevents the local
archived-data products from being confused with published external values or
theory-derived quantities. {#tbl:v3-provenance}

The active human-facing status is therefore:

| Branch | Current status | Evidence source |
|---|---|---|
| independent four-channel counting | blocked | local aftercut ntuples lack validated lepton-channel samples and labels |
| local `R_l`, local `N_nu`, local `R_l` alpha_s | blocked | `published_reference_quantities.json` and Phase 2/3 blocker evidence |
| hadronic selected-yield accounting | retained | `hadronic_yields_corrected_scope.json`, `hadronic_lineshape_status.json` |
| hadronic lineshape fitted values | blocked/readiness only | missing exact period mapping, backgrounds, off-peak acceptance, ISR model, active covariance |
| published-input `R_l` and width context | retained as external reference | `published_reference_quantities.json`, D21 classification |
| local D19 thrust alpha_s | `unsupported_downscope_required` | reviewed Phase 3 D19 regression |
| Phase 4b human gate | blocked | `partial_commitment_status.json` |
| Phase 4c | blocked | `partial_commitment_status.json` |

: Current branch-status summary. No row in this table authorizes full-data
unblinding or a new result quote. {#tbl:v3-current-status}

# Data Samples And Archived Yield Context

The archived data sample still provides a coherent hadronic selected-yield
handoff. These counts are archived-data measurements of selected events; they
are not luminosity-normalized cross sections and are not used to derive
luminosity. The anti-tautology guard remains binding because a count-derived
luminosity would make any later lineshape fit circular.

| Local scan group | Selected | Unselected | Total | Provenance |
|---|---:|---:|---:|---|
| high_scan | 190301 | 11234 | 201535 | archived data |
| low_scan | 123613 | 6917 | 130530 | archived data |
| near_peak_side | 131391 | 7360 | 138751 | archived data |
| peak | 2444238 | 135556 | 2579794 | archived data |
| total | 2889543 | 161067 | 3050610 | archived data |

: Coarse local scan-group selected-yield inventory from
`hadronic_lineshape_status.json`. The rows are readiness/accounting inputs only.
{#tbl:v3-scan-groups}

The Phase 4b fixed-seed 10 percent split remains useful as audit history. The
split scanned 3050610 entries, retained 305413 entries, and selected 289131
hadronic events. Its selected-key digest was
`835d24b1caca6aa95fc5ad0ad5caa19c`, with seed `2026052304`, fraction `0.1`,
and hash method `blake2b_digest64_seed_file_entry_run_event`.

| Quantity | Value | Source |
|---|---:|---|
| entries scanned | 3050610 | `partial_split_manifest.json` |
| partial entries retained | 305413 | `partial_split_manifest.json` |
| retained entry fraction | 0.100115 | `partial_split_manifest.json` |
| selected hadronic count | 289131 | `partial_hadronic_yields.json` |
| selected events inside tau bins | 289131 | `partial_split_manifest.json` |
| selected split pull | 0.346 | `partial_split_manifest.json` |

: Fixed-seed Phase 4b audit split summary. These numbers document audit
reproducibility and do not define an approval sample. {#tbl:v3-partial-split}

![Partial split fraction by file. The points show the deterministic fixed-seed
10 percent data fraction in each archived data file with binomial uncertainties
around the target fraction. The figure verifies split mechanics only; it is not
a physics validation and does not authorize full-data use.](figures/partial_split_fraction_by_file.pdf){#fig:v3-partial-split-fraction}

![Partial hadronic yields by scan group. The 10 percent selected yields are
compared with the Phase 3 full-data selected-yield handoff scaled by the
predeclared split fraction. The figure remains useful as audit evidence that
the split covered the local scan groups, but it does not form absolute cross
sections or luminosities.](figures/partial_hadronic_yields_by_scan_group.pdf){#fig:v3-partial-hadronic-yields}

# Blocked Four-Channel And Published-Input Context

The local lepton-channel path remains blocked by the archive content. The
stored aftercut files do not provide validated e+e-, mu+mu-, or tau+tau-
samples, and the local `process` label is constant rather than a usable channel
truth label. The resulting blocked local quantities are independent
lepton-channel yields, local `R_l`, local `Gamma_l`, local `N_nu`, and local
`R_l`-based alpha_s.

| Seed or label diagnostic | Data count | MC count | Interpretation |
|---|---:|---:|---|
| strict two charged | 0 | 19 | blocks basic local e+e-/mu+mu-like seed |
| low multiplicity | 15 | 13 | too sparse and unlabelled for channel counting |
| electron PID seed | 0 | 0 | no validated local electron channel |
| muon PID seed | 0 | 0 | no validated local muon channel |
| tau topology seed | 10607 | 1054 | diagnostic only without purity estimate |
| hadronic seed | 2889543 | 731006 | retained hadronic selected-yield path |

: Blocked local lepton-channel evidence from
`published_reference_quantities.json.blocked_local_branch_evidence`. These are
scope evidence counts, not final physics-channel yields. {#tbl:v3-blocked-leptons}

Published-input `R_l` rows are retained only as external reference context. In
`published_reference_quantities.json`, `R_l.status` is
`external_reference_rows_available_from_ALEPH_Table_21`, local independent
`N_nu` is false with status `not_computed_in_phase4a`, and
`R_l_based_alpha_s.status` is `blocked`. These labels are not optional: a
published ratio cannot be relabelled as a local archived-data measurement.

# Hadronic Lineshape Readiness

The hadronic lineshape branch is not abandoned, but it remains readiness-only.
The archived hadronic selected yields and published ALEPH input tables are
preparation inputs. They are insufficient for quoting $M_Z$, $\Gamma_Z$, or
sigma0_had because exact period mapping, backgrounds, off-peak acceptance, ISR
modelling, and active covariance are not complete.

| Required input | Status | Evidence |
|---|---|---|
| published luminosity | partial | ALEPH Table 4 transcribed; exact local period assignment still preparation-only |
| published beam energy | partial | ALEPH Tables 2 and 4 transcribed; covariance convention unresolved |
| luminosity covariance | partial | ALEPH Tables 5-7 transcribed; active covariance not yet built |
| exact local period mapping | blocked | local files are merged and lack paper period labels |
| hadronic backgrounds | blocked | no source-specific published/control uncertainties activated |
| hadronic efficiency and acceptance | partial | near-peak local MC conditional efficiency exists; off-peak acceptance absent |
| off-peak detector modelling | blocked | conditional on events already present in reconstructed aftercut ntuples; not a full generated-to-selected efficiency |
| ISR-convoluted fit model | blocked | not implemented until non-circular corrected cross-section inputs exist |
| full fit covariance | blocked | Ref. 41 or equivalent covariance package not recovered and activated |

: Hadronic lineshape readiness from `hadronic_lineshape_status.json`.
`fit_quoted` is false and the physics-result fields are null. {#tbl:v3-lineshape-readiness}

![Hadronic lineshape readiness at Phase 4b. The statuses carry forward the
readiness assessment after adding 10 percent split diagnostics. The figure
documents why selected-yield preparation survives the D19 downscope while
lineshape fitted values remain blocked.](figures/partial_lineshape_readiness.pdf){#fig:v3-partial-lineshape-readiness}

# Reviewed Phase 3 D19 Downscope

D19 fixed the intended local thrust-support contract: normalized
$\tau = 1 - T$, stable particles with c tau greater than 10 mm from the cited
Rivet metadata, neutrino and photon inclusion, full particle-level phase space,
ISR/FSR conventions, peak-only nominal alpha_s scope, and the reconstructed
`Thrust` branch mapping [@Farhi1977Thrust; @RivetMCLeadJetUEInfo]. The reviewed
Phase 3 regression asked whether the current local archive actually supports
that contract under the nominal selected detector-level branch and selection.
It does not.

| D19 detector-level gate | chi2/ndf | p-value | Max abs pull | Status |
|---|---:|---:|---:|---|
| nominal peak `Thrust` | 23.2301 | 4.14e-40 | 8.678 | fail_chi2_alarm |
| `1994_near_peak` `Thrust` | 22.4517 | 1.22e-38 | 8.092 | fail_chi2_alarm |

: Reviewed Phase 3 D19 support gates from
`phase3_regression_d19_status_from_4a.json`. The machine-readable D19 status is
`unsupported_downscope_required`. {#tbl:v3-d19-gates}

The regression also preserves the no-tuning guard. The Phase 4b 10 percent data
were used only to diagnose failure origin. They were not used to tune Phase 3
selection, branch choice, binning, correction factors, covariance sizes,
systematic magnitudes, fit ranges, or method choice.

![Nominal detector-level thrust tau ratio in Phase 4 tau bins. The stored
archive selection and `t/Thrust` branch fail the predeclared detector-level
gate in both the full peak and 1994 near-peak partitions. This is the central
reviewed evidence for the D19 downscope and is not used to tune the Phase 4
correction.](../../../phase3_selection/outputs/figures/phase3_regression_nominal_tau_ratio.pdf){#fig:v3-phase3-regression-nominal-tau-ratio}

![Tail-bin detector-level thrust ratios for audited selection definitions.
Including `passesNeuNch` or switching to explicit diagnostic selections does
not provide a documented nominal support path. The rows audit selection
semantics only and do not select a new operating point from the 10 percent
validation residual.](../../../phase3_selection/outputs/figures/phase3_regression_selection_tail_ratios.pdf){#fig:v3-phase3-regression-selection-tail-ratios}

![Tail-bin detector-level ratios for available reconstructed thrust-like
branches. Alternative branches are shown to localize branch semantics and
modelling effects, but none is promoted without archive documentation matching
the D19 particle-level definition. The nominal branch remains `t/Thrust` until
a formal strategy or regression revision changes it.](../../../phase3_selection/outputs/figures/phase3_regression_branch_tail_ratios.pdf){#fig:v3-phase3-regression-branch-tail-ratios}

![File-year and scan-group composition of the nominal detector-level thrust
tail. The tail deficit is compared to the same local 1994 MC reference used by
the corrected-scope handoff. The figure diagnoses whether the deficit is
localized in period or energy composition rather than applying an off-peak
response correction.](../../../phase3_selection/outputs/figures/phase3_regression_composition_tail_ratios.pdf){#fig:v3-phase3-regression-composition-tail-ratios}

![Selected event-shape and selection-input modelling quality for the peak
partition. Variables above the chi2/ndf alarm line are poor detector-level
support inputs for an unrestricted D19 thrust correction. These decisions are
support/downscope diagnostics, not a retuning of the selected sample.](../../../phase3_selection/outputs/figures/phase3_regression_variable_quality.pdf){#fig:v3-phase3-regression-variable-quality}

# Phase 4a And Phase 4b Thrust Audit History

The Phase 4a thrust products are retained because they document what was tried
before the D19 downscope. They include MC-only bin-by-bin correction factors,
a response-matrix cross-check, split closure, stress tests, covariance
diagnostics, and systematic-impact diagnostics. After the reviewed Phase 3
regression, those products are audit history only: they cannot support local
D19 thrust alpha_s, an observed thrust distribution, a human-gate package, or
Phase 4c.

The pre-downscope Phase 4b fixed-seed diagnostic used the `peak` partition as
the primary D19-aligned comparison and `all_scan` as a cross-check. The primary
corrected 10 percent comparison gave chi2/ndf = 35.5490/9 = 3.9499, p =
4.77e-05, maximum absolute pull = 3.018, pull RMS = 1.618, and status
`review_required_chi2_alarm`. This result is not bypassed or tuned; it is
superseded for gate purposes by the reviewed Phase 3 finding that selected
detector-level D19 thrust is unsupported.

| Partition | Role in v3 | chi2/ndf | p-value | Pull RMS | Status |
|---|---|---:|---:|---:|---|
| peak | audit history, pre-downscope primary | 3.9499 | 4.77e-05 | 1.618 | `review_required_chi2_alarm` |
| 1994_near_peak | audit history, response-matched diagnostic | 4.2382 | 1.64e-05 | 1.675 | `review_required_chi2_alarm` |
| all_scan | audit history, cross-check only | 3.8667 | 6.46e-05 | 1.574 | `review_required_chi2_alarm` |
| high_scan | audit history, off-peak diagnostic | 2.6898 | 0.00398 | 1.526 | `review_required_chi2_pvalue_alarm` |
| near_peak_side | audit history, off-peak diagnostic | 1.5922 | 0.111 | 1.219 | `passes_predeclared_diagnostic_thresholds` |
| low_scan | audit history, off-peak diagnostic | 0.5513 | 0.838 | 0.749 | `passes_predeclared_diagnostic_thresholds` |
| off_peak_sideband | audit history, off-peak combined diagnostic | 1.7422 | 0.0739 | 1.188 | `passes_predeclared_diagnostic_thresholds` |

: Fixed-seed Phase 4b thrust diagnostics from
`partial_validation_comparisons.json` and
`partial_thrust_partition_diagnostics.json`. In v3 all rows are audit history,
not gate evidence for proceeding. {#tbl:v3-partial-thrust-audit}

![Partitioned thrust chi2 summary. The markers show full-covariance chi2/ndf
for the fixed-seed 10 percent peak, 1994 near-peak, off-peak, and all-scan
partitions. In v3 the figure is retained to document the pre-downscope audit
trail, while the reviewed Phase 3 detector-level gate is the controlling
status evidence.](figures/partial_partition_chi2_summary.pdf){#fig:v3-partial-partition-chi2}

![Primary peak detector-level thrust data and MC comparison. The upper panel
compares the fixed-seed 10 percent peak-partition data tau distribution with
the Phase 4a validation-half reconstructed MC shape, and the lower panel shows
the data-to-MC ratio. This was the pre-downscope D19-aligned detector
diagnostic and is now retained as audit history only.](figures/partial_detector_thrust_data_mc_ratio.pdf){#fig:v3-partial-detector-thrust}

![Primary peak corrected 10 percent thrust diagnostic. The corrected
peak-partition normalized tau distribution is compared with the Phase 4a
expected particle-level truth reference using the carried diagnostic covariance.
This is an audit diagnostic, not a final observed thrust result and not a
human-gate package.](figures/partial_corrected_thrust_vs_expected.pdf){#fig:v3-partial-corrected-thrust}

![Primary peak corrected 10 percent thrust pulls. Pulls compare the corrected
peak-partition density with the Phase 4a expected truth reference using the
total diagnostic covariance. The threshold lines document the diagnostic alarm
without implying any retuning of correction factors, binning, or covariance
sizes.](figures/partial_corrected_thrust_pulls.pdf){#fig:v3-partial-corrected-pulls}

# Commitment Status

The status tracker is now downscope-driven rather than readiness-driven for
the thrust path. The key distinction is that the blocked four-channel and
hadronic-readiness guards remain valid, while the previously active local D19
thrust path is unsupported for the current archive.

| Decision | v3 status | Interpretation |
|---|---|---|
| D1 | resolved guard | no count-derived luminosity or absolute cross section is formed |
| D3 | downscoped | local `R_l` alpha_s is blocked; current D19 thrust alpha_s is unsupported |
| D5 | resolved guard | no local four-channel classification is attempted |
| D7 | blocked | no local `R_l` is formed from archived aftercut files |
| D8 | blocked/readiness | hadronic lineshape remains preparation-only |
| D10 | downscoped | Phase 4a/4b thrust products are audit history only |
| D13 | downscoped | archived MC response products cannot support current D19 downstream use |
| D15 | downscoped | prior active thrust branch is superseded by Phase 3 D19 downscope |
| D17 | downscoped guard | unfolding conventions remain binding for any future thrust scope |
| D18 | resolved | published `R_l` and `N_nu` context remains external only |
| D19 | `unsupported_downscope_required` | nominal peak and 1994 near-peak detector gates fail |
| D20 | downscoped | method-parity products are audit-only |
| D21 | resolved | published-input anti-tautology classification remains present |

: v3 commitment-status summary from `COMMITMENTS.md`,
`commitment_status_phase4a.json`, and `partial_commitment_status.json`.
{#tbl:v3-commitments}

# Human Gate Status

This note is not a Phase 4b human-gate approval package. The human gate is
blocked by the reviewed Phase 3 D19 downscope, independently of the earlier
Phase 4b corrected-thrust validation alarm. The next downstream package must be
a separate scope-change note, typesetting pass, and review package before any
new validation or full-data step.

| Gate item | v3 status | Consequence |
|---|---|---|
| full unblinding performed | false | no full-data observed result exists |
| forbidden outputs absent | true | no local `R_l`, local `N_nu`, local alpha_s, or count-derived luminosity is quoted |
| D19 support for current local thrust path | `unsupported_downscope_required` | local D19 thrust alpha_s is downscoped |
| Phase 4b human gate | `blocked_by_phase3_d19_downscope` | do not present v3 as approval material |
| Phase 4c | blocked | no Phase 4c work is authorized |

: Human-gate status from `partial_commitment_status.json` and
`blinding_guard.json`. {#tbl:v3-human-gate}

# Reproducibility And Machine-Readable Sources

This note was written from artifacts, JSON files, reviews, and figure
inventories only. It does not read ROOT data files and does not write analysis
code. The relevant machine-readable sources are:

| Source | Role in v3 |
|---|---|
| `phase3_regression_d19_status_from_4a.json` | controlling D19 downscope status and detector-gate numbers |
| `partial_commitment_status.json` | Phase 4b human-gate and Phase 4c blocked status |
| `commitment_status_phase4a.json` | downscoped Phase 4a commitment statuses |
| `partial_split_manifest.json` | fixed-seed 10 percent audit split metadata |
| `partial_hadronic_yields.json` | partial archived-data selected-yield diagnostics |
| `partial_validation_comparisons.json` | pre-downscope corrected-thrust audit diagnostics |
| `partial_thrust_partition_diagnostics.json` | partitioned thrust audit diagnostics and no-tuning contract |
| `hadronic_lineshape_status.json` | hadronic readiness requirements and null fitted results |
| `input_provenance.json` | Phase 4a provenance categories |
| `published_reference_quantities.json` | blocked local lepton branch and published-reference labels |

: Machine-readable source inventory for Phase 4b v3. JSON files are the source
of truth for the numbers in this note. {#tbl:v3-json-sources}

No Phase 4 generation chain, Phase 4c task, full-data task, or `pixi run all`
is needed or authorized for this note-writing step. The current `all` chain is
expected to stop at the downstream D19 gate until a separate approved scope
change replaces the unsupported thrust path.

# Conclusions

The reviewed Phase 3 regression changes the Phase 4b status. The current local
D19 thrust path is `unsupported_downscope_required`, with nominal peak chi2/ndf
= 23.2301 and p = 4.14e-40 and `1994_near_peak` chi2/ndf = 22.4517 and p =
1.22e-38. The Phase 4a thrust correction and Phase 4b fixed-seed 10 percent
diagnostics are retained only as audit history.

The remaining coherent analysis content is hadronic selected-yield/readiness
and published-input context with strict provenance labelling. Independent local
four-channel measurement, local `R_l`, local `N_nu`, local `R_l` alpha_s, local
D19 thrust alpha_s, full-data observed thrust, count-derived luminosity, and
Phase 4c outputs are not present. Phase 4b human-gate review is blocked, and
Phase 4c is not authorized.

