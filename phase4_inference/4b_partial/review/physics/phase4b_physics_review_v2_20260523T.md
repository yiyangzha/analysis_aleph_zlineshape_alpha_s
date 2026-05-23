# Phase 4b v2 Physics Review

Role: physics reviewer
Session: `phase4b_physics_review_v2_20260523T`
Date: 2026-05-23

## Inputs Reviewed

- `/sandbox/work/jfc/src/agents/physics_reviewer.md`
- `phase4_inference/4b_partial/outputs/INFERENCE_PARTIAL.md`
- `phase4_inference/4b_partial/outputs/results/partial_validation_comparisons.json`
- `phase4_inference/4b_partial/outputs/results/partial_thrust_partition_diagnostics.json`
- Key peak and all-scan thrust figures requested in the review prompt
- Existing v2 critical and constructive reviews for context
- Spot check of Phase 1 D19/D20 thrust commitments and `conventions/unfolding.md`

## Verdict

**REGRESS. Do not approve Phase 4b v2 for human-gate clearance.**

The v2 update fixes the original scope problem: `peak` is now the D19-aligned primary thrust validation partition, and `all_scan` is explicitly cross-check only. The remaining problem is physics, not presentation. The primary peak comparison still fails with full-covariance chi2/ndf = 35.54895677015289/9 = 3.9498840855725437, p = 4.7657858758371144e-05, max |pull| = 3.0181394759920512, pull RMS = 1.6181714745188653, and status `review_required_chi2_alarm`.

This is a **Category A regression** to **Phase 4a response/covariance modeling**, with cascade to Phase 3 selection/input modeling if the Phase 4a audit shows the discrepancy is already a detector-level branch, selection, or sample-composition problem.

## Category A Findings

### A1. Primary peak 10 percent thrust validation fails

`INFERENCE_PARTIAL.md` reports the failing primary result in the executive summary and partition table: chi2/ndf = 35.549/9, p = 4.766e-05, max |pull| = 3.018, pull RMS = 1.618, two bins with |pull| > 2, one bin with |pull| > 3, and status `review_required_chi2_alarm` (`INFERENCE_PARTIAL.md:9`, `:112-115`). The JSON source agrees at full precision (`partial_validation_comparisons.json:453-460`, `:2146-2168`; `partial_thrust_partition_diagnostics.json:7186-7215`).

The inspected plots are consistent with the numbers. The peak detector-level data/MC ratio is not a gross normalization failure, but it shows a coherent tail deficit, especially around 0.16 < tau < 0.30. After applying the frozen Phase 4a correction, the pull plot retains the same shape tension: the 0.16-0.20 bin is -3.018 and the 0.20-0.30 bin is -2.559 (`INFERENCE_PARTIAL.md:99-100`).

Required action: Phase 4b cannot PASS and should not be sent to the human gate as an approval-ready package. Full-data Phase 4c must remain blocked until the failing validation is understood and a regenerated artifact is reviewed.

### A2. Partition diagnostics point upstream, not to an all-scan-only Phase 4b issue

The v2 partition metadata implements the D19 scope correctly: `peak` is primary and `all_scan` is cross-check only (`INFERENCE_PARTIAL.md:68-78`; `partial_thrust_partition_diagnostics.json:20-40`). The no-tuning metadata records no post-10 percent changes to binning, correction factors, covariance, or systematic sizes (`INFERENCE_PARTIAL.md:82-88`; `partial_thrust_partition_diagnostics.json:4-9`).

That diagnostic does not clear the alarm. The response-matched `1994_near_peak` subset also fails with chi2/ndf = 38.14345019943581/9, p = 1.642807796952022e-05, pull RMS = 1.6752754796388962, and status `review_required_chi2_alarm` (`INFERENCE_PARTIAL.md:114-115`; `partial_thrust_partition_diagnostics.json:323-351`). The `all_scan` cross-check also fails with p = 6.460567728202473e-05, and `high_scan` has a p-value alarm.

The covariance diagnostics show this is not a diagonal-only statistical artifact. For the primary peak residual, data-stat-only gives chi2/ndf = 84.37/9, Phase 4a-model-only gives 78.53/9, and the combined full covariance still gives 35.55/9 with p = 4.766e-05 (`INFERENCE_PARTIAL.md:152-156`; `partial_thrust_partition_diagnostics.json:7028-7095`). The leading whitened mode contributes about 10.53 to chi2 with residual -3.245 (`INFERENCE_PARTIAL.md:160-166`; `partial_thrust_partition_diagnostics.json:7111-7117`).

Required action: regress first to Phase 4a. Audit response semantics (`tgen`/`tgenBefore` and particle-level definition), bin-by-bin correction adequacy, stress-test coverage, model/correction covariance, normalization-constraint handling, and whether the carried Phase 4a covariance honestly covers the observed peak data/MC shape difference without data-tuned inflation. If that audit shows the mismatch is already present before correction and is not explained by response/covariance choices, cascade to Phase 3.

## Category B Findings

None.

## Category C Findings

None.

## Checks

- D19 scope: passed in v2.
- No-tuning contract: passed.
- Blinding guard: no full-data result, local lepton result, local `R_l`, local `N_nu`, local `R_l`-based alpha_s, or count-derived luminosity found in the reviewed artifact.
- Full-covariance chi2: procedurally present, physically failing.
- Human-gate readiness: failed.

## Finding Counts

- Category A: 2
- Category B: 0
- Category C: 0
