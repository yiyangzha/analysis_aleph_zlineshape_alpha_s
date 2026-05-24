# Phase 4b Selected-Yield Readiness Status Critical Review

Date: 2026-05-24 UTC

Role: critical reviewer

Reviewed artifact:
`phase4_inference/4b_partial/outputs/PHASE4B_SELECTED_YIELD_READINESS_STATUS_20260524T223648Z.md`

Reviewed machine-readable output:
`phase4_inference/4b_partial/outputs/results/phase4b_selected_yield_readiness_status_20260524T223648Z.json`

Verdict: **PASS for the scoped selected-yield readiness/status artifact only**

This is not a full Phase 4b analysis-note/PDF review. This PASS does not
authorize cross sections, fits, Phase 4b execution, 10 percent validation,
human-gate presentation, Phase 4c, full unblinding, final hadronic lineshape
results, event-shape results, local lepton results, local `R_l`, local
`Gamma_l`, local `N_nu`, or alpha-s.

## Process Limitations

Repository instructions require subagents to use `model: "opus"`, but this
session's available interface exposes no opus/model override. I cannot claim
opus compliance for this review.

The repository instructions also prefer a dedicated Read tool for complete
file reads, but no such tool is exposed here. I used non-mutating complete-file
shell reads and Pixi-managed Python JSON reads as the available fallback. `rg`
is unavailable in this environment.

## Scope And Authorization Checks

The reviewed artifact correctly limits itself to readiness/status aggregation.
The markdown states that it does not execute Phase 4b 10 percent validation,
update the AN/PDF, prepare a human-gate package, authorize Phase 4c/full
unblinding, or quote any cross section, fit parameter, or final result
(`PHASE4B_SELECTED_YIELD_READINESS_STATUS_20260524T223648Z.md:5-10`). The JSON
matches this boundary: `cross_sections_authorized=false`,
`fits_authorized=false`, `phase4b_execution_authorized=false`,
`ten_percent_validation_executed=false`, `analysis_note_updated=false`,
`pdf_updated=false`, `human_gate_package_ready=false`,
`phase4b_human_gate_authorized=false`, `phase4c_authorized=false`,
`full_unblinding_performed=false`, `final_results_authorized=false`,
`event_shape_measurement_path_open=false`, and `alpha_s_authorized=false`
(`phase4b_selected_yield_readiness_status_20260524T223648Z.json:9-24`).

The selected-yield availability flag is appropriately narrow:
`selected_yields_available_from_archived_data=true` in JSON
(`phase4b_selected_yield_readiness_status_20260524T223648Z.json:21-23`),
while the prose explicitly states that selected-yield availability is narrower
than cross-section or final-fit readiness and lists the still-blocked inputs
(`PHASE4B_SELECTED_YIELD_READINESS_STATUS_20260524T223648Z.md:41-45`).

The next-action section preserves the same boundary. It says the status does
not authorize Phase 4b execution, 10 percent validation, AN/PDF updates,
human-gate presentation, Phase 4c, full unblinding, final hadronic lineshape
results, event-shape results, local lepton results, local `R_l`, local
`Gamma_l`, local `N_nu`, or alpha-s
(`PHASE4B_SELECTED_YIELD_READINESS_STATUS_20260524T223648Z.md:102-107`).
The JSON `scope_boundary.not_authorized` includes the same categories,
including cross sections, fits, event-shape measurement path, local `R_l`,
local `Gamma_l`, local `N_nu`, alpha-s, and any final or full-data result
(`phase4b_selected_yield_readiness_status_20260524T223648Z.json:88-107`).

## Selected-Yield Provenance And Row Checks

The artifact uses the required full-yield provenance label. The markdown says
the fixed-seed provenance label is not used for the full-yield rows and that
the rows use `measured_from_archived_data`
(`PHASE4B_SELECTED_YIELD_READINESS_STATUS_20260524T223648Z.md:53-59`). The
JSON selected rows all carry `provenance="measured_from_archived_data"`
(`phase4b_selected_yield_readiness_status_20260524T223648Z.json:109-141`),
and the JSON fixed-seed guard sets
`full_yield_rows_use_fixed_seed_label=false`
(`phase4b_selected_yield_readiness_status_20260524T223648Z.json:38-42`).

