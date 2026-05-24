# Phase 4b v3 Constructive Review

Role: constructive reviewer  
Phase: 4b v3 downscope/blocking package  
Primary PDF: `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v3.pdf`  
Primary markdown: `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v3.md`  
Primary inference artifact: `phase4_inference/4b_partial/outputs/INFERENCE_PARTIAL.md`  
Upstream regression artifact: `phase3_selection/outputs/SELECTION_PHASE3_REGRESSION_FROM_4A.md`

Process note: the analysis requires subagents to use `model: "opus"`, but this tool invocation does not expose a model override. I am recording that limitation here and in the session log.

## Verdict

**PASS as a downscope/blocking package. No Category A or B issues.**

This is not a Phase 4b human-gate approval and should not be treated as one. The v3 note is clear that the current local D19 thrust path is `unsupported_downscope_required`, that Phase 4a/4b thrust products are audit history only, and that Phase 4c is not authorized. It also preserves the remaining coherent scope: hadronic selected-yield/readiness accounting plus published-input context with explicit provenance boundaries.

## Category A Findings

None.

## Category B Findings

None.

## Category C Suggestions

### C1. Add a central experiment-log entry for the v3 note/PDF package

`experiment_log.md` records the downstream D19 propagation and the Phase 3 regression cascade (`experiment_log.md:3-30`, `experiment_log.md:57-85`), and the per-role note-writer/typesetter logs record the v3 note and PDF. However, the central experiment log does not itself mention `ANALYSIS_NOTE_4b_v3` or "Phase 4b v3" in the searched text. This is not a content blocker because the role logs exist, but after the v3 review/arbiter cycle the central log should get a concise entry recording the v3 downscope note, compiled PDF, review package, and continuing Phase 4c block.

### C2. Preserve the current "allowed next scope" boundary in any later scope-change note

The v3 note already makes the boundary visible: selected-yield/readiness and published-input context survive, while local D19 thrust alpha_s and Phase 4c are blocked. A later scope-change package should copy that boundary explicitly rather than re-opening the unsupported thrust path implicitly.

## Checks That Passed

- **Honest framing:** The abstract says v3 is "blocked-status and downscope documentation, not a Phase 4b approval package" and states that the human gate is blocked and Phase 4c is not authorized (`ANALYSIS_NOTE_4b_v3.md:11-19`). The Human Gate Status section repeats the same conclusion in a dedicated table (`ANALYSIS_NOTE_4b_v3.md:364-381`), and the conclusion closes with "Phase 4b human-gate review is blocked, and Phase 4c is not authorized" (`ANALYSIS_NOTE_4b_v3.md:410-423`).
- **D19 downscope consistency:** The AN's D19 gate table gives nominal peak chi2/ndf = 23.2301, p = 4.14e-40, and `1994_near_peak` chi2/ndf = 22.4517, p = 1.22e-38 (`ANALYSIS_NOTE_4b_v3.md:226-244`). These match the Phase 3 regression summary (`SELECTION_PHASE3_REGRESSION_FROM_4A.md:3-14`) and `phase3_regression_d19_status_from_4a.json`.
- **No-tuning guard:** The note states that the 10 percent data were not used to tune selection, branch choice, binning, correction factors, covariance sizes, systematic magnitudes, fit ranges, or method choice (`ANALYSIS_NOTE_4b_v3.md:246-249`), consistent with the upstream no-tuning section (`SELECTION_PHASE3_REGRESSION_FROM_4A.md:16-20`).
- **Remaining useful scope is clear:** Provenance categories and branch statuses separate archived data, MC, published external input, and theory input (`ANALYSIS_NOTE_4b_v3.md:88-118`). Hadronic selected-yield accounting is retained as readiness/accounting only (`ANALYSIS_NOTE_4b_v3.md:120-167`), and the hadronic lineshape table lists the still-blocking inputs before any fitted value can be quoted (`ANALYSIS_NOTE_4b_v3.md:198-219`).
- **Thrust audit history is not oversold:** The Phase 4a and Phase 4b thrust products are explicitly retained only as audit history and are not used to support thrust alpha_s, an observed thrust result, a human-gate package, or Phase 4c (`ANALYSIS_NOTE_4b_v3.md:280-311`).
- **Forbidden outputs remain absent:** The human-gate table states no full unblinding, no local `R_l`, local `N_nu`, local alpha_s, or count-derived luminosity, and blocked Phase 4c (`ANALYSIS_NOTE_4b_v3.md:372-381`). `blinding_guard.json` independently records `full_unblinding_performed = false`.
- **Commitments align:** `COMMITMENTS.md` marks D3, D10, D15, D19, and D20 as downscoped or unsupported for the current local thrust path, while preserving guards against count-derived luminosity and fabricated four-channel results (`COMMITMENTS.md:17-37`, `COMMITMENTS.md:45-53`).
- **Build/status checks:** `ANALYSIS_NOTE_4b_v3.pdf` exists, the TeX log records `Output written on ANALYSIS_NOTE_4b_v3.xdv (14 pages, 270084 bytes)`, all 12 markdown-referenced PDF figures exist, cited keys are present in `references.bib`, and `pixi run p4b-check` passed during this review. PDF text/rendering tools were limited in this environment, so this constructive review relies on the markdown, TeX source/log, file existence, and path/citation checks for the compiled PDF; a rendering reviewer remains responsible for full visual inspection.

## Constructive Assessment

As a constructive reviewer, I would not ask the note writer to make v3 look more complete or more positive. Its main value is that it stops the analysis from laundering a failed support path into a Phase 4b approval. The note is most useful precisely because it is explicit about what remains feasible and what is blocked.

The package does not claim resolving power for the unsupported local thrust measurement. Instead, it documents that the local archive, under the current D19 contract, cannot support a local thrust alpha_s extraction without a separate reviewed scope change. That is the correct scientific conclusion for this state.

## Category Counts

- Category A: 0
- Category B: 0
- Category C: 2
