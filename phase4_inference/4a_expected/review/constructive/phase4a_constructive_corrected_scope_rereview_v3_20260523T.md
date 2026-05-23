# Phase 4a Constructive Corrected-Scope Re-Review v3

Role: constructive reviewer  
Phase: 4a corrected-scope expected results  
Date: 2026-05-23  
PDF under review: `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v3.pdf`  
Markdown under review: `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v3.md`  
Inference artifact: `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED.md`

## Verdict

**ITERATE**

The corrected-scope physics story is now honest and mostly strong enough: v3 no longer claims observed-data, local lepton-channel, local `R_l`, local `N_nu`, local `R_l`-based alpha-s, or count-derived-luminosity results; the stress-test and NNLS validation fixes are substantive; the failed published-thrust-reference recovery is explicit; and D1-D21 traceability is now complete. However, one rendered figure-label failure remains in a main-body systematic figure. Under the Phase 4a figure-review rules, text collisions in rendered figures are Category A.

## Category A Findings

### A1. `thrust_systematic_impacts` still has a rendered label collision

The rendered file `phase4_inference/4a_expected/outputs/figures/thrust_systematic_impacts.png` still places the legend directly across the `ALEPH Open Simulation` experiment label. The overlap covers the experiment label and the long legend entry `Truth-tree semantics (zero shift; unresolved)`. This is exactly the class of rendered text collision that the review protocol treats as Category A for figure review.

This is not a physics-scope problem: the caption and prose correctly state that the zero truth-tree semantic impact is not exculpatory. The issue is the rendered figure itself. Move the legend, split the legend, or put the experiment label somewhere with clear whitespace; then regenerate both PNG/PDF and recompile the AN.

## Category B Findings

None.

## Category C Suggestions

1. The `thrust_response_matrix.png` experiment label is placed on a dark colormap region, making `Open Simulation` low contrast. It is still interpretable, but moving the label or adding a light backing would make the figure more robust in print.

2. `ANALYSIS_NOTE_4a_v3.md` line 511 lists `pixi run all` as the current full chain, while the fixer log records post-rebuild checks for `p4a-check`, `lint-plots`, and `git diff --check`. If `pixi run all` was not run after v3, the reproduction table should either say "implemented chain" only or the orchestrator should run it before relying on that row.

## Mandatory Checks

### Page Count And Substance

PASS. The TeX log records `Output written on ANALYSIS_NOTE_4a_v3.xdv (35 pages, 661928 bytes)`, so the note is above the 30-page threshold. The expansion is substantive rather than padding: v3 adds reduced full-covariance stress-test diagnostics and overcoverage interpretation, non-circular NNLS validation, a published-thrust-reference recovery table, and a full D1-D21 commitment table.

### Corrected Scope

PASS. The abstract states that no observed-data result, local `R_l`, local `N_nu`, local `R_l`-based alpha-s, count-derived luminosity, or local lepton-channel yield is presented. The results section keeps `alpha_s_status.quoted = false`, lineshape fit fields null, and `fit_quoted = false`. The comparisons section labels published `R_l` rows as external references only and keeps `N_nu` and `R_l`-based alpha-s blocked.

### Stress Tests, Overcoverage, And Resolving Power

PASS. The note now reports reduced full-covariance stress chi2 values of 3.279, 3.339, 3.465, and 3.847 for 9 degrees of freedom, with p-values 0.952, 0.949, 0.943, and 0.921. Pull RMS values are 0.594, 0.596, 0.602, and 0.615, explicitly identified as overcovered. The text attributes the overcoverage to correction-factor uncertainty as the dominant reduced covariance trace component and states the resolving-power limitation: Phase 4a cannot claim sensitivity to few-percent smooth shape differences once all validation uncertainties are included.

### Non-Circular NNLS

PASS. The NNLS comparison now uses the reduced statistical covariance for pass/fail: chi2 = 14.4399 for 9 dof, p = 0.1075. The old total-covariance value, chi2 = 0.9352 and p = 0.999573, is explicitly retained only as an uncertainty-budget diagnostic because it contains the method-shift outer product.

### Published Reference Recovery

PASS for Phase 4a corrected-scope readiness. The note documents a failed recovery attempt for a machine-readable published thrust table with uncertainties, including Rivet, HEPData legacy, HEPData public search, and public web/arXiv paths. It correctly states that validation-half MC truth is a closure reference, not an independent published physics comparison, and carries the overlay forward before any final thrust alpha-s or observed thrust result.

### D1-D21 Traceability

PASS. `commitment_status_phase4a.json` contains D1 through D21 with no missing labels. The AN appendix renders the full D1-D21 table and explains the important carry-forward items D13, D19, and D14, plus the corrected D20 non-circular NNLS status.

### Quarantine And Figure Framing

Mostly PASS. The previously misleading diagnostic plots are now framed as blocker or diagnostic evidence rather than validation; for example, charged multiplicity is explicitly tied to the absence of a strict two-prong population and large chi2/ndf, while selected thrust is labelled a detector-level diagnostic that motivates response correction. The remaining blocker is the rendered label collision in `thrust_systematic_impacts`.

## Counts

- Category A: 1
- Category B: 0
- Category C: 2
