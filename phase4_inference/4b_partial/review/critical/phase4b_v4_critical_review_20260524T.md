# Phase 4b v4 Critical Review

Reviewer: critical reviewer  
Date: 2026-05-24 UTC  
Artifact set:
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v4.pdf`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v4.md`
- `phase4_inference/4b_partial/outputs/INFERENCE_PARTIAL.md`
- `phase4_inference/4b_partial/outputs/results/hadronic_phase4b_scope_status.json`
- `phase4_inference/4b_partial/outputs/results/partial_split_manifest.json`
- `phase4_inference/4b_partial/outputs/results/partial_hadronic_yields.json`

## Verdict

**PASS for the Phase 4b v4 status-only package.**

This is not a Phase 4b human-gate approval PASS. The reviewed package correctly presents itself as blocked/status-only, does not request full unblinding, does not authorize Phase 4c, and does not quote final local `M_Z`, `Gamma_Z`, `sigma0_had`, lepton-channel, local `R_l`, local `N_nu`, `alpha_s`, or D19 thrust results.

Unresolved Category A findings: **0**.  
Unresolved Category B findings: **0**.  
Category C suggestions: **0**.

## Scope And Guard Checks

The controlling guard JSON supports the note's status-only framing. `hadronic_phase4b_scope_status.json` has `approval_ready=false`, `human_gate_package_ready=false`, and `status_only=true` at lines 214-218; `phase4c_authorized=false`, `final_results_authorized=false`, and `full_unblinding_performed=false` at lines 38-42. The note states the same boundary in `ANALYSIS_NOTE_4b_v4.md` lines 11-14 and repeats that it prevents approval material use at line 74.

The forbidden-result guard is preserved. The JSON sets `quotes_alpha_s=false` and `quotes_final_mz_gamma_sigma0_had=false` at lines 43-44, while the note explicitly says no final local `M_Z`, `Gamma_Z`, `sigma0_had`, local lepton, `R_l`, `N_nu`, or alpha-s result is quoted at lines 21-24 and lines 231-235.

D19 is not revived in the status note. The current guard has branch status `d19_thrust.status = unsupported_downscope_required`, and the note carries only the blocker/audit wording: line 89 marks D19 thrust as forbidden for Phase 4b gate use and legacy audit only, and lines 226-229 state it must not be used for a human gate, Phase 4c, observed thrust, or thrust alpha-s.

## Number Consistency

I spot-checked the key note values against the current JSON sources:

| Quantity | JSON evidence | Note evidence | Verdict |
|---|---:|---:|---|
| entries scanned | `partial_split_manifest.json.totals.entries_scanned = 3050610` | lines 119 and 133 quote 3,050,610 | PASS |
| partial entries | `partial_split_manifest.json.totals.partial_entries = 305413` | lines 119 and 134 quote 305,413 | PASS |
| partial entry fraction | `partial_split_manifest.json.totals.partial_entry_fraction = 0.10011538675871383` | lines 122 and 135 quote 0.100115 | PASS |
| partial selected count | `partial_split_manifest.json.totals.partial_selected_count = 289131` | lines 120 and 136 quote 289,131 | PASS |
| selected split pull | `partial_split_manifest.json.totals.selected_split_pull = 0.346497985439444` | line 137 quotes 0.346 | PASS |
| max split/yield pull | guard JSON line 57 has `1.6828462048822432` | line 138 quotes 1.683 | PASS |
| validation type | guard JSON line 109 has `split_and_selected_yield_mechanics_only` | line 140 quotes the same string | PASS |

The scan-group table is also consistent with `partial_hadronic_yields.json.scan_group_rows`: high scan `19046 / 19030.1 / 0.121`, low scan `12443 / 12361.3 / 0.775`, near-peak side `12960 / 13139.1 / -1.647`, and peak `244682 / 244423.8 / 0.551` match the JSON rows at lines 184-217 after rounding.

## Validation Interpretation

The 10 percent validation is correctly limited to mechanics. The guard JSON marks `not_a_cross_section_or_fit=true` and `validation_type=split_and_selected_yield_mechanics_only`; the note says the same in lines 126-129 and line 156. I found no language presenting this as cross-section validation, lineshape-fit validation, final fitted Z parameters, or full-data unblinding.

The remaining blocker table is complete relative to the controlling JSON. The JSON lists five blockers beginning at line 226: period/luminosity denominator mapping, correction/background applicability, off-peak acceptance or detector MC, full fit covariance, and ISR-convoluted fit implementation. The note reproduces these five blocker categories with statuses and `needed before human gate = true` at lines 212-218.

## Figure Checks

The v4 status note references only two figures, both present as PDF and PNG:
- `figures/partial_split_fraction_by_file.pdf`
- `figures/partial_hadronic_yields_by_scan_group.pdf`

