# Phase 4a Critical Review: Corrected Scope

Reviewer: critical reviewer  
Date: 2026-05-23  
Governing template: `/sandbox/work/jfc/src/agents/critical_reviewer.md`  
Artifact under review: `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED.md` and `ANALYSIS_NOTE_4a_v2.{md,pdf}`

## Tooling and Compatibility Notes

- The repository requests subagents with `model: "opus"`, but this spawn/runtime exposes no opus override. This review records that compatibility limitation.
- No dedicated full-file Read tool is exposed here. I used complete-file shell reads, complete-file `perl -0ne` section extraction, and pixi-backed JSON parsers as fallback. `rg` is unavailable in this environment.
- PDF text extraction was attempted with `pdftotext`, `pixi run pdftotext`, `pdfinfo`, system PDF tools, and Python PDF libraries (`pypdf`, `PyPDF2`, `fitz`, `pdfminer`, `pdfplumber`); none were available. The PDF exists at 667143 bytes and `ANALYSIS_NOTE_4a_v2.log` showed no undefined-reference/error hits in the warning grep. The content review therefore uses the compiled source markdown/TeX/log plus machine-readable outputs.

## Verdict

ITERATE

The corrected-scope artifact is honest about the blocked hadronic-lineshape and local lepton/R_l/N_nu paths, and the nominal split closure itself passes. However, Phase 4a cannot PASS yet because the stress-test validation uses diagonal chi2 despite having a covariance object, the stress tests show unaddressed overcoverage, the alternative-method cross-check is evaluated with a covariance that contains the same method shift being tested, and Phase 4a traceability/published-overlay obligations are incomplete.

## Category A Findings

### A1. Stress-test validation violates the full-covariance chi2 rule and leaves overcoverage uninvestigated

Evidence:

- `phase4_inference/src/p4a_expected_thrust.py:366` constructs a `density_cov` for the weighted stress test, but `phase4_inference/src/p4a_expected_thrust.py:368` evaluates the stress-test result with `diagonal_chi2(diff, density_cov, drop_last=True)`.
- The AN explicitly reports the stress-test p-values as diagonal diagnostics: `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v2.md:327-336`. The four stress tests have chi2/ndf = 0.352, 0.356, 0.362, and 0.378 with p-values 0.957, 0.956, 0.953, and 0.946.
- Computing the pull RMS from `thrust_validation.json` gives 0.588, 0.594, 0.606, and 0.640 for the 5%, 10%, 20%, and 50% stress tests. These are all below the 0.7 overcoverage threshold in the Phase 4a methodology.
- The AN text at `ANALYSIS_NOTE_4a_v2.md:327-338` says the tests pass, but it does not identify overcoverage, identify a dominant source, or estimate the pull RMS without that source.

Why this blocks PASS:

Phase 4a methodology classifies diagonal-only chi2 with an available covariance as a statistical-method violation, and it makes overcoverage investigation mandatory when pull RMS is below 0.7. This is a current Phase 4a validation problem, not an upstream regression.

Required fix:

Recompute and report stress-test chi2 with the reduced full covariance, or document why no valid full covariance exists for the stress tests. Add an overcoverage discussion using the stress-test pull RMS values, identify whether MC statistics, method covariance, normalization, or another term drives the low pulls, and update `thrust_validation.json`, `INFERENCE_EXPECTED.md`, and `ANALYSIS_NOTE_4a_v2.md`.

## Category B Findings

### B1. The NNLS alternative-method PASS metric is partly tautological

Evidence:

- The code builds `method_cov_density = outer(method_shift_density, method_shift_density)` at `phase4_inference/src/p4a_expected_thrust.py:437`, adds it to `total_density_cov` at line 439, and then tests the same `method_shift_density` with `chi2_with_covariance(method_shift_density, total_density_cov, ...)` at line 463.
- The serialized result reports an extremely high p-value: `thrust_validation.json` has alternative-method chi2/ndf = 0.1039 and p = 0.999573. The AN repeats this at `ANALYSIS_NOTE_4a_v2.md:321`.
- A non-circular check using the statistical covariance from `thrust_expected_result.json` gives chi2 = 14.44 for rank 9, chi2/ndf = 1.60, p = 0.108, and maximum per-bin statistical pull = 2.66. That still passes, but it is not the number reported in the artifact.

Why this must be fixed:

Using the method shift as a covariance component is reasonable for the systematic budget. It is not an independent validation of agreement between the bin-by-bin and NNLS corrections. The current PASS statement tests the shift against an uncertainty that was partly defined by that same shift.

Required fix:

Report the NNLS comparison against a covariance independent of the method-shift outer product, such as the statistical closure covariance, and reserve the method-shift outer product for the total systematic covariance. The AN can still state the total-covariance pull, but it must not be the basis for the alternative-method validation PASS.

### B2. Phase 4a decision-label traceability is incomplete in the phase artifact and JSON

Evidence:

