# Plan: Ref. 41 Covariance Package Recovery Extension

Date: 2026-05-25 UTC  
Session: `executor_ref41_covariance_package_recovery_20260525T`  
Scope: targeted Phase 4b input-recovery executor extension for the
`full_fit_covariance` blocker.

## Process Limitations

- Repository instructions require analysis subagents to use `model: "opus"`.
  This API does not expose opus to the orchestrator/executor surface, so this
  execution cannot claim opus compliance. This limitation will be recorded in
  the session log, markdown artifact, JSON artifact, and `experiment_log.md`.
- This interface does not expose the Claude Read tool. I will use
  non-mutating full-file shell fallbacks for context inspection and
  pixi-managed Python for structured checks. `rg` is also unavailable locally,
  so `find`/shell fallbacks are used for file discovery.
- No commit will be made. The orchestrator will review and commit.

## Inputs To Read

- Executor role definition:
  `/sandbox/work/jfc/src/agents/executor.md`.
- Prior full covariance extension and review:
  `phase4_inference/input_recovery/outputs/full_covariance_extension_20260525T000000Z.md`
  and `.json`, plus
  `phase4_inference/input_recovery/review/critical/full_covariance_extension_critical_review_20260525T000000Z.md`.
- Prior Ref. 41 period/covariance recovery and review:
  `phase4_inference/input_recovery/outputs/ref41_period_covariance_recovery_20260524T.md`
  and `.json`, plus
  `phase4_inference/input_recovery/review/critical/ref41_period_covariance_recovery_critical_review_20260524T.md`.
- Phase 4b readiness rollup:
  `phase4_inference/4b_partial/outputs/PHASE4B_INPUT_RECOVERY_READINESS_ROLLUP_20260525T001341Z.md`
  and the available machine-readable rollup under
  `phase4_inference/4b_partial/outputs/results/phase4b_input_recovery_readiness_rollup_20260525T001341Z.json`.

## Retrieval Plan

1. Create a documented temporary source cache under `/tmp` for raw third-party
   downloads, because this repository has no established source-cache
   directory and the requested raw CDS files are external source material.
2. Download or probe the exact CERN CDS record and attached files:
   - `https://cds.cern.ch/record/647436`
   - `https://cds.cern.ch/record/647436/files/ewnote.ps.gz?version=1`
   - `https://cds.cern.ch/record/647436/files/ewnote1.ps.gz?version=1`
   - `https://cds.cern.ch/record/647436/files/ewnote.txt?version=1`
   - `https://cds.cern.ch/record/647436/files/ewnote1.txt?version=1`
3. If time permits, probe the auxiliary cross-check source without using it as
   a substitute for Ref. 41:
   `https://cds.cern.ch/record/647419/files/xafits.ps.gz?version=1`.
4. Record HTTP status, final URL, byte size, SHA256 checksum, and extraction
   method for each retrieved file.

## Extraction Plan

1. Prefer CDS text attachments for transcription. If text files are missing or
   incomplete, decompress PostScript files and extract text using available
   non-mutating command-line tools, recording extraction quality.
2. Search extracted text for systematic-error tables, correlation matrices,
   covariance matrices, cross-section/asymmetry row definitions, units, fit
   input semantics, and final fit covariance semantics.
3. Produce small derived JSON/CSV inventories under
   `phase4_inference/input_recovery/outputs/ref41_covariance_package_20260525T/`.
   Do not place large raw third-party downloads in the repository.

## Decision Plan

Compare recovered Ref. 41 contents against the blocker contract:

- Does it provide final fit covariance?
- Does it provide cross-section/asymmetry covariance?
- Does it provide systematic correlations?
- Does it provide row definitions and units?
- Does it solve only published-fit covariance, or also the local compact
  archive covariance?
- Does it still leave local period/luminosity mapping unresolved?

The blocker may pass only if the recovered evidence satisfies the full
non-circular hadronic lineshape likelihood contract. Otherwise, keep all
authorization flags false and assign the most conservative non-passing status.

## Required Outputs

- Session log:
  `phase4_inference/input_recovery/logs/executor_ref41_covariance_package_recovery_20260525T.md`
- Markdown artifact:
  `phase4_inference/input_recovery/outputs/ref41_covariance_package_recovery_20260525T.md`
- JSON artifact:
  `phase4_inference/input_recovery/outputs/ref41_covariance_package_recovery_20260525T.json`
- Small derived tables:
  `phase4_inference/input_recovery/outputs/ref41_covariance_package_20260525T/`
- Concise append to `experiment_log.md`.

## Self-Checks

- Run a pixi-managed JSON guard confirming authorization flags are false,
  provenance labels are allowed, source/derived paths exist, and no final
  physics result is authorized.
- Run `git diff --check`.
