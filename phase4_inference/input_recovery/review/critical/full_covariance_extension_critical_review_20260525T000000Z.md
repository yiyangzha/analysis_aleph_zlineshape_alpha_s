# Critical Review: Full-Fit Covariance Source-Recovery Extension

Date: 2026-05-25 UTC
Reviewer role: Critical Reviewer
Artifact:
`phase4_inference/input_recovery/outputs/full_covariance_extension_20260525T000000Z.md`
Guard:
`phase4_inference/input_recovery/outputs/full_covariance_extension_20260525T000000Z.json`

## Review Scope

This is a focused source/covariance readiness review of the
`full_fit_covariance` input-recovery extension. It is not a full Phase 4b
analysis-note, PDF, plot, BibTeX, or human-gate review. I did not modify the
artifacts under review.

Process limitation recorded: repository instructions require subagents and
reviewers to use `model: "opus"` (`AGENTS.md:185-186` and
`AGENTS.md:317`), but this API exposes no opus option. This review therefore
cannot claim opus compliance. The artifact and JSON under review record the
same limitation (`full_covariance_extension_20260525T000000Z.md:25-26` and
`full_covariance_extension_20260525T000000Z.json:6-8`).

No dedicated Read tool is exposed in this interface, and `rg` is unavailable.
I used non-mutating shell fallbacks for file inspection and Pixi-managed
structured JSON checks.

## Evidence Checked

- The reviewed artifact status is
  `row_level_candidate_covariance_not_final_fit_covariance` at
  `full_covariance_extension_20260525T000000Z.md:9-13`, and the blocker
  verdict repeats `full_fit_covariance.current_passes = false` at
  `full_covariance_extension_20260525T000000Z.md:175-177`.
- The JSON agrees: `full_fit_covariance.current_status` is
  `row_level_candidate_covariance_not_final_fit_covariance` and
  `current_passes` is `false` at
  `full_covariance_extension_20260525T000000Z.json:121-124`; the mirrored
  `blocker_verdict` is also non-passing at
  `full_covariance_extension_20260525T000000Z.json:173-176`.
- The prior covariance contract is explicitly non-final, does not construct a
  final fit covariance, and does not unblock final results
  (`HADRONIC_COVARIANCE_CONTRACT.md:7-9`). Its readiness table marks
  Table 2 inactive, correction/background covariance missing, Ref. 41 missing,
  final corrected-cross-section covariance missing, and Table 21 forbidden as
  a correction/covariance source (`HADRONIC_COVARIANCE_CONTRACT.md:27-32`).
- Ref. 41 / ALEPH 99-086 remains source-existence evidence only. The upstream
  recovery artifact states it did not recover the actual complementary
  covariance package or equivalent official package
  (`ref41_period_covariance_recovery_20260524T.md:9-18`), and its blocker
  table keeps `full_fit_covariance` at
  `row_level_candidate_covariance_not_final_fit_covariance`
  (`ref41_period_covariance_recovery_20260524T.md:84`).
- The experiment log independently records the same current full-fit
  covariance status, including Ref. 41 non-recovery, Tables 2/4/5/7/9 as
  preparation or candidate evidence only, unresolved Table 2 convention,
  missing row mapping, missing correction/background/off-peak applicability,
  and no final covariance semantics (`experiment_log.md:18-34`).

## Review Questions

1. **Is it correct that `full_fit_covariance.current_passes=false` and status
   remains `row_level_candidate_covariance_not_final_fit_covariance`?**
   PASS. The markdown records the status at lines 9-13 and the final blocker
   verdict at lines 175-177. The JSON guard has the same status and
   `current_passes=false` at lines 121-124 and 173-176. The Pixi guard
   independently asserted these exact values.

2. **Does the artifact overclaim Ref. 41/ALEPH 99-086 recoverability,
   EP-99-104 Tables 2/4/5/7/9, or preparation matrices?**
   PASS. Ref. 41 is limited to bibliographic/source-existence evidence:
   `actual_ref41_package_recovered = false` and
   `equivalent_official_full_covariance_recovered = false` appear in the
   markdown at lines 64-66 and in JSON at lines 67-70. EP-99-104 Table 2 is
   inactive, Tables 4/5/7 are preparation components only, and Table 9 is
   candidate-only in the markdown component audit at lines 72-76 and JSON
   component status at lines 79-117. The artifact states preparation matrices
   and row-level candidate covariances do not authorize Phase 4b or final fit
   products at lines 119-134.

