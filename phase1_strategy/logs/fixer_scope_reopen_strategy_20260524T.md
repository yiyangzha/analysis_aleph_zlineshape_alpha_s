# Phase 1 Scope-Reopen Fixer Log

Date: 2026-05-24 UTC

Process limitation: repository instructions require analysis subagents to run
with `model: "opus"`, but this execution interface exposes no opus/model
override. This fixer used the inherited model available here and records the
limitation for audit.

## Approved Plan

1. Address all Category A and B findings from the Phase 1 scope-reopen
   critical review without rewriting the strategy from scratch.
2. Tighten A1 by making the event-shape reopening a Phase 3 support question
   only. No new replacement thrust, moment, restricted, calibrated, or
   different event-shape measurement is approved by this addendum.
3. Tighten A2 by adding machine-readable hadronic blocker gates with concrete
   passing statuses, source requirements, quantitative checks, and failure
   consequences.
4. Tighten A3 by expanding extraction and unfolding convention coverage into
   row-by-row tables naming branch, status, acceptance test, and downstream
   artifact.
5. Tighten B1 by adding a D-label supersession map and aligning
   `COMMITMENTS.md` where D22 needed the stricter support-only rule.
6. Run pixi-managed text checks plus `git diff --check`.

## Execution Notes

- Patched `phase1_strategy/outputs/STRATEGY_SCOPE_REOPEN_20260524T.md`.
- Patched `COMMITMENTS.md` to match the support-only D22 interpretation.
- Did not modify `prompt.md`.
- Did not authorize the Phase 4b human gate, Phase 4c, full unblinding, or
  any final result.
- Verification passed with pixi-managed scope-reopen text checks and
  `git diff --check`.
