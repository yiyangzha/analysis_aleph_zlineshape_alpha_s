# Phase 4a Corrected-Scope Final v3 Arbiter Report

Role: arbiter  
Phase: 4a corrected-scope expected results  
Date: 2026-05-23  
Artifact: `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED.md`  
Analysis note: `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v3.{md,pdf,log}`  
Result JSONs: `phase4_inference/4a_expected/outputs/results/`

## Compatibility Limitation

The analysis instructions require subagents to use `model: "opus"`, but this
tool environment exposes no `opus` model option. I proceeded with the
available inherited model, as requested, and record this limitation here and in
the session log.

## Scope Boundary

This adjudication applies the corrected Phase 4a scope. The independent
four-channel ALEPH reproduction remains blocked by the local hadronic aftercut
ntuples. I therefore do not require fabricated local lepton channels, local
`R_l`, local `N_nu`, local `R_l`-based alpha-s, observed-data results, or
count-derived luminosity.

The active Phase 4a path is hadronic lineshape readiness, MC-only expected
thrust correction and validation, thrust-based alpha-s readiness only, and
published-input-derived `R_l`/`N_nu` only as labelled external references.

## Verdict

**PASS**

The v3 corrected-scope artifact and targeted layout fixes resolve all blocking
Category A and Category B findings from the original corrected-scope arbiter
and the v3 re-review. Phase 4a corrected-scope may advance.

Final counts:

| Category | Count | Status |
|---|---:|---|
| A | 0 | No blocking findings remain. |
| B | 0 | The severe overfull-box finding is resolved. |
| C | 5 | Non-blocking carry-forward suggestions/warnings remain. |

The final Category C items are: low contrast suggestion for
`thrust_response_matrix.png`; clarify or rerun the `pixi run all` row in the
reproduction table; wide x-range suggestion for `selected_missing_momentum.png`;
BibTeX orphan-entry warning; and commit-pinning suggestion for the Rivet raw
metadata URL. The BibTeX report's note that titles use plain-text math
substitutions is compliant with the AN rules and is not counted as an issue.

## Structured Adjudication Table