I checked the four selected-yield rows against the Phase 3 source rows with a
Pixi-managed JSON assertion. The comparisons were exact:

| Local scan group | Reviewed row | Phase 3 source row | Verdict |
| --- | --- | --- | --- |
| `low_scan` | 123613 selected / 130530 total / 6917 unselected / `measured_from_archived_data` (`json:111-116`) | 123613 selected / 130530 total / 6917 unselected / `measured_from_archived_data` (`hadronic_yields_corrected_scope.json:5637-5642`) | match |
| `peak` | 2444238 selected / 2579794 total / 135556 unselected / `measured_from_archived_data` (`json:119-124`) | 2444238 selected / 2579794 total / 135556 unselected / `measured_from_archived_data` (`hadronic_yields_corrected_scope.json:5651-5656`) | match |
| `high_scan` | 190301 selected / 201535 total / 11234 unselected / `measured_from_archived_data` (`json:127-132`) | 190301 selected / 201535 total / 11234 unselected / `measured_from_archived_data` (`hadronic_yields_corrected_scope.json:5630-5635`) | match |
| `near_peak_side` | 131391 selected / 138751 total / 7360 unselected / `measured_from_archived_data` (`json:135-140`) | 131391 selected / 138751 total / 7360 unselected / `measured_from_archived_data` (`hadronic_yields_corrected_scope.json:5644-5649`) | match |

The markdown selected-yield table contains the same four rows and values
(`PHASE4B_SELECTED_YIELD_READINESS_STATUS_20260524T223648Z.md:63-68`), so the
markdown and JSON are consistent for the scoped yield payload.

The full archived selected-yield total is also consistent: the reviewed JSON
quotes 2889543 selected events from 3050610 entries, with 161067 unselected
(`phase4b_selected_yield_readiness_status_20260524T223648Z.json:152-157`),
matching the Phase 3 source totals (`hadronic_yields_corrected_scope.json:5729-5733`)
and the reviewed markdown prose
(`PHASE4B_SELECTED_YIELD_READINESS_STATUS_20260524T223648Z.md:76-78`).

## Off-Peak Sideband Aggregation

The off-peak sideband aggregation is correctly marked as derived bookkeeping,
not as a source row or cross-section input. The markdown says the aggregation
`low_scan + near_peak_side + high_scan` contains 445305 selected events out of
470816 total events, with 25511 unselected, and explicitly states that it is
not a separate source row and does not define a luminosity denominator,
efficiency, correction, cross section, or fit input
(`PHASE4B_SELECTED_YIELD_READINESS_STATUS_20260524T223648Z.md:70-74`).

The JSON matches this: `local_scan_group="off_peak_sideband"`,
`derived_from_source_rows=true`, and
`status="bookkeeping_only_not_luminosity_denominator_not_cross_section_input"`
with 445305 selected, 470816 total, and 25511 unselected
(`phase4b_selected_yield_readiness_status_20260524T223648Z.json:26-36`).
The arithmetic check passed:
123613 + 131391 + 190301 = 445305 selected;
130530 + 138751 + 201535 = 470816 total;
6917 + 7360 + 11234 = 25511 unselected.

The upstream period/luminosity map continues to guard against tautological
use: `table21_used_for_mapping_or_correction=false`,
`luminosity_derived_from_counts=false`, `excluded_unmapped_events=2889543`,
and `official_run_boundary_mapping_recovered=false`
(`hadronic_period_luminosity_map.json:1-25`). The file-level status remains
`period_lumi_mapping_blocked`, with `unmatched_included_events=0` and a
validation procedure that excludes diagnostic nearest-energy rows from final
denominator use (`hadronic_period_luminosity_map.json:879-882`).

## Blocker Ledger Consistency

