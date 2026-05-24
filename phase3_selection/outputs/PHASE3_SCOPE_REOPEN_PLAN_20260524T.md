# Phase 3 Scope-Reopen Extension Plan

Date: 2026-05-24 UTC

Mode: plan only. No scripts, results, figures, Pixi tasks, or commits are
modified by this artifact. Implementation waits for orchestrator approval.

## Process And Scope Guards

- Repository instructions require subagents with `model: "opus"`, but this
  interface exposes no model override. This executor uses the inherited model
  and logs the limitation.
- This pass uses the executor template and Phase 3 instructions: plan first,
  then code only after approval.
- The controlling scope is
  `phase1_strategy/outputs/STRATEGY_SCOPE_REOPEN_20260524T.md` and the passed
  arbiter verdict in
  `phase1_strategy/review/arbiter/phase1_scope_reopen_arbiter_20260524T.md`.
- No Phase 4b human gate, Phase 4c, full unblinding, final hadronic
  lineshape result, replacement event-shape measurement, or alpha-s result is
  authorized by this Phase 3 extension.
- All new machine-readable provenance labels will use only:
  `measured_from_archived_data`, `measured_from_MC`,
  `published_external_input`, and `theory_input`.
- Luminosity is not derived from selected counts. Table 21, archive fractions,
  10 percent residuals, and existing v6 fit residuals are not calibration or
  tuning inputs.

## Inputs Read For Planning

- `/sandbox/work/jfc/src/agents/executor.md`
- `phase3_selection/CLAUDE.md`
- `phase1_strategy/outputs/STRATEGY_SCOPE_REOPEN_20260524T.md`
- `COMMITMENTS.md`
- `phase1_strategy/review/arbiter/phase1_scope_reopen_arbiter_20260524T.md`
- Existing Phase 3 artifacts:
  `SELECTION.md`, `SELECTION_PHASE3_REGRESSION_FROM_4A.md`,
  `phase3_regression_d19_status_from_4a.json`,
  `thrust_branch_validation_corrected_scope.json`,
  `hadronic_cutflows.json`, `hadronic_yields_corrected_scope.json`, and
  `hadronic_efficiency_inputs_corrected_scope.json`
- v6 blocker evidence:
  `HADRONIC_LINESHAPE_GATE_v6.md`,
  `hadronic_lineshape_gate_v6_status.json`,
  `hadronic_lineshape_period_mapping_v6.json`,
  `hadronic_lineshape_generated_before_semantics_v6.json`,
  `hadronic_lineshape_unblockability_matrix_v6.json`, and row-input schema
  from `hadronic_lineshape_row_inputs_v6.json`
- `conventions/extraction.md`, `conventions/unfolding.md`,
  `methodology/03-phases.md`, `methodology/06-review.md`,
  `methodology/appendix-plotting.md`, and relevant `experiment_log.md`
  entries.

## Implementation Overview After Approval

The extension will be non-destructive and additive. It will not overwrite
`SELECTION.md`, `SELECTION_CORRECTED_SCOPE.md`, or
`SELECTION_PHASE3_REGRESSION_FROM_4A.md`.

Planned scripts:

1. `phase3_selection/src/phase3_scope_reopen_hadronic_handoff.py`
   - Read existing Phase 3 corrected-scope yields and efficiency inputs.
   - Read only v6 blocker-status, period-mapping, and generated-before
     semantics artifacts needed for handoff status. Do not use v6 residuals
     to choose or tune anything.
   - Write the Phase 3 hadronic handoff JSONs and markdown described below.

2. `phase3_selection/src/phase3_scope_reopen_event_shape_support.py`
   - Read the D19 regression status and existing branch inventory.
   - Write D22 support-only inventory JSON/markdown.
   - Preserve D19 failure numbers exactly and set
     `approved_for_phase4a=false` for every event-shape candidate/status row.