| # | Finding | Source | Their Cat | Final Cat | Rationale |
|---:|---|---|---|---|---|
| 1 | Stress-test validation previously used diagonal-only chi2 despite available covariance and did not explain pull-RMS overcoverage. | Original arbiter, v3 physics, v3 critical, v3 constructive | A, then resolved | None | v3 reports reduced full-covariance stress chi2 as the pass/fail metric: p-values 0.952, 0.949, 0.943, and 0.921 for 5%, 10%, 20%, and 50% deformations. Diagonal chi2 is diagnostic-only. Pull RMS values 0.594, 0.596, 0.602, and 0.615 are reported with an overcoverage and resolving-power explanation. |
| 2 | NNLS alternative-method validation was tautological when tested against a covariance containing the same method-shift outer product. | Original arbiter, v3 physics, v3 critical, v3 constructive | A, then resolved | None | v3 uses the reduced statistical covariance independent of the correction-method outer product for pass/fail: chi2 = 14.440 for 9 dof, p = 0.108. The old total-covariance value is retained only as a budget diagnostic. |
| 3 | Original plot-validation Category A findings, including RED FLAG label collisions and rendered figure failures. | Original arbiter, v3 plot validation | 15 A, then 1 A remained | None | v3 plot re-review verified 14 of the 15 original Category A plot findings resolved. The only remaining A was `thrust_systematic_impacts.png`; targeted fix2 re-review gives PASS with A = 0, B = 0, C = 0. No plot-validator RED FLAG remains open. |
| 4 | Compiled AN was below the hard 30-page threshold. | Original arbiter, v3 critical, v3 constructive | A, then resolved | None | `ANALYSIS_NOTE_4a_v3.log` records `Output written on ANALYSIS_NOTE_4a_v3.xdv (35 pages, 661736 bytes)`, above the >30-page gate. Added material is substantive: full-covariance stress diagnostics, non-circular NNLS validation, published-reference recovery, and D1-D21 traceability. |
| 5 | Published/reference thrust overlay or documented failed recovery was missing. | Original arbiter, v3 physics, v3 critical, v3 constructive | B, then resolved | None | `published_thrust_reference_recovery.json` and AN v3 document the recovery attempt, failure mode, searched sources, and the statement that same-MC truth is not an independent published comparison. This satisfies Phase 4a corrected-scope fallback while carrying the numerical overlay forward before any final thrust alpha-s result. |
| 6 | D1-D21 strategy commitment traceability was incomplete. | Original arbiter, v3 physics, v3 critical, v3 constructive | B, then resolved | None | `commitment_status_phase4a.json` contains D1 through D21 with no missing D labels, and both `INFERENCE_EXPECTED.md` and the AN appendix render the complete table with status, evidence path, and resolution class. |
| 7 | Truth-tree semantic zero impact could be misread as exculpatory. | Original arbiter, v3 physics, v3 plot validation | C/B, then resolved for gate | None | v3 figure captions, artifact text, and JSON keep the zero curve labelled as an unresolved semantic blocker for final thrust alpha-s. No alpha-s result is quoted. |
| 8 | `thrust_systematic_impacts.png` legend overlapped the experiment label and plotted content after v3. | v3 physics, critical, constructive, plot validation | A | None | First targeted recheck resolved the legend/severe-overfull part but found data-label collision still open. Second targeted recheck moved the experiment label above the axes and verified separation among label, legend, and plotted curves. Targeted fix2 verdict: PASS, A = 0, B = 0, C = 0. |
| 9 | Severe overfull hboxes in AN v3 tables, including 203.98163 pt, 119.26463 pt, and repeated 47.1127 pt entries. | v3 critical, v3 plot validation | B | None | Targeted layout recheck after the first fix verified the severe overfulls were gone. Current log has only 14.13042 pt and 7.75351 pt residual overfulls, accepted as small and unrelated to the reviewed rows. |
| 10 | Undefined citations or undefined references could invalidate the compiled note. | BibTeX validation, fixer evidence, arbiter spot check | None found | None | BibTeX v3 re-review passed with A = 0, B = 0. Current log search shows no undefined citation/reference diagnostics. |
| 11 | Corrected-scope forbidden results could have leaked into v3. | v3 physics, v3 critical, arbiter spot check | None found | None | `pixi run p4a-check` passes. Result guards keep `alpha_s_status.quoted = false`, `fit_quoted = false`, and no local `R_l`, `N_nu`, observed-data, lepton-channel, or count-derived luminosity result is presented. |
| 12 | `thrust_response_matrix.png` label contrast could be improved. | Constructive v3 | C | C | Non-blocking readability suggestion. The figure remains interpretable and no reviewer classified it as blocking. |
| 13 | Reproduction table mentions `pixi run all`; reviewer suggested either run it after v3 or clarify the row. | Constructive v3 | C | C | Non-blocking documentation suggestion. The current gate checks `p4a-check`, `lint-plots`, and `git diff --check` passed. |
| 14 | `selected_missing_momentum.png` x-axis is wider than the populated region. | Plot validation v3 | C | C | Non-blocking visual clarity suggestion. |
| 15 | BibTeX warnings: orphan entries and non-commit-pinned Rivet raw URL. | BibTeX validation v3 | C/warnings | C | Non-blocking under the BibTeX validator template. Orphans are valid entries for strategy context or later alpha-s carry-forward scope. |

## Required Confirmations

### Targeted Fix2 Closure

The targeted fix2 PASS resolves the only remaining v3 Category A. The remaining
issue after the first targeted layout fix was the experiment-label/data
collision in `thrust_systematic_impacts.png`. The second targeted recheck
verified the `ALEPH Open Simulation` label is above the axes, the plotted curves
remain inside the axes, and the legend is separated from both.

### Severe Overfull Category B

The severe overfull Category B is resolved. The first targeted layout recheck
verified the reviewer-flagged 203.98163 pt, 119.26463 pt, and repeated
47.1127 pt overfulls were removed. The second targeted recheck confirmed only
small residual warnings remain: 14.13042 pt and 7.75351 pt. These are accepted
as non-blocking.

