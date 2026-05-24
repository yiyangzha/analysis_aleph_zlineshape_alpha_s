# Phase 4a v4 Plot Re-validation Fix, Iteration 2

## Scope

This note addresses the three Category A findings from
`phase4_inference/4a_expected/review/validation/analysis_note_4a_v4_plot_rereview_20260524T.md`.
Only the Phase 4a expected plotting script and regenerated figure files are
in scope.

## Resolution

| Finding | Resolution |
|---|---|
| A1 `thrust_detector_cascade_diagnostic` raw partition labels | Mapped visible legend labels to `Peak` and `1994 near-peak`. |
| A2 `thrust_response_semantics` raw branch labels | Replaced visible legend entries with `Nominal truth response` and `Matched alternate truth response`. |
| A3 `thrust_covariance_source_trace` threshold/legend overlap | Added an opaque legend frame so the dashed 80% audit-threshold line does not cross readable legend text. |

## Verification

- `pixi run p4a-plots`: PASS.
- `pixi run lint-plots`: PASS, no plotting violations in 38 files.
- `pixi run p4a-check`: PASS.
- Visual inspection of the three regenerated PNGs: PASS.
- `git diff --check`: PASS.
