# Phase 4a Corrected-Scope Arbiter Report

Role: arbiter  
Phase: 4a corrected-scope expected results  
Date: 2026-05-23  
Artifact: `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED.md`  
Analysis note: `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v2.{md,pdf}`

## Scope Boundary

This adjudication applies the corrected scope stated in the review request. The independent four-channel ALEPH reproduction remains blocked by the local hadronic aftercut ntuples. I therefore do not require fabricated local lepton channels, local `R_l`, local `N_nu`, local `R_l`-based alpha-s, observed data results, or count-derived luminosity. The active Phase 4a deliverables are hadronic lineshape readiness, MC-only expected thrust correction and validation, thrust-based alpha-s readiness only, and published-input-derived `R_l`/`N_nu` context only when labelled as external references.

I read the arbiter role definition, the Phase 4a review protocol, the dismissal and regression rules, the validation target rule, `conventions/extraction.md`, `conventions/unfolding.md`, the strategy, the inference artifact, the AN markdown, the PDF/log existence evidence, and all five supplied review outputs. The environment exposes no `opus` model option despite the analysis instruction requiring `model: "opus"` subagents; this limitation is recorded in the session log.

## Verdict

**ITERATE**

The corrected-scope physics framing is acceptable: the note does not quote observed-data results, does not fabricate local lepton channels, keeps local `R_l`/`N_nu`/`R_l`-based alpha-s blocked, and does not derive luminosity from local event counts. Phase 4a still cannot pass because the stress-test and NNLS validation metrics are not yet acceptable, the plot-validation gate has automatic Category A red flags, the compiled note is below the hard page-count threshold, and the published/reference thrust comparison plus D1-D21 traceability are incomplete.

## Structured Adjudication

| # | Finding | Source | Their Cat | Final Cat | Rationale |
|---:|---|---|---|---|---|
| 1 | Stress-test validation is reported with diagonal chi2 despite an available covariance, and the sub-0.7 pull RMS overcoverage is not investigated. | Physics, Critical, Constructive | A, A, A | A | The AN states full-covariance chi2 is primary, but the stress table and JSON serialize diagonal diagnostics only. Phase 4a statistical-method rules require full-covariance validation when a covariance exists. The overcoverage discussion is also missing. |
| 2 | NNLS alternative-method PASS is partly tautological because the method shift is tested using a covariance containing the same method-shift outer product. | Physics, Critical, Constructive | B, B, A | A | The non-circular statistical-covariance check may still pass, but the reported p = 0.999573 is not an independent alternative-method validation. The regression checklist explicitly flags tautological comparison presented as validation, so this must be fixed before PASS. |
| 3 | Plot-validation Category A findings, including RED FLAG top-label collisions and additional visual/physics-rendering failures. | Plot validation | 15 A | 15 A | Plot-validator RED FLAG items are automatic Category A and cannot be downgraded. The non-RED-FLAG Category A plot findings are also accepted because the report identifies concrete rendered figure failures. |
| 4 | Compiled Phase 4a AN is 28 pages. | Constructive | A | A | The LaTeX log records `Output written ... (28 pages, ...)`. The analysis-note instruction classifies under 30 pages as Category A. Fix with substantive reproducibility and validation content, not padding. |
| 5 | Expected thrust result lacks a numerical published/reference overlay or a documented failed source-recovery attempt. | Physics, Critical, Constructive | B, B, B | B | Corrected scope does not require an observed-data or alpha-s result, but Phase 1 and Phase 4a review focus require a cited event-shape prediction/reference comparison where available. A documented failed recovery attempt is an acceptable Phase 4a fallback. |
| 6 | Phase 4a commitment traceability omits many D1-D21 strategy labels from the phase-local JSON and AN appendix. | Critical, Constructive | B, C | B | I did not find a silent physics violation, but the orchestrator checklist requires all D1-DN commitments to be fulfilled or formally revised. The current tracker lists only 11 of 21 decisions, so review cannot audit the full contract locally. |
| 7 | `thrust_systematic_impacts.png` shows truth-tree semantics exactly flat at zero. | Plot validation | B | C | The AN and inference artifact explicitly state the zero numerical impact does not resolve semantics and remains a blocker for final alpha-s. Cost to add clearer figure-level wording is about 0.2 agent-hours; the current physics conclusion is not affected because no alpha-s result is quoted. Carry forward as a fixer clarity item. |
| 8 | `selected_missing_momentum.png` x-axis extends far beyond most populated bins. | Plot validation | C | C | Accept as a non-blocking visual suggestion unless the regenerated plot set naturally tightens it. |
| 9 | BibTeX validation found no Category A or B issues. | BibTeX validation | PASS | None | Citation keys resolve and BibTeX title-format rules are satisfied. Orphan entries are warning-only in this corrected-scope AN. |

Final blocking counts: **18 Category A findings** and **2 Category B findings**. The 18 Category A count is 15 plot-validation A findings plus three non-plot A findings: stress validation, NNLS validation, and AN page count. The final Category B count is the published/reference thrust comparison and D1-D21 commitment traceability.

## Required Fixer Instructions

The fixer can work from the prioritized list below without re-reading every review.

### Category A: Must Resolve

1. Recompute and serialize stress-test validation with the reduced full covariance for each stress amplitude. Keep diagonal chi2 only as a labelled diagnostic. Update `thrust_validation.json`, `INFERENCE_EXPECTED.md`, `ANALYSIS_NOTE_4a_v2.md`, and any affected figures/tables. Add pull RMS values, identify the source of the sub-0.7 overcoverage, and state the resolving-power limitation.

