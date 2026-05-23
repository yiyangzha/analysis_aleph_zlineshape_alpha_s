# Local Archive Input Recovery Plan

## Scope

This recovery pass is limited to local filesystem evidence for the original
ALEPH Z-lineshape objective: classify archived events as hadronic, e+e-,
mu+mu-, or tau+tau-, support an R_l counting measurement, support N_nu from
the invisible width, and support a lineshape fit if scan-period data and
corrections are usable.

The Phase 4a expected-results artifact is currently blocked. This pass will
not produce physics results and will not advance Phase 4b. It will only test
whether local files contain overlooked event samples, trees, branches, labels,
documentation, or auxiliary inputs that change the blocker status.

## Compatibility Note

The repository orchestration instructions require all analysis subagents to
run with `model: "opus"`. This execution tool does not expose an opus model
selector. I will record this compatibility limitation in the recovery log and
proceed as the targeted EXECUTOR-style recovery agent requested by the user.

## Inputs To Read

- `prompt.md`
- `AGENTS.md`
- `agents/executor.md`
- `phase4_inference/CLAUDE.md`
- `phase4_inference/4a_expected/outputs/blocker_matrix.json`
- `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED.md`
- `phase4_inference/4a_expected/outputs/expected_diagnostics.json`
- `phase2_exploration/outputs/sample_inventory.json`
- `phase2_exploration/outputs/schema_summary.json`
- `phase2_exploration/outputs/yields.json`
- `phase3_selection/outputs/recovery_status.json`
- `phase3_selection/outputs/strategy_blockers.json`
- `experiment_log.md`

The environment exposes no separate Read tool, so full-file reads are done
through the `pixi run py` task or complete-file parsing in scripts, avoiding
chunked `cat`, `sed`, `head`, and `tail` reads.

## Checks

1. Inventory every ROOT file under `/sandbox/work/data` and `/sandbox/work/mc`,
   including `Something.root`, recording keys, tree names, entries, branch
   names, branch types, and suspicious non-tree ROOT objects.
2. Search `/sandbox/work` for non-ROOT files that may document compact PID,
   process labels, event selection, luminosity or energy periods, generator
   composition, or ALEPH open-data schema semantics.
3. Inspect event-level branch distributions relevant to four-channel
   classification: `process`, `pid`, charge, multiplicities,
   momentum/energy-like variables, pass flags, low-multiplicity candidates,
   and MC truth/generator branches.
4. Re-check all available trees, not just the main reconstructed `t` tree,
   for events with `nChargedHadrons <= 2` or lepton-like topology that prior
   scripts may have missed.
5. Estimate recoverability for four-channel counting R_l, invisible-width
   N_nu, absolute lineshape, and off-peak acceptance corrections using only
   source evidence found locally.

## Implementation

- Write a minimal reproducible scan script at
  `phase4_inference/input_recovery/src/local_archive_scan.py`.
- Add one pixi task only if needed to make the scan reproducible.
- Run the scan with `pixi run py ...`.
- Keep outputs machine-readable and concise enough for reviewers:
  `phase4_inference/input_recovery/outputs/local_archive_inventory.json`
  and `phase4_inference/input_recovery/outputs/local_recoverability.md`.
- Maintain the executor log at
  `phase4_inference/logs/executor_input_recovery_local_20260523T.md`.
- Append a concise entry to `experiment_log.md`.

## Blocker Status Decision Rule

For each existing blocker, the final report will assign one of:

- `RECOVERED`: local evidence supplies the exact missing input with enough
  documentation to support downstream reviewed analysis.
- `PARTIAL`: local evidence improves the situation but still lacks a required
  element such as authoritative mapping, selection definitions, covariance, or
  coverage.
- `STILL BLOCKED`: local evidence does not supply the required input.

No blocker will be marked recovered from inferred semantics alone.
