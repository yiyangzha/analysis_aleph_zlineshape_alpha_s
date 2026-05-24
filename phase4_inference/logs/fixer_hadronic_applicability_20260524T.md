## 2026-05-24 UTC - Hadronic applicability fixer start

- Fixer role started from `agents/fixer.md` for the targeted Phase 4a hadronic applicability review iteration.
- Process limitation: repository instructions require subagents to run as `model: "opus"`, but this execution tool exposes no opus selector. This fixer proceeds under the inherited model.
- Tooling limitation: no dedicated Read tool is exposed and `rg` is unavailable; complete-file shell reads and grep/find fallbacks are used. Analysis scripts will be run only through pixi.
- Findings to resolve: harden `p4a-check` so it scans `HADRONIC_APPLICABILITY.md` for forbidden final/local result quotes, and include ALEPH Table 4 published luminosity statistical uncertainty in diagnostic rate pulls where available.
- Scope guard: no final `M_Z`, `Gamma_Z`, `sigma0_had`, local lepton-channel quantity, local `R_l`, local `N_nu`, local `R_l` alpha_s, or D19 continuation will be activated or quoted.

- Code edits completed: `check_expected_artifact.py` now scans `HADRONIC_APPLICABILITY.md` for forbidden final/local result quotes and requires explicit blocked-status phrases; `p4a_hadronic_applicability.py` now includes ALEPH Table 4 luminosity `stat_error_per_mil` in the local diagonal uncertainty when present and labels missing row uncertainties; plot ratio label changed to `Candidate / Table 21`.
- Verification checkpoint: `pixi run p4a-hadronic-applicability` regenerated JSON, CSV, markdown, and figure outputs. `pixi run p4a-check` passed with the new applicability markdown scan active. `pixi run p4b-check` and `pixi run lint-plots` passed. `pixi run d19-thrust-downstream-gate` failed as expected with `D19 unsupported_downscope_required`.
- Diagnostic result after luminosity propagation: conclusion remains `no_local_candidate_clears_semantic_review`. Mean ratios are unchanged; max diagonal pulls are reduced to 156.70 for archive/ISR/paired candidates, 102.05 for generated-before, and 187.43 for raw selected rate. Covariance status remains `missing_full_covariance_diagonal_diagnostic_only`.
- Neighborhood check: inspected the same rate-row uncertainty region and propagated the new luminosity status fields into JSON and CSV; rows with missing Table 4 `stat_error_per_mil` are labelled `missing_table4_stat_error_per_mil_diagnostic_only`. Plot-label Category C was low-risk and was applied.
- Final whitespace and guard verification: synthetic forbidden-result probe was rejected by the new scanner, and `git diff --check` passed after log cleanup.
