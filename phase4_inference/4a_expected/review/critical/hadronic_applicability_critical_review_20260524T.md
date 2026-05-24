# Critical Review: Phase 4a Hadronic Applicability Diagnostic

Review scope: commit `bfacd73` (`feat(phase4): add hadronic applicability diagnostics`) and the targeted hadronic lineshape preparation diagnostic only. I did not require blocked local lepton, local `R_l`, or D19 thrust paths.

Verdict: **ITERATE for this diagnostic only**. I find no Category A issue in the current diagnostic content, but two Category B issues should be fixed before a targeted PASS. This review does **not** approve Phase 4b, Phase 4c, unblinding, or any final lineshape fit.

## Category A Findings

None.

## Category B Findings

### B1. `p4a-check` does not scan the new diagnostic markdown for forbidden result quotes

Evidence: `check_expected_artifact.py` defines `HADRONIC_APPLICABILITY = OUT / "HADRONIC_APPLICABILITY.md"` and requires the file to exist at lines 36-38 and 75-77, and it checks the diagnostic JSON flags at lines 137-142. However, the forbidden-result regex scan reads only `ARTIFACT = OUT / "INFERENCE_EXPECTED.md"` at line 20 and applies the regex loop to `artifact = ARTIFACT.read_text()` at lines 161-167. A future accidental line like `M_Z = ...` in `HADRONIC_APPLICABILITY.md` would not be caught unless the JSON also changed.

Current artifact state is clean: my direct regex check found no forbidden hits in `HADRONIC_APPLICABILITY.md`, and the JSON records `fit_quoted = false`, `physics_results = {"Gamma_Z": null, "M_Z": null, "sigma0_had": null}`, and `calibration_from_table21 = false`. The gap is the guard coverage, not the current prose.

Required fix: apply the same `FORBIDDEN_RESULT_PATTERNS` scan to `HADRONIC_APPLICABILITY.md` and require the explicit blocked-status phrases for final `M_Z`, `Gamma_Z`, `sigma0_had`, local lepton-channel quantities, local `R_l`, local `N_nu`, and local `R_l` alpha_s in that artifact.

### B2. Diagnostic pull uncertainties omit published luminosity uncertainty

Evidence: the diagnostic rate formula uses published luminosity in the denominator, `denominator = luminosity_nb_inv * efficiency` when an efficiency is present (`p4a_hadronic_applicability.py` lines 117-119), so the local diagnostic rate uncertainty should include a luminosity term if it is presented as a pull. The current `local_rate_uncertainty` includes `1/N_selected` and optionally `(efficiency_unc / efficiency)^2`, but no luminosity term (`p4a_hadronic_applicability.py` lines 95-101). The recovered ALEPH inputs include luminosity relative uncertainties in Table 5, with unit `10^-5 relative Delta L/L` and `total_error` rows (`aleph_ep_99_104_inputs.py` lines 92-113), plus correlated luminosity information in Tables 6 and 7 (`aleph_ep_99_104_inputs.py` lines 115-132 and the serialized Table 7).

The omission does not change the qualitative conclusion: the generated-before candidate has mean ratio 1.1032 and maximum diagonal pull 132.66, while the raw selected rate has mean ratio 0.8282 and maximum diagonal pull 193.07 in the JSON model summaries. But the artifact presents `Max |pull|` values in `HADRONIC_APPLICABILITY.md` lines 44-50, so the uncertainty model should propagate every denominator uncertainty available at this diagnostic level, or explicitly label the pull as excluding luminosity uncertainty.

Required fix: add the published luminosity statistical/systematic uncertainty term to the local candidate uncertainty where the mapping is known enough to do so. If the luminosity covariance is intentionally not used at this diagnostic stage, rename the reported quantity to make the omission explicit, for example `pull_excluding_luminosity_covariance`, and document the expected size of the omitted term.

## Category C Suggestions