3. **Does it correctly preserve Table 2 beam-energy convention ambiguity and
   correction/background/off-peak blockers?**
   PASS. Table 2 is explicitly
   `inactive_ambiguous_source_convention` in markdown at lines 85-91 and in
   JSON at lines 81-85. Correction/background applicability is
   `current_passes=false` at markdown line 99, with Table 9 candidate-only.
   Off-peak acceptance remains blocked at markdown lines 105-108 and JSON
   lines 64-65. This is consistent with the upstream off-peak extension, which
   reports peak-only local detector MC and no schema-matched off-peak package
   at `offpeak_acceptance_extension_20260525T000000Z.md:45-60` and
   `current_passes=false` at lines 98-100.

4. **Does it avoid constructing or validating a final covariance while
   claiming final readiness?**
   PASS. The artifact says the final corrected-cross-section covariance
   cannot be constructed at lines 119-134 and states no final covariance,
   PSD validation, or condition number validation was performed at line 130.
   The JSON sets `constructs_final_fit_covariance=false`,
   `final_corrected_cross_section_covariance_constructed=false`,
   `validated_psd=false`, `condition_number_validated=false`, and
   `reviewed_as_final_covariance=false` at lines 121-135. The Pixi guard
   asserted these fields.

5. **Does it preserve anti-circularity: no Table 21 or selected-count
   residual covariance/luminosity/correction inference?**
   PASS. The markdown says no covariance, luminosity, efficiency, correction,
   background, archive fraction, acceptance factor, or calibration was inferred
   from EP-99-104 Table 21 or selected-count residuals at lines 166-170. The
   JSON anti-circularity block sets all ten Table 21, selected-count residual,
   archive-fraction, and count-derived luminosity booleans false at lines
   48-58. The Pixi guard counted ten false anti-circularity booleans.

6. **Are all authorization booleans false for Phase 4b execution, human gate,
   Phase 4c, full unblinding, final results, cross sections/fits, local
   `R_l`/`N_nu`, and alpha_s?**
   PASS. The markdown authorization table sets the requested flags false at
   lines 137-162. The JSON authorization block sets all 24 authorization
   booleans false at lines 22-46, including `phase4b_execution_authorized`,
   `human_gate_authorized`, `human_gate_package_ready`,
   `phase4c_authorized`, `full_unblinding_authorized`,
   `final_results_authorized`, `cross_sections_authorized`,
   `fits_authorized`, `local_R_l_authorized`, `local_N_nu_authorized`,
   `local_R_l_N_nu_authorized`, `local_alpha_s_authorized`, and
   `alpha_s_authorized`. The Pixi guard reported
   `authorization_false_count= 24`.

7. **Are provenance labels restricted to the exact approved labels?**
   PASS. The prompt requires exactly `measured_from_archived_data`,
   `measured_from_MC`, `published_external_input`, and `theory_input`
   (`prompt.md:104-106`), and COMMITMENTS preserves that requirement in D16
   (`COMMITMENTS.md:153`). The JSON `allowed_provenance_labels` list contains
   exactly those four strings and `provenance_labels_used` contains only
   `measured_from_archived_data` and `published_external_input`
   (`full_covariance_extension_20260525T000000Z.json:12-20`). The Pixi guard
   independently checked the allowed set and used subset.

## Guard Checks

- Pixi-managed JSON guard: PASS. Output:
  `JSON_GUARD_PASS`, `authorization_false_count= 24`,
  `anti_circularity_false_count= 10`,
  `provenance_labels_used= ['measured_from_archived_data', 'published_external_input']`,
  and `strict_constructability_tests_false_count= 8`.
- `git diff --check`: PASS with no output.

## Regression Checklist

- Validation test failures without three documented remediation attempts: not
  applicable; this source-recovery extension ran no validation test.
- Single systematic > 80% of total uncertainty: not applicable; no systematic
  budget was produced.
- GoF toy distribution inconsistent with observed chi2: not applicable; no
  fit or GoF toy was produced.
- Flat-prior gate excluding > 50% of bins: not applicable.
- Tautological comparison presented as independent validation: not
  introduced. Table 21 and selected-count residuals remain forbidden inputs.
- Visually identical distributions that should be independent: not
  applicable; no figures or distributions were produced.
- Result with > 30% relative deviation from a well-measured reference: not
  applicable; no physics result was produced.
- Binding commitments silently replaced: not introduced. D8/D14 remain
  blocked for final fit values, D16 provenance is preserved, and D21
  anti-tautology is preserved (`COMMITMENTS.md:145-158` and
  `COMMITMENTS.md:256-265`).
- Fit chi2 identically zero or numerically trivial: not applicable; no fit was
  run.

## Findings

### Category A

None.

### Category B

None.

### Category C

None.

## Verdict

PASS for the scoped full-fit covariance source-recovery extension.

This PASS does not authorize Phase 4b execution, 10 percent validation, the
human gate, Phase 4c, full unblinding, final results, cross sections, fits,
local `R_l`, local `N_nu`, local `R_l`/`N_nu`, local alpha_s, or any final
alpha_s result.
