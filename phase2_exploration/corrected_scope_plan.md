# Phase 2 Corrected-Scope Addendum Plan

Session: executor_phase2_corrected_scope_20260523T

## Objective

Produce a targeted Phase 2 addendum after the corrected Phase 1 hadronic/thrust regression PASS. This is not a wholesale Phase 2 rerun. The addendum will preserve the valid Phase 2 evidence that the local `aftercut` files do not support independent lepton-channel measurements while updating the handoff for the active hadronic lineshape and thrust scope.

## Context Read

The executor role definition, `prompt.md`, revised `STRATEGY.md`, `COMMITMENTS.md`, `REGRESSION_TICKET.md`, Phase 2 instructions, existing Phase 2 artifact, Phase 2 JSON outputs, methodology Phase 2 requirements, artifact guidance, and `experiment_log.md` were read before writing this plan. No analysis code or artifact prose was written before this plan.

Compatibility limitation: repository orchestration instructions require subagents to run as `model: "opus"`, but this tool exposes no opus selector. I will record this in the session log and proceed with the highest available model.

## Decision on Additional Checks

Existing Phase 2 outputs are sufficient for the corrected-scope addendum except for one narrow metadata clarification: the corrected Phase 1 strategy requires a precise D19 thrust-branch handoff. I therefore used a small pixi-backed metadata read of `schema_summary.json` to list thrust-like branches in `t`, `tgen`, and `tgenBefore`. This did not read ROOT events, alter figures, or create new outputs.

No new scripts, figures, or pixi tasks are planned unless the artifact self-check finds a concrete missing machine-readable input. Current expectation: no code changes.

## Addendum Structure

Write `phase2_exploration/outputs/EXPLORATION_CORRECTED_SCOPE_ADDENDUM.md` with:

1. Summary of corrected Phase 2 status.
2. Reused Phase 2 evidence for data/MC inventory, hadronic selected yields, energy metadata, truth trees, event-shape variables, and lepton-channel absence.
3. Stale conclusions superseded by the corrected Phase 1 strategy: broad "analysis blocked" or "hadronic-only diagnostic" framing is replaced by active hadronic lineshape and thrust scope.
4. Input-provenance handoff table with categories: archived data, MC, published external input, and theory input.
5. D19 thrust branch mapping: detector-level `t`/`Thrust`, truth-level `tgen` and `tgenBefore` thrust-like branches, and the Phase 3 requirement to recompute thrust from reconstructed four-vectors on a slice before accepting branch semantics.
6. Phase 3 permissions and guardrails: may build hadronic selected yields, reviewed energy/period grouping, MC hadronic efficiency inputs, thrust response and closure plans; may not fabricate leptonic channels or claim Phase 3/4 implementation is complete.
7. Open issues and checks needed downstream.

## Verification

After writing the addendum and logs:

- Run `git diff --check`.
- Run a cheap markdown/provenance sanity check by searching the addendum for required terms and stale forbidden claims.
- Do not commit; the orchestrator owns commits.
