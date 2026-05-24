# Phase 4a v4 Arbiter Adjudication

Artifact set:
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v4.pdf`
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v4.md`
- `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED.md`

Date: 2026-05-24 UTC

## Verdict

**PASS for Phase 4a v4 preparation only.**

No Category A or Category B findings remain unresolved after the critical and plot re-review cycles. This PASS is narrowly scoped to the Phase 4a expected-results/preparation note and the hadronic selected-yield/source-preparation contract. The orchestrator may proceed to **Phase 4b planning only**.

This verdict does **not** authorize Phase 4b execution, Phase 4c, the human gate, unblinding, final local `M_Z`, `Gamma_Z`, `sigma0_had`, lepton-channel, `R_l`, `N_nu`, or `alpha_s` results. D19 thrust remains unsupported/downscoped and is not revived by this PASS.

## Structured Adjudication Table

| # | Finding | Source | Their Cat | Final Cat | Rationale |
|---|---|---|---|---|---|
| 1 | No final-result boundary; hadronic-only continuation; local lepton/`R_l`/`N_nu`; D19 revival guards | Physics review | PASS | PASS | Accepted. The reviewed note and JSON guards keep `M_Z`, `Gamma_Z`, `sigma0_had`, lepton-channel quantities, `R_l`, `N_nu`, and alpha-s unquoted or blocked. |
| 2 | Raw/selected data-MC diagnostic plots show large disagreements and should remain clearly diagnostic | Physics review | C | C | Accepted as a non-blocking hardening item. The note quarantines these figures as diagnostic/blocker evidence, not validation inputs. |
| 3 | Hadronic applicability/archive-fraction plots must not be shown later without anti-circularity language | Physics review | C | C | Accepted as a future-scope caution. It does not block Phase 4a because the v4 note explicitly labels these comparisons as diagnostic/reference-only. |
| 4 | Change log bullet lists render as inline hyphenated prose | Constructive review | C | C | Accepted. This affects scanability only; the body text restates the same scope guards clearly. |
| 5 | External-source request rows would be stronger with explicit accepted-when criteria | Constructive review | C | C | Accepted. This is useful Phase 4b planning hardening, not a Phase 4a blocker. |
| 6 | Reproduction table uses raw script invocations where named Pixi tasks exist | Constructive review | C | C | Accepted. This is a usability issue only and does not affect the physics or traceability gate. |
| 7 | Hadronic readiness table was not a faithful rendering of `hadronic_lineshape_status.json` | Critical original review | B | Resolved | Accepted as a real Category B finding. Fix commit `dc6b503` aligned the markdown, TeX, and PDF readiness table with the eight JSON requirement rows; the critical re-review verified resolution. |
| 8 | Efficiency-options table cited nonexistent `hadronic_lineshape_status.json.phase3_efficiency_options` | Critical original review | B | Resolved | Accepted as a real Category B finding. Fix commit `dc6b503` replaced the nonexistent source path with `phase3_selection/outputs/hadronic_efficiency_inputs_corrected_scope.json` and row-level `mc_efficiency` blocks; the critical re-review verified no stale path remains. |
| 9 | `thrust_response_matrix` experiment label had poor contrast over colormap | Plot validation original | A, RED FLAG | Resolved | Red-flag plot findings cannot be downgraded. The first fix moved the label into the top band; plot re-review verified this prior A issue was resolved. |
| 10 | `thrust_detector_cascade_diagnostic` used raw partition labels `peak` and `1994_near_peak` | Plot re-review | A, RED FLAG | Resolved | Red-flag plot finding accepted. Fix commit `223466d` mapped visible labels to `Peak` and `1994 near-peak`; plot re-review iteration 2 verified resolution. |
| 11 | `thrust_response_semantics` used raw branch/code labels including `tgenBefore` | Plot re-review | A, RED FLAG | Resolved | Red-flag plot finding accepted. Fix commit `223466d` replaced visible labels with reader-facing labels; plot re-review iteration 2 verified resolution. |
| 12 | `thrust_covariance_source_trace` threshold line crossed legend text | Plot re-review | A, RED FLAG | Resolved | Red-flag plot finding accepted. Fix commit `223466d` made the legend readable with an opaque frame; plot re-review iteration 2 verified resolution. |
| 13 | BibTeX integrity, citation keys, compile log, and external metadata validation | BibTeX validation | PASS | PASS | Accepted for citation integrity only. No missing cited keys, duplicate keys, citeproc-breaking math titles, or compile-log citation/reference problems remain. |
| 14 | Five valid orphan bibliography entries; `RivetMCLeadJetUEInfo` is release-branch URL rather than commit-pinned | BibTeX validation | C/warning | C | Accepted as non-blocking. The entries are valid and orphaned only because Phase 4a does not quote local `R_l`/alpha-s results; commit pinning is final-note hardening. |

