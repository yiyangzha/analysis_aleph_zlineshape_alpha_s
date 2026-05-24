# Phase 4b v6 Note Writer Session

## Process Limitations

- The repository process requires analysis subagents to be spawned with `model: "opus"`, but this tool interface does not expose a model override. I used the inherited model available in this session.
- This tool interface does not expose a dedicated Read tool. I used pixi-managed full-file alternatives (`pixi run py` or `pixi run python`) to read text and JSON inputs without chunked `cat`/`sed`/`head`/`tail` reads.
- `rg` is not installed in this environment. I used `find` for file inventory.

## Inputs Read

- `/sandbox/work/jfc/src/agents/note_writer.md`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v5.md`
- `phase4_inference/4b_partial/outputs/HADRONIC_LINESHAPE_GATE_v6.md`
- v6 result JSON files under `phase4_inference/4b_partial/outputs/results/`
- `methodology/analysis-note.md`
- `methodology/appendix-plotting.md`
- `phase4_inference/CLAUDE.md`

## Plan Before AN Text

Section structure:
- YAML title block updated to Phase 4b v6 status/downscope diagnostics.
- Abstract with explicit no-final-result, no-human-gate, and no-Phase-4c guard language.
- Change Log with a new top Phase 4b v6 entry.
- Current Scope and guard tables updated from v6 status JSON plus the current scope-status JSON.
- Fixed-Seed 10 Percent Mechanics retained from v5 where still current, sourced from `hadronic_phase4b_scope_status.json`.
- V6 Row-Level Candidate Inputs section with the twelve candidate rows and Table 21 validation-only language.
- V6 Generated-Before Denominator Semantics Audit section documenting near-peak support and scan-wide/final-efficiency failure.
- V6 Candidate Covariance and Reduced-Fit Diagnostics section documenting row-level covariance, full-covariance reduced toy fit, and poor diagnostic GoF without final-parameter claims.
- V6 Blocker and Downscope Status section with unblockability criteria, pass/fail status, and external input or formal downscope action.
- D19 and Forbidden Outputs retained as explicit guard section.
- Machine-Readable Sources and Reproduction/Handoff sections updated to v6.

Figures:
- Retain fixed-seed mechanics figures from v5: `partial_split_fraction_by_file.pdf`, `partial_hadronic_yields_by_scan_group.pdf`.
- Add required v6 figures: `hadronic_lineshape_v6_row_cross_sections.pdf`, `hadronic_lineshape_v6_table21_ratios.pdf`, `hadronic_lineshape_v6_covariance_correlation.pdf`, `hadronic_lineshape_v6_reduced_fit_residuals.pdf`, `hadronic_lineshape_v6_blocker_matrix.pdf`.
- All figure captions will be 2-5 interpretive sentences with pandoc-crossref labels.

Tables:
- Global guards from `hadronic_lineshape_gate_v6_status.json` and `hadronic_phase4b_scope_status.json`.
- Branch status table from `hadronic_phase4b_scope_status.json`.
- Fixed-seed split summary and scan-group rows from `hadronic_phase4b_scope_status.json`.
- Twelve row-level candidate input table from `hadronic_lineshape_row_inputs_v6.json`.
- Generated-before semantics table from `hadronic_lineshape_generated_before_semantics_v6.json`.
- Covariance and reduced-fit diagnostic tables from `hadronic_lineshape_covariance_v6.json` and `hadronic_lineshape_reduced_fit_v6.json`.
- Blocker/downscope table from `hadronic_lineshape_unblockability_matrix_v6.json` plus required external inputs.
- Machine-readable source inventory.

Change-log entries:
- v6 row-level candidate diagnostics added from executor commit `d4e01a6`.
- v6 denominator semantics audit added.
- v6 row-level covariance and reduced full-covariance toy diagnostic added.
- v6 formal-review-required downscope status added.
- no final local lineshape, lepton, `R_l`, `Gamma_l`, `N_nu`, alpha-s, D19, human-gate, Phase 4c, or full-data authorization.

Guardrails:
- Quote no final local `M_Z`, `Gamma_Z`, `sigma0_had`, local e/mu/tau, local `R_l`, local `Gamma_l`, local `N_nu`, alpha-s, or D19 thrust result.
- Treat Table 21 only as validation and never as calibration, tuning, luminosity, correction, efficiency, or fit input.
- This v6 note is concise by design: a diagnostic/status/downscope note, not the final Phase 4b human-gate AN.

## Draft Written

- Wrote `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v6.md`.
- Carried forward the fixed-seed 10 percent mechanics section from v5 only where the current v6/scope JSON still supports it.
- Replaced the v5 scan-aggregate candidate material with v6 row-level, semantics, covariance, reduced-fit, and blocker/downscope sections.
- Preserved explicit no-final-result, no-human-gate, and no-Phase-4c language throughout.

## Verification

- Ran a pixi-managed markdown/JSON sanity check with `pixi run py`.
- Verified all 7 referenced figure PDFs exist and are referenced by the note.
- Verified v6 guard fields remain false for human-gate readiness, Phase 4c authorization, and final-results authorization.
- Verified the note includes all 12 v6 row IDs and that all Table 21 calibration flags in the row JSON are false.
- Verified fixed external reference values from the reduced-fit JSON are not quoted in the note.
- Caption check: 7 figures; every figure caption has 2-5 sentences.
- Self-check metrics: 7 figures, 10 tables, 0 display equations, 12 row IDs represented.
- Ran `git diff --check`; no whitespace errors reported.
- No final results and no human-gate approval are claimed.