All six hadronic blockers remain non-passing. The markdown ledger lists:

- `exact_local_period_and_luminosity_denominator_mapping`:
  `blocked_exact_mapping_not_recovered`, `false`
- `correction_background_applicability`: `candidate_only_not_activated`,
  `false`
- `full_generated_to_selected_efficiency`:
  `near_peak_generated_before_candidate_audited_not_scan_wide_final`, `false`
- `offpeak_acceptance_or_detector_mc`: `STILL BLOCKED`, `false`
- `full_fit_covariance`: `row_level_candidate_covariance_not_final_fit_covariance`,
  `false`
- `isr_convoluted_fit_implementation`: `source_candidates_found_not_activated`,
  `false`

These rows appear at
`PHASE4B_SELECTED_YIELD_READINESS_STATUS_20260524T223648Z.md:80-96`. The JSON
contains the same six blocker IDs, statuses, and `current_passes=false`
(`phase4b_selected_yield_readiness_status_20260524T223648Z.json:43-74`).

I compared the reviewed selected-yield JSON blocker ledger to the latest input
recovery readiness extension JSON. The ledgers are identical. The latest
extension has the same six statuses and all `current_passes=false`
(`phase4b_input_recovery_readiness_extension_20260524T221920Z.json:38-96`),
including the updated ISR status `source_candidates_found_not_activated`
(`phase4b_input_recovery_readiness_extension_20260524T221920Z.json:86-94`).

## Regression Checklist

| Required check | Assessment |
| --- | --- |
| Any validation test failures without 3 documented remediation attempts? | No new validation test is introduced. Existing hadronic blockers and D19/event-shape limitations remain blocked, not accepted as passing. |
| Any single systematic > 80 percent of total uncertainty? | Not applicable. This artifact quotes no systematic budget or final uncertainty. |
| Any GoF toy distribution inconsistent with observed chi2? | Not applicable. This artifact runs no fit and quotes no GoF. |
| Any flat-prior gate excluding > 50 percent of bins? | Not applicable. No flat-prior gate or bin exclusion is introduced. |
| Any tautological comparison presented as independent validation? | No. The reviewed payload is selected-yield inventory only; period/luminosity mapping keeps `luminosity_derived_from_counts=false` and `table21_used_for_mapping_or_correction=false` (`hadronic_period_luminosity_map.json:1-7`). |
| Any visually identical distributions that should be independent? | Not applicable. This artifact adds no figures. |
| Any result with > 30 percent relative deviation from a well-measured reference value? | No final physics result is quoted. Selected event counts are inventory, not a physics measurement. |
| All binding commitments from the current scope fulfilled or explicitly blocked? | For this scoped artifact, yes: the required provenance labels are used, selected-yield availability is narrow, six hadronic blockers remain non-passing, and unauthorized branches remain blocked. |
| Is the fit chi2 identically zero or algebraically circular? | Not applicable. The artifact performs no fit and authorizes no fit. |

No regression trigger is introduced or hidden by this selected-yield readiness
artifact.

## Verification Commands

| Command | Result |
| --- | --- |
| `pixi run py - <<'PY' ... JSON assertions ... PY` | PASS. Selected rows exactly matched Phase 3 source rows; fixed-seed full-yield guard is false; off-peak aggregation arithmetic and status are correct; authorization flags are guarded; blocker ledger matches the latest readiness extension. |
| `git diff --check` | PASS. |

A first attempt to run the JSON assertion with bare `python` failed because
the repository environment exposes Python through the Pixi `py` task. The
successful verification above used `pixi run py` in compliance with the repo
execution rules.

## Findings

Category A findings: **none**.

Category B findings: **none**.

Category C findings: **none**.

Residual risk: this PASS is narrow. The artifact establishes selected-yield
availability only; it does not reduce or clear any of the six hadronic
lineshape blockers and must not be used as authority for cross sections,
fits, Phase 4b execution, or human-gate presentation.

## Final Verdict

**PASS** for the scoped Phase 4b selected-yield readiness/status artifact
only.
