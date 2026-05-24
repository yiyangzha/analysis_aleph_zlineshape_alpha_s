# Phase 4a Regression Ticket From Phase 4b v2 Validation

Date: 2026-05-24 UTC  
Investigator session: `investigator_phase4a_from_4b_v2_20260523T`  
Triggering phase: Phase 4b fixed-seed 10 percent validation, v2  
Triggering verdict: `REGRESS(4a)` in `phase4_inference/4b_partial/review/arbiter/phase4b_arbiter_v2_20260523T.md`  
Origin phase to fix first: **Phase 4a response/covariance modeling**  
Process limitation: repository instructions require subagents to use `model: "opus"`, but this tool invocation exposes no model override. This limitation is recorded here and in the logs.

## 1. Origin

The next origin phase to fix is Phase 4a response/covariance modeling. The Phase 4b v2 arbiter found that the original D19 sample-scope problem is fixed: the primary Phase 4b thrust validation now uses the `peak` partition, while `all_scan` is retained only as a cross-check. The remaining validation failure is therefore not explained by scan-inclusive nominal use.

The v2 evidence is:

- `phase4_inference/4b_partial/outputs/results/partial_validation_comparisons.json` sets `primary_partition = "peak"` and `status = "review_required_chi2_alarm"`.
- The primary `peak` comparison gives chi2/ndf = 35.54895677015289/9 = 3.9498840855725437, p = 4.7657858758371144e-05, max abs pull = 3.0181394759920512, pull RMS = 1.6181714745188653, two bins with abs pull > 2, and one bin with abs pull > 3.
- The response-matched `1994_near_peak` diagnostic also fails: chi2/ndf = 38.14345019943581/9 = 4.238161133270646, p = 1.642807796952022e-05, pull RMS = 1.6752754796388962, and three bins with abs pull > 2.
- The `all_scan` comparison remains failing but is no longer nominal: chi2/ndf = 34.80062217311449/9 = 3.866735797012721, p = 6.460567728202473e-05.
- The no-tuning metadata in `partial_thrust_partition_diagnostics.json` records that no correction factors, covariance, systematic sizes, binning, or fit ranges were changed after seeing the 10 percent data.

This distinguishes the current regression from the earlier Phase 4b D19 issue. The Phase 4b sample-definition/application fix was implemented and tested. Because both `peak` and `1994_near_peak` still fail, the next required audit is the Phase 4a model that supplies the frozen correction factors, response, expected reference, and covariance to Phase 4b.

Cascade to Phase 3 only if the Phase 4a audit shows that the residual is already a detector-level branch, selection, sample-composition, or data/MC modeling problem rather than a response/covariance construction problem.

## 2. Impact Trace

### Phase 4a artifacts affected

These Phase 4a products are invalid for downstream approval until the response/covariance regression is resolved and reviewed:

- `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED.md`
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v3.md`
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v3.tex`
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v3.pdf`
- `phase4_inference/4a_expected/outputs/results/thrust_expected_result.json`
- `phase4_inference/4a_expected/outputs/results/thrust_validation.json`
- `phase4_inference/4a_expected/outputs/results/thrust_systematics.json`
- `phase4_inference/4a_expected/outputs/results/commitment_status_phase4a.json`, if D19/D20/D17 status changes

Phase 4a figures that must be regenerated if any response, correction, covariance, or validation number changes:

- `thrust_response_matrix.{pdf,png}`
- `thrust_correction_factors.{pdf,png}`
- `thrust_covariance_correlation.{pdf,png}`
- `thrust_expected_distribution.{pdf,png}`
- `thrust_closure_pulls.{pdf,png}`
- `thrust_stress_tests.{pdf,png}`
- `thrust_systematic_impacts.{pdf,png}`
- `figure_captions.json`

The hadronic-lineshape readiness material can be reused unless the fixer changes shared input-provenance/status tables. The upstream Phase 2/3 diagnostic figures copied into the Phase 4a note can be reused unless the cascade reaches Phase 3.

### Phase 4b artifacts affected

These Phase 4b v2 products cannot be used as a PASS package or human-gate approval package:

- `phase4_inference/4b_partial/outputs/INFERENCE_PARTIAL.md`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v2.md`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v2.tex`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v2.pdf`
- `phase4_inference/4b_partial/outputs/results/partial_thrust_data_result.json`
- `phase4_inference/4b_partial/outputs/results/partial_validation_comparisons.json`
- `phase4_inference/4b_partial/outputs/results/partial_covariance_diagnostics.json`
- `phase4_inference/4b_partial/outputs/results/partial_thrust_partition_diagnostics.json`
- `phase4_inference/4b_partial/outputs/results/partial_commitment_status.json`, if upstream commitment status changes
- `phase4_inference/4b_partial/outputs/arrays/partial_thrust_arrays.npz`

Phase 4b figures that must be regenerated after the Phase 4a fix:

