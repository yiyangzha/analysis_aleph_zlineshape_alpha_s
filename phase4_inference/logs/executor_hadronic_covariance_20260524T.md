# Executor Session Log: Hadronic Covariance Contract

## 2026-05-24 UTC - Start and plan

- Started as executor subagent for the ALEPH hadronic-only Z-lineshape
  covariance contract/preparation task.
- Process limitation: repository instructions require subagents to run as
  `model: "opus"`, but this spawn interface exposes no opus override. This
  pass proceeds under the inherited model and records the limitation in the
  plan, this session log, `experiment_log.md`, and final response.
- Tooling limitation: no dedicated Read tool is exposed in this session, and
  `rg` is not installed. Local inspection uses available shell fallbacks and
  `pixi run py ...` where script execution is needed.
- Read the required local context at executor depth: `prompt.md`, `AGENTS.md`,
  `phase4_inference/CLAUDE.md`, hadronic continuation and period-mapping
  artifacts, input-recovery source/local metadata artifacts, the unblocking
  request, ALEPH EP-99-104 input transcription, `COMMITMENTS.md`, and the
  Phase 1 strategy.
- Wrote
  `phase4_inference/4a_expected/plan_hadronic_covariance.md` before code or
  final covariance-contract artifact content.

## 2026-05-24 UTC - Script written

- Added `phase4_inference/src/p4a_hadronic_covariance_contract.py` to generate
  a source-traced JSON and markdown contract from the recovered ALEPH
  transcriptions and local hadronic input table.
- Added the pixi task `p4a-hadronic-covariance-contract` and inserted it into
  the active `p4a` and `all` task chains.
- The script constructs preparation-only selected-count, luminosity
  statistical, and source-level luminosity systematic matrices; preserves the
  beam-energy printed-base table as inactive/ambiguous; and leaves
  correction/background and Ref. 41 covariance components missing for final
  fitting.

## 2026-05-24 UTC - Artifacts and verification

- Ran `pixi run p4a-hadronic-covariance-contract`, producing
  `phase4_inference/4a_expected/outputs/hadronic_covariance_contract.json` and
  `phase4_inference/4a_expected/outputs/HADRONIC_COVARIANCE_CONTRACT.md`.
- Contract status is `partial_covariance_contract_recovered_not_fit_ready`.
  Active preparation-only matrices are selected-count statistics (12x12),
  Table 4 luminosity statistics (25x25), and Table 5/7 luminosity systematic
  period relative covariance (7x7). Beam-energy Table 2 is inactive due to the
  unresolved printed superscript-square convention; correction/background
  covariance and Ref. 41 remain missing.
- Verification passed: JSON validation via `pixi run py -m json.tool`,
  `pixi run p4a-check`, `pixi run p4b-check`, and `git diff --check`.

