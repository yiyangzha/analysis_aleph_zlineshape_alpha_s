# Phase 4b v2 Physics Review

Reviewer: physics reviewer  
Session: `phase4b_physics_review_v2_20260523T`  
Date: 2026-05-23  
Process note: the analysis instructions require subagents to use `model: "opus"`, but this invocation exposes no model override. I proceeded under the available model and record that limitation here.

## Inputs Reviewed

- `prompt.md`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v2.pdf`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v2.md`
- `phase4_inference/4b_partial/outputs/INFERENCE_PARTIAL.md`
- `phase4_inference/4b_partial/outputs/results/partial_validation_comparisons.json`
- `phase4_inference/4b_partial/outputs/results/partial_thrust_partition_diagnostics.json`
- `phase4_inference/4b_partial/review/regression/REGRESSION_TICKET.md`
- Key thrust figures in `phase4_inference/4b_partial/outputs/figures/`

The compiled PDF exists. Text-extraction tools were not available in this environment, so I used the compiled PDF as the rendered artifact target where possible, the v2 markdown for searchable text, and direct image inspection of the key PNG figures.

## Verdict

**REGRESS. Do not approve Phase 4b v2 for human-gate clearance.**

I independently agree with the critical and constructive review outcome. The v2 update fixes the first Phase 4b scope issue: `peak` is now the D19-aligned primary validation partition, and `all_scan` is explicitly cross-check only. However, the primary peak-matched validation still fails: full-covariance chi2/ndf = 35.54895677015289/9 = 3.9498840855725437, p = 4.7657858758371144e-05, max |pull| = 3.0181394759920512, pull RMS = 1.6181714745188653, status `review_required_chi2_alarm`.

That is a real physics validation failure, not a presentation issue. Because the response-matched `1994_near_peak` subset also fails with chi2/ndf = 38.14345019943581/9 = 4.238161133270646 and p = 1.642807796952022e-05, the original all-scan aggregation explanation has been tested and is not sufficient. The next regression target should be **Phase 4a response/covariance modeling first**, with a cascade to **Phase 3 selection/input modeling** if the detector-level peak disagreement cannot be explained by the Phase 4a correction/covariance audit.

## Category A Findings

### A1. Primary peak corrected-thrust validation fails the 10% data gate

The primary v2 comparison is correctly aligned to the Phase 1 D19 peak-only thrust scope, but it fails decisively. `INFERENCE_PARTIAL.md` reports chi2/ndf = 35.549/9 = 3.95, p = 4.766e-05, max |pull| = 3.018, pull RMS = 1.618, and status `review_required_chi2_alarm`. `partial_validation_comparisons.json` gives the same source-of-truth numbers at full precision. The AN repeats the finding in the abstract, validation table, results table, human-gate checklist, and conclusion.

The visual evidence is consistent with the numbers. In `partial_detector_thrust_data_mc_ratio.png`, the detector-level peak data/MC ratio is not a bulk normalization catastrophe, but it has a coherent tail deficit, reaching about 0.934 in the 0.16-0.20 bin. In `partial_corrected_thrust_vs_expected.png` and `partial_corrected_thrust_pulls.png`, that shape tension remains after applying the frozen Phase 4a correction, with pulls of -3.018 in 0.16-0.20 and -2.559 in 0.20-0.30. This is exactly the kind of partial-unblinding validation alarm that should stop full-data unblinding.

Required action: Phase 4b cannot PASS. Do not present v2 as an approval-ready human-gate package. Continue the non-destructive regression until the peak validation failure is understood and a regenerated Phase 4b artifact is re-reviewed.

### A2. Partition diagnostics rule out an all-scan-only Phase 4b scope explanation

The v2 partitioning was the right diagnostic, but its outcome points upstream. `peak` is primary and fails. `1994_near_peak`, the subset most closely matched to the available local 1994 near-peak detector-response MC, also fails: chi2/ndf = 38.143/9, p = 1.643e-05. `all_scan` remains a failing cross-check with chi2/ndf = 34.801/9, p = 6.461e-05. `high_scan` also has a p-value alarm, while some off-peak partitions pass, so the pattern is not a simple single-bin or scan-aggregation artifact.

The covariance diagnostics strengthen this conclusion. For the primary peak residual, data-stat-only and Phase 4a-model-only covariances both under-cover the residual, and the total covariance still gives p = 4.77e-05. The leading whitened residual in `partial_whitened_residuals_peak.png` is about -3.245, with additional large eigenmode contributions, so the failure is a correlated shape discrepancy under the reduced full covariance.

Required action: regress to Phase 4a first. Audit response semantics (`tgen`/`tgenBefore` and particle-level definition), correction-method/model covariance, stress-test coverage, normalization-constraint handling, and whether the Phase 4a covariance legitimately covers observed peak data/MC differences without data-tuned inflation. If the detector-level peak mismatch remains unexplained after that audit, cascade to Phase 3 for selection/input modeling and reconstructed-thrust branch semantics.

## Category B Findings

None.

## Category C Findings

### C1. Improve whitened-residual figure readability in the next regenerated PDF

The peak and all-scan whitened-residual plots show the needed information, but their legend/title text visually collides near the top of the plot. This is not the physics blocker, but the next regenerated Phase 4b/4a PDF should clean it up because these plots are central to the regression narrative.

## Checks

- D19 scope: passed in v2. `peak` is primary; `all_scan` is cross-check only.
- No-tuning contract: passed. The metadata records no post-10% changes to correction factors, covariance, systematic sizes, binning, or fit range.
- Blinding: passed. I found no full-data result, local lepton result, local `R_l`, local `N_nu`, local `R_l`-based alpha-s, or count-derived luminosity.
- Full-covariance chi2: passed procedurally but fails physically. The validation uses the reduced full covariance rather than diagonal-only chi2.
- Human-gate readiness: failed. The primary 10% validation alarm is unresolved.

## Finding Counts

- Category A: 2
- Category B: 0
- Category C: 1
