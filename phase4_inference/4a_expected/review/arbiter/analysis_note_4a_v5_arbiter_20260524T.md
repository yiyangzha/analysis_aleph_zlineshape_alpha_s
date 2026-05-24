# Phase 4a v5 Arbiter

Date: 2026-05-24 UTC

Role: arbiter

Artifacts adjudicated:

- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v5.pdf`
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v5.md`
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v5.tex`
- `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED_SCOPE_REOPEN_20260524T.md`
- `phase4_inference/4a_expected/outputs/results/phase4a_scope_reopen_status_20260524T.json`

Execution and review commits considered:

- `2803b86 feat(phase4a): add scope reopen status package`
- `49376fb docs(phase4a): add scope-reopen note v5`
- `1f7f2e0 docs(phase4a): typeset v5 analysis note`
- `67d0369 review(phase4a): add v5 panel findings`
- `af91517 fix(phase4a): align v5 provenance labels`
- `6502e9d review(phase4a): pass v5 provenance rereview`

## Process Limitations

The local orchestration spec requires all subagents to be spawned with
`model: "opus"`, but this spawn API exposes no opus/model override. I recorded
that limitation and proceeded with the inherited model, as instructed.

The requested Read tool is not exposed in this interface. I used Pixi-managed
Python full-file reads as the safe fallback for required context, artifacts,
reviews, and logs. I did not modify executor artifacts or code.

PDF text extraction tools are not available in the Pixi environment, so I
verified the compiled PDF requirement through artifact existence, PDF header,
file size, TeX source, LaTeX log checks, post-fix reviewer evidence, and a
raw/inflated PDF stream scan for the stale provenance labels.

## Reviews Read

- `phase4_inference/4a_expected/review/physics/analysis_note_4a_v5_physics_review_20260524T.md`
- `phase4_inference/4a_expected/review/critical/analysis_note_4a_v5_critical_review_20260524T.md`
- `phase4_inference/4a_expected/review/constructive/analysis_note_4a_v5_constructive_review_20260524T.md`
- `phase4_inference/4a_expected/review/validation/analysis_note_4a_v5_plot_validation_20260524T.md`
- `phase4_inference/4a_expected/review/validation/analysis_note_4a_v5_bibtex_validation_20260524T.md`
- `phase4_inference/4a_expected/review/physics/analysis_note_4a_v5_physics_rereview_20260524T.md`
- `phase4_inference/4a_expected/review/critical/analysis_note_4a_v5_fresh_rereview_20260524T.md`

I also read the required phase context, review methodology, phase definitions,
extraction and unfolding conventions, Phase 1 scope-reopen strategy, Phase 3
scope-reopen critical review, Phase 4b v6 arbiter verdict, `COMMITMENTS.md`,
`prompt.md`, `experiment_log.md`, and `phase4_inference/CLAUDE.md`.

## Structured Adjudication Table

| # | Finding | Source | Their Cat | Final Cat | Rationale |
|---|---|---:|---:|---:|---|
| 1 | v5 note/PDF provenance ledgers used stale labels such as `archived data`, `MC`, `published input`, `published ref`, and `theory input` instead of the exact Phase 1 labels. | Physics initial review | A | Resolved | The finding was valid because D16 made exact labels binding. Fix commit `af91517` updated the note and rebuilt TeX/PDF. Post-fix physics and fresh critical re-reviews passed. My independent scan found no stale provenance-label table cells, and the markdown and normalized TeX both contain the exact allowed labels with counts `measured_from_archived_data` 13, `measured_from_MC` 3, `published_external_input` 17, and `theory_input` 2. |
| 2 | Scope package is acceptable only as a Phase 4a v5 status/readiness extension, not as final-result or human-gate authorization. | Critical, constructive, physics re-review, fresh critical re-review | PASS boundary | Accepted | The note and JSON keep the scope closed. The JSON authorization block has `human_gate_package_ready=false`, `phase4b_human_gate_authorized=false`, `phase4c_authorized=false`, `final_results_authorized=false`, and `full_unblinding_performed=false`. The global guards also keep alpha-s, local leptonic quantities, local `R_l`, local `Gamma_l`, local `N_nu`, D19 revival, replacement event-shape results, and count-derived luminosity disabled. |
| 3 | All six hadronic lineshape blockers remain non-passing. | Critical, constructive, physics review, upstream Phase 3/4b reviews | PASS boundary | Accepted | The status JSON lists the six blocker IDs under `hadronic_lineshape.blockers`; each has `status_for_phase4a_scope_reopen="blocked"`, `passes_human_gate=false`, and `phase4c_authorized=false`. The AN describes these as blockers, not as fit-ready results. |
| 4 | Table 21 is validation-only and must not be used as calibration, luminosity mapping, efficiency derivation, correction, covariance, or fit input. | Physics, critical, constructive, fresh critical re-review | PASS boundary | Accepted | The status JSON has `checks.table21_used_for_calibration=false`, `checks.luminosity_derived_from_counts=false`, `global_guards.uses_table21_for_luminosity_efficiency_correction_or_fit=false`, and `hadronic_lineshape.table21_role="validation_only"`. I found no contradictory authorization. |
| 5 | D19 remains unsupported/downscoped and D22 remains support-only. | Physics, critical, constructive, fresh critical re-review | PASS boundary | Accepted | The JSON has `d19_current_path.status="unsupported_downscope_required"` and `approved_for_phase4a=false`. D22 has `approved_for_phase4a=false`, `event_shape_measurement_approved=false`, and `alpha_s_authorized=false`, with any replacement measurement requiring a future fully specified Phase 1 addendum and review. |
| 6 | No Category A/B plotting issues. | Plot validator | PASS | Accepted | `pixi run lint-plots` passed in my arbiter run. The plot validator reported no RED FLAG findings, no Category A findings, and no Category B findings. |
| 7 | No Category A/B BibTeX or citation-integrity issues; orphaned bibliography entries are Category C only. | BibTeX validator | PASS/C | C | The validator found no missing cited keys, no citeproc failure, no duplicate keys, and no unsafe title math. Orphaned legitimate entries do not block this scope package. |
| 8 | Constructive cleanup suggestions: v4/v5 wording cleanup, blocker crosswalk, reproduction-table additions, and clearer D19 audit-history segregation. | Constructive review | C | C | These are useful handoff improvements but do not weaken the current status-only physics conclusion or authorization guards. No re-review is required for Category C suggestions. |

## Independent Checks Run

| Check | Result |
|---|---|
| `pixi run p4a-scope-reopen-check` | PASS: Phase 4a scope-reopen status checks passed. |
| `pixi run p4a-check` | PASS: Phase 4a forbidden-result consistency check passed. |
| `pixi run lint-plots` | PASS: no plotting violations in 48 files. |
| `pixi run git diff --check` | PASS before writing this arbiter output. |
| Full-file context/artifact read audit | PASS: all required context and adjudication artifacts existed and were read via Pixi-managed Python. |
| Provenance-label scan | PASS: no stale provenance-label table cells in markdown; allowed-label counts match in markdown and normalized TeX. |
| Forbidden-result scan | PASS: no assignment-style quotes for final local `M_Z`, `Gamma_Z`, `sigma0_had`, or alpha-s in the v5 note, scope artifact, or status JSON. |
| Authorization JSON scan | PASS: human gate, Phase 4c, final results, and full unblinding remain false in `authorization`. |
| PDF smoke check | PASS: `ANALYSIS_NOTE_4a_v5.pdf` exists, is 724375 bytes, and begins with `%PDF-1.5`. |
| TeX log grep | PASS: no undefined references, citation warnings, literal `??`, fatal errors, emergency stops, undefined control sequences, or overfull hboxes found. |
| Raw/inflated PDF stream stale-label scan | PASS: no stale plaintext provenance labels found in raw or inflated PDF streams. |

## Compiled PDF Requirement

The compiled PDF requirement holds after the fix. The reviewed PDF exists at
`phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v5.pdf`, begins with
`%PDF-1.5`, has the post-fix size of 724375 bytes, and the TeX log is clean for
the checked fatal/error/reference/citation/overfull patterns. The post-fix
physics and fresh critical re-reviews both included the PDF package in their
focused checks.

## Mandatory Regression Checklist

| Required check | Arbiter assessment |
|---|---|
| Any validation test failures without 3 documented remediation attempts? | No approval-path validation failure is accepted. Known D19 and hadronic issues remain blocker/status evidence only. |
| Any single systematic > 80% of total uncertainty? | No active final systematic budget is quoted in this status-only v5 package. |
| Any GoF toy distribution inconsistent with observed chi2? | No final observed fit or GoF toy validation is claimed. Prior poor-fit diagnostics remain blockers/downscope evidence. |
| Any flat-prior gate excluding > 50% of bins? | Not present in this status package. |
| Any tautological comparison presented as independent validation? | No. Table 21 is validation-only, luminosity is not derived from counts, and published-input rows are labelled external/reference context rather than local measurements. |
| Any visually identical distributions that should be independent? | No new evidence of this in the v5 scope-reopen package. |
| Any result with > 30% relative deviation from a well-measured reference? | No final local result is quoted. Large diagnostic discrepancies are retained as blocker evidence. |
| All binding commitments D1-D22 from the strategy fulfilled or formally downscoped? | Satisfied for this scope-only package. D16 exact provenance labels are now enforced; D8 hadronic final fit remains blocked; D19 remains unsupported/downscoped; D21 anti-tautology remains active; D22 remains support-only. |
| Is the fit chi2 identically zero or within numerical precision? | No final fit is quoted or authorized. |

No regression trigger is raised by this arbiter review.

## Downstream Authorization

This PASS authorizes only the Phase 4a v5 scope-reopen status/preparation
package and tightly scoped Phase 4b planning/readiness scoping under the same
closed guards.

This PASS does not authorize Phase 4b execution or a Phase 4b human-gate
package. It does not authorize Phase 4c, full unblinding, final local
hadronic lineshape parameters, local leptonic results, local `R_l`, local
`Gamma_l`, local `N_nu`, alpha-s, D19 revival, any replacement event-shape
measurement, or any final/full-data result.

## Verdict

**PASS** for the Phase 4a v5 scope-reopen status/preparation package only.

Unresolved Category A findings: **0**.

Unresolved Category B findings: **0**.
