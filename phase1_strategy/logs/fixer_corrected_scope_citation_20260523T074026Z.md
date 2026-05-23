# Fixer Log: Corrected Scope Stable-Particle Citation

Timestamp: 2026-05-23T07:40:26Z

Compatibility limitation: repository instructions require subagents to run as
model `opus`, but this tool exposes no `opus` selector. Proceeding with the
highest available model and recording the limitation here.

## Plan

1. Understand the remaining Category A finding: [D19] defines stable particles
   using `c tau > 10 mm` without a direct citation.
2. Locate every active strategy or commitment occurrence of the same threshold.
3. Verify a reliable public source for the threshold, preferring Rivet
   documentation/source/reference rather than memory.
4. Make the minimum citation-only/rephrase edits in `STRATEGY.md` and
   `COMMITMENTS.md`, preserving the corrected hadronic/thrust scope.
5. Append `experiment_log.md` and verify with `git diff --check` plus a grep
   for remaining uncited `10 mm` occurrences in active strategy/commitment text.

## Source Check

Verified the public Rivet source file
`https://gitlab.com/hepcedar/rivet/-/raw/release-4-1-x/analyses/pluginMC/MC_LEADJETUE.info`,
whose `RunInfo` states the stable-particle generator setting with
`c*tau > 10 mm`.

## Resolution

- UNDERSTAND: the binding [D19] stable-particle threshold is a numerical
  analysis definition and needs direct provenance.
- LOCATE: active occurrences were in `STRATEGY.md` [D19], the unfolding
  convention status row, and `COMMITMENTS.md` D19.
- FIX: cited the public Rivet `MC_LEADJETUE.info` source next to each active
  `10 mm` threshold occurrence.
- NEIGHBORHOOD CHECK: checked `STRATEGY.md` and `COMMITMENTS.md` for related
  `10 mm`/stable-threshold occurrences; no method or scope text was changed.
- VERIFY: `git diff --check` passed. Grep now shows all active `10 mm`
  threshold occurrences in strategy/commitment text are adjacent to the same
  Rivet source URL.
