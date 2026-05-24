# Executor Session Log: ZFITTER-Equivalent Source Recovery

Date: 2026-05-24 UTC

## Start

- Started from `/sandbox/work/jfc/src/agents/executor.md` for a targeted
  Phase 4b/4a input-recovery extension focused on the
  `isr_convoluted_fit_implementation` blocker.
- Process limitation: repository instructions require subagents with
  `model: "opus"`, but this session's API exposes no opus model selector.
  This pass cannot claim opus compliance.
- Tooling limitation: no dedicated Read tool is exposed, and `rg` is not
  available. Required context was inspected with non-mutating full-file shell
  fallbacks.
- Scope guard: this pass is source/toolchain recovery only. No Phase 4b
  execution, no 10 percent validation, no human-gate package, no Phase 4c,
  no full unblinding, no final values, and no code integration are authorized.

## Source Probes

- Probed DESY ZFITTER download metadata and headers. Found official CPC/request
  source trail for ZFITTER v6.42, v6.43, and v6.44.
- Probed Elsevier/Digital Commons Data metadata for ZFITTER v6.42. Found DOI,
  Catalogue Id, CPC article DOI, Fortran description, and CPC licence metadata.
- Probed arXiv ZFITTER manual headers and e-print headers without downloading
  the archive.
- Probed public DIZET v6.45 arXiv/CPC trail. Found maintained DIZET v6.45
  candidate metadata, including CPC/Code Ocean trail from indexed sources.
- Probed Mendeley Data TOPAZ0 4.0 metadata. Found TOPAZ0 v4.0 CPC candidate
  and licence metadata; ALEPH v4.4 cross-check version gap remains.
- Probed old CPC host summary URLs for ZFITTER and TOPAZ0. DNS resolution
  failed; this is negative evidence for old-host direct access only.

## Artifact

- Wrote
  `phase4_inference/input_recovery/outputs/zfitter_equivalent_source_recovery_20260524T.md`
  and
  `phase4_inference/input_recovery/outputs/zfitter_equivalent_source_recovery_20260524T.json`.
- The machine-readable output sets `source_candidate_found=true`,
  `implementation_activated=false`, `blocker_passes=false`,
  `phase4b_execution_authorized=false`, and `final_results_authorized=false`.
- The artifact explicitly distinguishes source candidates from activated
  implementations and preserves the non-passing blocker status.