3. `phase3_selection/src/check_phase3_scope_reopen.py`
   - Validate required schemas, guard fields, provenance labels, status values,
     and non-authorization booleans.
   - Fail if any event-shape row sets `approved_for_phase4a=true`, any output
     authorizes Phase 4c/human gate/final results, any luminosity is marked as
     count-derived, or D19 failure numbers are missing or stale.

Planned Pixi task edits after approval:

- `p3-scope-reopen-hadronic`
- `p3-scope-reopen-eventshape`
- `p3-scope-reopen-check`
- `p3-scope-reopen`
- Add `p3-scope-reopen` to `p3` and `all` after the existing Phase 3
  corrected-scope and regression tasks, before Phase 4 tasks.

## Output Package 1: Hadronic Handoff And Blocker Evidence

Planned outputs:

- `phase3_selection/outputs/hadronic_blocker_handoff_scope_reopen.json`
- `phase3_selection/outputs/HADRONIC_BLOCKER_HANDOFF_SCOPE_REOPEN_20260524T.md`
- `phase3_selection/outputs/hadronic_period_luminosity_map.json`
- `phase3_selection/outputs/hadronic_generated_to_selected_efficiency.json`

The package will cover all six v6 blocker gates, with Phase 3 owning only the
local selected-yield inventory, exact local metadata available from archived
data, and MC generated-to-selected denominator evidence. Phase 4 remains owner
for correction/background applicability, off-peak acceptance, final covariance,
and ISR-convoluted fit implementation.

Each blocker row in `hadronic_blocker_handoff_scope_reopen.json` will include:

- `blocker_id`
- `status`
- `artifact`
- `phase3_contribution`
- `downstream_owner`
- `source_keys`
- `validation_procedure`
- `quantitative_result`
- `failure_consequence`
- `passes_human_gate`
- `phase4c_authorized`

Expected blocker statuses at Phase 3 handoff depth:

| Blocker | Phase 3 contribution | Expected status |
| --- | --- | --- |
| `exact_local_period_and_luminosity_denominator_mapping` | Full local selected-yield inventory plus comparison to published luminosity-row candidates, with official run-boundary gap explicit. | `period_lumi_mapping_blocked` unless official mapping evidence is already present and proves `unmatched_included_events=0`. |
| `correction_background_applicability` | Handoff only: selected-yield provenance and no-Table-21-calibration guard. | `phase4_owned_correction_background_blocked` or equivalent blocked handoff status. |
| `full_generated_to_selected_efficiency` | Phase 3 generated-before denominator candidate semantics from MC. | `generated_to_selected_efficiency_blocked` unless generated-before semantics and scan-wide applicability are proven. |
| `offpeak_acceptance_or_detector_mc` | Handoff only: local MC reconstructed energy is 91.199997 GeV only. | `offpeak_acceptance_blocked`. |
| `full_fit_covariance` | Handoff only: count and efficiency statistical inputs, not final fit covariance. | `fit_covariance_blocked`. |
| `isr_convoluted_fit_implementation` | No Phase 3 implementation ownership. | `isr_fit_contract_blocked`. |

### `hadronic_period_luminosity_map.json` Schema

Required top-level fields:

- `created_utc`
- `scope_source`
- `blocker_id = "exact_local_period_and_luminosity_denominator_mapping"`
- `status`
- `passing_status_if_satisfied = "period_lumi_mapping_passed"`
- `provenance = "measured_from_archived_data"`
- `published_inputs_provenance = "published_external_input"`
- `anti_tautology_guard`
- `source_keys`
- `validation_procedure`
- `quantitative_result`
- `failure_consequence = "period_lumi_mapping_blocked; absolute cross sections and final lineshape parameters remain blocked"`
- `unmatched_included_events`
- `excluded_unmapped_events`
- `luminosity_derived_from_counts = false`
- `table21_used_for_mapping_or_correction = false`
- `human_gate_package_ready = false`
- `phase4c_authorized = false`
- `rows`