- `partial_detector_thrust_data_mc_ratio.{pdf,png}`
- `partial_corrected_thrust_vs_expected.{pdf,png}`
- `partial_corrected_thrust_pulls.{pdf,png}`
- `partial_covariance_correlation.{pdf,png}`
- `partial_partition_chi2_summary.{pdf,png}`
- `partial_whitened_residuals_peak.{pdf,png}`
- `partial_all_scan_detector_thrust_data_mc_ratio.{pdf,png}`
- `partial_all_scan_corrected_thrust_vs_expected.{pdf,png}`
- `partial_all_scan_corrected_thrust_pulls.{pdf,png}`
- `partial_whitened_residuals_all_scan.{pdf,png}`

The two whitened-residual figures also have a local plot-validation Category A issue: legend/text overlap with the ALEPH/Open Data/top label area. This is not the physics origin of the regression, but it must be fixed before any fresh Phase 4b PASS.

### Reusable components

Reuse the following unless the Phase 4a audit explicitly invalidates them:

- The fixed 10 percent split seed `2026052304`, BLAKE2b event-key hash method, selected-key digest `835d24b1caca6aa95fc5ad0ad5caa19c`, and blinding guard.
- The Phase 4b partitioning machinery and D19 roles: `peak` primary, `1994_near_peak` response-matched diagnostic, `near_peak_side`, `low_scan`, `high_scan`, `off_peak_sideband`, and `all_scan` cross-check only.
- The Phase 4b partial split/yield diagnostics and `partial_hadronic_yields.json`.
- Phase 3 selected-yield and thrust branch-preparation outputs, unless detector-level peak diagnostics indicate a Phase 3 origin.

## 3. Scope For The Phase 4a Fixer

The fixer must not patch prose around the failure. It must audit and, if needed, revise the Phase 4a response/covariance model non-destructively.

Concrete tasks:

1. **Response semantics audit.**
   - Audit the current `t -> tgen` response used in `phase4_inference/src/p4a_expected_thrust.py`.
   - Determine whether `tgen/Thrust` or `tgenBefore/Thrust` is the correct particle-level source for the D19 observable, or whether neither is sufficiently documented.
   - Explain the entry-count semantics: `tgen` matches reconstructed `t`, while `tgenBefore` has more entries and is currently key-matched only for a selected subset.
   - Re-run the response and closure diagnostics with any defensible alternative truth definition that can be constructed without using 10 percent data to choose the result.
   - If semantics remain unresolved, keep this as a blocker for final alpha_s and quantify whether the ambiguity can affect the Phase 4b corrected shape.

2. **Particle-level definition audit.**
   - Check the D19 definition against the implemented branch choice: normalized tau = 1 - T, stable particles with c tau > 10 mm, neutrinos and photons included, full particle-level phase space, ISR selection matching, and FSR inclusion.
   - Document cited/archive evidence for the truth-branch semantics. Branch presence and zero `tgenBefore - tgen` shift in current bins are not sufficient proof.

3. **Bin-by-bin correction adequacy.**
   - Re-evaluate whether the OPAL-style bin-by-bin correction is adequate given response diagonal fraction 0.5889609661206611 and visible off-diagonal migration.
   - Treat the current NNLS comparison as more than a number in the budget: compare corrected densities, closure pulls, condition numbers, residual norms, and bin-local differences.
   - If a response-matrix method is more robust, implement it as a reviewed alternative or primary method according to the strategy, with MC-only closure and stress validation. If binning must change, justify it using MC response/closure criteria fixed before looking at 10 percent residuals.
   - Do not select binning, fit ranges, or correction method because they reduce the observed 10 percent peak tension.

4. **Normalization constraint and reduced covariance.**
   - Verify that all covariance matrices live in the normalized-density space used for the corrected distribution.
   - Verify the reduced chi2 construction by comparing the current "drop final bin" method with an equivalent sum-zero projection or another documented basis-invariant treatment. The result should not depend materially on which bin is removed.
   - Check that data-stat covariance, Phase 4a model covariance, correction-method covariance, truth-semantics covariance, and any new components are not double-counted and are positive semidefinite within the stated tolerance.

5. **Named covariance-source decomposition.**
   - Replace the downstream aggregate `phase4a_expected_model_covariance_density` black box with a machine-readable decomposition into named sources.
   - Include at least: MC statistical correction uncertainty, correction-method/migration uncertainty, truth-branch semantics, stress/non-closure or shape-dependence coverage if promoted to the total, and any new detector/response component.
   - For each named source, serialize the covariance matrix or shift vector, reduced trace fraction, leading eigenmodes if applicable, and per-bin impact.
   - Audit whether any single named source exceeds 80 percent of the total reduced trace or diagonal uncertainty. The Phase 4b v2 peak diagnostic shows the aggregate Phase 4a model component contributes 85.44764927737998 percent of the total reduced trace; because that is not decomposed into named sources, it must be audited before acceptance.

