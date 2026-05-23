# Phase 4a Constructive Review: Corrected Scope

Reviewer role: constructive reviewer, using `/sandbox/work/jfc/src/agents/constructive_reviewer.md` as the governing prompt template.

Compatibility limitation: the analysis instructions request subagents with `model: "opus"`, but this spawn interface exposes no opus override. This review was performed with the available model and records that limitation.

Tooling note: no dedicated Read tool is exposed here, and `rg`, `pdftotext`, `pdfinfo`, and `mutool` are unavailable. I used complete-file shell reads and structured JSON parsing as fallback, reviewed the compiled-PDF status through `ANALYSIS_NOTE_4a_v2.log`, and inspected the rendered figure PNGs that are included in the PDF.

## Verdict

ITERATE

The corrected-scope framing is substantially improved: it does not fabricate local lepton channels, local `R_l`, local `N_nu`, `R_l`-based `alpha_s`, or observed-data results. It also keeps hadronic lineshape fitted values null and provenance-labelled. However, Phase 4a should not pass until the validation covariance, overcoverage, published-reference comparison, plot rendering, and note-completeness issues below are fixed.

## Category A Findings

### A1. Alternative-method and stress-test validation are not yet statistically independent enough for a Phase 4a pass

The NNLS alternative-method cross-check is reported as passing with full-covariance chi2 = 0.935 for 9 degrees of freedom and p = 0.999573 in `thrust_validation.json` and `ANALYSIS_NOTE_4a_v2.md:321`. That covariance includes the same NNLS-minus-bin-by-bin shift as an outer-product systematic, so the quoted p-value is partly tautological.

Evidence:

- `phase4_inference/src/p4a_expected_thrust.py:437-439` constructs `method_cov_density = outer(method_shift_density, method_shift_density)` and adds it to `total_density_cov`.
- `phase4_inference/src/p4a_expected_thrust.py:463` evaluates the method comparison using `total_density_cov`.
- `phase4_inference/src/p4a_expected_thrust.py:535-545` serializes that value as the alternative method's `full_covariance_chi2` and uses it for `passes`.
- Recomputing the same NNLS shift against the reduced statistical covariance gives chi2 = 14.440 for 9 degrees of freedom, chi2/ndf = 1.604, p = 0.1075. That still passes, but it is the non-circular validation number and is materially different from p = 0.9996.

The stress tests have a separate full-covariance gap. `phase4_inference/src/p4a_expected_thrust.py:368` calls `diagonal_chi2`, `p4a_expected_thrust.py:381` serializes only `diagonal_chi2`, and `ANALYSIS_NOTE_4a_v2.md:336` explicitly states the stress-test p-values are diagonal diagnostics. The unfolding convention requires chi2 with the full covariance when a covariance is available.

The same stress tests also trigger the Phase 4a overcoverage rule. Pull RMS values computed from `thrust_validation.json` are 0.588, 0.594, 0.606, and 0.640 for the 5%, 10%, 20%, and 50% stress amplitudes, all below the 0.7 investigation threshold. `ANALYSIS_NOTE_4a_v2.md:327-336` says all four tests pass but does not discuss overcoverage, identify the source that dominates it, or state resolving-power limitations.

Required fix:

- Serialize and report the NNLS comparison against a covariance that excludes the correction-method outer product, preferably the reduced statistical covariance. Use that non-circular number for pass/fail. Keep the total-covariance comparison only as a post-assignment diagnostic.
- For each stress amplitude, compute and serialize full reduced-covariance chi2, p-value, covariance diagnostics, and pass/fail. Keep diagonal chi2 only as a labelled diagnostic.
- Add the mandatory overcoverage discussion: identify the source responsible for the sub-0.7 pull RMS, estimate the pull RMS without that source where feasible, and state the resulting resolving-power limitation.
- Update `INFERENCE_EXPECTED.md`, `ANALYSIS_NOTE_4a_v2.md`, and the relevant JSON.

### A2. The rendered Phase 4a figures have label collisions

The main Phase 4a thrust figures visibly collide the ALEPH/Open Simulation label with the right-side phase/sqrt(s) label. I inspected `thrust_expected_distribution.png`, `thrust_response_matrix.png`, and the related Phase 4a PNG renderings; the top text overlaps around "Open Simulation" and "Phase 4a".

