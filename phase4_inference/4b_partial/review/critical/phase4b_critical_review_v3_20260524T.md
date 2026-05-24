# Phase 4b v3 Critical Review

Date: 2026-05-24 UTC  
Role: critical reviewer  
Target: `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v3.{md,pdf}` plus requested status artifacts, JSONs, reviews, logs, methodology, and conventions.

Process limitations:
- The analysis process requires subagents to use `model: "opus"`, but this tool invocation exposes no model override. This review proceeded with the inherited model and records the limitation here and in the session log.
- This interface does not expose the subagent `Read` tool. I used pixi-backed Python full-file reads for inspection rather than chunked shell reads.
- Local PDF utilities (`pdfinfo`, `pdftotext`, `pdftoppm`, `mutool`, `qpdf`, `gs`) are unavailable. I checked the compiled PDF via the TeX build log, TeX figure includes, source markdown, and rendered PNG counterparts for all referenced figures. The v3 log reports `Output written on ANALYSIS_NOTE_4b_v3.xdv (14 pages, 270084 bytes)` with zero overfull, undefined-reference, citation, warning, or error lines.

## Verdict

**PASS for the v3 blocked-status/downscope note.** I find no Category A or B issues. The document is not a Phase 4b human-gate approval package, and it states that status explicitly in the abstract and Human Gate section. The 14-page length would be unacceptable for a normal Phase 4b analysis note, but it is acceptable here because the deliverable is a blocked-status/downscope note whose purpose is to stop human-gate approval and Phase 4c, not to replace the full AN.

Phase 4b remains blocked. Phase 4c is not authorized.

## Findings

### Category A

None.

### Category B

None.

### Category C

**C1. Split D13 status more explicitly in the next scope package.**  
The v3 note summarizes D13 as downscoped for current D19 downstream use (`ANALYSIS_NOTE_4b_v3.md:352`), matching `commitment_status_phase4a.json` where D13 is `downscoped` with status `archived_MC_response_audit_superseded_by_d19_downscope`. The root `COMMITMENTS.md:29`, however, still marks D13 as `[A]` because independent model/hadronization comparisons remain required before any future alpha_s path. This is not blocking because the v3 note is specifically about the current unsupported D19 thrust path, but a later scope-change note should split "current D19 response products are audit-only" from "future model/hadronization comparison remains an active requirement."

**C2. Mirror v3 note/typesetting completion into the root experiment log.**  
The D19 downscope constraint is documented in `experiment_log.md:3-30`, and the v3 note/typesetting work is documented in dedicated session logs (`note_writer_phase4b_v3_downscope_20260524T.md` and `typesetter_phase4b_v3_downscope_20260524T.md`). This is sufficient for the current review, but the root experiment log does not separately record creation of `ANALYSIS_NOTE_4b_v3.{md,tex,pdf}`. Add a short root-log entry in a future housekeeping pass for audit clarity.

## Required Checks

### Numerical Spot Checks

I spot-checked more than five key numbers against the requested JSON sources:

| Check | AN value | JSON value | Verdict |
|---|---:|---:|---|
| D19 nominal peak chi2/ndf | 23.2301 (`AN`: 15-16, 239) | 23.23012479024515 in `phase3_regression_d19_status_from_4a.json` | match |
| D19 nominal peak p-value | 4.14e-40 (`AN`: 16, 239) | 4.1419635703757814e-40 | match |
| D19 nominal peak max pull | 8.678 (`AN`: 239) | 8.677930983137099 | match |
| D19 1994 near-peak chi2/ndf | 22.4517 (`AN`: 17, 240) | 22.45166577685869 | match |
| D19 1994 near-peak p-value | 1.22e-38 (`AN`: 17, 240) | 1.2225575164546584e-38 | match |
| Split entries scanned | 3050610 (`AN`: 141, 148) | `partial_split_manifest.json: totals.entries_scanned = 3050610` | match |
| Split retained entries | 305413 (`AN`: 141, 149) | `totals.partial_entries = 305413` | match |
| Split retained fraction | 0.100115 (`AN`: 150) | `totals.partial_entry_fraction = 0.10011538675871383` | match |
| Selected hadronic count | 289131 (`AN`: 141, 151) | `partial_hadronic_yields.json: totals.partial_selected_count = 289131` | match |
| Selected split pull | 0.346 (`AN`: 153) | `partial_split_manifest.json: totals.selected_split_pull = 0.346497985439444` | match |
| Peak 10% thrust chi2/ndf | 35.5490/9 = 3.9499 (`AN`: 292) | chi2 = 35.54895677015289, ndf = 9, chi2/ndf = 3.9498840855725437 | match |
| Peak 10% thrust p-value | 4.77e-05 (`AN`: 293, 300) | 4.7657858758371144e-05 | match |
| Peak 10% thrust pull RMS | 1.618 (`AN`: 293, 300) | 1.6181714745188653 | match |
| Full unblinding status | false (`AN`: 374) | `blinding_guard.json: full_unblinding_performed = false` | match |
| Phase 4c status | blocked (`AN`: 378) | `partial_commitment_status.json: phase4c_status = blocked` | match |

No stale numerical inconsistencies above the 1% Phase 4b threshold were found in these checks.

### Downscope Protocol

The downscope protocol is satisfied for the current v3 status note.