2. Recompute and report the NNLS alternative-method comparison using a covariance independent of the correction-method outer product, such as the reduced statistical covariance. Use this non-circular number for the validation pass/fail statement. Keep the total-covariance comparison only as a budget diagnostic.

3. Fix every plot-validation Category A item and regenerate both PDF and PNG figures, then recompile the PDF:
   - `aplanarity.png`: resolve or explicitly quarantine the poor data/MC disagreement so it is not presented as validation.
   - `archive_cutflow.png`: replace code-style `passesAll` tick text with publication-quality wording.
   - `charged_multiplicity.png`: resolve or explicitly quarantine the poor data/MC disagreement.
   - `nminus1_charged_multiplicity.png`: fix ratio-panel y-label crowding/collision.
   - `nminus1_visible_momentum.png`: move or restyle the loose-threshold line so it does not collide with the experiment label.
   - `particle_multiplicity.png`: fix the ratio-panel range/outlier handling so the central region is visually evaluable.
   - `selected_charged_multiplicity.png`: fix ratio-panel y-label crowding/collision.
   - `thrust_closure_pulls.png`, `thrust_correction_factors.png`, `thrust_covariance_correlation.png`, `thrust_expected_distribution.png`, `thrust_response_matrix.png`, `thrust_stress_tests.png`, and `thrust_systematic_impacts.png`: fix the `ALEPH Open Simulation` versus phase/energy label collisions.
   - `thrust_stress_tests.png`: also fix the legend overlap with the dashed threshold line.

4. Expand the compiled AN beyond 30 pages using substantive material. Natural additions are the corrected stress-test full-covariance diagnostics, the overcoverage investigation, the non-circular NNLS validation, a published thrust-reference overlay or failed-recovery log, and a complete D1-D21 commitment table. Recompile and record the new page count.

### Category B: Must Fix Before PASS

5. Add a numerical published/reference thrust overlay with chi2 or a documented failed recovery attempt. Acceptable targets include cited ALEPH/OPAL/Rivet/HEPData binned event-shape references if recoverable. If not recoverable in this environment, document the sources searched, search terms or retrieval paths, failure mode, and why same-MC validation truth is not an independent physics comparison.

6. Extend `commitment_status_phase4a.json`, `INFERENCE_EXPECTED.md`, and the AN appendix to cover all D1-D21 strategy decisions. Each row should state status, evidence path, and whether it is resolved, blocked/downscoped, not applicable to corrected Phase 4a, or carried forward.

7. While fixing plots, make the zero truth-tree semantic impact visibly non-misleading at figure/caption level. It may remain zero if the JSON supports that, but the figure and text must keep it labelled as an unresolved semantic blocker for final thrust alpha-s.

After these fixes, run the corrected Phase 4a chain, plot linter, PDF build, and a fresh full review panel. Because the plot validator reported RED FLAG items, the re-review must inspect regenerated figures, not just source diffs.

## Independent Regression Checklist

| Check | Status | Arbiter action |
|---|---|---|
| Validation test failures without 3 documented remediation attempts? | Yes | Stress validation uses diagonal-only chi2 and lacks overcoverage remediation. This is a current Phase 4a validation-method failure requiring iteration. |
| Any single systematic >80% of total uncertainty? | Yes, in at least some bins per reviewer spot checks | The correction-method component is identified and physically plausible given the broad response, and no final alpha-s or observed result is quoted. Re-run Phase 4a with dominance quantified; no upstream investigator is required solely from this item. |
| GoF toy distribution inconsistent with observed chi2? | Not applicable | No GoF toy distribution is used at this readiness depth. |
| Flat-prior gate excluding >50% of bins? | No evidence | No flat-prior gate or bin exclusion is used. |
| Tautological comparison presented as validation? | Yes | NNLS validation currently tests the method shift against a covariance containing the same shift. This is Category A and requires a non-circular validation metric. |
| Visually identical independent distributions? | No blocking evidence | `tgen` and `tgenBefore` equality is not used as independent validation; it remains a documented semantic blocker. |
| Result >30% relative deviation from a well-measured reference? | Not applicable | No Z-pole fit, observed thrust result, or alpha-s result is quoted. |
| All D1-DN strategy commitments fulfilled or formally revised? | No local audit trail | The artifact tracks only 11 of D1-D21. Complete the commitment table before PASS. |
| Fit chi2 identically zero/algebraically circular? | No | No lineshape fit is quoted, and the anti-tautology luminosity guard is explicit. |

The checked items trigger a Phase 4a re-run/fix iteration, not an upstream phase regression at this time. The defects are in the current validation/reporting layer and regenerated figures; the corrected scope itself remains valid.

## Dismissals and Downgrades

Only one reviewer finding is downgraded. The plot-validator Category B concern that the truth-tree semantic curve is exactly flat at zero is downgraded to Category C because the AN and inference artifact already document the zero impact as non-exculpatory and keep truth semantics as a blocker for final alpha-s. Estimated cost to make the figure-level wording clearer is 0.2 agent-hours. This does not affect the Phase 4a physics conclusion because no thrust alpha-s value or observed-data result is quoted. The fixer should still improve the regenerated figure/caption wording.

No Category A finding is dismissed or downgraded. No RED FLAG plot finding is downgraded.

## Final Status

**ITERATE**
