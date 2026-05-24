# Critical Re-review: Phase 4a Hadronic Applicability Diagnostic

Review scope: targeted re-review of commit `ffdb45c` (`fix(phase4): harden hadronic applicability diagnostics`) against the two Category B findings in `phase4_inference/4a_expected/review/critical/hadronic_applicability_critical_review_20260524T.md`.

Verdict: **PASS for this diagnostic only**. The two prior Category B findings are resolved, and I find no new Category A or B findings in the targeted hadronic applicability diagnostic. This verdict does **not** approve Phase 4b, Phase 4c, human-gate presentation, full-data unblinding, or any final lineshape fit.

## Process Limitations

- Repository instructions require subagents to run with `model: "opus"`, but this execution interface exposes no opus override. I proceeded under the inherited model and recorded this limitation in the session log.
- No dedicated Read tool is exposed in this interface. I used complete-file shell reads plus focused line-number inspection and pixi-backed structured checks.

## Re-reviewed Category B Findings

### B1. `p4a-check` now scans `HADRONIC_APPLICABILITY.md`

Status: **resolved**.

Evidence:

- `phase4_inference/src/check_expected_artifact.py` defines the forbidden result patterns for final `M_Z`, `Gamma_Z`, `sigma0_had`, local `R_l`, local `N_nu`, local `R_l` alpha_s, local lepton cross sections/rates/yields/results, and related `sigma_ee/mumu/tautau` forms at lines 46-55.
- The reusable scanner `scan_forbidden_result_claims(path)` reads the target file and raises on matching patterns at lines 59-66.
- The checker now calls `scan_forbidden_result_claims(ARTIFACT)` and `scan_forbidden_result_claims(HADRONIC_APPLICABILITY)` at lines 180-181, so the hadronic applicability markdown is covered.
- The checker also requires applicability-specific blocked-status phrases at lines 199-208, including final `M_Z`/`Gamma_Z`/`sigma0_had`, local lepton-channel, local `R_l`, local `N_nu`, local `R_l` alpha_s, `No D19 thrust`, and `not final`.
- My direct regex probe reported `HADRONIC_APPLICABILITY.md forbidden_hits 0` and `INFERENCE_EXPECTED.md forbidden_hits 0`.
- `pixi run p4a-check` passed and printed `Phase 4a forbidden-result consistency check passed`.

### B2. Diagnostic pull uncertainties include published luminosity uncertainty

Status: **resolved**.

Evidence:

- `phase4_inference/src/p4a_hadronic_applicability.py` now extracts ALEPH Table 4 row luminosity uncertainty from `published_scan_point.stat_error_per_mil` and converts it to a relative uncertainty at lines 95-99.
- `local_rate_uncertainty(...)` accepts `luminosity_rel_unc` at lines 102-108 and appends `luminosity_rel_unc**2` to the variance terms at lines 111-115.
- `rate_row(...)` computes `luminosity_rel_unc`, includes it in `local_unc`, and carries that uncertainty into the pull denominator through `combined_unc = math.hypot(local_unc, reference_unc)` at lines 132-140 and `pull_diagonal_diagnostic` at line 176.
- The JSON formula now describes the pull denominator as including `local_diagonal_count_efficiency_luminosity_uncertainty_nb` at line 350, and the uncertainty assumptions explicitly state that ALEPH Table 4 `stat_error_per_mil` is used where available at lines 352-358.
- Structured output check: `rate_rows = 60`; `rows_with_lumi_rel_unc = 50`; luminosity statuses are `included_table4_stat_error_per_mil` and `missing_table4_stat_error_per_mil_diagnostic_only`; sample rows carry `1.8 -> 0.0018` for `1992:lcal`.
- The generated artifact describes the luminosity uncertainty treatment at `HADRONIC_APPLICABILITY.md` lines 35-43.

## Scope and Blocker Checks

- The diagnostic remains non-final. `HADRONIC_APPLICABILITY.md` says it is a non-final diagnostic and does not quote final `M_Z`, `Gamma_Z`, or `sigma0_had` at lines 5-10.
- The conclusion remains blocker-preserving: `diagnostic_conclusion = no_local_candidate_clears_semantic_review`, and the artifact states this does not remove blockers at lines 12-16.
- The generated JSON records `fit_quoted = false`, `physics_results = {"Gamma_Z": null, "M_Z": null, "sigma0_had": null}`, and `calibration_from_table21 = false`.
- No final `M_Z`, `Gamma_Z`, `sigma0_had`, local lepton, local `R_l`, local `N_nu`, or local `R_l` alpha_s result is quoted. The artifact explicitly states that no D19 thrust, observed thrust, Phase 4b/4c thrust, local lepton-channel, local `R_l`, local `N_nu`, or local `R_l` alpha_s path is revived at lines 94-100.
- D19 remains blocked. `d19_thrust_status.json` has `status = unsupported_downscope_required`; `phase4c_thrust_status.json` has `blocked_by_d19_thrust_status = True`; `phase4c_hadronic_status.json` has `phase4c_hadronic_status = not_authorized_until_phase4b_hadronic_gate`.
- The diagnostic result remains incompatible rather than promoted: model summaries show independent rows = 10 for each candidate, mean ratios of 0.8742, 1.1032, 0.8742, 0.8742, and 0.8282, and max diagonal pulls of 156.70, 102.05, 156.70, 156.70, and 187.43. All statuses are `incompatible_or_requires_additional_acceptance_semantics`.
- Remaining blockers are still listed in the artifact at lines 84-92, including active covariance and the ISR-convoluted Breit-Wigner implementation.

## Plot and Check Results

- `phase4_inference/src/plot_p4a_hadronic_applicability.py` uses `figsize=(10, 10)`, `sharex=True`, and `fig.subplots_adjust(hspace=0)` at lines 60-68.
- The plot passes explicit `yerr` for the Table 21 reference, candidate rates, and ratio panel at lines 74-82 and 101-119.
- The ratio label is now `Candidate / Table 21` at line 122, matching the diagnostic/reference-only framing.
- The figure files exist: `hadronic_applicability_cross_sections.pdf` is 30126 bytes and the PNG is 141786 bytes. Visual inspection found no text collisions or hidden diagnostic outliers.
- `pixi run p4a-check` passed.
- `pixi run p4b-check` passed.
- `pixi run lint-plots` passed with `No plotting violations found in 31 file(s).`
- `git diff --check` passed with no output.

## Category A Findings

None.

## Category B Findings

None.

## Category C Suggestions

None for this targeted re-review.

## Scope Boundary

This PASS applies only to the targeted Phase 4a hadronic applicability diagnostic after the two prior Category B fixes. Phase 4b, Phase 4c, human-gate approval, full-data unblinding, final `M_Z`/`Gamma_Z`/`sigma0_had` fits, local lepton-channel quantities, local `R_l`, local `N_nu`, local `R_l` alpha_s, and D19 thrust continuation remain unapproved.
