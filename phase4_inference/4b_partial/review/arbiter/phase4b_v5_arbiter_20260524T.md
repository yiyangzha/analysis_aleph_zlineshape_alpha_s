# Phase 4b v5 Arbiter

Date: 2026-05-24 UTC  
Artifact: `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v5.{md,pdf}`  
Verdict: **PASS for the diagnostic/status-only v5 package**

This is not a Phase 4b human-gate approval package. Human gate remains
blocked, and Phase 4c remains unauthorized.

## Process Limitations

The repository requires analysis subagents, including arbiters, to be spawned
with `model: "opus"`. This interface exposes no model override, so this
arbiter used the inherited model available in the current tool.

The repository also asks subagents to use a dedicated Read tool for full-file
reads. This interface exposes no dedicated Read tool, so I used pixi-mediated
full-file reads and local checks as the available fallback. No commits were
made.

## Scope Boundary

The v5 note and gate artifacts define the current package as
`candidate_diagnostics_human_gate_blocked`, with
`final_results_authorized=false`, `human_gate_package_ready=false`, and
`phase4c_authorized=false`. The active content is hadronic-only diagnostic
preparation: fixed-seed 10 percent hadronic split/yield mechanics,
generated-before scan-aggregate candidate inputs, candidate covariance, and an
underconstrained toy fit diagnostic.

No final local `M_Z`, `Gamma_Z`, `sigma0_had`, local e/mu/tau result, local
`R_l`, local `N_nu`, alpha-s result, or D19 thrust result is authorized. Table
21 remains validation-only and is not used for calibration.

## Structured Adjudication

| # | Finding | Source | Their Cat | Final Cat | Rationale |
|---:|---|---|---|---|---|
| 1 | Package is acceptable only as a diagnostic/status note, not as human-gate approval. | Physics review | PASS scope statement | Accepted | The note, gate JSON, and scope JSON all carry no-final-result and no-Phase-4c guards. |
| 2 | Peak Table 21 pull should read as a future action item. | Constructive C1 | C | C | Valid improvement. It is non-blocking for v5 because the peak pull is already treated as diagnostic only and human gate is blocked. |
| 3 | Add explicit pass/fail criteria for the next hadronic gate iteration. | Constructive C2 | C | C | Valid handoff improvement for a future approval package, not required for this status-only package. |
| 4 | All 12 BibTeX entries are orphaned in v5. | BibTeX validator | C | C | Warning only. The v5 note has no bracketed bibliography citations, and malformed cited-key failures are absent. |
| 5 | v5 declares a bibliography but contains no bracketed citations. | BibTeX validator | C | C | Content-level warning only for this short status note; no citation-integrity failure. |
| 6 | `RivetMCLeadJetUEInfo` uses a branch URL rather than a commit-pinned URL. | BibTeX validator | C | C | Reproducibility suggestion only; the entry is orphaned in v5 and the URL resolved during validation. |
| 7 | APS DOI resolver returned HTTP 403 for PRL entries. | BibTeX validator | C | C | Non-blocking because Crossref/arXiv metadata validated the records and the entries are orphaned. |
| 8 | arXiv export API timed out once for `hep-ex/0509008`. | BibTeX validator | C | C | Non-blocking; arXiv abstract page and DOI/Crossref metadata validated the record. |
| 9 | Covariance figure exposed raw `low_scan`/`high_scan`, used misleading `ALEPH Table 4 row` axes, and used manual colorbar axes. | Critical review A1 | A | A, resolved | Not downgraded. Commit `7b12295`, the fixer log, and both focused re-reviews show the plot was regenerated with `Low scan`/`Peak`/`High scan`, `Scan-group aggregate`, and `mh.utils.make_square_add_cbar(ax)`. |
| 10 | Raw code identifiers and misleading axis labeling in covariance figure. | Plot validation A1, RED FLAG | A | A, resolved | Plot-validator red flags cannot be downgraded. The fix is evidenced by regenerated PNG/PDF, source mapping, and focused plot re-review PASS. |
| 11 | Covariance colorbar used unsupported manual axes pattern. | Plot validation A2, VIOLATION | A | A, resolved | Plot-validator violation cannot be downgraded. The fixed source uses the approved mplhep square colorbar helper, and `pixi run lint-plots` passes. |
| 12 | Re-review: raw scan labels removed. | Critical re-review | Resolved | Resolved | Accepted. Source maps raw labels to display labels and visual inspection found no underscores. |
| 13 | Re-review: axes now describe scan-group aggregates. | Critical re-review | Resolved | Resolved | Accepted. Source and rendered figure use `Scan-group aggregate`. |
| 14 | Re-review: manual colorbar pattern removed. | Critical re-review | Resolved | Resolved | Accepted. Source uses `mh.utils.make_square_add_cbar(ax)` followed by `fig.colorbar(im, cax=cax)`. |
| 15 | Re-review: neighborhood check found no same-class label/colorbar issue. | Critical re-review | Resolved | Resolved | Accepted. No new A/B/C issue was reported in the focused scope. |
| 16 | Focused plot re-review: no raw scan labels remain. | Plot re-review | Resolved | Resolved | Accepted. The regenerated PNG shows `Low scan`, `Peak`, and `High scan`. |
| 17 | Focused plot re-review: axes describe scan-group aggregates. | Plot re-review | Resolved | Resolved | Accepted. Both axes read `Scan-group aggregate`. |
| 18 | Focused plot re-review: approved colorbar helper is used. | Plot re-review | Resolved | Resolved | Accepted. No `fig.add_axes` or `plt.colorbar` pattern remains in the relevant script. |
| 19 | Focused plot re-review: figure remains readable with no overlap or clipping. | Plot re-review | Resolved | Resolved | Accepted. No new plot findings were identified in the focused re-review scope. |

