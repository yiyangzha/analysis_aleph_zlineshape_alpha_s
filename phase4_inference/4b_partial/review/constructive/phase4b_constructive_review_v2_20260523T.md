# Phase 4b v2 Constructive Review

Role: constructive reviewer  
Phase: 4b 10% data validation, v2 regression diagnostics  
Primary PDF: `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v2.pdf`  
Primary markdown: `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v2.md`  
Primary artifact: `phase4_inference/4b_partial/outputs/INFERENCE_PARTIAL.md`

Process note: the analysis requires subagents to use `model: "opus"`, but this tool invocation does not expose a model override. I am recording that limitation here and in the session log.

## Verdict

**REGRESS before human-gate clearance.**

The v2 note tells the truth about the remaining validation failure. It no longer treats the scan-inclusive result as nominal, it labels `peak` as the D19-aligned primary partition, it keeps `all_scan` as cross-check only, and it states that the primary peak validation is not a pass. The problem is that the validation failure remains real: the primary peak comparison has chi2/ndf = 35.5490/9 = 3.9499 with p = 4.77e-05 and status `review_required_chi2_alarm`.

The most constructive next action is **not** to pass this to the human gate as an approval PDF and not to iterate locally in Phase 4b only. The Phase 4b sample-definition regression test has now been done; it shows that demoting all-scan aggregation does not cure the discrepancy. Regress first to **Phase 4a response/covariance modeling**, with a planned cascade to **Phase 3 selection/input modeling** if the detector-level peak discrepancy cannot be explained by the Phase 4a correction/covariance model.

## Category A Findings

### A1. The primary peak 10% corrected-thrust validation still fails and blocks Phase 4b PASS

`INFERENCE_PARTIAL.md` states that the D19-aligned primary comparison is now `peak`, while `all_scan` is cross-check only, and gives chi2/ndf = 35.549/9 = 3.95, p = 4.766e-05, max pull = 3.018, pull RMS = 1.618, and status `review_required_chi2_alarm` (`INFERENCE_PARTIAL.md:9`). The AN repeats the same finding in the abstract and validation section (`ANALYSIS_NOTE_4b_v2.md:13`, `ANALYSIS_NOTE_4b_v2.md:481-489`). The JSON source agrees: `partial_validation_comparisons.json` records `primary_partition = peak`, chi2 = 35.54895677015289, ndf = 9, p = 4.7657858758371144e-05, max abs pull = 3.0181394759920512, and status `review_required_chi2_alarm` (`partial_validation_comparisons.json:453-460`, `partial_validation_comparisons.json:2146-2168`).

This is a methodology 6.7 regression trigger: a validation failure with p < 0.05 cannot be cleared by framing. The note is honest about it, but the phase still cannot PASS and Phase 4c full-data unblinding must remain blocked.

Required action: open or continue a non-destructive regression from Phase 4b to the upstream origin. Do not present v2 as a clean human-gate approval package.

### A2. Partition diagnostics exclude the original all-scan-only explanation but do not clear the upstream origin

The v2 partitioning is the right diagnostic. The machine-readable partition metadata sets `primary_partition = peak`, `cross_check_partition = all_scan`, and forbids post-10% changes to binning, correction factors, covariance, and systematic sizes (`partial_thrust_partition_diagnostics.json:3-9`, `partial_thrust_partition_diagnostics.json:8125`). The AN table makes the same scope visible: `peak` is primary, `all scan` is cross-check only, and all rows use the same fixed 10% keys (`ANALYSIS_NOTE_4b_v2.md:454-466`).

The outcome localizes the problem beyond the original Phase 4b all-scan aggregation: `peak` fails, `1994_near_peak` also fails with chi2/ndf = 38.1435/9 = 4.2382 and p = 1.643e-05, and `high_scan` has a p-value alarm, while `near_peak_side`, `low_scan`, and `off_peak_sideband` pass the predeclared thresholds (`ANALYSIS_NOTE_4b_v2.md:494-504`; `partial_validation_comparisons.json:667-696`, `partial_validation_comparisons.json:1139-1168`). Therefore the first regression-ticket hypothesis, "scan-inclusive nominal spectrum with near-peak response," is no longer sufficient.

