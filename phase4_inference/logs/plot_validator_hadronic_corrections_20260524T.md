# Plot Validator Log: Hadronic Corrections Addendum

Session: `hadronic_corrections_20260524T`

Scope: committed addendum `e216f4b feat(phase4): add hadronic correction source candidates`

## Tooling Limitation

Repository instructions require subagents to use `model: "opus"`. The available execution tool for this review did not expose an opus/model override, so the review was performed with the available tool configuration.

The repository instructions also prefer `rg` for file search, but `rg` was not installed in this environment. Standard shell inspection was used as fallback.

## Validation Log

- Confirmed `e216f4b` is the current committed addendum under review.
- Read the plot validator role definition and used its code/artifact validation posture. This addendum has no new figures, so visual PNG enumeration is not applicable.
- Reviewed `methodology/appendix-plotting.md` for plotting standards relevant to linting and visual validation.
- Reviewed `phase4_inference/4a_expected/outputs/HADRONIC_CONTINUATION.md`.
- Reviewed scoped source files:
  - `phase4_inference/src/p4a_hadronic_continuation.py`
  - `phase4_inference/src/write_hadronic_continuation.py`
- Reviewed `pixi.toml` and confirmed the requested tasks exist:
  - `lint-plots`
  - `p4a-hadronic-continuation`
  - `p4a-hadronic-artifact`
- Checked scoped addendum source for plotting-code patterns. No plotting code was introduced by the addendum scripts.
- Found prior hadronic continuation plot rereview at `phase4_inference/4a_expected/review/validation/hadronic_continuation_plot_rereview_20260524T.md`.

## Commands Run

```bash
pixi run lint-plots
```

Result: PASS. Output reported: `No plotting violations found in 29 file(s).`

```bash
pixi run p4a-hadronic-continuation
```

Result: PASS. The task wrote the expected hadronic continuation JSON and CSV outputs.

```bash
pixi run p4a-hadronic-artifact
```

Result: PASS. The task wrote `phase4_inference/4a_expected/outputs/HADRONIC_CONTINUATION.md`.

```bash
pixi run py - <<'PY'
import json
from pathlib import Path
paths = [
    Path('phase4_inference/4a_expected/outputs/hadronic_lineshape_input_table.json'),
    Path('phase4_inference/4a_expected/outputs/results/hadronic_lineshape_status.json'),
    Path('phase4_inference/4a_expected/outputs/results/d19_thrust_status.json'),
    Path('phase4_inference/4a_expected/outputs/results/phase4c_hadronic_status.json'),
    Path('phase4_inference/4a_expected/outputs/results/phase4c_thrust_status.json'),
    Path('phase4_inference/4a_expected/outputs/results/corrected_scope_branch_status.json'),
    Path('phase4_inference/4a_expected/outputs/aleph_ep_99_104_inputs.json'),
    Path('phase4_inference/input_recovery/outputs/hadronic_correction_candidates_ep_99_104.json'),
    Path('phase4_inference/input_recovery/outputs/source_recovery.json'),
]
for path in paths:
    json.loads(path.read_text())
PY
```

Result: PASS. All referenced JSON artifacts parsed successfully.

```bash
pixi run py - <<'PY'
import csv
from pathlib import Path
path = Path('phase4_inference/4a_expected/outputs/hadronic_lineshape_input_table.csv')
with path.open(newline='') as handle:
    rows = list(csv.DictReader(handle))
assert len(rows) == 27, len(rows)
PY
```

Result: PASS. The referenced CSV parsed successfully with 27 rows.

## Worktree Hygiene

The reproduction task rewrote `created_utc` fields in generated JSON outputs. These were timestamp-only deltas from rerunning the requested task. I restored the timestamp-only deltas after validation so the review leaves committed source and artifact files unchanged outside:

- `phase4_inference/4a_expected/review/validation/hadronic_corrections_artifact_validation_20260524T.md`
- `phase4_inference/logs/plot_validator_hadronic_corrections_20260524T.md`

## Outcome

PASS for this addendum only. No Category A, B, or C findings.
