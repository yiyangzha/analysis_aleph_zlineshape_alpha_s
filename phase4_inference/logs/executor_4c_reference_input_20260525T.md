# Executor Session Log: Phase 4c Reference-Input Hadronic

## Plan Produced

- Read the executor definition, Phase 4/4c methodology, review protocol,
  coding/plotting rules, extraction conventions, and the approved Phase 4b
  reference-input handoff artifacts.
- Process limitation: repository instructions describe spawning opus
  subagents and using a dedicated Read tool, but this execution surface exposes
  neither subagent model control nor a Read tool. The work is therefore run
  directly in executor style with non-mutating shell reads and Pixi-managed
  commands; standards and scope guards are not softened.
- Tool limitation: `rg` is unavailable locally, so discovery used `find` and
  direct file reads.
- Wrote `phase4_inference/4c_observed/plan.md` before any code edits.

