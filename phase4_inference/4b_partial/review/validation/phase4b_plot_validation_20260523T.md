# Phase 4b Plot Validation

Session: `20260523T`

Role-definition limitation: the analysis instructions require subagents to use
`model: "opus"`, but this execution environment exposes no `opus` model option.
This ultra-narrow validation proceeded with the inherited available model.

## Scope

This report uses only the requested inputs:

- `phase4_inference/4b_partial/review/physics/phase4b_figure_contact_sheet.png`
- `phase4_inference/4b_partial/review/physics/phase4b_key_thrust_contact_sheet.png`
- `phase4_inference/4b_partial/review/critical/phase4b_critical_review_20260523T.md`
- `phase4_inference/4b_partial/outputs/figures/`

The prior mechanical `pixi run lint-plots` result is recorded as passed in the
critical review and executor/typesetter logs. It was not rerun for this
replacement plot report.

## New Phase 4b Figures

| Figure | Status | Finding |
|---|---|---|
| `partial_split_fraction_by_file.png` | PASS | Contact-sheet view shows readable labels, target line, points, and no visible legend/data collision. |
| `partial_hadronic_yields_by_scan_group.png` | PASS | Contact-sheet view shows a legible scan-group yield comparison; the legend sits in open space. |
| `partial_detector_thrust_data_mc_ratio.png` | PASS | Contact-sheet view shows a readable two-panel ratio plot with no visible panel-gap or label collision. |
| `partial_corrected_thrust_vs_expected.png` | PASS | Contact-sheet view shows a readable corrected 10 percent data vs Phase 4a expected comparison; the validation tension is visible without rendering defects. |
| `partial_corrected_thrust_pulls.png` | Category A | The key-thrust contact sheet confirms the critical-review finding: the legend overlaps the red +3 threshold line. The contact sheet does not refute the collision. |
| `partial_covariance_correlation.png` | PASS | Contact-sheet view shows a legible correlation matrix with readable colorbar and no visible text collision. |
| `partial_lineshape_readiness.png` | PASS | Contact-sheet view shows readable readiness labels and no visible plotted-content overlap. |

## Inherited Copied Figures

The following non-`partial_` basenames are treated as already reviewed context
copies in the Phase 4b figure directory:

`aplanarity`, `archive_cutflow`, `charged_multiplicity`, `energy_coverage`,
`hadronic_lineshape_readiness`, `missing_momentum`,
`missing_transverse_momentum`, `nminus1_charged_multiplicity`,
`nminus1_missing_momentum`, `nminus1_missing_transverse_momentum`,
`nminus1_visible_momentum`, `particle_multiplicity`,
`selected_charged_multiplicity`, `selected_missing_momentum`,
`selected_sphericity`, `selected_thrust`, `selected_visible_momentum`,
`selection_approach_comparison`, `sphericity`, `thrust`,
`thrust_closure_pulls`, `thrust_correction_factors`,
`thrust_covariance_correlation`, `thrust_expected_distribution`,
`thrust_response_matrix`, `thrust_stress_tests`,
`thrust_systematic_impacts`, `visible_momentum`.

## Verdict

ITERATE.

Category counts:

- Category A: 1
- Category B: 0
- Category C: 0
