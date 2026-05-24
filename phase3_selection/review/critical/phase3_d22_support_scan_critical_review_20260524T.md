# Phase 3 D22 Support-Scan Critical Review

Date: 2026-05-24 UTC

Role: critical reviewer

Reviewed commit: `3737107 feat(phase3): add d22 event-shape support scan`

Verdict: **PASS for the Phase 3 D22 support-only scan only**

This PASS does not authorize Phase 4a, Phase 4b, Phase 4c, a human gate,
full unblinding, any alpha-s result, or any final event-shape result. It only
accepts that the new D22 artifact honestly scanned the predeclared
detector-level branch candidates and kept event-shape measurement approval
blocked.

## Process Limitations

The local orchestration spec requires subagents to be spawned with
`model: "opus"`, but this spawn interface exposes no opus/model override. I
proceeded with the inherited model and recorded the limitation in this review
and in `phase3_selection/logs/critical_reviewer_d22_support_scan_20260524T.md`.

The repository instructions request a dedicated Read tool for full-file reads.
This interface exposes no Read tool, and `rg` is not installed. I used
non-mutating full-file shell fallbacks and Pixi-managed Python probes as the
available safe fallback.

## Scope And Authorization

The controlling Phase 1 scope-reopen addendum says D22 is an active support
question only: no replacement event-shape measurement may feed Phase 4 until a
new fully specified Phase 1 addendum and review exists
(`phase1_strategy/outputs/STRATEGY_SCOPE_REOPEN_20260524T.md:145`,
`:159-180`). It also requires `approved_for_phase4a=false`
(`phase1_strategy/outputs/STRATEGY_SCOPE_REOPEN_20260524T.md:191`) and the
D22 detector gate chi2/ndf <= 3, p >= 0.05, and max pull <= 5
(`phase1_strategy/outputs/STRATEGY_SCOPE_REOPEN_20260524T.md:197`).

The new plan and markdown keep that boundary. The plan says the scan is not a
measurement and does not authorize Phase 4a/4b/4c, alpha-s, human gate, full
unblinding, or final results
(`phase3_selection/outputs/PHASE3_D22_SUPPORT_SCAN_PLAN_20260524T.md:7-10`).
The produced markdown repeats the same support-only statement
(`phase3_selection/outputs/REPLACEMENT_EVENT_SHAPE_SUPPORT_SCAN_20260524T.md:3`)
and states that even a passing branch would require a future fully specified
Phase 1 addendum before Phase 4 use
(`phase3_selection/outputs/REPLACEMENT_EVENT_SHAPE_SUPPORT_SCAN_20260524T.md:46`).

All authorization guards in the D22 payload are false: `approved_for_phase4a`,
`event_shape_measurement_approved`, `final_results_authorized`,
`full_unblinding_authorized`, `human_gate_package_ready`, and
`phase4c_authorized` are false at
`phase3_selection/outputs/replacement_event_shape_support_scan_20260524T.json:1904-1924`.
The candidate rows also keep `approved_for_phase4a=false`; for example the
first candidate is false at
`phase3_selection/outputs/replacement_event_shape_support_scan_20260524T.json:37`,
and grep found the same false value for all seven candidate rows.

## D19 Preservation

The D19 failure numbers are preserved exactly. The D22 scan records nominal
peak `chi2 = 209.07112311220635`, `ndf = 9`,
`chi2_ndf = 23.23012479024515`, `p_value = 4.1419635703757814e-40`, and
`max_abs_pull = 8.677930983137099`
(`phase3_selection/outputs/replacement_event_shape_support_scan_20260524T.json:1882-1890`).
The source D19 artifact has the same nominal values
(`phase3_selection/outputs/phase3_regression_d19_status_from_4a.json:80-135`).

For `1994_near_peak`, the D22 scan records `chi2 = 202.0649919917282`,
`ndf = 9`, `chi2_ndf = 22.45166577685869`,
`p_value = 1.2225575164546584e-38`, and
`max_abs_pull = 8.09201014318464`
(`phase3_selection/outputs/replacement_event_shape_support_scan_20260524T.json:1892-1899`).
The source D19 artifact has the same values
(`phase3_selection/outputs/phase3_regression_d19_status_from_4a.json:5-60`).
`pixi run p3-d22-support-scan-check` also passed and explicitly compares these
fields for equality.

