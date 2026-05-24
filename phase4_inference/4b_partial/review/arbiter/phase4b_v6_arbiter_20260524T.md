# Phase 4b v6 Arbiter

Date: 2026-05-24 UTC  
Artifact: `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v6.{md,pdf}`  
Primary artifact: `phase4_inference/4b_partial/outputs/HADRONIC_LINESHAPE_GATE_v6.md`  
Fix commit adjudicated: `806ba53 fix(phase4b): address v6 review blockers`  
Verdict: **PASS for the v6 status/downscope package only**

This is not a Phase 4b human-gate approval package. Human gate remains
blocked, Phase 4c remains unauthorized, full unblinding remains unauthorized,
and final results remain unauthorized.

## Process Limitations

The repository requires analysis subagents, including arbiters, to be spawned
with `model: "opus"`. This tool exposes no opus/model override, so this
arbiter used the inherited model available in the current interface.

The repository also asks subagents to use a dedicated Read tool for full-file
reads. This interface exposes no dedicated Read tool, so I used local full-file
reads, Pixi-managed JSON inspection, and direct rendered-image inspection as
the available fallback. `rg` is not installed in this environment, so I used
`find`/`grep` where inventory or targeted text checks were needed. No commits
were made.

## Scope Boundary

The current v6 note defines the package as status/downscope only. The abstract
states that it is not a human-gate approval package, does not request full
unblinding, does not authorize Phase 4c, and does not authorize final results.
The note's global guard table sets `human_gate_package_ready=false`,
`phase4c_authorized=false`, `final_results_authorized=false`, and
`full_unblinding_performed=false`.

The controlling v6 status JSON agrees:

| Source | Guard | Value |
|---|---|---:|
| `hadronic_lineshape_gate_v6_status.json` | `human_gate_package_ready` | false |
| `hadronic_lineshape_gate_v6_status.json` | `phase4c_authorized` | false |
| `hadronic_lineshape_gate_v6_status.json` | `final_results_authorized` | false |
| `hadronic_lineshape_gate_v6_status.json` | `full_unblinding_performed` | false |
| `hadronic_lineshape_unblockability_matrix_v6.json` | `recommended_action` | `reviewed_downscope_or_pause_for_external_inputs` |

The v6 blocker status is controlled by
`hadronic_lineshape_gate_v6_status.json`; the inherited
`hadronic_phase4b_scope_status.json` is now explicitly described only as a
scope-guard and split/yield-mechanics source, not as the v6 blocker authority.

## Structured Adjudication

