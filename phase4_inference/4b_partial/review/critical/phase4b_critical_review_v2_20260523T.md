# Phase 4b v2 Critical Review

Role: critical reviewer
Phase: 4b fixed-seed 10% validation, v2 regression diagnostics
Session: `critical_reviewer_phase4b_v2_20260523T`
Primary artifact: `phase4_inference/4b_partial/outputs/INFERENCE_PARTIAL.md`
Primary note: `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v2.md`

Process note: the analysis instructions require subagents to run with `model: "opus"`, but this invocation exposes no model override. I record that limitation here and in the session log. I did not edit analysis artifacts.

PDF note: `ANALYSIS_NOTE_4b_v2.pdf` exists and the compile log records 45 pages with no fatal errors; direct PDF text extraction was not possible because `pdftotext`, `mutool`, `gs`, `pypdf`, and `fitz` were unavailable in this environment. This review therefore uses the markdown source, compile log, inference artifact, and machine-readable JSONs.

## Verdict

**REGRESS before human-gate clearance.**

The v2 fix correctly addresses the original D19 scope problem: `peak` is now the primary Phase 4b thrust validation partition and `all_scan` is cross-check only. That local Phase 4b sample-definition issue is no longer the blocking explanation. The remaining problem is more serious: the D19-aligned `peak` validation itself fails with full-covariance chi2/ndf = 35.5489567702/9 = 3.94988408557, p = 4.76578587584e-05, max |pull| = 3.01813947599, and status `review_required_chi2_alarm`.

Under methodology section 6.7, this is a regression trigger: the Phase 4b validation failure has p < 0.05 at a phase gate, and it is a data/expected disagreement on the primary thrust observable. Since the peak and 1994-near-peak partitions both fail after the all-scan demotion, the next origin phase is **Phase 4a response/covariance modeling**, with cascade to **Phase 3 selection/input modeling** if the Phase 4a audit shows the residual is already a detector-level modelling or branch-semantics problem.

## Category A Findings

### A1. Primary D19-aligned peak validation still fails

Evidence:

- `partial_validation_comparisons.json` records `primary_partition = "peak"` and status `review_required_chi2_alarm`, with chi2 = 35.54895677015289, ndf = 9, chi2/ndf = 3.9498840855725437, p = 4.7657858758371144e-05, max |pull| = 3.0181394759920512, pull RMS = 1.6181714745188653, two bins with |pull| > 2, and one bin with |pull| > 3.
- `INFERENCE_PARTIAL.md:9` reports the same primary comparison values and explicitly says threshold crossings are review findings, not tuning instructions. The partition summary repeats the failing peak row at `INFERENCE_PARTIAL.md:114`.
- `ANALYSIS_NOTE_4b_v2.md:13`, `:481-489`, `:496`, `:567-582`, `:769-778`, and `:788-790` repeat the same result and block Phase 4c.
- Methodology section 6.7 says regression triggers include data/MC disagreement on observables and closure failures with p < 0.05; Phase 4b is explicitly a 10% validation gate.

This cannot PASS and cannot be sent to the human gate as an approval package. Full-data Phase 4c must remain blocked.

Required action: open/continue non-destructive regression. Do not tune the correction factors, covariance size, systematic sizes, binning, or fit range using the 10% data.

### A2. The v2 partition test exhausts the original all-scan-only explanation and points upstream

Evidence:

- D19 now says the nominal thrust alpha-s path uses peak data only and scan-inclusive thrust may only be a labelled cross-check without scan-dependent response closure (`STRATEGY.md:38-40`, `COMMITMENTS.md:33`, `partial_commitment_status.json["D19"]`).
- v2 implements that: `partial_thrust_partition_diagnostics.json` sets peak `primary_for_phase4b_validation = true` with 244682 selected events, while `all_scan` has 289131 selected events and `cross_check_only = true`. The AN renders the same table at `ANALYSIS_NOTE_4b_v2.md:454-466`; the inference artifact does so at `INFERENCE_PARTIAL.md:68-80`.
- The `1994_near_peak` response-matched diagnostic also fails: chi2 = 38.14345019943581, ndf = 9, chi2/ndf = 4.238161133270646, p = 1.642807796952022e-05, pull RMS = 1.6752754796388962, three bins with |pull| > 2. This is reported in the AN at `ANALYSIS_NOTE_4b_v2.md:497` and the artifact at `INFERENCE_PARTIAL.md:115`.
- The primary peak covariance decomposition shows undercoverage is not isolated to one component: data-stat-only gives chi2/ndf = 84.3691/9 with p = 2.18e-14, Phase 4a-model-only gives 78.5289/9 with p = 3.17e-13, and total covariance still gives 35.5490/9 with p = 4.77e-05 (`ANALYSIS_NOTE_4b_v2.md:521-529`).
- The regression ticket already defines the diagnostic stop point: if peak-matched residuals fail, regress to Phase 4a response/covariance (`REGRESSION_TICKET.md:25-28`, `:90-91`).

