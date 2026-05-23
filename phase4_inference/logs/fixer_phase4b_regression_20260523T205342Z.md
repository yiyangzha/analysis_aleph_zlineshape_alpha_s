# Phase 4b Regression Fixer Session

Session: `fixer_phase4b_regression_20260523T205342Z`  
Date: 2026-05-23  
Role: fixer  

## Compatibility Limitation

The analysis instructions require subagents to run with `model: "opus"`, but
this execution environment exposes no `opus` selector. This fixer is proceeding
with the inherited model under the user's explicit process note.

## Approved Scope

- Preserve the fixed-seed 10 percent split exactly: seed `2026052304`,
  fraction `0.10`, and hash method
  `blake2b_digest64_seed_file_entry_run_event`.
- Add fixed-partition Phase 4b thrust diagnostics using only the already
  unblinded 10 percent event keys.
- Keep `all_scan` labelled as a cross-check only.
- Do not retune correction factors, covariance, systematic sizes, binning, or
  fit range after seeing 10 percent data.
- Do not produce full-data, Phase 4c, local lepton-channel, local `R_l`, local
  `N_nu`, local `R_l` alpha-s, or count-derived luminosity outputs.

## Progress

- Approved plan received. Starting with partition diagnostics and serialization
  before plot, artifact, and AN propagation.
- Partition diagnostic serialization implemented in
  `phase4_inference/src/p4b_partial_data.py`.
- Verification: `pixi run p4b-partial` regenerated fixed-seed outputs with
  unchanged selected-key digest `835d24b1caca6aa95fc5ad0ad5caa19c`.
- Primary D19-aligned partition is now `peak`; `all_scan` is serialized as
  cross-check only. Peak and 1994-near-peak diagnostics still fail the
  predeclared chi2/p-value criteria, which points to escalation beyond a pure
  scan-inclusive aggregation mistake.
- Verification before checkpoint commit: `pixi run p4b-check` passed and
  `git diff --check` passed.
- Checkpoint committed as `35c51d3` (`fix(phase4b): add thrust partition
  diagnostics`).
- Plot/artifact/checker propagation completed. Existing primary thrust figures
  now show the `peak` partition, `all_scan` is plotted separately as a
  cross-check, partition chi2 and whitened-residual figures were added, and
  the pull legend was moved away from the +3 line.
- `INFERENCE_PARTIAL.md` and `check_partial_artifact.py` now require the D19
  partition scope, no-tuning metadata, partition arrays, and
  `partial_thrust_partition_diagnostics.json`.
- Verification for this group passed: `pixi run py -m py_compile` on changed
  scripts, `pixi run p4b-plots`, `pixi run p4b-artifact`,
  `pixi run p4b-check`, `pixi run lint-plots`, and `git diff --check`.
- Non-destructive `ANALYSIS_NOTE_4b_v2.{md,tex,pdf,log}` produced. The note
  propagates the D19 partition scope, no-tuning metadata, peak/all-scan
  figures, partition chi2 table, covariance-component diagnostics, and
  whitened-residual diagnostics.
- PDF build path used pandoc, `postprocess_tex.py`, deterministic table-caption
  repair, and Tectonic. The log records 45 pages, no undefined references or
  citations, no fatal errors, and seven non-fatal overfull boxes from compact
  source-summary table rows.
- Final scoped verification passed: `pixi run p4b-check`,
  `pixi run lint-plots`, and `git diff --check`.
