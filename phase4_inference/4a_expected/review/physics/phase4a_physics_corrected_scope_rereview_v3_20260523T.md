# Phase 4a Physics Re-Review: Corrected Scope v3

Reviewer: physics reviewer  
Date: 2026-05-23  
Governing template: `/sandbox/work/jfc/src/agents/physics_reviewer.md`  
Artifact under review: `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v3.pdf`, `ANALYSIS_NOTE_4a_v3.md`, `INFERENCE_EXPECTED.md`, and associated Phase 4a result JSONs and figures

## Tooling and Compatibility Notes

- The analysis instructions request subagents with `model: "opus"`, but this runtime exposes no opus model selection. This re-review used the inherited available model as requested and records that limitation here.
- The runtime lacks `rg`, `pdftotext`, `pdfinfo`, `mutool`, and Python PDF reader packages. ImageMagick PDF rendering is blocked by the system PDF security policy. I verified the compiled PDF log reports `35 pages`, reviewed the PDF source markdown/TeX, checked the machine-readable JSONs, and visually inspected the PNG figure assets used by the compiled PDF. This is a tooling limitation, not an artifact finding.
- I did not modify analysis code or result artifacts. Only this review and the companion session log were written.

## Verdict

PASS

The v3 artifact resolves the prior corrected-scope physics blockers. The note no longer relies on diagonal-only stress-test validation, no longer uses the correction-method outer product for the NNLS pass/fail decision, and now states the overcoverage and resolving-power limitations explicitly. It also documents a failed published-thrust-reference recovery path and does not present same-MC validation truth as an independent physics comparison. I find no remaining Category A or B physics issue at Phase 4a corrected-scope depth.

## Mandatory Re-Review Checks

### Full-covariance stress validation

PASS. The AN and inference artifact now use reduced full-covariance chi2 as the primary stress-test statistic. The four stress rows give full-covariance p-values 0.952, 0.949, 0.943, and 0.921 for 5%, 10%, 20%, and 50% deformations. The diagonal chi2 values are retained only in a separate diagnostic table and are labelled diagnostic-only in `thrust_validation.json`.

### NNLS non-circular validation

PASS. The NNLS alternative-method comparison now uses `stat_density_covariance_reduced_drop_last_bin` for pass/fail. The serialized primary statistic is chi2 = 14.440 for 9 degrees of freedom, p = 0.108. The old total-covariance value, p = 0.999573, is retained only as `total_covariance_chi2_budget_diagnostic`, which is the correct interpretation because that covariance includes the method-shift outer product.

### Overcoverage and resolving power

PASS. The stress-test pull RMS values are reported as 0.594, 0.596, 0.602, and 0.615, all below 0.7. The note identifies the correction-factor uncertainty as the largest reduced covariance trace component and states the practical limitation: Phase 4a demonstrates readiness for large smooth tilts but cannot claim sensitivity to few-percent smooth truth-shape differences once the full validation covariance is included.

### Published thrust comparison

PASS at Phase 4a depth. No numerical published thrust overlay is provided, but `published_thrust_reference_recovery.json` documents the attempted recovery path, the HEPData/Rivet/public-search failure mode, and the explicit carry-forward requirement. The AN states that validation-half MC truth is not an independent published comparison. This satisfies the corrected-scope fallback for Phase 4a, while leaving a numerical published overlay required before a final observed thrust or thrust-based alpha-s result.

### Corrected scope and result claims

PASS. I found no quoted observed-data result, local lepton-channel yield, local `R_l`, local `N_nu`, local `R_l`-based alpha-s, thrust-based alpha-s, count-derived luminosity, or fitted `M_Z`, `Gamma_Z`, or `sigma0_had`. The serialized result guards agree: `alpha_s_status.quoted = false`, `fit_quoted = false`, and the lineshape physics result fields are null.

### Figures and diagnostic data/MC plots

PASS with one Category C readability suggestion. The formerly blocking thrust-label collisions are resolved in the key thrust figures I inspected. The detector-level data/MC disagreement plots still show poor agreement in several variables, but the AN quarantines them as diagnostics and explicitly avoids using them as validation or precision inputs. This is physically acceptable for corrected-scope Phase 4a.

## Category A Findings

None.

## Category B Findings

None.

## Category C Findings

### C1. Minor label crowding remains in `thrust_systematic_impacts.png`

The legend and experiment label area in `thrust_systematic_impacts.png` are readable, but visually crowded. This does not alter the physics conclusion because the caption and text clearly state that the zero truth-tree semantic curve is unresolved and blocks final thrust alpha-s. It is worth cleaning before final documentation.

## Additional Physics Checks

- The split closure remains a real independent MC split, with derivation and validation halves separated and full-covariance closure p = 0.618.
- The covariance diagnostics are acceptable at readiness depth: normalized-density covariance singularity is handled by dropping the final bin; the reduced total covariance is positive semidefinite with condition number 14373, well below the 1e10 concern threshold.
- The correction-method component is dominant, which is physically plausible given response diagonal fraction 0.589. Because no observed result or alpha-s fit is quoted, this is a carried limitation rather than a current blocking uncertainty claim.
- The truth-tree semantic zero shift is not overclaimed. It remains a blocker for final thrust alpha-s until the archive particle-level branch semantics are externally documented.
- D1-D21 traceability is now present in `commitment_status_phase4a.json` and in the AN appendix. I found no silent replacement of a Phase 1 binding decision within the corrected Phase 4a scope.

## Final Classification

PASS

Category counts: A = 0, B = 0, C = 1.
