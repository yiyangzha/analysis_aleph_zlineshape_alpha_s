# External Source Recovery Plan

## Scope

This targeted executor pass searches external/corpus-accessible source
material for the original ALEPH Z-lineshape objective: lineshape parameters,
invisible width, four-channel event classification, $R_l$, and
$\alpha_s(M_Z)$. Phase 4a is already blocked; this pass will not produce
physics results, will not quote local measurements, and will not advance
Phase 4b.

## Compatibility Note

Repository orchestration instructions require analysis subagents to run with
`model: "opus"`. This execution tool exposes no opus model selector. I will
record that compatibility limitation in the session log and proceed as the
targeted EXECUTOR-style recovery agent requested by the user.

## Required Context Read

Before research, I read the requested local context:

- `prompt.md`
- `AGENTS.md`
- `agents/executor.md`
- `phase4_inference/CLAUDE.md`
- `phase1_strategy/outputs/STRATEGY.md`
- `phase4_inference/4a_expected/outputs/blocker_matrix.json`
- `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED.md`
- `phase4_inference/4a_expected/outputs/aleph_ep_99_104_inputs.json`
- `retrieval_log.md`
- `experiment_log.md`

No separate Read tool is exposed in this environment, so complete-file shell
reads were used as the available fallback. `rg` is not installed, so filesystem
searches use `find`.

## Recovery Targets

1. Check whether any LEP corpus/RAG/MCP interface is locally exposed. If not,
   record that limitation explicitly and use authoritative fallback sources.
2. Search for ALEPH Z-lineshape and invisible-width source material,
   especially CERN-EP-99-104 / EPJ C 14 (2000) 1-50 and the complementary
   covariance material referenced by that paper.
3. Search for citable per-energy/per-period event counts, efficiencies,
   backgrounds, covariance inputs, and channel definitions for hadronic,
   e+e-, mu+mu-, and tau+tau- final states from ALEPH or LEP EWWG sources.
4. Search for ALEPH open-data or archived ntuple documentation that maps
   compact PID/process labels or explains the reconstructed ROOT branch schema
   used in `/sandbox/work/data` and `/sandbox/work/mc`.
5. Search for off-peak detector-level MC availability or citable
   acceptance-versus-energy corrections sufficient for a scan-dependent
   efficiency model.
6. Search for the exact $R_l \to \alpha_s(M_Z)$ theory contract at N4LO, but
   classify it as usable only after $R_l$ inputs become available.

## Source Strictness

Every recovered numerical value, coefficient, uncertainty, or table reference
must carry a citation, DOI, arXiv record, URL, or source-table pointer. Values
typed from memory are not admissible. Prior local transcriptions are treated as
source evidence only when tied to the ALEPH paper table and page references
already recorded in `aleph_ep_99_104_inputs.json`.

## Outputs

- `phase4_inference/input_recovery/outputs/source_recovery.md`
- `phase4_inference/input_recovery/outputs/source_recovery.json`
- `phase4_inference/logs/executor_input_recovery_sources_20260523T.md`
- concise appended entries in `retrieval_log.md` and `experiment_log.md`

## Blocker Classification Rule

For each blocker in
`phase4_inference/4a_expected/outputs/blocker_matrix.json`, the final report
will classify status as:

- `RECOVERED`: source material supplies the exact missing input with enough
  documentation to support reviewed downstream analysis.
- `PARTIAL`: source material improves the evidentiary state but still lacks a
  required element such as exact local-period mapping, covariance, channel
  counts, selection definitions, or detector-level correction coverage.
- `STILL BLOCKED`: source material does not supply the required input.

No blocker will be marked recovered from inferred semantics or an uncited
assumption.
