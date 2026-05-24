# Phase 4a v4 Fix Iteration

## Scope

Targeted fixes for the Phase 4a v4 plot-validation Category A finding and critical-review Category B findings.

## Resolutions

- RESOLVED A1: `thrust_response_matrix` now places the required `ALEPH Open Simulation` label in the reserved top label band by calling the plot helper with `loc=0`. Regenerated `thrust_response_matrix.pdf` and `thrust_response_matrix.png`; visual inspection of the PNG confirms the label is black on white margin rather than over the dark colormap.
- RESOLVED B1: `@tbl:lineshape-readiness` in `ANALYSIS_NOTE_4a_v4.md` now follows `hadronic_lineshape_status.json.requirements`, including the active archived selected-yield row and exact status labels for partial candidates and the ISR model contract. The off-peak detector-modelling evidence now matches the JSON source evidence.
- RESOLVED B2: `@tbl:efficiency-options` now cites `phase3_selection/outputs/hadronic_efficiency_inputs_corrected_scope.json` and the repeated row-level `mc_efficiency` blocks in `phase4_inference/4a_expected/outputs/hadronic_lineshape_input_table.json`, not the nonexistent `hadronic_lineshape_status.json.phase3_efficiency_options`.

## Verification

- `pixi run p4a-plots` regenerated the response figure.
- `pixi run p4a-check` passed.
- `pixi run lint-plots` passed with no plotting violations in 38 files.
- `ANALYSIS_NOTE_4a_v4.tex` and `.pdf` rebuilt via the v4 pandoc, postprocess, table-layout repair, and tectonic sequence.
- `git diff --check` passed.