Evidence:

- `phase4_inference/src/plot_p4a_expected.py:47-55` applies the same long `mh.label.exp_label` to all Phase 4a plots with `llabel="Open Simulation"` and `rlabel=r"Phase 4a, sqrt(s) approx 91.2 GeV"`.
- The compiled PDF includes the corresponding PDF figures, so this is not only a quick-look PNG issue.

Required fix:

- Shorten or reposition the plot labels so there is no collision in every Phase 4a PDF/PNG figure.
- Re-run plot generation and PDF compilation.
- Visually inspect the regenerated figures before re-review.

### A3. The compiled Phase 4a analysis note is below the hard page-count threshold

The Phase 4a TeX log reports `Output written on ANALYSIS_NOTE_4a_v2.xdv (28 pages, 559280 bytes)`. The analysis-note instructions classify under 30 pages as Category A. This is close, but still below the explicit threshold.

Required fix:

- Expand with useful reproducibility content, not padding. Natural additions include the corrected non-circular validation diagnostics from A1, the overcoverage study, a published thrust-reference comparison or failed-attempt record, and a fuller branch-specific Phase 4b precondition checklist.
- Recompile and record the resulting page count.

## Category B Findings

### B1. The thrust branch lacks a published numerical reference overlay or a documented failed recovery attempt

The Phase 4a review focus asks for published overlays when reference analyses provide numerical results. The corrected strategy also makes published binned ALEPH/OPAL thrust spectra numerical targets: `phase1_strategy/outputs/STRATEGY.md:93` names published binned ALEPH thrust/1-thrust spectra in HEPData/Rivet, and `STRATEGY.md:352` says Phase 4a must compare the corrected thrust distribution to a cited event-shape prediction.

The current AN does not do that. `ANALYSIS_NOTE_4a_v2.md:340-360` presents the corrected expected thrust distribution, while `ANALYSIS_NOTE_4a_v2.md:396` says the only legitimate Phase 4a comparison is method and provenance. I found no targeted retrieval log entry documenting a failed attempt to obtain binned published thrust distributions for this comparison.

Required fix:

- Add a published thrust/reference overlay with a quantitative comparison, using a cited binned ALEPH/OPAL/Rivet/HEPData target if recoverable.
- If the binned reference cannot be recovered in the current environment, document the targeted search terms, sources checked, and failure mode in the experiment/retrieval log and explain in the AN why the overlay is deferred.

## Category C Suggestions

1. Mirror the convention/reference completeness table from `ANALYSIS_NOTE_4a_v2.md:287-304` into `INFERENCE_EXPECTED.md`; the inference artifact is the first review target and should expose the same traceability.
2. In `commitment_status_phase4a.json`, include central corrected-scope commitments that are currently only implicit in prose, especially D11, D19, and D21. The AN discusses them, but a machine-readable status row would make arbiter checks cleaner.
3. The hadronic lineshape readiness plot would be clearer if the x-axis categories were labelled `blocked`, `partial`, and `ready` rather than a numerical readiness score.

## Strengths To Preserve

- The scope framing is honest. `ANALYSIS_NOTE_4a_v2.md:11`, `:18`, and `:417` clearly block local lepton channels, local `R_l`, local `N_nu`, and local `R_l`-based `alpha_s`.
- The hadronic lineshape status is appropriately conservative. `hadronic_lineshape_status.json` has `fit_quoted = false` and null `M_Z`, `Gamma_Z`, and `sigma0_had` fields while listing exact period mapping, backgrounds, off-peak modelling, ISR model, and fit covariance as blocked or partial.
- The primary split closure is a real independent MC split rather than same-sample algebra. `thrust_validation.json` reports split-closure full-covariance chi2 = 7.183 for 9 degrees of freedom, p = 0.618, with maximum pull 1.589.
- Systematic variation sizes are measured from MC comparisons or validation residuals. I did not find arbitrary flat variations such as an unsupported +/-50% background assignment in the corrected Phase 4a thrust outputs.

ITERATE