- `COMMITMENTS.md:15-35` contains D1-D21 with statuses.
- `commitment_status_phase4a.json` contains only D1, D2, D3, D8, D10, D13, D14, D16, D17, D18, and D20.
- The AN Appendix B similarly states it is a subset: `ANALYSIS_NOTE_4a_v2.md:514-532` lists only those 11 decisions.

Impact:

I did not find a silent violation of the omitted decisions. For example, D19 is described in the AN text and D21 is implemented in the published-input R_l rows. But the Phase 4a review protocol requires checking every Phase 1 decision label, and the phase-local machine-readable status omits 10 of 21 labels: D4, D5, D6, D7, D9, D11, D12, D15, D19, and D21.

Required fix:

Extend `commitment_status_phase4a.json`, `INFERENCE_EXPECTED.md`, and the AN appendix to cover all D1-D21 with status, evidence path, and whether the decision is resolved, blocked/downscoped, or carried forward. This is especially important for D11, D15, D19, and D21 because they are active in this corrected-scope Phase 4a artifact.

### B3. The Phase 4a AN lacks a numerical published thrust/reference overlay or documented failed extraction attempt

Evidence:

- Phase 1 requires the thrust branch to compare corrected thrust to cited event-shape predictions/references: `phase1_strategy/outputs/STRATEGY.md:352`.
- The AN comparison section says no local Z-pole lineshape pull can be made and then limits thrust comparison to method practice: `ANALYSIS_NOTE_4a_v2.md:396`.
- The expected thrust figure at `ANALYSIS_NOTE_4a_v2.md:360` compares corrected MC pseudo-data to validation truth, not to an independent published ALEPH/OPAL thrust distribution or event-shape prediction.

Impact:

The artifact correctly does not quote observed thrust or alpha_s, so this is not a false result claim. But Phase 4a methodology asks for a published overlay when published numerical results exist. For a corrected-scope thrust branch, the minimum needed before PASS is either a published/reference overlay at expected-result level or a concrete documented failed attempt to extract the published distribution.

Required fix:

Add a numerical published/reference thrust overlay with chi2 or a documented source-recovery failure with enough detail for the arbiter to accept deferral. Do not present same-MC validation truth as an independent physics comparison.

## Checks That Passed

- Hadronic lineshape status is honest: `hadronic_lineshape_status.json` has `fit_quoted = false` and `physics_results = {"M_Z": null, "Gamma_Z": null, "sigma0_had": null}`. The AN repeats this at `ANALYSIS_NOTE_4a_v2.md:364-376`.
- Local R_l/N_nu/R_l-based alpha_s are not overclaimed. `published_reference_quantities.json` has `R_l.local_independent_measurement = false`, `N_nu.status = not_computed_in_phase4a`, and `R_l_based_alpha_s.status = blocked`; the AN repeats the external-input-only classification at `ANALYSIS_NOTE_4a_v2.md:398-415`.
- The primary split closure is a real split closure, not same-sample algebra. The MC split is 365634 derivation pairs and 365372 validation pairs, and closure gives full-covariance chi2/ndf = 7.183/9 = 0.798 with p = 0.618 and max absolute pull = 1.589 from `thrust_validation.json`.
- Covariance diagnostics pass at readiness depth: `thrust_validation.json` reports statistical covariance rank 9 with PSD tolerance satisfied and positive-eigenvalue condition number 1173; the reduced total covariance has rank 9 and condition number 14373, well below 1e10.
- Systematic values are not arbitrary flat percentages. The systematics file has per-bin vectors for MC statistics, correction method, truth-tree semantics, and stress non-closure. The zero truth-tree semantic impact is documented as a blocker, not used to claim the semantic uncertainty is solved.
- AN numerical spot checks against JSON passed: selected data count 2889543, MC selected finite pairs 731006, response diagonal fraction 0.588961, closure p = 0.618, lineshape null fields, and alpha_s `quoted = false` all match the machine-readable outputs.
- `pixi run p4a-check` passed, and `pixi run lint-plots` reported no plotting violations in 19 plotting files.

## Regression Checklist

- Validation failures without remediation: no failed closure/stress test is reported, but A1 is a current-phase validation-method failure that must be fixed before PASS.
- Single systematic >80% of total uncertainty: correction-method variance is >80% of total variance in at least one bin, but the AN identifies it as the largest source and ties it to the broad response diagonal fraction 0.588961. No upstream regression is triggered from this alone.
- GoF toy inconsistency: no GoF toys exist at this Phase 4a readiness depth.
- Flat-prior/bin-exclusion trigger: not applicable; no flat-prior bin exclusion is used.
- Tautological validation: B1 identifies a current-phase tautological PASS metric for the NNLS cross-check; fix locally before accepting the validation claim.
- Visually identical independent distributions: no independent visual-identity claim accepted; truth-tree equality is explicitly treated as unresolved semantics.
- Result >30% from reference: no fitted Z-pole or alpha_s result is quoted.
- Fit chi2 identically zero: no lineshape fit is quoted.

## Final Status

ITERATE
