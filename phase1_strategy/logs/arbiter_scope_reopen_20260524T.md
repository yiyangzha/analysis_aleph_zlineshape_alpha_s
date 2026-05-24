# Phase 1 Scope-Reopen Arbiter Log

Date: 2026-05-24 UTC

## Process Limitation

Repository instructions require analysis subagents to run with
`model: "opus"`, but this interface exposes no opus/model override. I used the
inherited model available here and recorded the limitation in the arbiter
review.

`rg` was not installed, so I used `grep`, `find`, `sed`, and `nl` fallbacks for
local inspection. Requested Python checks were run through `pixi run py`.

## Work Performed

1. Read the required methodology, conventions, strategy addendum,
   commitments, prompt, original reviews, fixer log, focused re-reviews, and
   regression ticket.
2. Inspected fix commit `4ff0d0a`, which changed `COMMITMENTS.md`,
   `experiment_log.md`, the fixer log, and
   `phase1_strategy/outputs/STRATEGY_SCOPE_REOPEN_20260524T.md`.
3. Ran `git diff --check`; it passed.
4. Ran a `pixi run py` text audit over the strategy, commitments, and prompt.
   After normalizing wrapped lines, the audit passed. It checked:
   - human gate and Phase 4c remain unauthorized;
   - local lepton/R_l/Gamma_l/N_nu/local R_l alpha_s remain blocked;
   - current D19 remains `unsupported_downscope_required`;
   - D22 is support-only and replacement event-shape candidates require a new
     Phase 1 addendum/review before Phase 4 use;
   - all D1-D22 labels appear in the strategy map and commitments;
   - exact provenance labels are present;
   - `approved_for_phase4a = true` only appears in explicitly forbidden or
     failure-context language.
5. Wrote the arbiter review:
   `phase1_strategy/review/arbiter/phase1_scope_reopen_arbiter_20260524T.md`.

## Adjudication Summary

Original physics review: PASS accepted. Its Category C suggestions are
non-blocking; the D19 failure-number suggestion is now represented in the
support schema.

Original constructive review: PASS accepted. Its C suggestions were largely
incorporated by commit `4ff0d0a`; remaining validator/cleanup ideas are
downstream maintenance items.

Original critical review:

- A1 fixed by making D22 support-only and requiring a future Phase 1
  addendum/review before any replacement event-shape measurement can feed
  Phase 4.
- A2 fixed by adding machine-readable six-blocker gates with artifacts,
  statuses, source requirements, quantitative tests, and failure consequences.
- A3 fixed by expanding extraction and unfolding convention coverage
  row-by-row.
- B1 fixed by adding the D1-D22 superseded decision map and aligning
  `COMMITMENTS.md`.
- C1 addressed by exact event-shape source targets in the support schema.

Focused critical and constructive re-reviews: PASS accepted. No new A/B issues
remain for this scope-reopen decision.

## Verdict

**PASS** for Phase 1 scope-reopen acceptance and downstream non-destructive
Phase 3 re-execution/extension only.

This does not authorize the Phase 4b human gate, Phase 4c, full unblinding,
final hadronic lineshape results, any replacement event-shape measurement,
direct D19 revival, local lepton-channel results, local `R_l`, local
`Gamma_l`, local `N_nu`, local `R_l` alpha_s, event-shape alpha_s, or any
final physics result.

No commit was made.