The scan did not alter `phase3_selection/outputs/replacement_event_shape_support.json`.
`git show --name-status 3737107` lists only the new scan outputs/scripts,
`experiment_log.md`, and `pixi.toml`; it does not list
`replacement_event_shape_support.json`. The existing support file still has
`approved_for_phase4a=false`, `d22_status =
"support_only_requires_new_phase1_addendum"`, and
`full_unblinding_authorized=false`
(`phase3_selection/outputs/replacement_event_shape_support.json:1-3`,
`:96-104`).

## Branch Scan And Gate

All seven shared detector-level branches were scanned. The D22 payload lists
`Thrust`, `ThrustCorr`, `ThrustCorrInverse`, `ThrustWithMissP`,
`Thrust_charged`, `Thrust_neutral`, and
`nChargedHadrons_GT0p4Thrust` as `candidate_branches`,
`support_intersection`, and `validation_intersection`
(`phase3_selection/outputs/replacement_event_shape_support_scan_20260524T.json:5-33`).
Those are the same seven detector-level branches present in both the prior
support inventory and branch-validation source
(`phase3_selection/outputs/replacement_event_shape_support.json:4-22`;
`phase3_selection/outputs/thrust_branch_validation_corrected_scope.json:2-20`).

No candidate is falsely presented as a measurement. Every candidate has
`measurement_definition_status = "requires_new_phase1_addendum"`,
`event_shape_measurement_approved=false`, and
`uses_current_d19_path=false` enforced by the checker
(`phase3_selection/src/check_phase3_d22_support_scan.py:92-99`). The markdown
summarizes that no branch passed the detector support gate
(`phase3_selection/outputs/REPLACEMENT_EVENT_SHAPE_SUPPORT_SCAN_20260524T.md:34-46`).

The D22 support gate is implemented as required. The output states the gate as
`chi2_ndf_max = 3.0`, `p_value_min = 0.05`, and `max_abs_pull_max = 5.0` for
`peak` and `1994_near_peak`
(`phase3_selection/outputs/replacement_event_shape_support_scan_20260524T.json:1935-1943`).
The code returns `support_failed_detector_alarm` unless both required
partitions pass status and threshold checks
(`phase3_selection/src/phase3_scope_reopen_event_shape_scan.py:232-239`).

The observed candidate metrics all fail or are insufficient:

| Branch | Peak chi2/ndf | Peak p | Peak max pull | 1994 chi2/ndf | 1994 p | 1994 max pull | Status |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `Thrust` | 23.2301 | 4.14e-40 | 8.678 | 22.4517 | 1.22e-38 | 8.092 | failed |
| `ThrustCorr` | 24.7786 | 4.88e-43 | 9.107 | 23.4673 | 1.48e-40 | 8.368 | failed |
| `ThrustCorrInverse` | 22.6105 | 6.13e-39 | 8.096 | 21.7337 | 2.76e-37 | 7.574 | failed |
| `ThrustWithMissP` | 22.9039 | 1.71e-39 | 7.539 | 22.0995 | 5.64e-38 | 7.158 | failed |
| `Thrust_charged` | 41.0663 | 4.16e-74 | 14.292 | 36.2200 | 7.96e-65 | 13.138 | failed |
| `Thrust_neutral` | 111.6637 | 1.46e-210 | 24.154 | 120.7040 | 4.12e-228 | 25.056 | failed |
| `nChargedHadrons_GT0p4Thrust` | n/a | n/a | n/a | n/a | n/a | n/a | insufficient populated bins |

These values were read directly from
`phase3_selection/outputs/replacement_event_shape_support_scan_20260524T.json`
with a Pixi-managed Python probe. The result is consistent with the markdown
statement that detector-level support passing branches are `none`
(`phase3_selection/outputs/REPLACEMENT_EVENT_SHAPE_SUPPORT_SCAN_20260524T.md:46`).

## Tuning And Provenance

I found no evidence that Phase 4b ten percent residuals were used for branch
choice, binning, selection, covariance, systematic size, fit range, or method.
The scan code reads the branch inventories, D19 status JSON, local ROOT
records, and existing Phase 3 helper functions
(`phase3_selection/src/phase3_scope_reopen_event_shape_scan.py:100-122`,
`:273-302`, `:497-544`). Searches for `4b`, `residual`, and `partial` in the
reviewed D22 code/artifacts found only guard statements and attestations, not
Phase 4b input paths
(`phase3_selection/src/phase3_scope_reopen_event_shape_scan.py:327-328`,
`:514-520`;
`phase3_selection/src/check_phase3_d22_support_scan.py:97-113`).

