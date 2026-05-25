# Critical Review: Off-Peak Acceptance/Detector-MC Extension

Date: 2026-05-25 session label  
Reviewer role: focused Critical Reviewer for the Phase 4b off-peak acceptance/detector-MC extension.

Scope: focused source/local-semantics review only. This is not a full
analysis-note, PDF, fit, systematics, or unblinding review. I did not modify
the artifacts under review.

Artifacts reviewed:

- `phase4_inference/input_recovery/outputs/offpeak_acceptance_extension_20260525T000000Z.md`
- `phase4_inference/input_recovery/outputs/offpeak_acceptance_extension_20260525T000000Z.json`

## Process Limitation

Repository instructions require review subagents to use `model: "opus"`.
This API exposes no opus option, so this review cannot claim opus compliance.
This is a process limitation of the execution interface, not a physics finding
on the artifact.

This interface also exposes no dedicated Read tool. I inspected the requested
context with non-mutating full-file shell fallbacks and Pixi-managed
structured JSON checks.

## Verdict

PASS.

No Category A or Category B findings were found for this focused extension.
The artifact correctly keeps `offpeak_acceptance_or_detector_mc` blocked,
treats EP-99-104 and DPHEP/FCC material as non-activating context, preserves
the anti-tautology guards, and authorizes no Phase 4b execution, human gate,
Phase 4c, full unblinding, final result, local `R_l`/`N_nu`, or alpha-s path.

## Evidence And Review Questions

1. `offpeak_acceptance_or_detector_mc.current_passes=false` and status remains
   `STILL BLOCKED`.

   Pass. The markdown guard table sets
   `offpeak_acceptance_or_detector_mc.current_passes` to `false` at
   `offpeak_acceptance_extension_20260525T000000Z.md:69-75`. The blocker
   verdict then states `current_status = "STILL BLOCKED"` and
   `current_passes = false` at
   `offpeak_acceptance_extension_20260525T000000Z.md:96-106`. The JSON repeats
   `current_status: "STILL BLOCKED"`, `current_passes: false`, and
   `advanced_beyond_still_blocked: false` at
   `offpeak_acceptance_extension_20260525T000000Z.json:137-141`. My
   Pixi-managed guard reported `current_status= STILL BLOCKED` and
   `current_passes= False`.

2. The artifact does not overclaim EP-99-104 official off-peak MC context or
   DPHEP/FCC preservation context.

   Pass. The artifact says EP-99-104 documents official ALEPH off-peak MC and
   energy-dependent efficiency context, but classifies it as "Published
   external context only; not activated for the local compact archive" at
   `offpeak_acceptance_extension_20260525T000000Z.md:43-50`. The strict
   promotion tests reject activation because the acceptance correction is not
   schema matched, selection equivalence is not proven, uncertainties are not
   propagated to the compact archive, and no scan-point covariance was
   recovered at `offpeak_acceptance_extension_20260525T000000Z.md:52-61`.
   The JSON likewise sets `promotes_blocker: false` and
   `public_schema_matched_package_found: false` at
   `offpeak_acceptance_extension_20260525T000000Z.json:88-94`.

   The DPHEP/FCC statement is also limited correctly: prior reviewed work is
   cited as preservation/subset-validation context, not a mapping from local
   `recons_aftercut` files to official acceptance/correction denominators
   (`offpeak_acceptance_extension_20260525T000000Z.md:49`). This is consistent
   with the reviewed correction/background extension, which kept DPHEP/FCC
   material from proving denominator equivalence or source-specific background
   applicability.

3. The local inventory check avoids mistaking data files or peak-only MC for
   schema-matched off-peak detector MC.

   Pass. The markdown says `/sandbox/work/mc` contains 40
   `LEP1MC1994_recons_aftercut-*.root` files, with representative `t`, `tgen`,
   and `tgenBefore` trees carrying `Energy = 91.199997` GeV only, and
   classifies this as "Peak-only local detector MC; not off-peak coverage" at
   `offpeak_acceptance_extension_20260525T000000Z.md:45`. It also says local
   data include off-peak data-side compact archives and `Something.root` with
   histogram key `H;1`, not a schema-matched detector-MC tree, at
   `offpeak_acceptance_extension_20260525T000000Z.md:46`.

   The JSON inventory records the same checks: seven data-side ROOT files
   checked, MC glob `LEP1MC1994_recons_aftercut-*.root`, `mc_file_count: 40`,
   representative MC energy unique values `[91.199997]`,
   `extra_data_file_something_root_has_schema_matched_tree: false`,
   `schema_matched_offpeak_detector_mc_recovered: false`, and
   `acceptance_vs_energy_correction_recovered: false`
   (`offpeak_acceptance_extension_20260525T000000Z.json:65-87`). My
   Pixi-managed guard independently checked those fields and reported
   `mc_file_count= 40` and `representative_mc_energy_unique_values=
   [91.199997]`.