## Category A/B Status

Unresolved Category A findings: **0**.

Unresolved Category B findings: **0**.

No reviewer finding was dismissed as out of scope. The original A and B findings were accepted, fixed, and verified by fresh re-review records.

## Mandatory Regression Checklist

| Check | Arbiter assessment | Evidence and rationale |
|---|---|---|
| Validation test failures without 3 documented remediation attempts | No unresolved trigger | Phase 4a split closure passes (`chi2 = 7.183`, `ndf = 9`, `p = 0.618`). The 10% detector-level D19 diagnostic failure triggered Phase 3 regression and is now downscoped as `unsupported_downscope_required`, blocking D19 Phase 4b/4c and thrust alpha-s rather than being accepted as a result. |
| Any single systematic >80% of total uncertainty | No active-result trigger | The included reduced-trace fractions are 76.3% for correction-method migration and 23.7% for MC statistical correction, so no included source exceeds 80% of the reduced total. Bin-local diagonal dominance above 80% is serialized as `review_required`, but it belongs to audit-only/downscoped thrust material and no final thrust or alpha-s result is quoted. |
| GoF toy distribution inconsistent with observed chi2 | Not applicable | No final hadronic lineshape fit, observed GoF toy ensemble, or final fitted parameter is presented. Closure/stress chi2 diagnostics are MC-only preparation checks and are not identically zero. |
| Flat-prior gate excluding >50% bins | No trigger | I found no flat-prior gate or wholesale bin exclusion in the reviewed Phase 4a artifacts. |
| Tautological comparison presented as independent validation | No trigger | Published `R_l` rows are labelled external/reference-only under D21, not local validation. Same-MC or semantic checks are described as diagnostics/audit history; split closure uses statistically independent MC halves. |
| Visually identical distributions that should be independent | No trigger | Plot validators inspected the current 35-figure inventory and the final plot re-review passed with no remaining visual red flags. |
| Result >30% relative deviation from well-measured reference | No active-result trigger | The v4 note does not quote final local `M_Z`, `Gamma_Z`, `sigma0_had`, lepton-channel, `R_l`, `N_nu`, or alpha-s results. Published reference quantities are context-only. |
| All binding `[D]` commitments from strategy fulfilled or formally downscoped | Satisfied for Phase 4a scope | `commitment_status_phase4a.json` covers D1-D21. Unavailable branches are explicitly blocked or downscoped, not silently replaced: D2/D7/D8/D14 remain blocked, D3/D10/D13/D15/D17/D19/D20 are downscoped, and the rest are resolved/not applicable with evidence paths. |
| Fit chi2 identically zero / algebraically circular fit alarm | No trigger | No final fit is quoted (`fit_quoted: false`; `M_Z`, `Gamma_Z`, and `sigma0_had` are null). The MC-only split-closure chi2 is nonzero (`7.183/9`). |

## Checks Run by Arbiter

| Check | Result |
|---|---|
| `pixi run p4a-check` | PASS: Phase 4a forbidden-result consistency check passed. |
| `pixi run lint-plots` | PASS: no plotting violations found in 38 files. |
| `git diff --check` | PASS. |
| PDF metadata smoke check | PASS: `pdfinfo` reports 41 pages, 723711 bytes, PDF 1.5. |
| PDF text smoke check | PASS: `pdftotext` extraction produced 79904 characters; no stale `phase3_efficiency_options`; readiness row includes `archived selected hadronic yields` and `active`. |
| LaTeX log smoke check | PASS: no undefined references, undefined citations, LaTeX warnings, overfull hboxes, or undefined-control-sequence diagnostics in checked patterns; log reports `Output written on ANALYSIS_NOTE_4a_v4.xdv (41 pages, 811952 bytes)`. |

## Final Decision

**PASS.** Phase 4a v4 review gate is passed for the scoped preparation artifact. The orchestrator may proceed to **Phase 4b planning only**, preserving all current blockers on final results, human-gate presentation, unblinding, Phase 4c, and D19 thrust continuation.