No original Category A or B finding remains unresolved.

## Plot Red-Flag Handling

The original plot-validator findings were automatic Category A issues. I do
not downgrade them. I mark them resolved only because there is independent
evidence from the fixer log, commit `7b12295`, focused critical re-review,
focused plot re-review, and the current checks:

- `pixi run lint-plots`: PASS, `No plotting violations found in 41 file(s).`
- `pixi run p4b-check`: PASS.
- The fixed source uses human-facing scan labels and the approved colorbar
  helper.

## Regression Checklist

| Check | Status | Arbiter assessment |
|---|---|---|
| Validation test failures without 3 documented remediation attempts? | No unhandled active-package failure | D19/thrust validation failures are formally downscoped and legacy-audit-only. The Table 21 peak pull is a blocker for human gate, not a passed validation. |
| Any single systematic > 80% of total uncertainty? | Not applicable | v5 quotes no final systematic budget; candidate covariance is diagnostic only. |
| GoF toy distribution inconsistent with observed chi2? | Not applicable | No toy GoF distribution is claimed. The toy fit is explicitly not validation. |
| Flat-prior gate excluding > 50% of bins? | Not applicable | No such gate is used in v5. |
| Tautological comparison presented as independent validation? | No | Table 21 has `table21_used_for_calibration=false` and is described as validation-only, not as a correction or calibration. |
| Visually identical distributions that should be independent? | No evidence | Reviews inspected rendered figures and found no such issue. |
| Result with > 30% relative deviation from a well-measured reference? | No final result quoted | Candidate rows are not final measurements. The large Table 21 pulls are correctly retained as diagnostic blockers, not interpreted as agreement. |
| All binding commitments [D1]-[DN] fulfilled or formally downscoped? | Satisfied for status scope | D1, D7, D8, D10, D14, D18, D19, and D21 guards remain active. D19 is formally `unsupported_downscope_required`; final lineshape fitting remains blocked by D8/D14 inputs. |
| Fit chi2 identically zero / ndf zero / trivial? | Present and correctly handled | `fit_triviality_alarm=true`, `ndf=0`, and `validation_use=not_validation_underconstrained` are explicit. This is the reason the package is status-only and human-gate blocked. |

The regression checklist does not require escalation for this diagnostic PASS.
It does require preserving the current human-gate block.

## Motivated-Reasoning And Dismissal Checks

The executor/note narrative does not promote the scale-plausible
generated-before aggregate into a result. It explicitly records the 18.6-sigma
peak Table 21 pull, incomplete covariance, unresolved denominator semantics,
missing off-peak acceptance, and toy-fit triviality. I found no calibration
derived from Table 21 agreement and no count-derived luminosity.

No reviewer finding is dismissed as out of scope. The original Category A plot
findings were fixed and re-reviewed. The remaining physics blockers are not
dismissed; they are the reason the package cannot proceed to human gate.

## Verdict

**PASS** for Phase 4b v5 as a **diagnostic/status-only package**.

Human gate remains **blocked**. The compiled PDF exists and can document the
diagnostic status, but it is not suitable as a human-gate approval package.
Phase 4c is **not authorized**.
