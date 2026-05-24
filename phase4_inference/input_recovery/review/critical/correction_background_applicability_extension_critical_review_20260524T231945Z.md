# Critical Review: Correction/Background Applicability Extension

Date: 2026-05-24 UTC  
Reviewer role: Critical Reviewer  
Artifact:
`phase4_inference/input_recovery/outputs/correction_background_applicability_extension_20260524T231945Z.md`  
Guard:
`phase4_inference/input_recovery/outputs/correction_background_applicability_extension_20260524T231945Z.json`

## Process Limitation

Repository instructions require review subagents to use `model: "opus"`.
This API exposes no opus model option, so this review cannot claim opus
compliance. This is a process limitation of the execution interface, not a
physics finding on the artifact.

No dedicated Read tool is exposed in this interface, and `rg` is unavailable
locally. I read the requested context with non-mutating full-file shell
fallbacks and used Pixi-managed JSON inspection for the guard. This is a
focused source/local-semantics review, not a full analysis-note/PDF review.

## Verdict

PASS.

No Category A or Category B findings were found for this focused
correction/background applicability extension. The artifact correctly keeps
`correction_background_applicability` blocked as
`candidate_only_not_activated`, does not activate EP-99-104 Table 9
correction/background candidates for the local compact archive, preserves the
anti-circularity guards, and authorizes no Phase 4b execution, human gate,
Phase 4c, full unblinding, final result, local `R_l`/`N_nu`, or alpha-s path.

## Review Questions

1. **Is `correction_background_applicability.current_passes=false` and does
   status remain `candidate_only_not_activated`?** Yes. The markdown states
   the extension found no evidence advancing the blocker beyond
   `candidate_only_not_activated` and explicitly records
   `current_passes=false` (artifact lines 10-21). The blocker verdict repeats
   `current_status = "candidate_only_not_activated"` and
   `current_passes = false` (lines 109-119). The JSON guard sets
   `current_status: "candidate_only_not_activated"`, `current_passes: false`,
   and `advanced_beyond_candidate_only_not_activated: false` (JSON lines
   39-48). The Pixi-managed JSON guard also passed with
   `current_status= candidate_only_not_activated` and
   `current_passes= False`.

2. **Does the artifact overclaim EP-99-104 Table 9, DPHEP/FCC CLAS16, local
   compact flags, or local process metadata?** No. EP-99-104 Table 9 is
   treated as an official published candidate source only (artifact lines
   12-17 and 37). This is consistent with the upstream candidate inventory,
   which says the Table 9 values are not activated and leave local selection
   equivalence, period mapping, background applicability, and covariance
   unresolved (candidate artifact lines 5-10 and 23-35). The extension says
   DPHEP/FCC CLAS16 is preservation/subset-validation context, not a proof of
   local compact completeness, Table 9 denominator equivalence, local
   background categories, uncertainties, or covariance (artifact lines
   64-78). This matches the period/luminosity extension, which keeps FCC
   evidence subset-level and not blocker-resolving (period extension lines
   72-77 and 117-121). Local compact flags are described as provenance and
   diagnostic selected-event metadata only; the artifact explicitly rejects
   `passesAll`, `passesNTupleAfterCut`, `passesLEP1TwoPC`, related flags, and
   `process` as official denominator/background-label proof (artifact lines
   80-88). That matches the prior correction contract, which marks local flags
   and `process` insufficient (contract lines 45-59 and 63-79).

3. **Does it preserve anti-circularity?** Yes. The markdown says Table 21 or
   selected-count agreement remains forbidden as a correction/background
   calibration and is not used as correction, background, luminosity, or
   archive-fraction input (artifact lines 47-52). The JSON sets
   `table21_used_for_mapping_or_correction=false`,
   `luminosity_derived_from_counts=false`,
   `correction_derived_from_selected_count_agreement=false`,
   `background_derived_from_selected_count_agreement=false`,
   `archive_fraction_derived_from_selected_count_agreement=false`, and
   `selected_count_agreement_used_as_calibration=false` (JSON lines 28-37).
   This is consistent with the binding scope, which leaves final hadronic
   lineshape values unauthorized until all six blockers pass and forbids
   fabricating local `R_l`/`N_nu`/alpha-s paths (prompt lines 92-110).

4. **Are all authorization booleans false for Phase 4b execution, human gate,
   Phase 4c, full unblinding, final results, local `R_l`/`N_nu`, and
   alpha-s?** Yes. The markdown authorization table sets
   `phase4b_execution_authorized`, `phase4b_10_percent_validation_executed`,
   `human_gate_package_ready`, `phase4b_human_gate_authorized`,
   `phase4c_authorized`, `full_unblinding_performed`,
   `final_results_authorized`, `local_R_l_authorized`,
   `local_N_nu_authorized`, and `alpha_s_authorized` to `false` (artifact
   lines 90-107). The JSON additionally sets `analysis_note_modified`,
   `pdf_modified`, `local_lepton_results_authorized`,
   `local_alpha_s_authorized`, and `alpha_s_authorized` to false (JSON lines
   12-27). The Pixi guard counted 14 authorization booleans and all were
   false.

5. **Are provenance labels restricted to the exact approved labels?** Yes.
   The controlling prompt requires exactly `measured_from_archived_data`,
   `measured_from_MC`, `published_external_input`, and `theory_input` (prompt
   lines 104-106). The JSON `approved_provenance_labels` list contains exactly
   those four strings (JSON lines 50-55). A Pixi-managed recursive JSON walk
   found only `measured_from_archived_data`, `measured_from_MC`, and
   `published_external_input` in provenance-bearing fields; all are approved.
   `theory_input` is approved but not needed by this extension.

6. **Does it avoid final cross sections, fits, and physics-result quotes?**
   Yes. The markdown states no Phase 4b 10 percent validation was run and no
   analysis-note markdown, TeX, or PDF files were created or modified
   (artifact lines 19-22). It also states no final hadronic cross sections,
   final lineshape parameters, local lepton quantities, local `R_l`, local
   `N_nu`, event-shape result, or alpha-s result is authorized (artifact lines
   105-107). The JSON guard sets `final_cross_sections_quoted=false`,
   `local_fit_executed=false`, and
   `final_mz_gamma_z_sigma0_had_quoted=false` (JSON lines 35-37). The
   upstream readiness extension likewise says all six blockers remain
   non-passing and no 10 percent validation, AN/PDF update, human gate, Phase
   4c, full unblinding, final hadronic lineshape results, local lepton
   results, local `R_l`, local `Gamma_l`, local `N_nu`, or alpha-s can proceed
   (readiness extension lines 95-121).

## Guard Checks

- Pixi-managed JSON guard: PASS. It reported
  `JSON_GUARD_PASS`, `current_status= candidate_only_not_activated`,
  `current_passes= False`, `authorization_false_count= 14`,
  `anti_circularity_false_count= 9`, `strict_tests_false_count= 5`, and
  approved provenance labels only.
- `git diff --check`: PASS with no output.

## Category A Findings

None.

## Category B Findings

None.

## Category C Suggestions

None.

## Final Classification

PASS.