### C1. The plot would be clearer with an explicit note that the Table 21 points are references, not calibration targets

The rendered `hadronic_applicability_cross_sections.png` is readable: no text collision, no legend overlap, ratio panel shares the x axis, and the large 1995 outlier is visible rather than hidden. The plotting code uses `figsize=(10, 10)`, `sharex=True`, and `hspace=0` at lines 61-68; passes explicit `yerr` for the published reference, candidate rates, and ratios at lines 74-82 and 101-119; uses `ALEPH Open Data` labeling with `data=True` at lines 136-143; and saves PDF and PNG at lines 146-149. `pixi run lint-plots` reported no plotting violations in 31 files.

The legend label `Published ALEPH Table 21` is accurate, and the caption says Table 21 is an external reference. A small in-plot or caption-level phrase like "external reference only" would further reduce the chance that a reader mistakes the published points for a calibration anchor.

## Checks Performed

- Anti-circularity: passed for current content. The artifact states that Table 21 is used only as an external validation/reference target and no luminosity, efficiency, background, or scale factor is derived from it (`HADRONIC_APPLICABILITY.md` lines 20-27). The implementation sets `anti_tautology_status = "external_reference_only_not_calibration"` in each rate row (`p4a_hadronic_applicability.py` lines 149-151) and writes `calibration_from_table21 = False` in the JSON guard (`p4a_hadronic_applicability.py` lines 312-316).

- No final result quote: passed for current content. The diagnostic artifact says it does not quote final `M_Z`, `Gamma_Z`, or `sigma0_had` (`HADRONIC_APPLICABILITY.md` lines 5-10) and says no D19 thrust, observed thrust, Phase 4b/4c thrust, local lepton-channel, local `R_l`, local `N_nu`, or local `R_l` alpha_s path is revived (`HADRONIC_APPLICABILITY.md` lines 90-96). The JSON records `fit_quoted = false` and null physics results.

- Ratio-only or indicative-luminosity rows: passed. The category function excludes rows with `ratio_only_due_luminosity` or non-measured Table 4 luminosity from `independent_absolute_validation` (`p4a_hadronic_applicability.py` lines 83-92), and summaries use only rows with `validation_category == "independent_absolute_validation"` (`p4a_hadronic_applicability.py` lines 174-179). My JSON count found 10 independent row references, 2 ratio-only diagnostic row references, and 15 rows with no Table 21 reference; rate rows split into 50 independent and 10 ratio-only diagnostic rows.

- Diagnostic formula and units: partially passed, with B2 above. The core rate units are coherent if `L_pub_nb_inv` is in nb^-1: `N_selected / L_pub_nb_inv` gives nb, and `N_selected / (L_pub_nb_inv * epsilon)` also gives nb (`HADRONIC_APPLICABILITY.md` lines 20-27; `p4a_hadronic_applicability.py` lines 117-125). The missing luminosity uncertainty is the remaining issue.

- Pixi wiring: passed. `pixi.toml` defines `p4a-hadronic-applicability = "python phase4_inference/src/p4a_hadronic_applicability.py && python phase4_inference/src/plot_p4a_hadronic_applicability.py"` at line 83. The active `p4a` chain includes both new scripts at line 88, and `all` includes both new scripts in the Phase 4a segment at line 96. `pixi run p4a-check` passed during this review.

- Plot standards and misleading-error-bar check: passed for the targeted plot, apart from C1. The code passes explicit uncertainties for derived quantities and uses a proper ratio layout. The rendered PNG has visible labels, no overlap, and the error bars are not mplhep auto-errors.

## Scope Boundary

This review is only a targeted critical review of the hadronic applicability diagnostic. It does not approve Phase 4b, Phase 4c, human-gate presentation, full-data unblinding, a final `M_Z`/`Gamma_Z`/`sigma0_had` fit, local lepton-channel measurements, local `R_l`, local `N_nu`, local `R_l` alpha_s, or any D19 thrust continuation.
