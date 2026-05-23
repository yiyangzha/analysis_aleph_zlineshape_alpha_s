# Phase 4a Physics Review: Corrected Scope

Reviewer: physics reviewer  
Date: 2026-05-23  
Governing template: `/sandbox/work/jfc/src/agents/physics_reviewer.md`  
Artifact under review: `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v2.{pdf,md}`, `INFERENCE_EXPECTED.md`, thrust result JSON, and Phase 4a figures

## Tooling and Compatibility Notes

- `AGENTS.md` requests `model: "opus"` for all subagents. This runtime does not expose an opus model override, so this review records that compatibility limitation.
- `rg`, `pdftotext`, `pdfinfo`, `mutool`, and Python PDF readers were unavailable. ImageMagick PDF rendering was blocked by the system PDF security policy. I verified that the compiled PDF exists (`ANALYSIS_NOTE_4a_v2.pdf`, 652K) and that the LaTeX log has no visible warning/error grep hits, then reviewed the rendered source Markdown plus every Phase 4a PNG figure. This is a tooling limitation, not an artifact modification.
- I did not modify analysis code or results. Only this review and the companion session log were written.

## Verdict

ITERATE

The corrected-scope physics story is substantially healthier than the stale blocked-scope note: no observed-data result is quoted, the local lepton-channel and local `R_l`/`N_nu` paths are not fabricated, the hadronic lineshape branch is explicitly preparation-only, and the thrust branch is correctly framed as MC-only expected validation rather than an alpha-s result. However, I would not approve the Phase 4a corrected note yet because the thrust stress-test validation is still reported with diagonal-only chi2 despite an available covariance, and the NNLS alternative-method cross-check is tested against a covariance containing the same method shift being validated. The missing published/reference thrust overlay is also a physics-completeness gap for the expected note.

## Category A Findings

### A1. Stress-test validation is reported with diagonal chi2 and hides the covariance behavior

The note states that the primary validation statistic is the reduced full-covariance chi2 and that diagonal chi2 is only diagnostic (`ANALYSIS_NOTE_4a_v2.md:306-318`). The split closure follows that rule, but the stress-test table reports only the serialized diagonal diagnostics: chi2/ndf = 0.352, 0.356, 0.362, and 0.378 with p-values 0.957, 0.956, 0.953, and 0.946 (`ANALYSIS_NOTE_4a_v2.md:327-338`; `INFERENCE_EXPECTED.md:56-68`). The JSON records `diagonal_chi2` for the stress tests (`thrust_validation.json:188-224`) while covariance diagnostics and reduced covariance matrices are available (`thrust_validation.json:63-123`).

This is a physics approval blocker because the stress tests are the only Phase 4a demonstration that the bin-by-bin correction has resolving power away from the MC prior. A diagonal-only stress-test PASS is not enough for a normalized, correlated thrust distribution. The reported pull RMS values computed from the serialized pulls are about 0.59, 0.60, 0.60, and 0.62 for the 5%, 10%, 20%, and 50% stresses, so the current presentation also looks overcovered in the diagonal metric.

I independently checked the same stress residuals against the reduced statistical covariance from `thrust_expected_result.json`; they appear to pass with chi2/ndf about 0.83, 0.87, 0.95, and 1.23. That makes this likely a fixable reporting/serialization problem, not necessarily a failed method. The required fix is to serialize and report the reduced full-covariance stress-test chi2 values, keep the diagonal values explicitly diagnostic, and update the text/figure interpretation so the resolving-power claim is based on the covariance-aware test.

## Category B Findings

### B1. The NNLS alternative-method PASS is partly tautological

The correction-method systematic is the measured bin-by-bin minus NNLS density shift (`thrust_systematics.json:21-37`). The note then presents the NNLS comparison as a full-covariance PASS with chi2/ndf = 0.104 and p = 0.999573 (`ANALYSIS_NOTE_4a_v2.md:321`; `thrust_validation.json:1-24`). That covariance includes the method-shift outer product by construction (`ANALYSIS_NOTE_4a_v2.md:203-210`), so the quoted agreement is partly testing the method shift against an uncertainty term defined from the same method shift.

The cross-check is still useful, and the shift is not negligible: the largest density difference is 0.1385 (`thrust_validation.json:3-14`), while the response diagonal fraction is only 0.588961 (`ANALYSIS_NOTE_4a_v2.md:220-223`). When I recompute the NNLS difference against the reduced statistical covariance only, the result is chi2 = 14.44 for 9 degrees of freedom, p = 0.108. That still passes, but it is a materially different physics statement from p = 0.9996.

