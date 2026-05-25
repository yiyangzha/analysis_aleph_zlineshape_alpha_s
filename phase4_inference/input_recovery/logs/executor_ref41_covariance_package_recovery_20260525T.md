# Executor Session Log: Ref. 41 Covariance Package Recovery

Date: 2026-05-25 UTC  
Session: `executor_ref41_covariance_package_recovery_20260525T`

## Milestones

- Started targeted Phase 4b input-recovery executor extension for the
  `full_fit_covariance` blocker.
- Recorded process limitation: repository instructions require subagents to
  use `model: "opus"`, but this API does not expose opus. This execution
  cannot claim opus compliance and must not soften standards because of that.
- Recorded process limitation: this interface exposes no Claude Read tool.
  Context inspection uses non-mutating full-file shell fallbacks and
  pixi-managed Python for structured checks. `rg` is unavailable locally.
- Read the executor role definition from `/sandbox/work/jfc/src/agents/executor.md`.
- Read prior blocker artifacts and reviews for the full covariance and Ref. 41
  recovery paths.
- Wrote plan:
  `phase4_inference/input_recovery/plan_ref41_covariance_package_recovery_20260525T.md`.
- Downloaded CDS record 647436 and attached Ref. 41 files into
  `/tmp/ref41_covariance_package_20260525T`; raw third-party files were not
  added to the repository.
- Downloaded auxiliary `xafits.ps.gz` from CDS record 647419 for cross-check
  context only. It was not substituted for Ref. 41.
- Verified gzip integrity for `ewnote.ps.gz`, `ewnote1.ps.gz`, and
  `xafits.ps.gz`.
- Extracted PostScript literal strings with pixi-managed Python because
  `ps2ascii` and Ghostscript were unavailable.
- Wrote small derived extracted text, table inventory, compact Ref. 41
  ZFITTER 6.23 fit-result correlations, derived published-fit covariance CSVs,
  and source manifest under
  `phase4_inference/input_recovery/outputs/ref41_covariance_package_20260525T/`.
- Decision: the actual Ref. 41 package is recovered, improving the blocker
  status beyond bibliographic/source-existence evidence. The package still
  does not pass `full_fit_covariance` because it does not establish a reviewed
  local compact-archive covariance with exact period/luminosity mapping,
  correction/background applicability, off-peak acceptance, and non-circular
  local row semantics.
- Wrote markdown artifact
  `phase4_inference/input_recovery/outputs/ref41_covariance_package_recovery_20260525T.md`.
- Wrote JSON artifact
  `phase4_inference/input_recovery/outputs/ref41_covariance_package_recovery_20260525T.json`.
- Ran pixi-managed JSON guard. Result: `JSON_GUARD_PASS`; all 32
  authorization flags are false, provenance labels are within the allowed set,
  source and derived paths exist, and `current_passes=false`.
- Ran `git diff --check`. Result: PASS with no output.
- No commit was made, per orchestrator instruction.
