# Phase 4b Constructive Review

Role: constructive reviewer  
Phase: 4b 10% data validation  
Primary PDF: `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v1.pdf`  
Primary artifact: `phase4_inference/4b_partial/outputs/INFERENCE_PARTIAL.md`

## Verdict

**ITERATE before human-gate clearance.**

The Phase 4b note is honest about the 10% validation result: it does not call the result a pass, it keeps full-data Phase 4c blocked, and it preserves the corrected scope with no local lepton channels, local `R_l`, local `N_nu`, local `R_l`-based alpha-s, count-derived luminosity, or full-data observed result. However, the primary corrected-thrust validation has a predeclared high-chi2 alarm and is not yet diagnosed well enough to clear the human gate.

Regression is not forced by this constructive review alone because the note has not hidden or accepted the problem as a measurement. If the requested Phase 4b diagnostics trace the discrepancy to Phase 3 selection modelling or the Phase 4a correction/covariance model, or if three documented remediation/diagnosis attempts cannot make the alarm interpretable, the arbiter should open a regression ticket.

## Category A Findings

### A1. The 10% corrected-thrust validation alarm blocks Phase 4b PASS until diagnosed

The primary Phase 4b validation statistic fails the stated alarm band. `partial_validation_comparisons.json` gives `status = review_required_chi2_alarm`, full-covariance chi2 = 34.800622 for 9 dof, chi2/ndf = 3.866736, p = 6.460568e-05, and maximum absolute pull = 2.959619. The AN reports the same values in the abstract, the Phase 4b validation section, the human-gate checklist, and the conclusion.

This is correctly framed as an alarm, not as a successful validation. But the review protocol asks Phase 4b reviewers whether diagnostics are clean and whether the human gate has enough context to act. They are not clean: the secondary comparison to the Phase 4a corrected expected density is also poor, chi2 = 43.046026 for 9 dof, chi2/ndf = 4.782892, p = 2.114078e-06. The note must iterate before gate clearance with a bounded diagnosis that does not retune correction factors, covariance sizes, binning, or fit range after seeing the 10% data.

Minimum acceptable iteration:

- Add a compact alarm-diagnosis subsection before the human-gate checklist that decomposes the high chi2 into bin or eigenmode contributions using the already-unblinded 10% sample.
- Quantify whether the discrepancy is concentrated in the off-peak/scan composition, detector-level shape, correction method, or covariance model using only frozen Phase 4a inputs and the fixed 10% sample.
- State the decision rule for the arbiter/human gate: clear with a documented limitation, iterate again, or regress to the origin phase if the issue is upstream.

## Category B Findings

### B1. The partial-data pull diagnostics omit the required pull RMS and exceedance counts

The AN reports the maximum absolute pull as 2.96 and shows the per-bin pull plot, but it does not quote the pull RMS or the observed counts above the usual 2 sigma and 3 sigma thresholds for the 10% validation. From `partial_validation_comparisons.json`, the ten pulls are `[-0.644, 1.450, 1.777, 0.210, -0.030, -1.487, -1.066, -2.960, -2.589, -0.481]`, giving pull RMS = 1.574, 2 of 10 bins with |pull| > 2, and 0 of 10 bins with |pull| > 3.

The analysis-note methodology requires pull RMS and expected exceedance context when reporting pull distributions. This information matters here because the chi2 alarm is not driven by a single >3 sigma bin; it is a correlated shape discrepancy. Add the pull RMS, expected exceedance counts for 10 bins, and a one-sentence interpretation next to Table `partial-thrust-results` or the human-gate checklist.

### B2. The 10% pull figure obscures the +3 sigma alarm threshold

The rendered `partial_corrected_thrust_pulls.png` places the legend directly on top of the +3 sigma red threshold line. This is not as severe as a data/label collision, but it weakens the exact figure a human gate will use to inspect the validation alarm. Move the legend or threshold annotation so both +3 and -3 sigma references are unobstructed in the compiled PDF.

## Category C Suggestions

### C1. Add a chi2 eigenmode or whitened-residual table

The covariance matrix is highly structured but numerically usable: `partial_covariance_diagnostics.json` reports the reduced total diagnostic covariance rank = 9, minimum eigenvalue = 4.531e-06, maximum eigenvalue = 0.038474, condition number = 8492.099, and PSD = true. A small table of the leading whitened residual/eigenmode contributions would make clear whether the high chi2 is a coherent shape mode or a few local bins.

### C2. Add a scan-group or energy-slice diagnostic using only the fixed 10% data

The note already states that the local data include off-peak scan metadata while the MC correction is a single near-peak 1994 sample. A fixed-sample breakdown of the detector-level or corrected residual by local scan group would help distinguish an energy-composition issue from a correction-method issue without exposing any additional data.

### C3. Add a covariance-component sensitivity check

The current total diagnostic covariance combines 10% data statistics with the Phase 4a expected-model covariance. A diagnostic-only table showing the primary residual tested against data-stat-only, Phase 4a-model-only, and total covariance would help identify whether the alarm is undercoverage, model-shape tension, or both. This must be framed as diagnosis only, not as permission to resize the covariance after unblinding.

### C4. Make the non-tuning rule operational

The note correctly says not to tune corrections or systematics after seeing 10% data. It would be stronger if the human-gate checklist named allowed and forbidden next actions explicitly: allowed diagnostics on the fixed 10% sample, code/audit checks against frozen inputs, and regression to upstream phases; forbidden correction-factor retuning, post-hoc systematic inflation, bin dropping, or fit-range selection based on the 10% residuals.

## Checks That Passed

- **Scope honesty:** `blinding_guard.json` records `full_unblinding_performed = false`, `phase4c_approval_required = true`, and forbidden outputs absent for Phase 4c observed result, full-data corrected thrust, local lepton-channel yields, local `R_l`, local `N_nu`, local `R_l`-based alpha_s, and count-derived luminosity. The AN repeats these restrictions in the abstract, provenance, human-gate checklist, and conclusion.
- **Number consistency:** The AN values for the primary 10% validation match `partial_validation_comparisons.json`: chi2/ndf = 34.8006/9 = 3.8667, p = 6.46e-05, max pull = 2.96, status `review_required_chi2_alarm`. The secondary comparison also matches: chi2/ndf = 43.0460/9 = 4.7829, p = 2.11e-06.
- **Covariance handling:** The note uses the full reduced covariance for the primary chi2 and labels diagonal-only comparisons as diagnostic-only. The serialized reduced total covariance is PSD with rank 9 and condition number 8492.099, below the 1e10 convention threshold.
- **Phase 4a carry-forward:** Phase 4a closure remains healthy in the carried reference: chi2 = 7.182719 for 9 dof, p = 0.618102. The Phase 4b problem is therefore a 10% data-readiness alarm, not a stale Phase 4a closure failure hidden in the note.
- **Compiled output:** The TeX log records `Output written on ANALYSIS_NOTE_4b_v1.xdv (44 pages, 868820 bytes)` and contains no undefined-reference, undefined-citation, LaTeX-error, or overfull diagnostics in the searched warning lines.

## Category Counts

- Category A: 1
- Category B: 2
- Category C: 4
