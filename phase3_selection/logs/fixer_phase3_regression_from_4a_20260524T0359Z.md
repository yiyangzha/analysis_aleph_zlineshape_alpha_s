# Fixer Session Log: Phase 3 Regression From Phase 4a Audit

Date: 2026-05-24 UTC  
Role: Phase 3 regression fixer  
Regression ticket: `phase3_selection/review/regression/REGRESSION_TICKET_PHASE3_FROM_PHASE4A_AUDIT.md`

## Process Notes

- Used `/sandbox/work/jfc/src/agents/fixer.md` as the role definition and
  prompt template basis.
- Process limitation: repository instructions require subagents to use
  `model: "opus"`, but this execution tool exposes no model override. I
  proceeded with the inherited model and record the limitation here.
- Scope was Phase 3 only. I did not run Phase 4a, Phase 4b, or Phase 4c tasks.
- The implementation is non-destructive: it adds Phase 3 regression scripts,
  outputs, figures, and a superseding regression artifact without overwriting
  `SELECTION.md` or `SELECTION_CORRECTED_SCOPE.md`.

## Findings Addressed

### RESOLVED - selected detector-level thrust modelling audit

Added `phase3_selection/src/phase3_regression_from_4a.py` to audit
detector-level thrust in the Phase 4 tau bins by branch, selection definition,
data partition, file/year/scan group, and selected support variables.

Machine-readable outputs written:

- `phase3_regression_branch_semantics_from_4a.json`
- `phase3_regression_selection_flags_from_4a.json`
- `phase3_regression_composition_from_4a.json`
- `phase3_regression_detector_tau_ratios_from_4a.json`
- `phase3_regression_event_shape_diagnostics_from_4a.json`
- `phase3_regression_d19_status_from_4a.json`

Result: D19 status is `unsupported_downscope_required`. The nominal stored
`passesAll` plus `t/Thrust` comparison fails the predeclared detector-level
gate in the peak partition with chi2/ndf = 23.23012479024515 and p =
4.1419635703757814e-40, and in the 1994 near-peak partition with chi2/ndf =
22.45166577685869 and p = 1.2225575164546584e-38.

### RESOLVED - component-flag and composition audit

The regression output quantifies stored `passesAll`, component intersections
excluding and including `passesNeuNch`, and existing explicit loose/tight
diagnostic selections. It also serializes year, file, local-energy,
scan-group, and partition composition for detector-level tau ratios.

Result: stored `passesAll` and the component intersection excluding
`passesNeuNch` give the same nominal thrust gate; adding `passesNeuNch` or
using explicit loose/tight diagnostic selections does not produce a documented
nominal support path.

### RESOLVED - figures and artifact

Added `phase3_selection/src/plot_phase3_regression_from_4a.py` and
`phase3_selection/src/write_selection_phase3_regression_from_4a.py`.

New figures:

- `phase3_regression_nominal_tau_ratio.{pdf,png}`
- `phase3_regression_selection_tail_ratios.{pdf,png}`
- `phase3_regression_branch_tail_ratios.{pdf,png}`
- `phase3_regression_composition_tail_ratios.{pdf,png}`
- `phase3_regression_variable_quality.{pdf,png}`

New written artifact:

- `phase3_selection/outputs/SELECTION_PHASE3_REGRESSION_FROM_4A.md`

### RESOLVED - no-tuning and downstream guard

Added `phase3_selection/src/check_phase3_regression_from_4a.py` and pixi tasks
for the Phase 3 regression chain. The checker verifies required JSON outputs,
frozen Phase 4 tau bins, no-tuning metadata, figure presence, and the
non-destructive artifact statement.

The `all` task now inserts the Phase 3 regression outputs and a downstream
gate before Phase 4 tasks. With the current `unsupported_downscope_required`
status, downstream Phase 4 reruns are intentionally blocked pending separate
scope-change note writing, typesetting, and review.

## Verification

- `pixi run p3-regression` passed.
- `pixi run p3-regression-check-from-4a` passed.
- `pixi run lint-plots` passed with no plotting violations in 27 files.
- `pixi run py -m py_compile phase3_selection/src/phase3_regression_from_4a.py phase3_selection/src/plot_phase3_regression_from_4a.py phase3_selection/src/write_selection_phase3_regression_from_4a.py phase3_selection/src/check_phase3_regression_from_4a.py` passed.
- `git diff --check` passed before log creation and will be rerun before commit.

## Stop Point

Stopped after Phase 3 outputs and checks as requested. Phase 4b human gate and
Phase 4c remain blocked.
