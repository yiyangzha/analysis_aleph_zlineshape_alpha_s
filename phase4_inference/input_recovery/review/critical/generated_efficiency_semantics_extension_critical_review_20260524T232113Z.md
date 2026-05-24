# Critical Review: Generated Efficiency Semantics Extension

Date: 2026-05-24 UTC

Reviewer role: focused Critical Reviewer for the Phase 4b generated-efficiency
semantics extension.

Scope: focused source/local-semantics review only. This is not a full
analysis-note, PDF, fit, systematics, or unblinding review.

Process limitation: repository instructions require subagents to use
`model: "opus"`, but this API exposes no opus option. This review cannot claim
opus compliance. This interface also exposes no dedicated Read tool; review
context was inspected with non-mutating shell/Pixi-managed checks.

Artifact reviewed:

- `phase4_inference/input_recovery/outputs/generated_efficiency_semantics_extension_20260524T232113Z.md`
- `phase4_inference/input_recovery/outputs/generated_efficiency_semantics_extension_20260524T232113Z.json`

## Verdict

PASS.

No Category A or Category B findings.

## Evidence And Review Questions

1. `full_generated_to_selected_efficiency.current_passes=false` and verdict
   remains `still_blocked_near_peak_candidate_only`.

   Pass. The markdown states
   `full_generated_to_selected_efficiency.current_passes = false` and verdict
   `still_blocked_near_peak_candidate_only` at
   `generated_efficiency_semantics_extension_20260524T232113Z.md:123-132`.
   The JSON repeats `current_status =
   still_blocked_near_peak_candidate_only`, `current_passes = false`, and the
   same blocker verdict at
   `generated_efficiency_semantics_extension_20260524T232113Z.json:92-98` and
   `:132-136`. This is consistent with the Phase 4b readiness ledger, where
   `full_generated_to_selected_efficiency` remains non-passing at
   `PHASE4B_INPUT_RECOVERY_READINESS_EXTENSION_20260524T221920Z.md:103`.

2. The artifact does not overclaim local MC `tgenBefore` semantics or
   scan-wide applicability.

   Pass. The artifact limits `tgenBefore` to a local near-peak candidate:
   973,769 `tgenBefore` entries versus 771,597 `t` entries, with both `t` and
   `tgenBefore` at 91.199997 GeV only
   (`generated_efficiency_semantics_extension_20260524T232113Z.md:49-57`).
   It explicitly says this does not prove the final denominator definition,
   selection equivalence, or scan-wide applicability
   (`generated_efficiency_semantics_extension_20260524T232113Z.md:59-65`).
   The JSON records `candidate_supports_scan_wide_final_efficiency = false`
   and all final activation requirements false
   (`generated_efficiency_semantics_extension_20260524T232113Z.json:97-109`).

3. The artifact correctly rejects `tgen` as a generated-before denominator
   if entry-paired to `t`.

   Pass. The markdown reports 771,597 `t` entries and 771,597 `tgen` entries,
   classifying `tgen` as entry-paired and not an independent generated-before
   denominator
   (`generated_efficiency_semantics_extension_20260524T232113Z.md:49-55`).
   The JSON records `tgen_matches_t_entry_count_all_files = true` and
   `paired_tgen_retention.semantics =
   tgen_entry_paired_to_t_not_generated_before_denominator`
   (`generated_efficiency_semantics_extension_20260524T232113Z.json:52-57`,
   `:70-75`). This agrees with the upstream Phase 3 efficiency artifact,
   which marks the `tgen` option as
   `not_generated_before_selection_denominator` and
   `not_generated_before_denominator_blocked`
   (`hadronic_generated_to_selected_efficiency.json:36-48`).

4. Anti-tautology is preserved: no Table 21, no selected-count residual
   efficiency, and no cross-section back-substitution.

   Pass. The markdown states that Table 21 was not used for efficiency,
   correction, tuning, luminosity, calibration, or fit choices, and that
   selected-count and candidate cross-section residuals were not used to infer
   efficiency
   (`generated_efficiency_semantics_extension_20260524T232113Z.md:102-113`).
   The JSON guard booleans for Table 21, selected counts, candidate
   cross-section residuals, cross-section back-substitution, and count-derived
   luminosity are all false
   (`generated_efficiency_semantics_extension_20260524T232113Z.json:111-119`).
   This is consistent with the D21 anti-tautology commitment in
   `COMMITMENTS.md:48` and the hadronic lineshape v6 blocker text forbidding
   Table 21 calibration/tuning at `COMMITMENTS.md:98-103`.

5. All authorization booleans are false for Phase 4b execution, human gate,
   Phase 4c, full unblinding, final results, local R_l/N_nu, and alpha_s.

   Pass. The markdown guard table sets `phase4b_execution_authorized`,
   `phase4b_human_gate_authorized`, `phase4c_authorized`,
   `full_unblinding_authorized`, `final_results_authorized`,
   `local_R_l_authorized`, `local_N_nu_authorized`, and
   `alpha_s_authorized` to false
   (`generated_efficiency_semantics_extension_20260524T232113Z.md:108-121`).
   The JSON authorization object also sets those booleans false, including
   `ten_percent_validation_authorized` and `local_R_l_N_nu_authorized`
   (`generated_efficiency_semantics_extension_20260524T232113Z.json:120-130`).
   This matches `prompt.md:97-110`, which withholds authorization for final
   lineshape results, local `R_l`, local `N_nu`, and alpha-s.

6. Provenance labels are restricted to the exact approved labels.

   Pass. The markdown lists exactly
   `measured_from_archived_data`, `measured_from_MC`,
   `published_external_input`, and `theory_input`
   (`generated_efficiency_semantics_extension_20260524T232113Z.md:37-39`).
   The JSON `allowed_labels` list contains the same four labels and
   `labels_used` is a subset of that set, with `all_labels_valid = true`
   (`generated_efficiency_semantics_extension_20260524T232113Z.json:34-47`).
   This satisfies D16 in `COMMITMENTS.md:43`.

7. The artifact avoids final cross sections, fits, and physics-result quotes.

   Pass. The opening scope says it does not run Phase 4b validation, update
   AN/PDF files, run local fits, derive cross sections, or quote final physics
   results
   (`generated_efficiency_semantics_extension_20260524T232113Z.md:5-10`).
   The JSON scope records `ten_percent_validation_executed = false`,
   `analysis_note_updated = false`, `pdf_updated = false`,
   `local_fit_run = false`, `cross_sections_derived = false`, and
   `final_physics_results_quoted = false`
   (`generated_efficiency_semantics_extension_20260524T232113Z.json:11-20`).
   The experiment log records the same boundary: no Table 21 or selected-count
   residual efficiency, no 10 percent validation, no AN/PDF update, no local
   fit, no human gate, no Phase 4c, no full unblinding, no final hadronic
   lineshape result, no local `R_l`, no local `N_nu`, and no alpha-s result
   (`experiment_log.md:2123-2143`).

## Guard Results

- `pixi run py -m json.tool
  phase4_inference/input_recovery/outputs/generated_efficiency_semantics_extension_20260524T232113Z.json`
  passed.
- Pixi-managed custom JSON guard passed. It asserted the process limitation,
  scope false booleans, exact provenance label policy, MC counts
  (`files=40`, `t=771597`, `tgen=771597`, `tgenBefore=973769`,
  `passesAll=731006`), peak-only energy dictionaries, `tgen` rejection,
  `tgenBefore` near-peak-only semantics, non-passing blocker status,
  anti-tautology guards, and authorization booleans.
- `git diff --check` passed with no whitespace errors.

## Findings

No Category A findings.

No Category B findings.

No required fixes.