Evidence that the stronger D19 path was attempted and failed is explicit and quantified: nominal peak `Thrust` fails with chi2/ndf = 23.23012479024515, p = 4.1419635703757814e-40, and max pull = 8.677930983137099; `1994_near_peak` fails with chi2/ndf = 22.45166577685869, p = 1.2225575164546584e-38, and max pull = 8.09201014318464. The Phase 3 artifact also shows alternative selections and thrust-like branches were audited and not promoted: stored `passesAll`, component intersections, `passesNeuNch`, loose/tight diagnostics, and multiple thrust branches all fail or are insufficiently supported.

The scope change is carried into the AN: lines 11-19 say v3 is blocked-status/downscope documentation and not a Phase 4b approval package; lines 84-85 say local D19 thrust alpha_s is unsupported pending separate scope-change review; lines 286-288 state Phase 4a/4b thrust products cannot support thrust alpha_s, observed thrust, human-gate, or Phase 4c.

Impact and downstream status are explicit: `partial_commitment_status.json` sets `phase4b_human_gate_status = blocked_by_phase3_d19_downscope`, `phase4c_status = blocked`, and `phase4_status = blocked_pending_separate_downstream_scope_and_review`; the note repeats this at lines 366-378 and lines 405-408. I also ran the downstream gate and it intentionally failed with: `D19 unsupported_downscope_required: downstream Phase 4 rerun is blocked by the Phase 3 gate`.

### Stale Support/Pass/Human-Gate Wording

I searched the v3 markdown for `PASS`, `pass`, `APPROVE`, `approval`, `human gate`, `human-gate`, `Phase 4c`, `authorized`, `full-data`, `observed result`, `unblinding`, `support`, and `v2`.

No stale PASS/approval wording was found. The only approval/human-gate references state that v3 is not an approval package and that the gate is blocked (`AN`: 11-19, 366-378). Occurrences of `passes_predeclared_diagnostic_thresholds` at lines 304-306 are limited to off-peak audit partitions and are not used to authorize D19, human-gate approval, or Phase 4c.

### Forbidden Result Fabrication

I found no fabricated local lepton, local `R_l`, local `N_nu`, count-derived luminosity, full-data observed, or Phase 4c result.

Evidence:
- `blinding_guard.json` has `full_unblinding_performed = false` and lists forbidden outputs absent: Phase 4c observed result, full-data corrected thrust distribution, local lepton yields, local `R_l`, local `N_nu`, local `R_l` alpha_s, and count-derived luminosity.
- `hadronic_lineshape_status.json` has `fit_quoted = false` and `physics_results = {M_Z: null, Gamma_Z: null, sigma0_had: null}`.
- `published_reference_quantities.json` has `N_nu.local_independent_measurement = false`, `N_nu.status = not_computed_in_phase4a`, `R_l.status = external_reference_rows_available_from_ALEPH_Table_21`, and `R_l_based_alpha_s.status = blocked`.
- The v3 note repeats the absence of these outputs at lines 24-27, 74-75, 109, 174-176, 202-203, 374-378, and 420-423.

### Figures

The v3 markdown references 12 PDF figures. All 12 exist at the referenced paths, and all have PNG counterparts that render non-blank:

1. `figures/partial_split_fraction_by_file.pdf`
2. `figures/partial_hadronic_yields_by_scan_group.pdf`
3. `figures/partial_lineshape_readiness.pdf`
4. `../../../phase3_selection/outputs/figures/phase3_regression_nominal_tau_ratio.pdf`
5. `../../../phase3_selection/outputs/figures/phase3_regression_selection_tail_ratios.pdf`
6. `../../../phase3_selection/outputs/figures/phase3_regression_branch_tail_ratios.pdf`
7. `../../../phase3_selection/outputs/figures/phase3_regression_composition_tail_ratios.pdf`
8. `../../../phase3_selection/outputs/figures/phase3_regression_variable_quality.pdf`
9. `figures/partial_partition_chi2_summary.pdf`
10. `figures/partial_detector_thrust_data_mc_ratio.pdf`
11. `figures/partial_corrected_thrust_vs_expected.pdf`
12. `figures/partial_corrected_thrust_pulls.pdf`

The figures are appropriate for the claims made in v3: split/yield figures support audit reproducibility, lineshape readiness supports the blocked-readiness statement, Phase 3 regression figures support D19 downscope, and Phase 4b thrust figures are explicitly presented as audit history. The data/MC ratio figures show systematic deviations in the thrust tail, but those deviations are the stated reason for downscope rather than unacknowledged validation failures.

### AN Completeness / 14-Page PDF

The v3 PDF is 14 pages. Under the normal Phase 4b AN completeness standard, that would be a Category A failure because Phase 4b should be a publication-quality draft with full methods, systematics, validations, and results. Here, the document repeatedly and explicitly states that it is **blocked-status and downscope documentation, not a Phase 4b approval package** (`AN`: 11-19, 366-378). It also blocks Phase 4c. Therefore the short length is acceptable for this scoped status deliverable and should not be judged as a complete AN.

If this document were presented to the human gate as an approval package, it would immediately become Category A. It is not doing that.

## Verification Commands

- `pixi run p4b-check`: PASS (`Phase 4b partial artifact checks passed`).
- `pixi run p3-regression-check-from-4a`: PASS (`Phase 3 regression checks passed`).
- `pixi run lint-plots`: PASS (`No plotting violations found in 27 file(s)`).
- `pixi run py phase3_selection/src/check_phase3_regression_from_4a.py --downstream-gate`: expected failure with `D19 unsupported_downscope_required: downstream Phase 4 rerun is blocked by the Phase 3 gate`.

## Bottom Line

The v3 note correctly stops the analysis at the D19 downscope. It should proceed to arbiter review as a PASS for blocked-status documentation, not to the human gate.
