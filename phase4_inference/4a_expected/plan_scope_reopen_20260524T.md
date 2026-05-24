# Phase 4a Scope-Reopen Expected-Results/Status Extension Plan

Date: 2026-05-24 UTC

Mode: executor plan first. This plan is written before adding or modifying
analysis scripts, outputs, Pixi tasks, or logs for this scope-reopen pass.

## Process And Tooling Limitations

- The local orchestration spec requires all analysis subagents to be spawned
  with `model: "opus"`, but the available execution interface exposes no opus
  model override. This executor proceeds with the inherited available model and
  records the limitation in the session and experiment logs.
- The repository instructions request a dedicated Read tool for full-file
  reads. This interface exposes no such tool. Required files were read with
  non-mutating full-file shell fallbacks and Pixi-managed checks where useful;
  this limitation is recorded in the session log.
- `rg` is unavailable in this environment, so file discovery used `find`.

## Controlling Scope

This pass implements the reviewed Phase 1 scope-reopen addendum and reviewed
Phase 3 scope-reopen handoff for Phase 4a expected-results/status purposes
only. It does not authorize Phase 4b human gate, Phase 4c, full unblinding, or
any final physics result.

The current D19 implementation remains `unsupported_downscope_required`.
D22 replacement event-shape work is support-only with
`approved_for_phase4a=false` until a future fully specified Phase 1 addendum
and review approve a measurement. D22 outputs will not be used to create
event-shape Phase 4a results.

Table 21 is validation-only. It will not be used to tune, calibrate, map
luminosity, derive efficiency, choose corrections, or fit.

## Inputs Read

- Root and phase instructions: `AGENTS.md`, `CLAUDE.md`,
  `phase4_inference/CLAUDE.md`
- Executor role definition: `/sandbox/work/jfc/src/agents/executor.md`
- Physics prompt: `prompt.md`
- Methodology: Phase definitions, orchestration, blinding, artifacts, tools,
  coding, plotting, and checklist files under `/sandbox/work/jfc/src/methodology`
- Conventions: `/sandbox/work/jfc/src/conventions/extraction.md` and
  `/sandbox/work/jfc/src/conventions/unfolding.md`
- Tracking/logs: `COMMITMENTS.md`, `experiment_log.md`, `retrieval_log.md`
- Controlling upstream artifacts and reviews listed in the user request,
  including Phase 1 scope-reopen, Phase 3 scope-reopen handoff/support JSONs,
  Phase 3 scope-reopen reviews, Phase 4a v4 arbiter, and Phase 4b v6 status
  authority.

## Scripts To Add Or Update

1. Add `phase4_inference/src/p4a_scope_reopen_status.py`.
   - Reads the Phase 3 scope-reopen handoff JSONs, Phase 4b v6 status JSON,
     and existing Phase 4a status JSONs.
   - Writes a consolidated Phase 4a scope-reopen status JSON under
     `phase4_inference/4a_expected/outputs/results/`.
   - Writes the primary non-destructive markdown artifact
     `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED_SCOPE_REOPEN_20260524T.md`.
   - Uses only the required provenance labels:
     `measured_from_archived_data`, `measured_from_MC`,
     `published_external_input`, and `theory_input`.
   - Uses logging plus `rich`, with no bare `print()`.

2. Add `phase4_inference/src/check_p4a_scope_reopen_status.py`.
   - Validates the new JSON/artifact guard fields.
   - Fails if human-gate, Phase 4c, full-unblinding, or final-result flags are
     true.
   - Fails if D19 is not blocked, if D22 is approved for Phase 4a, if Table 21
     is used for calibration/mapping/correction, if luminosity is derived from
     counts, or if invalid provenance labels appear.
   - Scans the new markdown for forbidden final-result claims.

3. Update `pixi.toml`.
   - Add `p4a-scope-reopen-status`,
     `p4a-scope-reopen-check`, and `p4a-scope-reopen`.
   - Include the scoped task in `p4a` and `all` after the existing Phase 4a
     hadronic preparation contracts and before downstream Phase 4b tasks.
   - Do not add any D22 measurement task or reactivate the D19 downstream gate.

## Artifacts To Produce

Primary artifact:

- `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED_SCOPE_REOPEN_20260524T.md`

Machine-readable status:

- `phase4_inference/4a_expected/outputs/results/phase4a_scope_reopen_status_20260524T.json`

Logs:

- Append incrementally to
  `phase4_inference/logs/executor_4a_scope_reopen_20260524T.md`
- Append relevant milestones to `experiment_log.md`

Optional commitment tracking:

- Append a non-destructive dated note to `COMMITMENTS.md` if the implementation
  can accurately summarize D1-D22 after the reviewed Phase 3 handoff. Do not
  mark any active blocker resolved unless the new status package actually
  resolves it.

## Figures

No new figures are planned. This pass consolidates machine-readable blocker
status and authorization guards; it does not introduce new plotted quantities.
Existing Phase 3 and Phase 4b figures already cover the relevant diagnostic
plots, and replotting them would risk broad historical rewrites outside the
scoped Phase 4a status-extension objective.

## Expected Status Outcome

The expected output is a rigorous blocked/status package, not a final fit:

- `human_gate_package_ready=false`
- `phase4c_authorized=false`
- `final_results_authorized=false`
- `full_unblinding_performed=false`
- exact local period/luminosity denominator mapping remains blocked
- generated-to-selected efficiency remains blocked for final scan-wide use
- correction/background applicability, off-peak acceptance, fit covariance,
  and ISR-convoluted fit implementation remain unresolved or Phase 4-owned
  blockers
- D19 remains `unsupported_downscope_required`
- D22 remains support-only with `approved_for_phase4a=false`

## Verification Plan

Run focused Pixi checks only:

```bash
pixi run p4a-scope-reopen-status
pixi run p4a-scope-reopen-check
pixi run p4a-scope-reopen
pixi run p4a-check
pixi run lint-plots
pixi run py -m py_compile phase4_inference/src/p4a_scope_reopen_status.py phase4_inference/src/check_p4a_scope_reopen_status.py
git diff --check
```

No broad historical rewrite tasks will be run unless a focused check requires
them.
