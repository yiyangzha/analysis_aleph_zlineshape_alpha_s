# Phase 4b v3 Arbiter Verdict

Role: arbiter  
Session: `phase4b_arbiter_v3_20260524T`  
Date: 2026-05-24  
Scope: adjudicate the completed Phase 4b v3 review cycle after plot-label rereview

## Process Limitations

- The analysis process requires all analysis subagents to run with `model: "opus"`, but this invocation interface exposes no model override. I proceeded under the inherited model and record the tooling limitation here and in the session log.
- The dedicated Read tool is not exposed in this environment. I used complete-file local reads and avoided chunk-limited `cat`/`sed`/`head`/`tail` inspection patterns.
- Local PDF text utilities (`pdftotext`, `pdfinfo`) are not installed. I adjudicated the compiled PDF through file metadata, the generated TeX, the TeX log showing `Output written on ANALYSIS_NOTE_4b_v3.xdv (14 pages, 270084 bytes)`, the markdown source, and the plot validator's rendered-PNG inspection.

## Scope Guard

This verdict is only for the v3 blocked/downscope status package. It is not Phase 4b human-gate approval. It does not authorize Phase 4c, full-data unblinding, a local D19 thrust alpha_s result, local lepton-channel results, local `R_l`, local `N_nu`, count-derived luminosity, or any full-data result.

The controlling downstream state remains:

| Item | Status |
|---|---|
| D19 local thrust support | `unsupported_downscope_required` |
| Phase 4b human gate | `blocked_by_phase3_d19_downscope` |
| Phase 4c | `blocked` |
| Full unblinding | not performed |

## Structured Adjudication Table

| # | Finding | Source | Their Cat | Final Cat | Rationale |
|---|---|---|---|---|---|
| 1 | v3 honestly frames the package as blocked/downscope status, not approval material. | Physics, Critical, Constructive | PASS | PASS | The abstract, Human Gate Status, commitment table, and conclusions state that the human gate is blocked and Phase 4c is not authorized. This matches `partial_commitment_status.json`. |
| 2 | No forbidden local results are revived or fabricated. | Physics, Critical, Constructive | PASS | PASS | The note does not quote local lepton-channel yields, local `R_l`, local `N_nu`, local `R_l` alpha_s, local D19 thrust alpha_s, full-data observed thrust, lineshape fit values, or count-derived luminosity. The JSON guards record `full_unblinding_performed = false` and `phase4c_status = blocked`. |
| 3 | D19 downscope is supported by quantified Phase 3 regression evidence. | Physics, Critical, Constructive | PASS | PASS | `phase3_regression_d19_status_from_4a.json` gives nominal peak chi2/ndf = 23.23012479024515, p = 4.1419635703757814e-40, and 1994 near-peak chi2/ndf = 22.45166577685869, p = 1.2225575164546584e-38. The note quotes the rounded values and does not tune around them. |
| 4 | Failed pre-downscope 10 percent thrust validation remains visible as audit history. | Physics, Critical, Constructive | PASS | PASS | The note quotes the peak corrected-thrust alarm chi2/ndf = 35.5490/9 = 3.9499, p = 4.77e-05, max pull = 3.018, and labels it audit history, not gate evidence. |
| 5 | Three Phase 3 regression figures exposed code/archive labels and missing categorical x-axis labels. | Initial plot validation | A, A, A | A RESOLVED | Plot validator Category A findings may not be downgraded. Commit `47d9f49` changed only display labels and regenerated figures. The plot rereview explicitly verifies A1-A3 resolved and reports no new A/B plot issues. |
| 6 | Plot package after the label fix passes programmatic and visual validation. | Plot rereview | PASS | PASS | Rereview inspected all 12 referenced PNG/PDF figure pairs, checked no duplicate PNG content, reran `lint-plots`, `p3-regression-check-from-4a`, `p4b-check`, and `git diff --check`, and found no Category A/B issues. My required reruns also passed. |
| 7 | BibTeX keys resolve; orphaned entries and non-pinned Rivet URL are warnings. | BibTeX | C, C, C | C | No cited key is missing, title fields avoid LaTeX math, DOI/arXiv/URL checks passed where applicable. Orphaned entries and commit-pinning are nonblocking for this status package; pinning should be revisited in any final AN. |
| 8 | D13 status should be split more explicitly in a later scope package. | Critical | C | C | Valid suggestion. Root `COMMITMENTS.md` keeps future model/hadronization comparison active while v3 downscopes the current D19 response products. This distinction does not affect the current blocked verdict because no future alpha_s path is authorized. |
| 9 | Root experiment log should mirror the v3 note/PDF/review package. | Critical, Constructive | C, C | C RESOLVED HERE | I added a central experiment-log entry for this arbiter cycle. This is audit housekeeping and does not require re-review. |
| 10 | Preserve the allowed-next-scope boundary in any later scope-change note. | Constructive | C | C | Valid carry-forward. Any later scope-change package must not implicitly revive the unsupported D19 path and must go through separate note writing, typesetting, and review. |
| 11 | Short 14-page document would be insufficient for a normal Phase 4b AN. | Critical | Not blocking for scoped package | ACCEPTED FOR LIMITED SCOPE | I agree with the reviewer: a 14-page full 4b approval note would be Category A. Here the artifact is explicitly a blocked-status package whose purpose is to stop approval and Phase 4c, so the length is appropriate for the limited package. |