| # | Finding | Source | Their Cat | Final Cat | Rationale |
|---:|---|---|---|---|---|
| 1 | v6 is acceptable only as a status/downscope package, not as a human-gate package. | Physics review | PASS | Accepted | The note and v6 JSON guards all keep human gate, Phase 4c, full unblinding, and final results disabled. |
| 2 | Blocker matrix could be misread because one diagnostic row is green/pass. | Constructive C1 | C | C, partly addressed | The current note says the first six rows remain blockers and the single passing diagnostic row does not authorize Phase 4c. The plot now labels it `Diagnostic pass`; keep as a future clarity improvement if another version is prepared. |
| 3 | Future handoff should give explicit acceptance tests for each blocker. | Constructive C2 | C | C | Valid suggestion for a future approval package. It does not block this downscope package because the six blockers are already explicit and gate-blocking. |
| 4 | Original BibTeX validation found no citation-integrity A/B issue but warned that v6 had zero bracketed citations and orphaned entries. | BibTeX validation | PASS/C | C, superseded in part | Citation integrity passed originally. The zero-citation weakness was separately classified as B by critical review and has been fixed; remaining orphan/URL warnings are non-blocking. |
| 5 | Blocker matrix legend overlapped the heatmap data region. | Plot validator; critical review | A | A, resolved | Plot-validator A findings are not downgraded. I mark this resolved only because the fix moved the legend/status key outside the heatmap axes, focused plot re-review passed, and direct inspection of the current PNG shows no overlap. |
| 6 | Blocker matrix labels were mechanically derived from JSON identifiers. | Plot validator; critical review | A | A, resolved | Not downgraded. The current source maps criterion IDs through `BLOCKER_LABELS`, and the rendered PNG shows publication labels such as `Off-peak acceptance or detector MC` and `ISR-convoluted fit implementation`. |
| 7 | Stale machine-readable status sources conflicted with the v6 D8/reduced-fit state. | Critical B1 | B | B, resolved | The current note identifies the v6-specific gate JSON as blocker authority. `partial_commitment_status_v6.json` now records `D8_v6_fit_diagnostic` with `fit_status=computed_reduced_diagnostic_not_final` and all authorization flags false. |
| 8 | The v6 AN used published inputs but contained zero bibliography citations. | Critical B2 | B | B, resolved | The current note cites `ALEPHZedometry1999` for ALEPH Table 4/Table 21 material and `ALEPHZedometry1999; LEPEWWG2006` for the fit-model/source requirement discussion. Focused BibTeX re-review verified both keys exist in `references.bib`. |
| 9 | No unauthorized final physics outputs were found. | Critical verified checks; physics review | PASS | Accepted | The note quotes no final local `M_Z`, `Gamma_Z`, `sigma0_had`, local lepton, `R_l`, `Gamma_l`, `N_nu`, alpha-s, D19 thrust, or Phase 4c result. |
| 10 | Table 21 is validation-only, not calibration/tuning. | Physics review; critical verified checks | PASS | Accepted | The note states Table 21 is not a calibration, luminosity, correction, efficiency, or fit target, and v6 JSON has `table21_used_for_calibration=false`. |
| 11 | Reduced fit is non-final and not ISR/ZFITTER-equivalent. | Physics review; critical verified checks | PASS | Accepted | The fit JSON and note report `fit_status=computed_reduced_diagnostic_not_final`, `chi2=5327.120088477479`, `p_value=0.0`, and `final_results_authorized=false`. Poor GoF is used as blocker/downscope evidence. |
| 12 | Focused critical re-review found A1, B1, and B2 resolved after `806ba53`. | Critical re-review | PASS | Accepted | The re-review cites source, JSON, citation, and check evidence for each original A/B finding and found no new focused-scope A/B issue. |
| 13 | Focused plot re-review found the blocker-matrix A findings resolved. | Plot re-review | PASS | Accepted | The re-review verified no legend overlap, publication labels, PDF/PNG presence, and `pixi run lint-plots` PASS. Direct image inspection by this arbiter agrees. |
| 14 | Focused BibTeX re-review found the citation B resolved. | BibTeX re-review | PASS | Accepted | The re-review verified the used bibliography keys `ALEPHZedometry1999` and `LEPEWWG2006` are present and citeproc-safe. |

No original Category A or B finding remains unresolved. No Category A/B
finding is dismissed as out of scope; the original plot A findings were fixed
and re-reviewed, and the critical B findings were fixed and re-reviewed.

## Plot-Validator A Handling

The plot-validator findings were Category A and cannot be downgraded. I mark
them resolved, not downgraded, based on independent evidence:

- The current plotting source uses explicit `BLOCKER_LABELS` for the formerly
  raw criteria.
- The current plotting source anchors the legend outside the heatmap with
  `bbox_to_anchor=(1.02, 0.5)` after reserving right margin.
- Direct inspection of
  `phase4_inference/4b_partial/outputs/figures/hadronic_lineshape_v6_blocker_matrix.png`
  shows the status key to the right of the heatmap, with no heatmap-cell
  overlap.
- `pixi run lint-plots` passes with `No plotting violations found in 43
  file(s)`.
- The focused plot re-review independently reports PASS.

## Critical B Resolution

The two critical B findings had to be resolved before PASS.

For B1, the current AN states that `hadronic_lineshape_gate_v6_status.json`
controls v6 blocker status and that `hadronic_phase4b_scope_status.json` is not
the v6 blocker authority. `partial_commitment_status_v6.json` now distinguishes
the reduced toy diagnostic from a final fit and keeps
`human_gate_package_ready=false`, `phase4c_authorized=false`, and
`final_results_authorized=false`.

For B2, the current AN now contains real Pandoc citations to
`ALEPHZedometry1999` and `LEPEWWG2006`; focused BibTeX re-review confirmed the
keys are present in `references.bib` and no fabricated Ref. 41 key was added.

