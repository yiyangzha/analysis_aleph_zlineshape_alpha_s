# Phase 4b v5 Hadronic Gate Note Writer Session

## Plan

- Start from `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v4.md` and preserve the status-only framing, no-final-result guards, D19 downscope, and Phase 4c/full-unblinding block.
- Add a new Phase 4b v5 Change Log entry for commits `5d12f0e` and `d7deb40`, emphasizing that the package remains diagnostic and is not a human-gate approval package.
- Add generated-before scan-aggregate candidate content from `hadronic_lineshape_scan_group_inputs.json`: low/peak/high candidate cross sections, Table 21 validation reference, ratio, pull, provenance, and `table21_used_for_calibration=false`.
- Add the gate-status blockers from `hadronic_lineshape_gate_status.json`, including the generated-before denominator semantic-review blocker, incomplete covariance, off-peak acceptance, period/luminosity mapping, and toy ISR-model blocker.
- Reference the new hadronic gate figures that exist on disk: `candidate_hadronic_scan_group_cross_sections.pdf`, `candidate_hadronic_covariance_correlation.pdf`, and `candidate_hadronic_fit_residuals.pdf` with captions that mark them candidate-only/non-final.
- Preserve the v4 split/yield mechanics figures because they remain the only passing 10 percent mechanics validation.
- Verify figure references, run `pixi run p4b-check`, run `git diff --check`, append a brief experiment-log entry, and commit conventionally.

## Required Context Read

- Read `/sandbox/work/jfc/src/agents/note_writer.md` and used it as the governing prompt template.
- Read `prompt.md`, `phase4_inference/CLAUDE.md`, `methodology/analysis-note.md`, and `methodology/appendix-plotting.md`.
- Read `HADRONIC_LINESHAPE_GATE.md`, `INFERENCE_PARTIAL.md`, `ANALYSIS_NOTE_4b_v4.md`, the v4 arbiter, the required hadronic gate JSON files, and recent `experiment_log.md` entries.
- Checked commit summaries for `5d12f0e` and `d7deb40`.

## Process Limitations

- Repository instructions require analysis subagents to run with `model: "opus"`, but this spawn interface exposes no model override. This session proceeds under the inherited model and records the limitation here as requested.
- The interface exposes no dedicated Read tool, and `rg`/`jq` are not available in the local shell. Required files were read with non-mutating shell commands; JSON values were taken directly from the checked-in JSON text artifacts.

## Figure Inventory Classification

- Required in this v5 status note: `partial_split_fraction_by_file.pdf`, `partial_hadronic_yields_by_scan_group.pdf`, `candidate_hadronic_scan_group_cross_sections.pdf`, `candidate_hadronic_covariance_correlation.pdf`, and `candidate_hadronic_fit_residuals.pdf`.
- Optional/excluded for this status note: legacy D19 thrust audit figures beyond the split/yield mechanics figures. They remain available in v4 and `INFERENCE_PARTIAL.md`, but v5 does not use them as current-scope validation because D19 is `unsupported_downscope_required`.
- Optional/excluded for this status note: broad Phase 2, Phase 3, and Phase 4a selection/systematics figures. They are not necessary for this concise diagnostic update and are covered by earlier AN versions.

## Draft Complete

- Wrote `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v5.md`.
- The note explicitly states that v5 is not a human-gate approval package, Phase 4c and full unblinding remain unauthorized, no final local `M_Z`, `Gamma_Z`, or `sigma0_had` is quoted, D19 remains `unsupported_downscope_required`, local lepton/`R_l`/`Gamma_l`/`N_nu`/alpha-s results are not fabricated, Table 21 is validation-only, and the toy fit has `fit_triviality_alarm=true`.
- Figure existence check passed for all five referenced PDFs.
- Guard-language smoke check found the expected no-final-result and candidate-only language.
- `pixi run p4b-check` passed.
- `git diff --check` passed.

## Numerical Consistency Check

- Verified the key generated-before scan-aggregate values against `hadronic_lineshape_scan_group_inputs.json`: 3 candidate cross sections, 3 candidate uncertainties, 3 Table 21 references, 3 Table 21 uncertainties, 3 ratios, 3 pulls, 3 selected counts, 3 luminosities, and 3 luminosity-weighted `sqrt(s)` values.
- Verified gate and fit guards against `hadronic_lineshape_gate_status.json`, `hadronic_lineshape_fit_diagnostic.json`, and `hadronic_phase4b_scope_status.json`.
- Inconsistencies found and corrected: 0.
