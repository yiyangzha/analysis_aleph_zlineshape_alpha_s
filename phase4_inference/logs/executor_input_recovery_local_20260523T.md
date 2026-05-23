# Executor Log: Local Archive Input Recovery

## 2026-05-23T03:00Z — Context and Plan

- Ran as a targeted EXECUTOR-style recovery agent using `agents/executor.md`
  and `phase4_inference/CLAUDE.md` as governing templates.
- Read the required Phase 4a blocker, inference, exploration, selection, and
  experiment-log context before scanning.
- Compatibility limitation: repository instructions require subagents to use
  `model: "opus"`, but this tool exposes no opus model selector. Proceeded
  under the available execution model and recorded this limitation here.
- Wrote `phase4_inference/input_recovery/local_archive_plan.md` before code
  or local archive scanning.

## 2026-05-23T03:04Z — Initial Scan

- Added `phase4_inference/input_recovery/src/local_archive_scan.py` and pixi
  task `p4-input-recovery`.
- Ran `pixi run p4-input-recovery`.
- Initial output showed a topology diagnostic exception caused the `t`/`tgen`
  scalar summaries to be dropped from the aggregate. This made the first
  aggregate energy/process/PID evidence unusable.

## 2026-05-23T03:14Z — Scan Repair and Rerun

- Repaired the scan so scalar, vector, low-multiplicity, and topology
  sections fail independently. Also separated archive-side auxiliary-file
  candidates from JFC framework/spec files under `/sandbox/work/jfc`.
- Reran `pixi run p4-input-recovery`.
- Verified the scan preserved `Energy`, `process`, `pid`, and
  `nChargedHadrons` summaries for the reconstructed `t` trees.

## 2026-05-23T03:20Z — Energy Aggregation Repair

- Corrected aggregate energy-range calculation to use branch min/max values
  directly rather than only small unique-count maps.
- Reran `pixi run p4-input-recovery`.
- Final outputs:
  - `phase4_inference/input_recovery/outputs/local_archive_inventory.json`
  - `phase4_inference/input_recovery/outputs/local_recoverability.json`
  - `phase4_inference/input_recovery/outputs/local_recoverability.md`

## Evidence Summary

- ROOT inventory: 47 ROOT files opened successfully, including 7 data-side
  ROOT files and 40 MC ROOT files. `Something.root` contains one `TH1F` and no
  event tree.
- Event-tree coverage: data `t` entries = 3,050,610; MC `t` entries =
  771,597.
- Data Energy metadata span 89.37799835205078 to 93.04399871826172 GeV.
- MC reconstructed Energy metadata are fixed at 91.19999694824219 GeV.
- Data `nChargedHadrons <= 2` in reconstructed `t` trees: 0.
- MC `nChargedHadrons <= 2` in reconstructed `t` trees: 19.
- Data reconstructed `pid` values are all compact/placeholder `999`;
  `process` is `-1` in inspected reconstructed/generator trees.
- No archive-side auxiliary documentation outside `/sandbox/work/jfc` was
  found for compact PID, channel labels, luminosity/energy periods, MC
  generator composition, or ALEPH open-data schema semantics.

## Decision

- No physics result was produced.
- Phase 4b was not advanced.
- Final blocker statuses in `local_recoverability.md`:
  - inclusive/leptonic event samples or published per-channel counts:
    STILL BLOCKED
  - validated channel labels or authoritative PID/lepton-ID mapping:
    STILL BLOCKED
  - independent luminosity and beam-energy table with covariance: PARTIAL
  - off-peak detector-level MC or validated acceptance-versus-energy
    correction: STILL BLOCKED
  - exact R_l to alpha_s theory contract: STILL BLOCKED
