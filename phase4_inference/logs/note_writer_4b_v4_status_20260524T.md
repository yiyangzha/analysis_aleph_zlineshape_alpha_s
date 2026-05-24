# Phase 4b v4 Status Note Writer Session

## Plan

- Governing prompt: use `/sandbox/work/jfc/src/agents/note_writer.md`; this interface exposes no `model: "opus"` override, so this session cannot enforce the repository's required subagent model selection.
- Scope: produce `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v4.md` as a status-only Phase 4b note, not a human-gate approval package.
- Inputs: read the required prompt, Phase 4 instructions, methodology, Phase 4a v4 note/status/review, Phase 4b inference/status JSONs, Phase 4b v3 note/review, and experiment log.
- Structure: preserve the compact status-note pattern from v3, update the accepted scope to Phase 4a v4 and the Phase 4b hadronic status guard, and include a short v4 Change Log.
- Tables: build status/guard, 10% split/yield mechanics, scan-group yields, provenance, and remaining-blocker tables using JSON values only.
- Figures: reference only existing Phase 4b figure PDFs, especially `partial_split_fraction_by_file.pdf` and `partial_hadronic_yields_by_scan_group.pdf`, after verifying they exist.
- Constraints: do not quote final local `M_Z`, `Gamma_Z`, `sigma0_had`, local e/mu/tau quantities, local `R_l`, local `Gamma_l`, local `N_nu`, local `R_l` alpha_s, or thrust alpha_s; retain D19 as `unsupported_downscope_required`; state Phase 4c/full unblinding remain unauthorized.
- Checks: verify figure references, run `pixi run p4b-check`, run `git diff --check`, append `experiment_log.md`, and commit with a conventional commit.

## Input Read Milestone

- Read the required role, prompt, Phase 4 instructions, analysis-note and plotting methodology, Phase 4b executor artifact, Phase 4b v3 note/review, Phase 4a v4 note/review, status JSONs, and experiment log using complete-file reads or structured JSON reads through `pixi run -- python`.
- Current controlling source is `phase4_inference/4b_partial/outputs/results/hadronic_phase4b_scope_status.json`: it sets `status_only=true`, `human_gate_package_ready=false`, `phase4c_authorized=false`, `final_results_authorized=false`, and validates only the fixed-seed 10 percent hadronic split/yield mechanics.
- Existing figure inventory includes the two current-scope hadronic mechanics figures required for v4: `partial_split_fraction_by_file.pdf` and `partial_hadronic_yields_by_scan_group.pdf`.

## Draft and Verification Milestone

- Wrote `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v4.md` as a compact status-only update, not a human-gate approval package.
- Preserved the explicit forbidden-output boundary: no final local `M_Z`, `Gamma_Z`, `sigma0_had`, local e/mu/tau channels, local `R_l`, local `Gamma_l`, local `N_nu`, local alpha-s, or thrust alpha-s is quoted.
- Figure reference check passed: 2 markdown figure references, both existing under `phase4_inference/4b_partial/outputs/figures/`.
- Verification passed: `pixi run p4b-check` and `git diff --check`.
