# Phase 4b v2 Arbiter Review

Role: arbiter  
Session: `phase4b_arbiter_v2_20260523T`  
Date: 2026-05-23  
Phase: 4b fixed-seed 10 percent partial-unblinding validation, v2 regression diagnostics

## Process Compatibility Notes

- The analysis instructions require subagents to use `model: "opus"`, but this execution environment exposes no model override. This arbiter proceeded with the available inherited model because the user explicitly identified the limitation.
- The compiled PDF `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v2.pdf` exists. Direct PDF text extraction was not available in this environment (`pdftotext`, `mutool`, `gs`, `qpdf`, `pdfinfo`, and Python PDF libraries were unavailable), so this adjudication relies on the markdown source, TeX log, reviewer reports, direct figure inspection, and machine-readable JSONs. The TeX log records `Output written on ANALYSIS_NOTE_4b_v2.xdv (45 pages, 947384 bytes)`.
- I did not edit analysis code or Phase 4b output artifacts. This report and the matching session log are review outputs only.

## Inputs Read

- Arbiter role definition: `/sandbox/work/jfc/src/agents/arbiter.md`
- Review methodology: `/sandbox/work/jfc/src/methodology/06-review.md`, especially sections 6.5.1, 6.6, 6.7, and 6.8
- Applicable convention: `conventions/unfolding.md`
- Phase 4b v2 artifacts: `phase4_inference/4b_partial/outputs/INFERENCE_PARTIAL.md`, `ANALYSIS_NOTE_4b_v2.md`, `ANALYSIS_NOTE_4b_v2.pdf`
- Regression ticket: `phase4_inference/4b_partial/review/regression/REGRESSION_TICKET.md`
- Phase 4b v2 physics, critical, constructive, plot-validation, and BibTeX validation reviews
- Key JSONs: `partial_validation_comparisons.json`, `partial_thrust_partition_diagnostics.json`, and `partial_commitment_status.json`
- Direct figure inspection: `partial_whitened_residuals_peak.png` and `partial_whitened_residuals_all_scan.png`

## Final Verdict

**REGRESS(4a). Do not pass Phase 4b v2. Do not proceed to the human gate as an approval package. Do not proceed to Phase 4c full-data unblinding.**

The v2 artifacts fix the original D19 scope defect: `peak` is now the primary Phase 4b thrust validation partition and `all_scan` is cross-check only. That correction does not clear the validation alarm. The primary D19-aligned peak comparison still fails with full-covariance chi2/ndf = 35.54895677015289/9 = 3.9498840855725437, p = 4.7657858758371144e-05, maximum absolute pull = 3.0181394759920512, pull RMS = 1.6181714745188653, two bins with |pull| > 2, one bin with |pull| > 3, and status `review_required_chi2_alarm`.

Because the `peak` and `1994_near_peak` partitions both fail after the scan-inclusive aggregate is demoted, the first regression origin is now **Phase 4a response/covariance modeling**. Cascade to **Phase 3 selection/input modeling** only if the Phase 4a audit shows that the discrepancy is already a detector-level branch, selection, or sample-composition problem.

## Structured Adjudication Table

| # | Finding | Source | Their Cat | Final Cat | Rationale |
|---|---|---|---|---|---|
| 1 | Primary D19-aligned peak 10 percent corrected-thrust validation fails. | Physics A1; Critical A1; Constructive A1 | A, A, A | A | Reviewers agree and the artifact/JSON confirm the failure. `INFERENCE_PARTIAL.md` and `ANALYSIS_NOTE_4b_v2.md` report chi2/ndf = 35.549/9, p = 4.766e-05, max |pull| = 3.018, and status `review_required_chi2_alarm`; `partial_validation_comparisons.json` gives the same values at full precision. Methodology 6.7 makes a validation failure with p < 0.05 a regression trigger. |
| 2 | v2 resolves the original D19 all-scan nominal-scope problem, but the remaining failure points upstream. | Physics A2; Critical A2; Constructive A2 | A, A, A | A | `partial_commitment_status.json` now includes D19 and states that `peak` is primary while `all_scan` is cross-check only. However, `1994_near_peak` also fails with chi2/ndf = 38.14345019943581/9, p = 1.642807796952022e-05, and status `review_required_chi2_alarm`. The Phase 4b sample-definition hypothesis was tested and is not sufficient to explain the remaining alarm. |
| 3 | Phase 4a response/covariance model must be audited before any Phase 4b PASS. | Physics A2; Critical A2; Constructive A2; regression ticket stop point | A, A, A | A | The peak covariance decomposition shows data-stat-only chi2/ndf = 84.3691/9, Phase 4a-model-only chi2/ndf = 78.5289/9, and total covariance chi2/ndf = 35.5490/9. The leading whitened residual is -3.245. This is consistent with response/covariance undercoverage or semantics, not a resolved local 4b presentation issue. |
| 4 | `partial_whitened_residuals_peak.png` and `partial_whitened_residuals_all_scan.png` have legend/text overlap in the experiment-label area. | Plot validation A1 | A | A | Plot-validator red flags are automatically Category A and cannot be downgraded. Direct inspection confirms the legend text overlaps the ALEPH/Open Data/top label area in both figures. This is a local plot fix required before any re-review PASS, although it is not the physics origin of the regression. |
| 5 | Human-gate wording remains too permissive. | Critical B1; Constructive B1 | B, B | B | The phrase "clear, resolve, or regress" can be read as allowing a procedural override of a p < 0.05 validation failure. The next human-facing note must state that this v2 state cannot be approved for Phase 4c; the allowed outcomes are regression assignment or a regenerated and re-reviewed Phase 4b artifact after the upstream issue is fixed. |
| 6 | D19 commitment status. | Physics checks; Critical checks; Constructive checks; `partial_commitment_status.json` | Passed / fixed | Cleared | D19 is no longer a blocking commitment failure in v2. The primary validation is peak-only and `all_scan` is cross-check only. The unresolved issue is the failed peak validation, not D19 scope compliance. |
| 7 | BibTeX validation warnings. | BibTeX validation | C | C | BibTeX validation passes. Orphaned entries and a branch-pinned Rivet URL are warning-only and do not affect the Phase 4b physics verdict. |
| 8 | Constructive suggestions to preserve high-scan diagnostic context and add an explicit "local Phase 4b fix exhausted" row. | Constructive C1, C2 | C, C | C | These are useful for the next regression narrative. They are not independently blocking beyond the Category A regression requirement. |

