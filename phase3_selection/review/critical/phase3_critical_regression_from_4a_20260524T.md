# Phase 3 Critical Review: Regression From Phase 4a Audit

Date: 2026-05-24 UTC  
Role: critical reviewer  
Target: `phase3_selection/outputs/SELECTION_PHASE3_REGRESSION_FROM_4A.md` and associated `phase3_regression_*_from_4a.json` outputs

Process limitation: the analysis process requires subagents to use `model: "opus"`, but this tool invocation exposes no model override. This review proceeded with the inherited model and records the limitation here and in the session log.

## Verdict

**PASS for the Phase 3 regression package, with downstream stop enforced.** I find no Category A or B defects in the Phase 3 regression conclusion. The status `unsupported_downscope_required` is supported by the detector-level evidence, the no-tuning guard is explicit and machine-readable, and the downstream stop point is correct.

Phase 4a/4b outputs that still carry the old D19 thrust path must not be used for human-gate approval or Phase 4c. They must be superseded by a separate scope-change note/review package before proceeding.

## Findings

### Category A

None.

### Category B

None.

### Category C / Downstream Condition

**C1. Existing downstream artifacts still contain stale D19 carry-forward wording, but the Phase 3 package correctly blocks their use.**

Evidence: `COMMITMENTS.md:33` still marks D19 as `[x]`, `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED.md:39` still describes the thrust observable as active under D19, and `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED.md:205` still lists D19 as `carry_forward`. Phase 4b v2 also says D19 is carried forward in `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v2.md:840`.

This is not a current Phase 3 blocker because the reviewed regression artifact explicitly says Phase 4a/4b must not be rerun as a narrow technical fix (`SELECTION_PHASE3_REGRESSION_FROM_4A.md:14`) and that Phase 4b human-gate approval plus Phase 4c remain blocked (`SELECTION_PHASE3_REGRESSION_FROM_4A.md:128`). It becomes Category A if a downstream agent proceeds from those stale Phase 4 artifacts instead of rebuilding the note around the D19 downscope.

## Review Questions

**Is `unsupported_downscope_required` supported?** Yes.

The machine-readable D19 status is `unsupported_downscope_required` in `phase3_regression_d19_status_from_4a.json:3`. The nominal peak gate fails with chi2/ndf = 23.23012479024515, p = 4.1419635703757814e-40, max absolute pull = 8.677930983137099, and status `fail_chi2_alarm` (`phase3_regression_d19_status_from_4a.json:80-149`). The response-matched `1994_near_peak` gate also fails with chi2/ndf = 22.45166577685869, p = 1.2225575164546584e-38, max absolute pull = 8.09201014318464, and status `fail_chi2_alarm` (`phase3_regression_d19_status_from_4a.json:5-74`).

The written artifact quotes the same nominal failures: peak chi2/ndf = 23.23 and p = 4.14e-40, and `1994_near_peak` chi2/ndf = 22.45 and p = 1.22e-38 (`SELECTION_PHASE3_REGRESSION_FROM_4A.md:9-12`). These are far beyond the Phase 3 alarm thresholds of chi2/ndf > 3, p < 0.05, or any pull > 5.

Alternative branches and selections do not provide a documented support path. The branch audit shows every thrust-like branch either fails the peak detector-level gate or is insufficiently populated (`SELECTION_PHASE3_REGRESSION_FROM_4A.md:45-53`). The selection audit shows stored `passesAll`, component intersections with and without `passesNeuNch`, and loose/tight explicit diagnostics all fail (`SELECTION_PHASE3_REGRESSION_FROM_4A.md:57-65`). My review-side scan of `phase3_regression_detector_tau_ratios_from_4a.json` counted 245 branch/selection/partition records and found zero satisfying chi2/ndf <= 3, p >= 0.05, and max pull <= 5.

The composition audit also supports downscope rather than a restricted rescue: `1994_near_peak`, `all_scan`, `high_scan`, `low_scan`, `near_peak_side`, `off_peak_sideband`, and `peak` all fail with chi2/ndf from 4.959 to 23.57 (`SELECTION_PHASE3_REGRESSION_FROM_4A.md:71-81`). The selected support-input table keeps the same direction: nominal Thrust has chi2/ndf = 6.441, and several support inputs remain poor, including charged multiplicity, particle multiplicity, visible momentum, missing momentum, sphericity, and aplanarity (`SELECTION_PHASE3_REGRESSION_FROM_4A.md:83-105`; poor-input list also serialized in `phase3_regression_d19_status_from_4a.json:156-162`).

