# Plan: Reference-Input Phase 4b Contract

Session: `reference_input_contract_20260525Trefinput`

## Process Note

Repository instructions require analysis subagents with `model: "opus"`. The
available subagent surface does not expose opus, and the first delegated
executor stalled before writing files. The orchestrator is writing this narrow
gate/ledger correction directly to unblock Phase 4b. This is not a statistical
analysis script, fit, or physics-result artifact, and standards are not
softened.

## Scope

Write a compact contract that separates two ledgers:

1. Strict independent ALEPH reproduction, where exact local denominator
   mapping, off-peak detector MC, full local covariance, and local lepton
   channels remain blocking.
2. Reference-input hadronic archived-data validation, where local archived
   selected hadronic yields are combined with published ALEPH luminosity,
   correction, background, acceptance, covariance, and model inputs using
   explicit provenance.

## Outputs

- `phase4_inference/input_recovery/outputs/reference_input_contract_20260525Trefinput.md`
- `phase4_inference/input_recovery/outputs/reference_input_contract_20260525Trefinput.json`
- `phase4_inference/input_recovery/logs/executor_reference_input_contract_20260525Trefinput.md`
- `COMMITMENTS.md` blocker-ledger update
- `experiment_log.md` entry

## Execution Rules

- Do not try to make the v6 row-level mapping pass.
- Retire the v6 row-level candidate fit for the active Phase 4b path because
  the row-level period/luminosity mapping is not validated and gives large
  Table 21 pulls.
- Authorize the three-energy-point reference-input hadronic path for Phase 4b
  validation, not an independent ALEPH official reproduction.
- Keep local lepton, local `R_l`, local `Gamma_l`, local `N_nu`, and local
  `alpha_s` claims blocked.
- Keep Phase 4c blocked until the reference-input 4b package is produced,
  reviewed, and accepted.