Required fix: report the NNLS validation against a covariance independent of the method-shift outer product, and reserve the method-shift outer product for the systematic budget. The total-covariance comparison may remain as a budget diagnostic, but it should not be the basis for the alternative-method PASS.

### B2. The expected thrust result lacks a numerical published/reference overlay or documented failed extraction

The Phase 1 thrust contract requires the corrected thrust distribution to be compared to a cited event-shape prediction or published reference before alpha-s work (`phase1_strategy/outputs/STRATEGY.md:350-354`). The v2 note cites ALEPH/OPAL event-shape references and describes method parity, but the actual expected thrust result is only compared to validation-half MC truth (`ANALYSIS_NOTE_4a_v2.md:340-360`). The comparisons section says there is no local Phase 4a measurement to compare to Z-pole fitted values and limits the thrust comparison to method/provenance practice (`ANALYSIS_NOTE_4a_v2.md:394-417`).

For Phase 4a, this does not require an observed-data comparison or an alpha-s fit. It does require either a numerical overlay of the MC-only expected particle-level thrust distribution with a cited ALEPH/OPAL/Rivet/HEPData reference shape, or a documented failed source-recovery attempt explaining why no such overlay can be made yet. Without that, the expected thrust branch has closure against its own MC but no external sanity check of the particle-level shape convention.

## Checks That Passed

- Scope control passed. `M_Z`, `Gamma_Z`, and `sigma0_had` are null and `fit_quoted = false`; local `R_l`, `N_nu`, and `R_l`-based alpha-s are blocked rather than fabricated (`ANALYSIS_NOTE_4a_v2.md:362-417`; `INFERENCE_EXPECTED.md:21-35`, `99-112`).
- The anti-tautology guard is respected. Published luminosity and beam-energy inputs are preparation-only, and no luminosity is derived from local event counts (`INFERENCE_EXPECTED.md:9-19`; `ANALYSIS_NOTE_4a_v2.md:421-430`).
- The primary split closure is a real even/odd MC split and uses the reduced full covariance: chi2 = 7.183 for 9 degrees of freedom, p = 0.618 (`ANALYSIS_NOTE_4a_v2.md:317-319`; `thrust_validation.json:148-187`).
- Covariance PSD and conditioning diagnostics are acceptable at expected-result depth: reduced total covariance rank 9, condition number 14373, and PSD within tolerance (`thrust_validation.json:104-122`).
- Systematic variations are measured quantities rather than arbitrary flat inflations. I did not find a placeholder flat background or arbitrary ±50% source in the corrected-scope thrust systematics (`thrust_systematics.json:1-72`; `INFERENCE_EXPECTED.md:70-79`).
- The truth-tree semantic issue is not overclaimed. The zero `tgenBefore` minus `tgen` impact is kept as a semantic blocker for final alpha-s, not as proof that the particle-level convention is solved (`ANALYSIS_NOTE_4a_v2.md:261-267`, `434-457`).
- Figure inspection passed for scope honesty. Several data/MC diagnostic figures show visible modelling differences, especially visible momentum and detector-level thrust, but the note labels these as diagnostics and does not use them as precision inputs. `pixi run lint-plots` passed.

## Regression / Health Checklist

- Validation failures without remediation: A1 is a current Phase 4a validation-method issue; fix locally before PASS.
- Single systematic >80% of total uncertainty: the correction-method outer product contributes more than 80% of the diagonal variance in the first two thrust bins in my spot check. The note identifies method dependence as dominant and physically plausible given the broad response. I do not trigger upstream regression from this alone because no observed result or alpha-s fit is quoted, but Phase 4b/4c must not hide this dominance.
- GoF toy inconsistency: not applicable at Phase 4a readiness depth.
- Flat-prior/bin-exclusion trigger: not applicable.
- Tautological comparison: B1 is a current-phase tautological validation metric for the NNLS cross-check.
- Visually identical independent distributions: no independent validation claim rests on the visually/semantically identical `tgen` and `tgenBefore`; the ambiguity remains a blocker.
- Result >30% from reference: no Z-pole or alpha-s result is quoted.
- Fit chi2 identically zero: no lineshape fit is quoted.

## Final Status

ITERATE