### Plot-Validator RED FLAG Handling

No plot-validator RED FLAG remains open. The v3 plot re-review verified the
prior 15 Category A plot findings, leaving only the new
`thrust_systematic_impacts.png` rendered collision. The targeted fix2 review
closed that final Category A with PASS. I do not downgrade any RED FLAG; the
PASS evidence supersedes it by verifying the regenerated figure.

### Page Count

The current v3 log reports 35 pages:

`Output written on ANALYSIS_NOTE_4a_v3.xdv (35 pages, 661736 bytes).`

This remains above the >30-page gate.

### Citations And References

The v3 BibTeX validator passed with A = 0 and B = 0. My log spot check found no
undefined citation or undefined reference diagnostics in
`ANALYSIS_NOTE_4a_v3.log`.

## Independent Regression Checklist

| Check | Status | Arbiter assessment |
|---|---|---|
| Validation failures without 3 documented remediation attempts? | No open trigger | The prior stress and NNLS validation failures were remediated in v3. `thrust_validation.json` records four validation/remediation paths: independent split closure, NNLS response-matrix cross-check, truth-tree semantics variation, and graded shape stress tests. Current split closure, stress tests, and NNLS all pass at Phase 4a readiness depth. |
| Any single systematic >80% of total uncertainty? | Present but explained; no open regression | The correction-method outer-product component contributes >80% of the total variance in the first two thrust bins when assessed per-bin. This was already identified by reviewers as dominant and is now quantitatively documented. It is physically plausible given the broad response, is measured from the NNLS-vs-bin-by-bin difference, and no final alpha-s or observed result is quoted. This is a carried readiness limitation, not an unexplained dominant systematic requiring regression. |
| GoF toy distribution inconsistent with observed chi2? | Not applicable | No GoF toy distribution is used in corrected-scope Phase 4a. |
| Flat-prior gate excluding >50% of bins? | No | No flat-prior gate or bin-exclusion procedure is used. |
| Tautological comparison presented as validation? | No open trigger | The previous NNLS tautology is fixed. The non-circular statistic uses reduced statistical covariance for pass/fail; the total-covariance comparison is diagnostic-only. |
| Visually identical independent distributions? | No open trigger | `tgen` and `tgenBefore` equality is not presented as independent validation. It is labelled as an unresolved semantic blocker for final thrust alpha-s. |
| Result >30% relative deviation from a well-measured reference? | Not applicable | No local observed-data fit, local `R_l`/`N_nu`, or alpha-s value is quoted. Published-input-derived rows are labelled external references only. |
| All D1-DN strategy commitments fulfilled or formally revised? | Yes for Phase 4a corrected scope | D1-D21 are present in JSON, `INFERENCE_EXPECTED.md`, and the AN appendix with resolution classes and evidence paths. Blocked/carry-forward decisions are explicitly labelled rather than silently replaced. |
| Fit chi2 identically zero or algebraically circular? | No | No hadronic lineshape fit chi2 or final alpha-s fit is quoted. The artifact explicitly avoids count-derived luminosity and local `R_l` circularity. |

The checklist does not require phase regression. The only dominance condition is
explained, quantified, and scoped as a readiness limitation with no final
physics result quoted.

## Commands And Spot Checks

I ran the following independent checks from the analysis root:

| Command | Result |
|---|---|
| `pixi run p4a-check` | PASS: forbidden-result consistency check passed. |
| `pixi run lint-plots` | PASS: no plotting violations found in 19 files. |
| `git diff --check` | PASS. |

Additional spot checks:

- `commitment_status_phase4a.json` contains D1 through D21 with no missing D
  labels.
- `thrust_validation.json` uses reduced full-covariance stress metrics and
  reduced statistical covariance for NNLS pass/fail.
- `ANALYSIS_NOTE_4a_v3.log` has no undefined citation/reference diagnostics
  and records 35 pages.

## Final Status

**PASS**

Phase 4a corrected-scope may advance.