No Category A or B finding remains open after the plot-label fix and rereview.

## Dismissal Rules

No Category A or B reviewer finding was dismissed. The only non-applied items are Category C future-scope suggestions:

| Item | Cost estimate | Physics impact now | Future commitment |
|---|---:|---|---|
| Split D13 current-audit vs future-model-comparison wording | about 0.5 agent-hours | No effect on this v3 status package because no D19 thrust result or alpha_s path is authorized. | Required in any later scope-change package before reviving thrust alpha_s. |
| Commit-pin the Rivet metadata URL | about 0.25 agent-hours | No effect on the blocked verdict; the cited URL resolves and supports the threshold statement. | Prefer a pinned URL in any final or revived-scope AN. |
| Preserve allowed next-scope boundary | about 0.5 agent-hours | No effect now because this package blocks downstream work. | Required in any separate scope-change note and review. |

## Regression Trigger Check

| Check | Result | Arbiter assessment |
|---|---|---|
| Validation test failure without documented remediation? | D19 detector-level gates and the 10 percent thrust diagnostic fail. | Addressed by Phase 4a audit, Phase 3 regression, formal D19 downscope, and downstream gate block. It remains blocking for approval/unblinding but not for a blocked-status package. |
| Single systematic greater than 80% of total uncertainty? | No active measurement/systematic result in v3. Phase 4a audit had correction-method reduced trace 76.3%, below 80%. | No unresolved trigger for this package. |
| GoF toy inconsistency? | No active GoF-toy result is presented. | No trigger. |
| More than 50% bin exclusion? | No flat-prior/bin-exclusion gate is used. | No trigger. |
| Tautological comparison presented as validation? | No count-derived luminosity, no back-substitution calibration, and no approval validation is claimed. | No trigger. |
| Visually identical independent distributions? | Plot rereview reports no duplicate PNG content among referenced figures. | No trigger. |
| Result more than 30% from a well-measured reference? | No active extracted result is quoted. | No trigger. |
| Binding D1-D21 commitments fulfilled or formally downscoped? | Yes for the limited package. D19 is formally `unsupported_downscope_required`; D10/D15/D17/D20 are downscoped/audit-only; D1/D5/D7/D8/D18/D21 guards are preserved. | No hidden commitment drift that would authorize downstream work. |
| Fit chi2 identically zero? | No fit result is quoted. | No trigger. |

The existing D19 failure is the reason for the blocked status. It does not require another iteration of this v3 status package because the package correctly blocks Phase 4b approval and Phase 4c.

## Motivated-Reasoning Check

The executor/note-writer narrative is not laundering failure into success. The package does not claim consistency by inflating uncertainties, does not use a circular calibration, does not defer a result-changing issue while advancing, and does not replace D19 with a tuned branch or charged-only observable. It states the failed gates, keeps the failed 10 percent validation as audit history, and blocks downstream unblinding.

## Verification Commands

| Command | Arbiter result |
|---|---|
| `pixi run p4b-check` | PASS: Phase 4b partial artifact checks passed. |
| `pixi run p3-regression-check-from-4a` | PASS: Phase 3 regression checks passed. |
| `pixi run lint-plots` | PASS: no plotting violations found in 27 files. |
| `git diff --check` | PASS: no whitespace errors reported. |
| `pixi run py phase3_selection/src/check_phase3_regression_from_4a.py --downstream-gate` | Expected nonzero exit with `D19 unsupported_downscope_required: downstream Phase 4 rerun is blocked by the Phase 3 gate`. |

## Verdict

All Category A/B review findings are resolved for the limited v3 blocked/downscope status package. Phase 4b human-gate approval remains blocked. Phase 4c remains blocked. The next valid action is a human/project decision on downscope/rescoping or a new strategy/regression path, not unblinding.

PASS (blocked/downscope status package only)
