# Phase 1 Scope-Reopen Critical Re-Review

Date: 2026-05-24 UTC

Role: focused Phase 1 critical re-reviewer for prior A/B findings in
`phase1_strategy/review/critical/phase1_scope_reopen_critical_review_20260524T.md`
after fix commit `4ff0d0a`.

Process limitation: repository instructions require analysis subagents to run
with `model: "opus"`, but this tool exposes no opus/model override. This
focused re-review uses the inherited model available in the interface and logs
that limitation in
`phase1_strategy/logs/critical_reviewer_scope_reopen_rereview_20260524T.md`.

## Verdict

Focused re-review verdict: **PASS**.

The prior Category A and B findings checked in this focused re-review are
resolved at Phase 1 strategy depth. This PASS is limited to the fix for A1,
A2, A3, and B1 from the prior critical review, plus the prior C1 source-target
suggestion. It does not approve downstream implementation, the Phase 4b human
gate, Phase 4c, full unblinding, or any final physics result.

Human gate remains **blocked**. Phase 4c remains **not authorized**.

## Evidence Table

| Prior finding | Focused status | Evidence |
| --- | --- | --- |
| A1. Replacement thrust/event-shape scope undefined or unsafe | **Resolved** | The addendum now states that it "does not approve or fully define any replacement thrust, moment, restricted, calibrated, or different event-shape measurement" and that any actual replacement event-shape measurement needs a new fully specified Phase 1 addendum and review before Phase 3 promotion or Phase 4 use (`STRATEGY_SCOPE_REOPEN_20260524T.md:85-92`). It also requires all candidates under this addendum to carry `measurement_definition_status = requires_new_phase1_addendum` and `approved_for_phase4a = false` (`STRATEGY_SCOPE_REOPEN_20260524T.md:176-191`). |
| A2. Six hadronic lineshape blockers lack concrete acceptance tests | **Resolved** | The hadronic blocker table now requires markdown and JSON evidence with `blocker_id`, `status`, `artifact`, `source_keys`, `validation_procedure`, `quantitative_result`, and `failure_consequence` (`STRATEGY_SCOPE_REOPEN_20260524T.md:211-214`). All six blockers have named artifacts, passing statuses, source requirements, quantitative thresholds, validation procedures, and failure consequences (`STRATEGY_SCOPE_REOPEN_20260524T.md:216-223`). The covariance row requires PSD tolerance, condition number < 1e10, machine-readable component and total matrices, and full-covariance chi2; the ISR row requires an ISR-convoluted or ZFITTER-equivalent model and published-input reproduction before final local fit values can be quoted (`STRATEGY_SCOPE_REOPEN_20260524T.md:222-223`). |
| A3. Extraction and unfolding convention enumeration too collapsed | **Resolved** | The extraction table is now row-by-row with active branch, status, acceptance test, and downstream artifact for standard configuration, systematic sources, validation checks, and pitfalls relevant to the corrected scope (`STRATEGY_SCOPE_REOPEN_20260524T.md:257-284`). The unfolding table separately lists particle-level definition, correction procedure, covariance, alternative method cross-check, literature requirement, closure/stress/model/covariance/data-MC gates, normalization, flat systematics, double-counting, response matching, observable redefinition, and hadronic applicability (`STRATEGY_SCOPE_REOPEN_20260524T.md:286-305`). This is sufficient for Phase 1 corrected-scope completeness against `conventions/extraction.md` and `conventions/unfolding.md`. |
| B1. D-label traceability ambiguous | **Resolved** | The addendum now includes a superseded decision map covering D1 through D22 with current status and scope-reopen interpretation (`STRATEGY_SCOPE_REOPEN_20260524T.md:116-145`). `COMMITMENTS.md` carries matching D22 support-only language and states that no replacement event-shape measurement is approved until a fully specified Phase 1 addendum/review defines it (`COMMITMENTS.md:15-18`, `COMMITMENTS.md:49`). |
| C1. Event-shape replacement source targets should be exact | **Addressed** | The support artifact schema now requires exact source targets: `aleph_2004_event_shapes`, `opal_2005_event_shape_distributions_moments`, and `opal_2011_resummed_nnlo_event_shapes`, plus any newly recovered corpus source (`STRATEGY_SCOPE_REOPEN_20260524T.md:199-200`). |

## Focused Checks

Replacement event-shape scope is safely restricted. The addendum makes the
reopened path a Phase 3 support question only, blocks direct current-D19 revival,
and prohibits Phase 4 use until a future fully specified Phase 1 addendum and
review exist. This satisfies the A1 required fix without approving an undefined
replacement measurement.

Hadronic lineshape blocker criteria are now concrete enough for downstream
execution and review. The six blockers have pass/fail statuses, source
requirements, artifacts, validation tests, and explicit failure consequences.
The prior missing PSD, condition-number, full-covariance, and ISR/ZFITTER-
equivalent gates are now present.

Convention enumeration is adequate for the corrected scope. The extraction and
unfolding tables do not merely cite the conventions; they identify active branch,
status, acceptance test, and downstream artifact. Future event-shape measurement
rows are correctly marked as requiring a new Phase 1 addendum rather than being
silently approved here.

D-label traceability is resolved for this focused re-review. The addendum's
D1-D22 supersession map matches the stricter support-only D22 interpretation in
`COMMITMENTS.md`, and stale baseline thrust language is explicitly superseded
rather than revived.

## Mechanical Verification

Ran a pixi-managed text audit checking:

- support-only event-shape language and `approved_for_phase4a = false`;
- all six hadronic blocker IDs and passing statuses;
- covariance and ISR fit gate phrases;
- D1-D22 presence in both the supersession map and `COMMITMENTS.md`;
- support-only D22 commitment language.

Result: **passed**.

Also ran `git diff --check`.

Result: **passed**.

## New Focused-Scope Findings

No new A/B findings within the requested focused re-review scope.

## Final Statement

**PASS** for the prior A/B focused re-review after fix commit `4ff0d0a`.

Human gate remains **blocked**. Phase 4c remains **not authorized**. Final
hadronic lineshape values, final event-shape measurements, event-shape alpha-s,
full unblinding, and any final physics result remain unauthorized until the
required downstream phase execution, review, and human-gate protocol are
completed.
