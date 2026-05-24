# Critical Reviewer Session Log: Phase 3 Regression From Phase 4a Audit

Date: 2026-05-24 UTC  
Role: critical reviewer  
Review output: `phase3_selection/review/critical/phase3_critical_regression_from_4a_20260524T.md`

## Scope

Reviewed:

- `phase3_selection/outputs/SELECTION_PHASE3_REGRESSION_FROM_4A.md`
- `phase3_selection/outputs/phase3_regression_*_from_4a.json`
- `phase3_selection/src/phase3_regression_from_4a.py`
- `phase3_selection/src/plot_phase3_regression_from_4a.py`
- `phase3_selection/src/write_selection_phase3_regression_from_4a.py`
- `phase3_selection/src/check_phase3_regression_from_4a.py`
- `pixi.toml`
- `phase3_selection/review/regression/REGRESSION_TICKET_PHASE3_FROM_PHASE4A_AUDIT.md`
- `phase3_selection/CLAUDE.md`
- `/sandbox/work/jfc/src/methodology/06-review.md`
- `/sandbox/work/jfc/src/methodology/03-phases.md`
- `/sandbox/work/jfc/src/methodology/appendix-plotting.md`
- `experiment_log.md`
- `regression_log.md`

Process limitation: repository instructions require subagents to use `model: "opus"`, but this tool invocation exposes no model override. I proceeded with the inherited model and recorded the limitation in the review.

## Checks

`rg` was unavailable in this environment, so file discovery/search used `find` and `grep`.

Core D19 evidence checked:

- `phase3_regression_d19_status_from_4a.json` gives `d19_status = unsupported_downscope_required`.
- Nominal peak status: chi2/ndf = 23.23012479024515, p = 4.1419635703757814e-40, max abs pull = 8.677930983137099, status `fail_chi2_alarm`.
- `1994_near_peak` status: chi2/ndf = 22.45166577685869, p = 1.2225575164546584e-38, max abs pull = 8.09201014318464, status `fail_chi2_alarm`.
- The artifact quotes the same rounded values and marks D19 as `unsupported_downscope_required`.

Alternative-support checks:

- Branch table: `Thrust`, `ThrustCorr`, `ThrustCorrInverse`, `ThrustWithMissP`, `Thrust_charged`, and `Thrust_neutral` all fail the peak detector-level gate; `nChargedHadrons_GT0p4Thrust` is insufficiently populated.
- Selection table: stored `passesAll`, component intersection excluding `passesNeuNch`, component intersection including `passesNeuNch`, explicit loose, and explicit tight all fail.
- Review-side scan of the detector tau JSON counted 245 branch/selection/partition records and found zero passing the gate-like condition chi2/ndf <= 3, p >= 0.05, max abs pull <= 5.
- Composition rows show all seven partitions fail.

No-tuning checks:

- Artifact states 10 percent Phase 4b data are origin diagnostics only.
- D19 status JSON repeats the no-tuning guard.
- Detector tau JSON sets `used_for_tuning = false`.
- Detector tau JSON embeds Phase 4b origin context with `used_for_nominal_phase4a_model = false`.
- Code selects D19 status from nominal Phase 3 detector gates and support-input quality, not from a revised Phase 4b p-value.

Downstream stop checks:

- D19 status JSON sets `phase4_status = blocked_pending_separate_downstream_scope_and_review`.
- Artifact says Phase 4a/4b must not be rerun as a narrow technical fix and Phase 4b human-gate plus Phase 4c remain blocked.
- `pixi.toml` inserts `check_phase3_regression_from_4a.py --downstream-gate` before Phase 4 tasks in `all`.
- Direct downstream-gate run failed intentionally with the correct stop message.

Stale artifact scan:

- Existing downstream artifacts still contain old D19 carry-forward/resolved wording, including `COMMITMENTS.md`, Phase 4a expected outputs, and Phase 4b v2 note text.
- This is recorded as a downstream condition, not a Phase 3 blocker, because the reviewed Phase 3 regression package explicitly blocks their use until a separate scope-change note/review path supersedes them.

## Commands

- `pixi run p3-regression-check-from-4a`: passed.
- `pixi run py phase3_selection/src/check_phase3_regression_from_4a.py --downstream-gate`: failed intentionally with `D19 unsupported_downscope_required: downstream Phase 4 rerun is blocked by the Phase 3 gate`.
- `pixi run lint-plots`: passed with no plotting violations in 27 files.

## Figure Inspection

Visually inspected:

- `phase3_regression_nominal_tau_ratio.png`
- `phase3_regression_selection_tail_ratios.png`
- `phase3_regression_branch_tail_ratios.png`
- `phase3_regression_composition_tail_ratios.png`
- `phase3_regression_variable_quality.png`

The figures are nonblank, carry ALEPH Open Data labels, and show the intended detector-level failures. No Category A plotting issue was found.

## Result

No Category A or B findings. Category C/downstream condition: stale downstream D19 carry-forward language must be superseded before any Phase 4b human-gate package or Phase 4c unblinding. Review verdict is PASS for the Phase 3 regression package with downstream stop enforced.
