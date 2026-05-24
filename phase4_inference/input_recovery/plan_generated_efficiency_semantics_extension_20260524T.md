# Generated Efficiency Semantics Extension Plan

Date: 2026-05-24 UTC

Process limitation: repository instructions require subagents to use
`model: "opus"`, but this API exposes no opus option. This execution cannot
claim opus compliance.

Interface limitation: this session does not expose a Read tool. Required
context is read with Pixi-managed Python full-file reads rather than shell
chunk readers.

## Scope

Audit whether local MC `t`, `tgen`, and `tgenBefore` information, together
with existing Phase 3 and Phase 4 artifacts, supports any improved,
reviewable generated-to-selected efficiency semantics for the
`full_generated_to_selected_efficiency` blocker.

This is an input-recovery/status extension only. It will not run Phase 4b
10 percent validation, update analysis-note or PDF files, run local fits,
derive cross sections, use Table 21 or selected-count residuals as an
efficiency source, or quote final physics results.

## Inputs

Read and cross-check:

- `prompt.md`
- `AGENTS.md`
- `phase4_inference/CLAUDE.md`
- `COMMITMENTS.md`
- `phase3_selection/outputs/hadronic_generated_to_selected_efficiency.json`
- `phase3_selection/outputs/HADRONIC_BLOCKER_HANDOFF_SCOPE_REOPEN_20260524T.md`
- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_generated_before_semantics_v6.json`
- `phase4_inference/4b_partial/outputs/HADRONIC_LINESHAPE_GATE_v6.md`
- `phase4_inference/input_recovery/outputs/run_period_local_metadata.md`
- `phase4_inference/4a_expected/outputs/HADRONIC_OFFPEAK_ACCEPTANCE.md`
- `phase4_inference/4b_partial/outputs/PHASE4B_INPUT_RECOVERY_READINESS_EXTENSION_20260524T221920Z.md`

## Checks

1. Compare existing MC tree-count semantics: `t`, `tgen`, and `tgenBefore`;
   preserve the distinction between selected-reconstructed retention,
   paired reconstructed/generated entries, and generated-before candidates.
2. Check whether local MC coverage is scan-wide or near-peak only.
3. Check whether denominator semantics are proven by source documentation,
   not merely by `tgenBefore > t`.
4. Check whether uncertainty and covariance semantics are available for final
   scan-wide efficiency use.
5. Enforce anti-tautology guards: no Table 21 correction, no selected-count
   residual efficiency, no cross-section back-substitution.
6. Enforce authorization guards: Phase 4b execution, human gate, Phase 4c,
   full unblinding, final results, local `R_l`/`N_nu`, and `alpha_s` remain
   false unless explicitly source-proven and reviewed.

## Outputs

Write:

- Timestamped markdown:
  `phase4_inference/input_recovery/outputs/generated_efficiency_semantics_extension_20260524T*.md`
- Matching JSON:
  `phase4_inference/input_recovery/outputs/generated_efficiency_semantics_extension_20260524T*.json`
- Session log:
  `phase4_inference/input_recovery/logs/executor_generated_efficiency_semantics_extension_20260524T*.md`
- Concise `experiment_log.md` entry with a unique heading.

## Validation

Run Pixi-managed JSON and guard checks over the new JSON artifact, then run
`git diff --check`.

The JSON must keep
`full_generated_to_selected_efficiency.current_passes=false` unless full
scan-wide generated-to-selected denominator semantics, applicability,
uncertainty, and covariance are actually source-proven and reviewed.