Each row will include:

- `row_id`
- `year`
- `local_files`
- `local_energy_values_gev`
- `local_scan_group`
- `selected_count`
- `total_count`
- `selection`
- `published_luminosity_row`
- `luminosity_nb_inv_full`
- `sqrt_s_gev`
- `luminosity_status`
- `source_key`
- `assignment_method`
- `official_run_boundary_mapping_recovered`
- `max_assignment_residual_gev`
- `included_selected_count`
- `excluded_unmapped_count`
- `unmatched_included_events`
- `status`

Reuse:

- `hadronic_yields_corrected_scope.json` for full archived selected counts by
  file, local energy, and scan group.
- v6 period-mapping artifacts only for published-row/status handoff and
  existing exact-mapping blockers, not for residual tuning.

Still blocked unless new evidence appears:

- Official ALEPH run-period boundaries or archive file provenance proving the
  local selected events are assigned to the exact published luminosity
  denominators.

### `hadronic_generated_to_selected_efficiency.json` Schema

Required top-level fields:

- `created_utc`
- `scope_source`
- `blocker_id = "full_generated_to_selected_efficiency"`
- `status`
- `passing_status_if_satisfied = "generated_to_selected_efficiency_passed"`
- `provenance = "measured_from_MC"`
- `source_keys`
- `validation_procedure`
- `quantitative_result`
- `failure_consequence = "generated_to_selected_efficiency_blocked; efficiency-corrected scan cross sections and final fit values remain blocked"`
- `no_cross_section_back_substitution = true`
- `derive_efficiency_from_archive_fraction = false`
- `derive_efficiency_from_counts = false`
- `derive_efficiency_from_table21 = false`
- `mc_energy_coverage`
- `scan_wide_applicability`
- `human_gate_package_ready = false`
- `phase4c_authorized = false`
- `efficiency_options`
- `per_file_tree_semantics`

The main candidate row will be
`generated_before_to_reconstructed_selected_efficiency_candidate` with:

- `numerator`
- `numerator_definition`
- `denominator`
- `denominator_definition`
- `efficiency`
- `stat_uncertainty_binomial`
- `denominator_semantics_status`
- `scan_wide_status`
- `status`
- `limitation`

The selected-denominator and paired-`tgen` options will be retained as
blocked/reference rows with statuses such as `selected_denominator_only_blocked`
or `not_generated_before_denominator_blocked`.

Reuse:

- `hadronic_efficiency_inputs_corrected_scope.json` and v6 generated-before
  semantics status.

Still blocked unless new evidence appears:

- Reviewed proof that `tgenBefore` is the intended generated-before-selection
  denominator for the selected hadronic process and a scan-wide applicability
  model or covariance for all included scan points.

## Output Package 2: D22 Replacement Event-Shape Support Inventory

Planned outputs:

- `phase3_selection/outputs/replacement_event_shape_support.json`
- `phase3_selection/outputs/REPLACEMENT_EVENT_SHAPE_SUPPORT_20260524T.md`

This package is support-only. It will not approve a replacement thrust,
moment, restricted, calibrated, charged-only, or different event-shape
measurement. It will preserve the current D19 failure numbers and require a
new fully specified Phase 1 addendum/review before any measurement use.

Required JSON fields:

- `created_utc`
- `scope_source`
- `d22_status = "support_only_requires_new_phase1_addendum"`
- `approved_for_phase4a = false`
- `human_gate_package_ready = false`
- `phase4c_authorized = false`
- `final_results_authorized = false`
- `uses_current_d19_path = false`
- `predeclared_before_4b_residuals = true`
- `predeclaration_utc`
- `no_tuning_status = "attested_no_residual_tuning"`
- `d19_failure_summary_present = true`
- `d19_failure_summary`
- `source_targets`
- `candidates`

Every candidate row will include the Phase 1 addendum fields:

