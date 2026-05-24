# Hadronic Corrections Addendum Artifact Validation

Validator: Plot/Artifact Validator

Scope: committed addendum `e216f4b feat(phase4): add hadronic correction source candidates`

## Verdict

PASS for this addendum only.

No Category A or Category B findings were found. No Category C findings were found.

## Scope Notes

- This addendum produced no new figures. Visual figure enumeration is therefore not applicable for this addendum.
- Prior hadronic continuation plot rereview exists at `phase4_inference/4a_expected/review/validation/hadronic_continuation_plot_rereview_20260524T.md`.
- The requested subagent model was `opus`, but the available execution tool did not expose a model override. This limitation is recorded in the validator log.

## Inputs Reviewed

- `methodology/appendix-plotting.md`
- `phase4_inference/4a_expected/outputs/HADRONIC_CONTINUATION.md`
- `phase4_inference/src/p4a_hadronic_continuation.py`
- `phase4_inference/src/write_hadronic_continuation.py`
- `pixi.toml`

## Plotting Validation

- `pixi run lint-plots` passed: no plotting violations found in 29 files.
- The scoped addendum scripts are artifact writers and do not introduce new plotting code paths. No `matplotlib`, `mplhep`, `savefig`, `set_title`, ratio-plot, colorbar, histogram error-bar, or `exp_label` usage was found in the scoped addendum scripts.
- Since no new figures were produced, visual PNG inspection and per-figure enumeration are not applicable to this addendum.

## Artifact Validation

The requested reproduction tasks passed:

| Command | Result |
| --- | --- |
| `pixi run lint-plots` | PASS |
| `pixi run p4a-hadronic-continuation` | PASS |
| `pixi run p4a-hadronic-artifact` | PASS |

Referenced machine-readable artifacts exist:

- `phase4_inference/4a_expected/outputs/hadronic_lineshape_input_table.json`
- `phase4_inference/4a_expected/outputs/hadronic_lineshape_input_table.csv`
- `phase4_inference/4a_expected/outputs/results/hadronic_lineshape_status.json`
- `phase4_inference/4a_expected/outputs/results/d19_thrust_status.json`
- `phase4_inference/4a_expected/outputs/results/phase4c_hadronic_status.json`
- `phase4_inference/4a_expected/outputs/results/phase4c_thrust_status.json`
- `phase4_inference/4a_expected/outputs/results/corrected_scope_branch_status.json`
- `phase4_inference/4a_expected/outputs/aleph_ep_99_104_inputs.json`
- `phase4_inference/input_recovery/outputs/hadronic_correction_candidates_ep_99_104.json`
- `phase4_inference/input_recovery/outputs/source_recovery.json`

JSON artifacts parsed successfully. The hadronic input table contains 27 rows, and `hadronic_lineshape_status.json` contains 11 published hadronic correction candidate entries. The CSV table parsed successfully with 27 rows.

## Findings

### Category A

None.

### Category B

None.

### Category C

None.

## Operational Notes

The reproduction task rewrites `created_utc` fields in generated JSON outputs. Those timestamp-only deltas were restored after validation so this review leaves committed source and artifact files unchanged outside the requested review output and log.