## Checks Run

| Check | Result |
|---|---|
| `pixi run p4b-check` | PASS: Phase 4b partial artifact checks passed |
| `pixi run lint-plots` | PASS: no plotting violations in 43 files |
| `git diff --check` | PASS |
| PDF smoke check | PASS: `ANALYSIS_NOTE_4b_v6.pdf` exists, size 212852 bytes, header `%PDF-1.5` |
| Current JSON authorization check | PASS: human gate, Phase 4c, full unblinding, and final results all false |
| TeX log actionable-warning grep | PASS: no fatal errors, undefined references, citation warnings, overfull/underfull boxes, or rerun warnings found |

## Regression Checklist

| Required check | Arbiter assessment | Evidence / consequence |
|---|---|---|
| Any validation test failures without 3 documented remediation attempts? | No unhandled approval-path validation failure. | The v6 candidate/Table 21 discrepancies and poor reduced-fit GoF are not presented as passing validation; they are the stated reason for downscope. The repository contains prior hadronic recovery, correction, off-peak, contract, D19, and v6 fix logs. The current package asks for reviewed downscope or external inputs, not approval. |
| Any single systematic > 80% of total uncertainty? | Not applicable to this package. | v6 quotes no final systematic budget. Candidate covariance is explicitly diagnostic and not final fit covariance. |
| Any GoF toy distribution inconsistent with observed chi2? | No toy GoF distribution is claimed. | The reduced diagnostic fit has `chi2=5327.120088477479`, `ndf=9`, and `p_value=0.0`; the note treats this as poor diagnostic GoF and a blocker. |
| Any flat-prior gate excluding > 50% of bins? | Not applicable. | No flat-prior or equivalent bin-exclusion gate is used in v6. |
| Any tautological comparison presented as independent validation? | No. | `derives_luminosity_from_counts=false`; `uses_table21_or_archive_fraction_for_correction=false`; Table 21 is validation-only with `table21_used_for_calibration=false`. |
| Any visually identical distributions that should be independent? | No evidence. | Plot and focused re-reviews inspected the rendered v6 figure set; no such issue was reported, and direct blocker-matrix inspection found the fixed visual distinct and readable. |
| Any result with > 30% relative deviation from a well-measured reference? | No final result is quoted; large candidate deviations remain blockers. | Candidate rows include large deviations such as `1995:peak` with Table 21 ratio `1.7669` and pull `54.51`, but these are explicitly diagnostic/downscope evidence, not measurement results. |
| All binding commitments [D1]-[DN] from strategy fulfilled or formally downscoped? | Satisfied for this status/downscope scope; not satisfied for human gate. | D1 anti-circularity remains active, D8/D14 final hadronic fit requirements remain blockers, D19 thrust remains `unsupported_downscope_required`, and D21 anti-tautology is preserved. Unmet commitments are not silently replaced; they block human gate and Phase 4c. |
| Fit chi2 identically zero or algebraically trivial? | No. | The reduced diagnostic has `ndf=9`, `chi2=5327.12`, and `fit_triviality_alarm=false`. Its issue is poor GoF, not zero/trivial chi2, and it is not used as a final fit. |

The regression checklist does not support human-gate advancement. It supports
only an honest status/downscope PASS while preserving the current block.

## Motivated-Reasoning Check

The v6 narrative does not convert poor agreement into a result. It explicitly
records large Table 21 pulls, a p-value of 0.0 for the toy fit, incomplete
final covariance, missing exact period/luminosity denominator mapping, missing
off-peak acceptance or detector MC, and no ISR-convoluted final fit. The
executor's favorable claim is only that the package is reviewable as downscope
evidence, not that the analysis is ready for human gate.

## Verdict

**PASS** for the Phase 4b v6 **status/downscope package only**.

Human gate is **blocked**. Phase 4c is **not authorized**. Full unblinding is
**not authorized**. Final local hadronic lineshape parameters, local lepton
quantities, local `R_l`, local `Gamma_l`, local `N_nu`, alpha-s, D19 thrust
revival, and any full-data result are **not authorized**.