- `candidate_id`
- `candidate_class`
- `measurement_definition_status = "requires_new_phase1_addendum"`
- `approved_for_phase4a = false`
- `uses_current_d19_path = false`
- `d19_failure_summary_present = true`
- `predeclared_before_4b_residuals = true`
- `no_tuning_status = "attested_no_residual_tuning"`
- `branch_semantics_status`
- `detector_support_status`
- `closure_status`
- `covariance_status`
- `source_targets`
- `support_decision`
- `failure_consequence`

The preserved D19 rows will be copied from
`phase3_regression_d19_status_from_4a.json`:

- nominal peak: `chi2/ndf = 23.23012479024515`,
  `p_value = 4.1419635703757814e-40`
- 1994 near peak: `chi2/ndf = 22.45166577685869`,
  `p_value = 1.2225575164546584e-38`

Reuse:

- `phase3_regression_d19_status_from_4a.json` for the blocked current-path
  failure summary.
- `thrust_branch_validation_corrected_scope.json` only as branch-inventory
  support, with its semantic warning preserved.
- Phase 1 exact source targets:
  `aleph_2004_event_shapes`,
  `opal_2005_event_shape_distributions_moments`, and
  `opal_2011_resummed_nnlo_event_shapes`.

Still blocked:

- Any actual replacement event-shape measurement definition.
- Any event-shape alpha-s quote.
- Any Phase 4a/4b/4c use of replacement event-shape outputs.

## Figures

Default plan: no new figures. Existing Phase 3 regression figures already show
D19 detector-level failures and event-shape support diagnostics, and the
hadronic handoff is primarily a schema/status package.

If approval or review requires a support diagnostic figure, it will be
versioned under `phase3_selection/outputs/figures/`, saved as both PDF and
PNG, and checked with `pixi run lint-plots`. Data plots will use
`mplhep` CMS style, ALEPH Open Data/Open Simulation labels, `figsize=(10, 10)`,
no titles, `bbox_inches="tight"`, `dpi=200`, `transparent=True`, and ratio
plots will use `sharex=True` plus `hspace=0`.

## No-Tuning Safeguards

- Do not inspect or use revised Phase 4b residuals to select event-shape
  branch, selection, binning, correction, covariance, systematic, fit range,
  or method choices.
- Do not use v6 Table 21 ratios, reduced-fit residuals, or candidate
  cross-section residuals to tune Phase 3 choices.
- Do not promote alternative thrust-like branches or restrictions because
  they look better in existing 10 percent validation artifacts.
- Do not revive current D19. Preserve it as
  `unsupported_downscope_required`.
- Keep every D22 event-shape candidate support-only with
  `approved_for_phase4a=false`.
- Keep all hadronic outputs non-final with `human_gate_package_ready=false`,
  `phase4c_authorized=false`, and `final_results_authorized=false`.

## Verification Plan After Approval

Phase 3 implementation checks:

```bash
pixi run p3-scope-reopen-hadronic
pixi run p3-scope-reopen-eventshape
pixi run p3-scope-reopen-check
pixi run p3-scope-reopen
pixi run py -m py_compile phase3_selection/src/phase3_scope_reopen_hadronic_handoff.py phase3_selection/src/phase3_scope_reopen_event_shape_support.py phase3_selection/src/check_phase3_scope_reopen.py
pixi run lint-plots
git diff --check
```

Integration checks:

```bash
pixi run p3
```

Run `pixi run p4a-check` only if Phase 4a validators or readers are changed
to consume the new Phase 3 handoff fields. Run `pixi run p4b-check` only if
Phase 4b validators or readers are changed. This Phase 3 extension will not
regenerate Phase 4a/4b results, approve a human gate, or authorize Phase 4c.

Expected commit after implementation and verification:

```bash
git commit -m "feat(phase3): add scope-reopen handoff support artifacts"
```

No commit is made in plan mode.