Visual inspection of the PNGs found no blocking issue. `partial_split_fraction_by_file.png` shows ALEPH Open Data labeling, the 0.10 target line, and all six file fractions within the plotted binomial uncertainties. `partial_hadronic_yields_by_scan_group.png` shows the 10 percent data and Phase 3 scaled expectation pairs over four scan groups; the points agree visually with the table values and do not imply a cross-section or fit validation. `pixi run lint-plots` passed with no plotting violations in 39 files.

## PDF And Log Smoke Checks

`pdfinfo` and `pdftotext` are not installed in this environment, and the pixi environment does not provide `pypdf`, `PyPDF2`, `pdfminer`, or `fitz`. Available PDF smoke checks passed: `file` identifies `ANALYSIS_NOTE_4b_v4.pdf` as PDF 1.5, the file exists with size 99,265 bytes, and the TeX log reports `Output written on ANALYSIS_NOTE_4b_v4.xdv (9 pages, 182968 bytes)` with no matched undefined-reference, undefined-citation, LaTeX error, warning, overfull, or underfull diagnostics.

## Decision-Label And Commitment Drift

I rechecked the Phase 1 decision labels and current commitment tracker for this status package. Strategy [D1] forbids count-derived luminosity; the note preserves this at lines 126-127 and the guard has `derives_luminosity_from_counts=false`. [D5], [D7], [D8], [D10], [D11], [D18], [D19], and [D21] are explicitly carried in the note commitment table at lines 239-247.

The labels not repeated in the short status note are not silently replaced: `COMMITMENTS.md` marks local independent `N_nu` [D2], local `R_l` alpha-s [D3], Bhabha/electron-channel [D12], luminosity/beam-energy package [D14], and thrust method parity [D20] as blocked or downscoped, and `commitment_status_phase4a.json` contains D1-D21 with evidence paths. For this package, the active result-bearing decision [D8] remains blocked for final fitted values because exact period mapping, backgrounds, off-peak acceptance, ISR implementation, and covariance are incomplete. I find no decision-label drift for the status-only scope.

## Mandatory Regression Checklist

| Check | Assessment | Evidence |
|---|---|---|
| Validation failures without 3 remediation attempts | No new unresolved trigger in this status package | The current-scope hadronic check is split/yield mechanics only and passes with max pull 1.683. The known D19 thrust failures remain downscoped/audit-only, with `unsupported_downscope_required` in the note at lines 226-229. |
| Any single systematic > 80% of total uncertainty | Not applicable to active status result | The package quotes no final systematic budget or fitted result; current blockers explicitly include inactive covariance at note lines 217-218. |
| GoF toy distribution inconsistent with observed chi2 | Not applicable | No final hadronic fit or GoF toy ensemble is presented; the note says no lineshape fit validation at lines 126-129. |
| Flat-prior gate excluding > 50% bins | No trigger found | No flat-prior gate or bin exclusion is presented in the v4 status note. |
| Tautological comparison presented as independent validation | No trigger found | The note labels the split/yield check as mechanics only and says no luminosity/cross-section validation at lines 126-129 and 156-157. |
| Visually identical distributions that should be independent | No trigger found | The two status figures show different quantities, and neither is used as an independent physics distribution comparison. |
| Result > 30% relative deviation from well-measured reference | Not applicable | No final local `M_Z`, `Gamma_Z`, `sigma0_had`, lepton, `R_l`, `N_nu`, or alpha-s result is quoted. |
| All binding [D] commitments fulfilled or formally downscoped | Satisfied for status-only scope | Current commitments and guard tables keep final lineshape, local leptonic, `R_l`, `N_nu`, alpha-s, and D19 outputs blocked/downscoped rather than silently replacing them. |
| Fit chi2 identically zero / algebraically circular fit alarm | No trigger | No final fit is performed or quoted; the guard keeps `final_results_authorized=false` and `quotes_final_mz_gamma_sigma0_had=false`. |

## Checks Run

| Check | Result |
|---|---|
| `pixi run p4b-check` | PASS: Phase 4b partial artifact checks passed. |
| `pixi run p4a-check` | PASS: Phase 4a forbidden-result consistency check passed. |
| `pixi run lint-plots` | PASS: no plotting violations in 39 files. |
| `git diff --check` | PASS. |
| PDF existence/type smoke | PASS: PDF exists, 99,265 bytes, PDF 1.5 by `file`. |
| TeX log smoke | PASS: output written on 9-page XDV; no matched warning/error/reference/citation diagnostics. |

## Process Limitations

The repository requires reviewer subagents to run with `model: "opus"`, but this spawn interface exposes no model override. I recorded this limitation in the session log. No dedicated Read tool was available, so I used complete-file shell reads rather than chunked shell reads. `rg`, `pdfinfo`, and `pdftotext` were unavailable.
