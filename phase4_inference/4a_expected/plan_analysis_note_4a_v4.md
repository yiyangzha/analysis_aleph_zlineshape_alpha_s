# Phase 4a Note Writer Plan: ANALYSIS_NOTE_4a_v4

Session timestamp: 2026-05-24T13:04:43Z

## Process Limitations

- Repository instructions require all subagents to run with `model: "opus"`, but this spawn interface exposes no model override. I cannot verify or set `opus`; this limitation is recorded here, in the session log, and in the final response.
- The role definition instructs subagents to use a dedicated Read tool. This interface exposes shell execution but no Read tool; I read artifacts from disk without reading raw ROOT data files and used `pixi run py` only for JSON inspection.

## Inputs Read

- `prompt.md`
- `phase4_inference/CLAUDE.md`
- `/sandbox/work/jfc/src/agents/note_writer.md`
- `/sandbox/work/jfc/src/methodology/analysis-note.md`
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v3.md`
- `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED.md`
- Reviewed hadronic contracts: `HADRONIC_CONTINUATION.md`, `HADRONIC_APPLICABILITY.md`, `HADRONIC_PERIOD_MAPPING.md`, `HADRONIC_ISR_MODEL_CONTRACT.md`, `HADRONIC_COVARIANCE_CONTRACT.md`, `HADRONIC_CORRECTION_CONTRACT.md`, and `HADRONIC_OFFPEAK_ACCEPTANCE.md`
- Machine-readable JSON under `phase4_inference/4a_expected/outputs/results/` and hadronic contract JSON sidecars under `phase4_inference/4a_expected/outputs/`
- Figure inventory under Phase 2, Phase 3, and Phase 4a output figure directories

## AN Section Structure

The v4 note will preserve the existing v3 section structure rather than rewrite the whole document:

1. Abstract
2. Change Log
3. Introduction
4. Data Samples
5. Event Selection
6. Corrections and Unfolding
7. Systematic Uncertainties
8. Statistical Method and Validation
9. Results
10. Comparisons
11. Published Thrust Reference Recovery
12. Cross-Checks
13. Limitations and Open Issues
14. Reproducibility and Code
15. Conclusions and Next Stage
16. Appendices

## Planned v4 Changes

- Add a Phase 4a v4 Change Log entry summarizing hadronic run-period/source recovery, covariance contract, ISR model contract, correction/background applicability contract, off-peak acceptance contract, exact external-source requests, and phase-transition guards.
- Preserve corrected scope: independent four-channel reproduction and local e/mu/tau, local `R_l`, local `Gamma_l`, local `N_nu`, and local `R_l` alpha_s remain blocked; hadronic lineshape preparation remains active; D19 thrust remains `unsupported_downscope_required`.
- Keep final `M_Z`, `Gamma_Z`, `sigma0_had`, local `R_l`, local `N_nu`, and local alpha-s unquoted.
- Make provenance explicit across archived data, MC, published external input, and theory input.
- Integrate contract tables using numbers from JSON only:
  - hadronic contract readiness
  - phase-transition guards
  - covariance components
  - correction/off-peak blocker status
  - exact external-source requests
- Add source/readiness-contract prose where a contract has no new figure.

## Figure Plan

Keep v3 figure references and add only figures already produced and relevant to the reviewed hadronic contracts:

- Required existing figures retained from v3: selection, diagnostic, thrust audit, covariance, and hadronic readiness figures already referenced.
- Additional hadronic contract figures available and relevant:
  - `figures/hadronic_applicability_cross_sections.pdf`
  - `figures/hadronic_period_mapping_archive_fraction.pdf`
- No figure is invented for the ISR, covariance, correction, or off-peak contracts when the artifact is a source/readiness contract only.

## Results Tables Needed

- Existing v3 tables retained.
- New concise v4 tables:
  - `tbl:hadronic-contract-readiness-v4`
  - `tbl:phase-transition-guards-v4`
  - `tbl:hadronic-covariance-components-v4`
  - `tbl:correction-offpeak-blockers-v4`
  - `tbl:external-source-requests-v4`

## Systematic Sources

The v4 update does not add or activate a new systematic source for a final fit. It documents preparation-level covariance and correction/background contracts. The prior thrust systematic subsections remain audit history only after D19 downscope.

## Sample Inventory Tables

The existing data, MC, input-provenance, and scan-group inventories remain the sample inventory. v4 will add contract readiness tables rather than overwrite the sample inventory.

## Self-Check Plan

- Verify no final Z-pole or local `R_l`/`N_nu`/alpha-s result is quoted as a local result.
- Count display equations, figure references, tables, and comparison statements.
- Run `pixi run p4a-check`.
- Run `git diff --check`.
- Commit with a conventional commit message.