4. Anti-tautology is preserved: no Table 21, selected-count residual,
   cross-section residual, or back-substitution acceptance inference.

   Pass. The markdown states Table 21 was not used for acceptance, correction,
   tuning, luminosity, calibration, or fit choices, and selected-count and
   candidate cross-section residuals were not used to infer acceptance at
   `offpeak_acceptance_extension_20260525T000000Z.md:63-67`. The guard table
   sets `table21_used_for_acceptance_or_correction`,
   `acceptance_inferred_from_selected_counts`,
   `acceptance_inferred_from_table21_residuals`, and
   `cross_section_back_substitution_used` to `false` at
   `offpeak_acceptance_extension_20260525T000000Z.md:69-75`.

   The JSON anti-tautology object sets all seven anti-tautology booleans
   false, including `selected_count_residual_used_for_acceptance`,
   `candidate_cross_section_residual_used_for_acceptance`,
   `cross_section_back_substitution_used`, `luminosity_derived_from_counts`,
   and `archive_fraction_inferred_from_selected_counts`
   (`offpeak_acceptance_extension_20260525T000000Z.json:103-110`). The custom
   Pixi guard reported `anti_tautology_false_count= 7`.

5. All authorization booleans are false for Phase 4b execution, human gate,
   Phase 4c, full unblinding, final results, cross sections/fits, local
   `R_l`/`N_nu`, and alpha_s.

   Pass. The markdown authorization table sets the requested guards to false:
   `phase4b_execution_authorized`,
   `phase4b_10_percent_validation_authorized`,
   `human_gate_package_ready`, `phase4b_human_gate_authorized`,
   `phase4c_authorized`, `full_unblinding_authorized`,
   `full_unblinding_performed`, `final_results_authorized`,
   `cross_sections_authorized`, `cross_sections_derived`, `fits_authorized`,
   `local_fit_executed`, `local_R_l_authorized`, `local_N_nu_authorized`,
   `local_R_l_N_nu_authorized`, and `alpha_s_authorized` at
   `offpeak_acceptance_extension_20260525T000000Z.md:76-94`.

   The JSON authorization object is stricter and sets 23 authorization/result
   booleans to false, including `final_hadronic_lineshape_results_authorized`,
   `final_physics_results_quoted`, `local_alpha_s_authorized`, and
   `final_alpha_s_authorized`
   (`offpeak_acceptance_extension_20260525T000000Z.json:112-135`). The custom
   Pixi guard reported `authorization_false_count= 23`.

6. Provenance labels are restricted to the exact approved labels.

   Pass. The markdown states the machine-readable provenance labels are
   restricted to `measured_from_archived_data`, `measured_from_MC`,
   `published_external_input`, and `theory_input` at
   `offpeak_acceptance_extension_20260525T000000Z.md:37-39`. The JSON
   `allowed_provenance_labels` list contains exactly those four labels, and
   `provenance_labels_used` contains only
   `measured_from_archived_data`, `measured_from_MC`, and
   `published_external_input`
   (`offpeak_acceptance_extension_20260525T000000Z.json:17-27`). The custom
   Pixi guard reported the same used-label set and found no unapproved label.

7. The artifact avoids final cross sections, fits, and physics-result quotes.

   Pass. The opening scope says the extension does not run Phase 4b 10 percent
   validation, update analysis-note or PDF files, run local fits, derive cross
   sections, use Table 21 or selected-count residuals for acceptance, or quote
   final physics results
   (`offpeak_acceptance_extension_20260525T000000Z.md:6-10`). The JSON scope
   repeats `phase4b_10_percent_validation_executed=false`,
   `analysis_note_updated=false`, `pdf_updated=false`,
   `local_fit_executed=false`, `cross_sections_derived=false`, and
   `final_physics_results_quoted=false`
   (`offpeak_acceptance_extension_20260525T000000Z.json:6-16`).

## Guard Results

- `pixi run py -m json.tool phase4_inference/input_recovery/outputs/offpeak_acceptance_extension_20260525T000000Z.json >/dev/null` passed.
- Pixi-managed custom JSON guard passed. It checked blocker status, exact
  provenance labels, 23 false authorization booleans, 7 false anti-tautology
  booleans, strict promotion tests, the 40-file peak-only MC inventory, the
  `Something.root` non-tree classification, and no recovered schema-matched
  off-peak detector MC or acceptance-vs-energy correction.
- `git diff --check` passed with no output.

## Findings

No Category A findings.

No Category B findings.

No Category C suggestions.

## Final Classification

PASS.