**Is no-tuning preserved?** Yes.

The artifact says the 10 percent data are used only to diagnose origin, not to tune selection, branch choice, binning, correction factors, covariance sizes, systematic magnitudes, fit ranges, or method choice (`SELECTION_PHASE3_REGRESSION_FROM_4A.md:16-20`). The D19 status JSON carries the same no-tuning guard (`phase3_regression_d19_status_from_4a.json:4`). The detector tau JSON sets `used_for_tuning` to false (`phase3_regression_detector_tau_ratios_from_4a.json:16136`) and labels the Phase 4b context as diagnostic, with `used_for_nominal_phase4a_model` false (`phase3_regression_detector_tau_ratios_from_4a.json:16114-16120`).

The code path also preserves the guard. The D19 decision function only promotes support if the nominal stored `passesAll` / `Thrust` peak and `1994_near_peak` gates pass and support inputs are not poor; otherwise it selects `unsupported_downscope_required` (`phase3_selection/src/phase3_regression_from_4a.py:548-582`). The checker requires `used_for_tuning=false`, frozen Phase 4 tau bins, D19 no-tuning guard language, and the downstream gate (`phase3_selection/src/check_phase3_regression_from_4a.py:60-78`).

**Are all ticket-required diagnostics present and machine-readable?** Yes.

The regression artifact lists the required machine-readable outputs for branch semantics, selection flags, composition, detector tau ratios, event-shape diagnostics, D19 status, and figure captions (`SELECTION_PHASE3_REGRESSION_FROM_4A.md:118-124`). The checker declares those JSONs required and validates required top-level keys (`phase3_selection/src/check_phase3_regression_from_4a.py:22-29`). I ran `pixi run p3-regression-check-from-4a`; it passed.

Quantitatively, the branch recomputation contains 18 rows: 13 data rows and 5 MC rows, with maximum median absolute delta 1.5364e-05 and maximum absolute delta 7.9938e-04, so branch mechanics are checked without mistaking that for modeling support. Composition diagnostics include 13 file rows, 4 year rows, 4 scan-group rows, 506 exact-energy rows, and 7 partition rows. Five regression figures exist as PDF and PNG, each with a 3-sentence caption; `pixi run lint-plots` reported no plotting violations in 27 files.

**Is the downstream cascade and stop point correct?** Yes.

The D19 status JSON sets `phase4_status` to `blocked_pending_separate_downstream_scope_and_review` (`phase3_regression_d19_status_from_4a.json:155`). The written artifact says Phase 4a and Phase 4b must not be rerun as a narrow technical fix (`SELECTION_PHASE3_REGRESSION_FROM_4A.md:14`) and that Phase 4b human-gate approval plus Phase 4c remain blocked until a scope-change note/review path is completed (`SELECTION_PHASE3_REGRESSION_FROM_4A.md:126-128`). `pixi.toml:92` places `check_phase3_regression_from_4a.py --downstream-gate` before Phase 4 tasks in `all`. I ran that gate directly; it exited nonzero with `D19 unsupported_downscope_required: downstream Phase 4 rerun is blocked by the Phase 3 gate`, which is the correct stop behavior.

## Verification Performed

- Read the critical reviewer role instructions, Phase 3 instructions, review methodology, Phase 3 methodology, plotting rules, regression ticket, target artifact, JSON outputs, code, tasks, and logs.
- Ran `pixi run p3-regression-check-from-4a`: passed.
- Ran `pixi run py phase3_selection/src/check_phase3_regression_from_4a.py --downstream-gate`: failed intentionally with the downstream block message.
- Ran `pixi run lint-plots`: passed with no plotting violations.
- Visually inspected the five new regression PNG figures for blank output, label presence, and obvious overlap. No blocking figure issue was found.

## Bottom Line

The Phase 3 regression package supports `unsupported_downscope_required`. Proceeding now means rebuilding downstream scope/documentation around the D19 downscope, not rerunning Phase 4a/4b as if D19 thrust remains supported.