The original Phase 4b sample-definition/application mismatch was real, but v2 has tested it. Because the D19-aligned peak and 1994-near-peak diagnostics still fail, leaving the origin as "review may decide" is no longer sufficient. The next regression origin is Phase 4a response/covariance: response semantics (`tgen`/`tgenBefore`), bin-by-bin correction adequacy, NNLS/method covariance treatment, stress-test coverage, normalization-constraint handling, and whether the Phase 4a model covariance undercovers real data/MC shape differences. If that audit shows the discrepancy is already present at detector level due to selection or branch semantics, cascade to Phase 3.

## Category B Findings

### B1. Human-gate wording remains slightly too permissive

`ANALYSIS_NOTE_4b_v2.md:769` says Phase 4c is blocked unless the review panel and human gate "explicitly clear, resolve, or regress" the validation finding. The surrounding checklist is stricter (`ANALYSIS_NOTE_4b_v2.md:778-784`), but the word "clear" can be misread as allowing a procedural override of a p < 0.05 validation failure.

Required action for the next human-facing version: state that this v2 state cannot be approved for Phase 4c. The allowed outcomes are regression assignment, or a regenerated and re-reviewed Phase 4b artifact after the upstream issue is fixed.

## Category C Findings

None.

## Mandatory Spot Checks

I spot-checked the following JSON values against the note and/or inference artifact:

| JSON value | JSON source value | Note/artifact match |
|---|---:|---|
| Primary partition | `peak` | `ANALYSIS_NOTE_4b_v2.md:454-458`, `INFERENCE_PARTIAL.md:68-72` |
| Cross-check partition | `all_scan`, cross-check only | `ANALYSIS_NOTE_4b_v2.md:464`, `:589-595`, `INFERENCE_PARTIAL.md:78`, `:125-131` |
| Peak chi2/ndf and p | 35.5489567702/9, p = 4.76578587584e-05 | `ANALYSIS_NOTE_4b_v2.md:13`, `:481-489`, `INFERENCE_PARTIAL.md:9`, `:114` |
| Peak max abs pull, pull RMS, counts | 3.01813947599, 1.61817147452, abs pull > 2: 2, abs pull > 3: 1 | `ANALYSIS_NOTE_4b_v2.md:13`, `:496`, `:769`, `INFERENCE_PARTIAL.md:9`, `:114` |
| `1994_near_peak` chi2/ndf and p | 38.1434501994/9, p = 1.64280779695e-05 | `ANALYSIS_NOTE_4b_v2.md:497`, `INFERENCE_PARTIAL.md:115` |
| Peak selected count | 244682 | `ANALYSIS_NOTE_4b_v2.md:458`, `INFERENCE_PARTIAL.md:72` |
| All-scan selected count | 289131 | `ANALYSIS_NOTE_4b_v2.md:464`, `INFERENCE_PARTIAL.md:78` |
| No-tuning flags | correction retuned false, covariance resized false, systematic sizes changed false, binning/range changed false | `ANALYSIS_NOTE_4b_v2.md:468-475`, `INFERENCE_PARTIAL.md:82-89` |
| D19 commitment status | peak-only primary, `all_scan` cross-check only | `ANALYSIS_NOTE_4b_v2.md:855`, `INFERENCE_PARTIAL.md:211` |

No stale v1/v2 inconsistency was found in the key result numbers. The remaining v1/v2 issue is not numeric: `INFERENCE_PARTIAL.md:248` still says the artifact is ready for the note writer, which is stale after v2 note production, but it does not change the result interpretation.

## Checks That Passed

- D19 scope is now explicit and implemented in the artifact, note, and JSON.
- The no-tuning contract is present and machine-readable.
- The note does not quote a full-data observed result, local `R_l`, local `N_nu`, local `R_l`-based alpha-s, or count-derived luminosity.
- BibTeX v2 validation passed according to `phase4_inference/logs/bibtex_validator_phase4b_v2_20260523T.md:20-26`.
- PDF build status is adequate for this bounded critical pass: `ANALYSIS_NOTE_4b_v2.log:1078` records output written, and only non-fatal overfull hboxes were found in the searched warning lines.

## Category Counts

- Category A: 2
- Category B: 1
- Category C: 0
