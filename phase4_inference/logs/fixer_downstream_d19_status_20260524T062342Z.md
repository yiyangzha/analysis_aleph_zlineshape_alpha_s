# Downstream D19 Status Fixer

Timestamp: 2026-05-24T06:23:42Z

Role: targeted downstream status fixer using `/sandbox/work/jfc/src/agents/fixer.md`.

Process limitation: the analysis process requires subagents to run with
`model: "opus"`, but this execution interface exposes no model override. This
fixer proceeded with the inherited model and records the limitation here.

## Scope

- Remove stale downstream D19 thrust-support claims after the reviewed Phase 3
  regression.
- Preserve prior Phase 4a/4b outputs as audit history.
- Do not edit or compile `ANALYSIS_NOTE_*.md`, `.tex`, or `.pdf`.
- Do not rerun Phase 4 generation chains, Phase 4c, or full-data tasks.

## Changes

- Marked D19 as `unsupported_downscope_required` in root and Phase 4
  commitment/status surfaces.
- Added explicit Phase 4a/4b supersession language for thrust alpha_s,
  observed thrust results, Phase 4b human-gate approval, and Phase 4c.
- Updated small status/artifact/caption emitters and checkers so targeted
  future reruns do not restore stale D19 carry-forward wording.
- Preserved the reviewed Phase 3 evidence: nominal peak chi2/ndf = 23.2301
  with p = 4.14e-40, and 1994_near_peak chi2/ndf = 22.4517 with p =
  1.22e-38.

## Pending Verification

Verification completed and is recorded in `experiment_log.md`.

Passing checks:

- `pixi run py -m py_compile phase4_inference/src/p4a_expected_status.py phase4_inference/src/write_inference_expected_corrected_scope.py phase4_inference/src/p4b_partial_data.py phase4_inference/src/write_inference_partial_corrected_scope.py phase4_inference/src/check_expected_artifact.py phase4_inference/src/check_partial_artifact.py phase4_inference/src/plot_p4a_expected.py phase4_inference/src/plot_p4b_partial.py`
- `pixi run py -m json.tool` on the changed Phase 4a/4b status and caption JSON files
- `pixi run p3-regression-check-from-4a`
- `pixi run p4a-check`
- `pixi run p4b-check`
- stale-claim grep over the scoped downstream files and emitters
- `git diff --check`

Intentional block:

- `pixi run py phase3_selection/src/check_phase3_regression_from_4a.py --downstream-gate` exited nonzero with the expected message: `D19 unsupported_downscope_required: downstream Phase 4 rerun is blocked by the Phase 3 gate`.