6. **Stress and alternative-method coverage.**
   - The current stress tests use smooth truth-shape tilts at 5, 10, 20, and 50 percent and are overcovered with pull RMS below 0.7. Audit whether those tests cover the kind of tail-shape residual observed in the peak data.
   - Add or justify a predeclared MC-only stress suite that probes realistic response failures: migration broadening/narrowing, detector-level tail deficits, bin-local deformations, alternative correction method differences, and finite-MC/statistical fluctuations.
   - Any stress promoted into the total covariance must be motivated by MC closure, an alternative method, a measured calibration, or a cited uncertainty. Do not add arbitrary inflation.

7. **Detector-level peak diagnostic cascade condition.**
   - Compare the 10 percent `peak` detector-level data/MC ratio to the Phase 4a validation-half reconstructed MC by bin, year/file, and available scan metadata.
   - The Phase 4b v2 AN reports the detector-level peak tail deficit before correction, including ratios around the 0.16-0.20 and 0.20-0.30 tau bins, while Phase 3 already labels selected detector-level thrust as a diagnostic warning with normalized-shape chi2/ndf = 6.572.
   - If the mismatch is already a detector-level selection/input/branch/sample-composition failure that cannot be absorbed by a valid response/covariance model, open a Phase 3 regression. Candidate Phase 3 checks include `passesAll` selection semantics, year/file composition, reconstructed `Thrust` branch validation beyond the 1000-event slice, energy dependence, and single-energy MC applicability.

8. **No-tuning guard.**
   - The 10 percent data may diagnose the failure origin only.
   - Do not tune correction factors, covariance sizes, systematic source magnitudes, binning, fit ranges, or method choice to improve the 10 percent p-value.
   - Any revised Phase 4a model must be chosen from MC closure, response conditioning, published/cited uncertainty, or predeclared methodology.

Expected rework scale: 4 to 8 agent-hours for Phase 4a response/covariance audit and regeneration, plus 2 to 4 agent-hours for Phase 4b regeneration and note/PDF update. If the cascade reaches Phase 3, add 4 to 8 agent-hours before rebuilding Phase 4a/4b.

## 4. Downstream Cascade

Required cascade:

1. Re-run Phase 4a expected inference non-destructively after the response/covariance fix. Produce new expected-result artifacts and JSONs rather than editing reviewed versions in place.
2. Rebuild Phase 4a figures and analysis note/PDF if any numbers, methods, figures, or conclusions change.
3. Re-review Phase 4a at the level required for the changed response/covariance model. If the fix changes core method or systematic treatment, use a fresh 4-bot+bib review rather than a narrow plot/prose check.
4. Re-run Phase 4b fixed-seed validation with the exact same 10 percent split and D19 partitioning machinery. No full-data access.
5. Rebuild `INFERENCE_PARTIAL.md`, Phase 4b JSONs, arrays, figures, `ANALYSIS_NOTE_4b_v*.{md,tex,pdf}`, and references as needed.
6. Fix the local whitened-residual plot overlap before the Phase 4b re-review.
7. Run a fresh full Phase 4b 4-bot+bib review. The human gate may be re-presented only after a documented Phase 4b PASS.
8. Phase 4c full-data unblinding remains blocked until the re-reviewed compiled Phase 4b PDF is approved at the human gate.

If Phase 4a assigns the origin to Phase 3 detector-level selection/input modeling, stop the Phase 4a-only cascade and open a Phase 3 regression ticket. After Phase 3 is fixed and reviewed, rebuild Phase 4a and Phase 4b.

## 5. Regression Triggers Met

Methodology section 6.7 triggers met:

- **Validation p < 0.05 after documented Phase 4b remediation.** The D19 partition remediation fixed the sample-scope issue, but the primary `peak` validation still has p = 4.7657858758371144e-05 and `1994_near_peak` has p = 1.642807796952022e-05.
- **Data/MC observable disagreement.** The failing observable is corrected thrust, and the Phase 4b v2 artifacts show a detector-level peak tail shape discrepancy before correction plus a corrected-shape full-covariance failure after applying frozen Phase 4a inputs.
- **Plot red flags.** `partial_whitened_residuals_peak` and `partial_whitened_residuals_all_scan` have legend/text overlap. This is a required local Phase 4b plot fix, not the physics origin.
- **Dominant covariance-component concern to audit.** The aggregate Phase 4a model covariance contributes 85.44764927737998 percent of the reduced trace in the peak diagnostic. This is not yet a named-source trigger, but it must be decomposed and checked for a single-source dominance problem.

Not the active trigger:

- D19 sample scope is no longer the blocker in v2. `peak` is primary and `all_scan` is cross-check only.
- No final `R_l`, `N_nu`, alpha_s, lineshape parameter, or full-data observed result is quoted in Phase 4b v2, so there is no final-parameter validation-target trigger at this stage.

## 6. Approval Status

Human gate remains blocked. The Phase 4b v2 compiled PDF may be used as evidence of the failed validation state, but it must not be presented as an approval-ready PASS package. Phase 4c unblinding is not authorized.