The peak detector-level table shows the discrepancy is already visible before correction in the tail: detector data/MC is 0.93445 in the 0.16-0.20 bin and 0.96153 in the 0.20-0.30 bin, while the corrected pulls are -3.018 and -2.559 (`ANALYSIS_NOTE_4b_v2.md:567-582`). The covariance decomposition also shows both individual components under-cover the residual and the total covariance still fails (`ANALYSIS_NOTE_4b_v2.md:521-539`). That points to Phase 4a response/covariance undercoverage and/or Phase 3 detector-level input/selection modeling, not a remaining Phase 4b labeling issue.

Required action: regress to Phase 4a first to audit the response semantics, correction model, stress-test coverage, method-dependence covariance, and whether the Phase 4a expected-model covariance can legitimately cover the observed peak residual without data-tuned inflation. If the peak detector-level data/MC mismatch remains the primary explanation after that audit, cascade to Phase 3 for selection/input modeling and branch-semantics checks.

## Category B Findings

### B1. The human-gate decision wording is still slightly too permissive for the current reviewed state

The AN correctly says the gate cannot clear while the validation alarm is unresolved (`ANALYSIS_NOTE_4b_v2.md:769-782`) and says a `REGRESS(N)` outcome must trace the origin phase non-destructively (`ANALYSIS_NOTE_4b_v2.md:784`). However, the wording "explicitly clear, resolve, or regress" could be misread as allowing a review/human override of a p < 0.05 validation failure without upstream remediation (`ANALYSIS_NOTE_4b_v2.md:769`).

For the next human-facing version, replace that with an unambiguous rule: this v2 state cannot be approved for Phase 4c; the allowed outcomes are regression assignment or a regenerated/re-reviewed Phase 4b artifact after the upstream issue is fixed. This is a governance issue, not a request to tune the result.

## Category C Suggestions

### C1. Add an explicit "local Phase 4b fix exhausted" row to the next regression ticket or note

The current artifacts contain the evidence, but the next regression artifact should make the conclusion one line: "Phase 4b sample-definition/application was tested by peak and 1994-near-peak partitions; both fail, so the origin is upstream unless a code audit finds a Phase 4b arithmetic bug." This will prevent the next iteration from repeating the already-completed all-scan demotion.

### C2. Preserve the high-scan p-value alarm as diagnostic context

`high_scan` is not nominal, but its p = 0.00398455 shows the discrepancy is not confined to the peak partition (`partial_validation_comparisons.json:1139-1168`). Keep it in the regression narrative as a diagnostic clue, while preserving the D19 rule that only `peak` is primary.

## Checks That Passed

- **Truthful framing:** v2 explicitly says the Phase 4b validation finding is not a pass and that full-data Phase 4c remains blocked (`ANALYSIS_NOTE_4b_v2.md:13`, `ANALYSIS_NOTE_4b_v2.md:788-790`).
- **D19 scope:** `peak` is nominal and `all_scan` is cross-check only in both prose and machine-readable metadata (`INFERENCE_PARTIAL.md:68-78`; `partial_commitment_status.json:8`).
- **No-tuning and blinding:** The no-tuning contract records no post-10% changes to binning, correction factors, covariance, or systematic sizes (`ANALYSIS_NOTE_4b_v2.md:468-475`). The blinding guard remains explicit: no full-data result, local lepton result, local `R_l`, local `N_nu`, `R_l`-based alpha_s, or count-derived luminosity is presented (`ANALYSIS_NOTE_4b_v2.md:141-150`).
- **Number consistency:** AN, inference artifact, and JSON agree on the primary peak chi2, p-value, pull RMS, max pull, and status to the quoted precision.
- **PDF build status:** The v2 TeX log records `Output written on ANALYSIS_NOTE_4b_v2.xdv (45 pages, 947384 bytes)` and only non-fatal overfull boxes in the searched warning lines (`ANALYSIS_NOTE_4b_v2.log:907-937`, `ANALYSIS_NOTE_4b_v2.log:1078`). Text extraction tools (`pdftotext`, `mutool`, `gs`) were not available in this environment, so this constructive review relies on the markdown source plus the compile log for PDF status; the dedicated rendering reviewer should remain responsible for visual PDF inspection.

## Category Counts

- Category A: 2
- Category B: 1
- Category C: 2
