# Phase 4a v3 Targeted Plot/Layout Re-Review

Date: 2026-05-23

Scope: targeted verification of the two fixes requested after the Phase 4a v3 corrected-scope re-review. This is not a full new review.

Model limitation: the analysis instructions require subagents to use `model: "opus"`, but this tool environment exposes no `opus` model option. I proceeded with the inherited available model and record that limitation here.

## Inputs Checked

- Prior plot re-review: `phase4_inference/4a_expected/review/validation/phase4a_plot_validation_corrected_scope_rereview_v3_20260523T.md`
- Current figure: `phase4_inference/4a_expected/outputs/figures/thrust_systematic_impacts.png`
- Current PDF/log: `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v3.pdf`, `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v3.log`
- Fixer log: `phase4_inference/logs/fixer_phase4a_corrected_scope_20260523T.md`

## Checks Performed

- Visually inspected `thrust_systematic_impacts.png`.
- Inspected `ANALYSIS_NOTE_4a_v3.log` for the reviewer-flagged severe overfull hboxes.
- Ran `pixi run lint-plots`.
- Ran `git diff --check`.

## Findings

### A1. `thrust_systematic_impacts.png` Still Has Label/Data Collision

The legend has been moved away from the `ALEPH Open Simulation` label and no longer collides with that text. However, the orange correction-method peak and descending curve still occupy the same top-left region as the experiment label. In the rendered PNG, the orange peak marker sits immediately beside the large `ALEPH` text and the orange line passes through the visual space used by the experiment label.

Because the requested fix was to verify that the legend/label/data collision is resolved, this remains a Category A layout issue. The figure should move the experiment label, change the y-range/annotation placement, or otherwise create clear separation between the label and the plotted peak.

### B1. Severe Overfull Hboxes Resolved

The TeX log no longer contains the severe reviewer-flagged widths:

- `203.98163 pt`
- `119.26463 pt`
- repeated `47.1127 pt`

The current log contains only two residual overfull hboxes:

- `14.13042 pt` at TeX line 372, involving `LEP1MC1994`
- `7.75351 pt` at TeX line 1078, involving `hadronization/nonperturbative`

These are small table-entry overflows and are far below the previous severe failures. I do not judge them to impair readability in this targeted review.

## Command Results

- `pixi run lint-plots`: PASS, no plotting violations found in 19 files.
- `git diff --check`: PASS, no whitespace errors reported.

## Verdict

ITERATE

Category counts:

- Category A: 1
- Category B: 0
- Category C: 0