Consolidated counts: Category A = 4 total (three physics/regression entries and one automatic plot red flag); Category B = 1; Category C = 2. D19 is cleared in v2 and is not counted as an unresolved finding.

## Regression Checklist Evaluation

| Check | Arbiter evaluation |
|---|---|
| Any validation test failures without 3 documented remediation attempts? | **Yes.** The primary peak validation fails with p = 4.7657858758371144e-05, and `1994_near_peak` also fails with p = 1.642807796952022e-05. The v2 partitioning is a diagnostic/remediation attempt for the all-scan hypothesis, but it did not resolve the peak validation failure. This triggers regression under methodology 6.7. |
| Any single systematic > 80 percent of total uncertainty? | No confirmed single named systematic in the Phase 4b artifact. However, the aggregate Phase 4a expected-model covariance contributes 85.44764927737998 percent of the reduced trace for the peak diagnostic. Because this is an aggregate model component rather than a named systematic source, I do not count it as a standalone checklist trigger, but the Phase 4a regression must decompose it into named sources and verify that no single source dominates. |
| Any GoF toy distribution inconsistent with observed chi2? | Not applicable. No GoF toy distribution is presented for this Phase 4b diagnostic. |
| Any flat-prior gate excluding > 50 percent of bins? | No. No flat-prior gate or bin-exclusion gate is used. |
| Any tautological comparison presented as independent validation? | No current evidence. The 10 percent data comparison is against frozen Phase 4a references and is not used to tune the correction. Published-input `R_l` and `N_nu` remain external context only. |
| Any visually identical distributions that should be independent? | No such issue was found in the reviewed artifacts or inspected key plots. |
| Any result with > 30 percent relative deviation from a well-measured reference value? | Not applicable to a final physics parameter because Phase 4b quotes no local `R_l`, `N_nu`, alpha_s, lineshape parameter, or full-data observed result. The active issue is validation failure, not a reported parameter deviation. |
| All binding commitments D1-DN from the strategy fulfilled or formally revised? | D19 is **cleared in v2**: `peak` is primary and `all_scan` is cross-check only. The commitment JSON also preserves D1, D5, D7, D8, D10, D11, D15, D17, D18, and D21. No binding-commitment violation is adjudicated here, but the validation failure still blocks advancement. |
| Is the fit chi2 identically zero or algebraically circular? | No. No final fit is quoted, and the relevant validation chi2 is high, not zero. |
| Plot-validator red flags present? | **Yes.** The two whitened-residual figures have top legend/text overlap. Under the arbiter prompt, plot-validator red flags are automatic Category A. |

At least one mandatory checklist item is checked. Phase 4b v2 cannot PASS.

## Required Regression Tasks

1. Open a non-destructive regression to **Phase 4a response/covariance modeling**. Update or supersede the existing regression ticket to reflect the v2 evidence: the Phase 4b all-scan sample-definition issue has been tested, D19 scope is fixed, and the primary peak and `1994_near_peak` validations still fail.
2. Audit Phase 4a response semantics and correction inputs: `tgen` versus `tgenBefore`, particle-level definition consistency, bin-by-bin correction adequacy, normalization-constraint handling, reduced-vector chi2 construction, and whether the Phase 4a covariance honestly covers real peak data/MC shape differences.
3. Decompose the Phase 4a expected-model covariance into named sources. Verify that no single source is silently dominating the total and that the stress-test/alternative-method covariance is not under-covering the observed peak residual.
4. Do not retune correction factors, resize systematics, change binning, or select a fit range using the 10 percent data. The 10 percent data may diagnose the failure origin but must not be used to tune the model.
5. If the Phase 4a audit shows the mismatch is already present at detector level due to branch semantics, hadronic selection, local period/sample composition, or data/MC modeling inputs, cascade to **Phase 3 selection/input modeling** and then rebuild affected Phase 4a and Phase 4b outputs.
6. Regenerate Phase 4b after the upstream fix using the same fixed 10 percent split and no full-data access. Rebuild `INFERENCE_PARTIAL.md`, the analysis note, PDF, JSON outputs, and all affected figures non-destructively.
7. Fix the two whitened-residual plots so their legends do not overlap the ALEPH/Open Data/top label area. Re-run plot linting and require a fresh plot-validation pass.
8. Tighten the human-gate wording in the next note: the current v2 state cannot be approved for Phase 4c. The allowed outcomes are regression assignment or a regenerated/re-reviewed Phase 4b artifact after remediation.
9. Re-review the affected upstream phase if it changes, then rerun the full Phase 4b 4-bot plus BibTeX review panel. Only a documented Phase 4b PASS can be presented to the human gate.

## Human Gate Status

**Blocked.** The compiled Phase 4b v2 PDF is not approval-ready for human-gate clearance. It may be used as evidence of the current failed validation state, but it must not be presented as a PASS package and cannot authorize Phase 4c full-data unblinding.