The new D22 output uses exact provenance labels:
`measured_from_archived_data` and `measured_from_MC` appear at the top level
and on candidate rows
(`phase3_selection/outputs/replacement_event_shape_support_scan_20260524T.json:1905-1919`,
`:271-275`). A grep over the reviewed D22 artifacts and scripts found no
invalid combined provenance label such as `archived_data_and_MC`. The older
required context file
`phase3_selection/outputs/thrust_branch_validation_corrected_scope.json` does
contain historical combined provenance at line 50, but the D22 scan uses that
file only for the branch inventory and does not propagate that invalid label
into new D22 outputs.

## Code And Task Wiring

The scan is non-destructive by construction: it writes versioned D22 scan
outputs and does not write `replacement_event_shape_support.json`
(`phase3_selection/src/phase3_scope_reopen_event_shape_scan.py:39-43`,
`:552-553`). The added Pixi tasks are present:
`p3-d22-support-scan` and `p3-d22-support-scan-check`
(`pixi.toml:82-83`). They are intentionally not wired into `p3` or `all`, as
the plan explains this support scan should not rewrite historical outputs
(`phase3_selection/outputs/PHASE3_D22_SUPPORT_SCAN_PLAN_20260524T.md:85-94`).

The new scripts use `logging` with `RichHandler`
(`phase3_selection/src/phase3_scope_reopen_event_shape_scan.py:26-31`;
`phase3_selection/src/check_phase3_d22_support_scan.py:10-15`). Grep found no
bare `print(` in either new script. The commit is scoped to eight files:
`git show --name-status 3737107` lists only the two new scripts, three new
outputs, the executor log, `experiment_log.md`, and `pixi.toml`, so I found no
broad historical rewrite.

## Commands Run

| Command | Result |
| --- | --- |
| `pixi run p3-d22-support-scan-check` | PASS: D22 support scan checks passed |
| `pixi run lint-plots` | PASS: no plotting violations in 51 files |
| `pixi run py -m py_compile phase3_selection/src/phase3_scope_reopen_event_shape_scan.py phase3_selection/src/check_phase3_d22_support_scan.py` | PASS |
| `git diff --check` | PASS |

`git status --short` was clean before writing this review and session log.

## Findings

Category A findings: **none**.

Category B findings: **none**.

Category C note: the checker manually verifies the active D22 output, and the
output itself has `full_unblinding_authorized=false`, but
`check_phase3_d22_support_scan.py` does not include
`full_unblinding_authorized` in `GUARD_FALSE_KEYS`
(`phase3_selection/src/check_phase3_d22_support_scan.py:30-37`). This is not a
blocking defect for the reviewed artifact because the scan writer sets the
flag false through `GUARD_FLAGS`
(`phase3_selection/src/phase3_scope_reopen_event_shape_scan.py:52-60`) and I
verified the output directly.

## Regression Checklist

| Required check | Assessment |
| --- | --- |
| Any validation test failures without 3 documented remediation attempts? | No approval-path validation failure is accepted. The D22 scan is support-only; all detector failures keep support blocked. |
| Any single systematic > 80% of total uncertainty? | Not applicable. No systematic budget or result is quoted. |
| Any GoF toy distribution inconsistent with observed chi2? | Not applicable. No toy GoF result is introduced. |
| Any flat-prior gate excluding > 50% of bins? | Not applicable. |
| Any tautological comparison presented as independent validation? | No. The scan is a detector-level support diagnostic and explicitly does not approve a measurement. |
| Any visually identical distributions that should be independent? | Not applicable. This commit adds no figures. |
| Any result with > 30% relative deviation from a well-measured reference value? | No final result is quoted. The large data/MC disagreements are blockers, not accepted results. |
| All binding commitments D1-DN fulfilled? | Yes for D22 scope. D19 remains unsupported, D22 remains support-only, and `approved_for_phase4a=false` remains binding (`COMMITMENTS.md:46-49`, `:160-163`). |
| Is the fit chi2 identically zero? | Not applicable. No fit is performed. |

No phase regression ticket is required from this review.

## Final Verdict

**PASS** for the scoped Phase 3 D22 support-only scan at commit `3737107`.

The event-shape measurement remains blocked. No replacement branch is approved,
and no Phase 4a/4b/4c use, human gate, alpha-s result, full unblinding, or
final event-shape result is authorized.
