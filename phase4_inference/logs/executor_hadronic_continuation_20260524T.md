# Executor Hadronic Continuation Session

Date: 2026-05-24

## Start

- Executor role definition read from `/sandbox/work/jfc/src/agents/executor.md`
  and used as the governing prompt.
- Repository instructions require analysis subagents to run with
  `model: "opus"`, but this execution interface exposes no opus override. This
  executor proceeds under the inherited model.
- No dedicated Read tool is exposed in this interface. Complete-file local
  reads and complete-file structured parsing are used instead; chunk-limited
  `cat`/`sed`/`head`/`tail` inspection patterns are not used.
- `rg` is unavailable in this environment, so `find`/`grep` fallbacks are used.

## Plan

- Wrote `phase4_inference/4a_expected/hadronic_continuation_plan.md` before
  code edits.

## Corpus Interface Check

- Checked visible environment variables, common CLI entry points, and local
  `/sandbox/work/jfc` file names for LEP corpus, RAG, MCP, INSPIRE, or HEPData
  interfaces. No usable corpus interface was exposed in this session.
- Continued using only already recovered authoritative sources, especially the
  transcribed ALEPH CERN-EP-99-104 source module and source-recovery outputs.

## Implementation

- Added `phase4_inference/src/p4a_hadronic_continuation.py` to build a
  row-by-row hadronic lineshape input table and split branch statuses.
- Added `phase4_inference/src/write_hadronic_continuation.py` to write
  `HADRONIC_CONTINUATION.md`.
- Updated Phase 4a/4b status checks and writers so D19 blocks thrust/D19
  downstream use, not hadronic lineshape continuation.
- Updated `pixi.toml` so `all` no longer includes the intentional D19
  downstream gate; added the separate `d19-thrust-downstream-gate` task.

## Verification

- Passed `pixi run p3-corrected-scope`.
- Passed `pixi run p3-regression-artifact-from-4a && pixi run
  p3-regression-check-from-4a`.
- Passed `pixi run p4a-status`, `pixi run p4a-hadronic-continuation`,
  `pixi run p4a-hadronic-artifact`, and `pixi run p4a-check`.
- Passed `pixi run p4b-partial`, `pixi run p4b-artifact`, and
  `pixi run p4b-check` after updating the Phase 4b status split.
- Passed `pixi run lint-plots`.
- Passed `git diff --check`.
- Passed `pixi run all`; the global chain no longer fails on the intentional
  D19 downstream gate.
- Ran `pixi run d19-thrust-downstream-gate`; it intentionally failed with
  `D19 unsupported_downscope_required: downstream Phase 4 rerun is blocked by
  the Phase 3 gate`, confirming the thrust/D19 block remains active.
