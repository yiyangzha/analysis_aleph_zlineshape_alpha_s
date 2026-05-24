# Phase 4b v2 Plot Validation

Validator: orchestrator fallback after repeated plot-validator subagent stalls  
Session: `phase4b_plot_validation_v2_20260523T`  
Date: 2026-05-23

## Process Note

Four plot-validator subagents were spawned for this review slot and stalled without producing the required review file. To complete the mandatory Phase 4b panel, the orchestrator performed a bounded mechanical plot validation using the plot-validator checklist: `pixi run lint-plots`, script trap checks, direct inspection of key PNGs, and a contact sheet of all rendered PNGs.

## Verdict

**ITERATE / REGRESS. Plot validation has Category A issues.**

The prior Category A issue in `partial_corrected_thrust_pulls.png` is fixed: the legend is now above the axes and no longer overlaps the +3 threshold line. However, both new whitened-residual figures have top legend/text overlap with the ALEPH label area. These figures are central to the regression diagnostic and must be regenerated before any Phase 4b PASS or human-gate presentation.

## Programmatic Checks

- `pixi run lint-plots`: PASS, `No plotting violations found in 23 file(s).`
- `phase4_inference/src/plot_p4b_partial.py`: `mh.style.use("CMS")` present at line 22.
- Save helper writes both PDF and PNG with `bbox_inches="tight"`, `dpi=200`, `transparent=True`, and closes the figure at lines 40-44.
- No `set_title` calls found.
- Single-panel and ratio plots use `figsize=(10, 10)`.
- Ratio plots use `sharex=True` and `fig.subplots_adjust(hspace=0)` at lines 129-136 and 173-180.
- Experiment label is applied to the main panel only in ratio plots through `label(ax)`, not `label(rax)`.
- The covariance colorbar uses `mh.utils.make_square_add_cbar(ax)` and `fig.colorbar(mesh, cax=cax)`, not the forbidden `fig.colorbar(..., ax=...)` pattern.
- No `.view()[:]` derived-quantity `histtype="errorbar"` trap was found.

## Category A Findings

### A1. Whitened-residual legends overlap the experiment label area

Figures:

- `partial_whitened_residuals_peak.png`
- `partial_whitened_residuals_all_scan.png`

Both figures place a two-entry legend above the axes using `bbox_to_anchor=(0.5, 1.10)`. In the rendered PNGs, the legend text overlaps the ALEPH/Open Data label and the top rlabel region. This is a plot-validator Category A overlap/readability failure. The fix should move the legend to an actually empty region inside the axes or reserve more top margin so the legend and experiment label do not collide.

## Prior Finding Check

- `partial_corrected_thrust_pulls.png`: PASS. The old legend overlap with the +3 threshold line is fixed; the legend is above the axes and does not obscure the threshold or data points.

## New v2 Diagnostic Figure Checks

- `partial_partition_chi2_summary.png`: PASS. Long partition labels are angled and readable; legend does not obscure markers.
- `partial_whitened_residuals_peak.png`: FAIL A1.
- `partial_whitened_residuals_all_scan.png`: FAIL A1.
- `partial_all_scan_detector_thrust_data_mc_ratio.png`: PASS.
- `partial_all_scan_corrected_thrust_vs_expected.png`: PASS.
- `partial_all_scan_corrected_thrust_pulls.png`: PASS.

## Figure Enumeration

Contact sheet used: `phase4_inference/4b_partial/review/validation/phase4b_v2_plot_contact_sheet.png`.

| Figure | Status |
| --- | --- |
| `aplanarity.png` | PASS, carry-forward visual |
| `archive_cutflow.png` | PASS, carry-forward visual |
| `charged_multiplicity.png` | PASS, carry-forward visual |
| `energy_coverage.png` | PASS, carry-forward visual |
| `hadronic_lineshape_readiness.png` | PASS, carry-forward visual |
| `missing_momentum.png` | PASS, carry-forward visual |
| `missing_transverse_momentum.png` | PASS, carry-forward visual |
| `nminus1_charged_multiplicity.png` | PASS, carry-forward visual |
| `nminus1_missing_momentum.png` | PASS, carry-forward visual |
| `nminus1_missing_transverse_momentum.png` | PASS, carry-forward visual |
| `nminus1_visible_momentum.png` | PASS, carry-forward visual |
| `partial_all_scan_corrected_thrust_pulls.png` | PASS |
| `partial_all_scan_corrected_thrust_vs_expected.png` | PASS |
| `partial_all_scan_detector_thrust_data_mc_ratio.png` | PASS |
| `partial_corrected_thrust_pulls.png` | PASS, prior overlap fixed |
| `partial_corrected_thrust_vs_expected.png` | PASS |
| `partial_covariance_correlation.png` | PASS |
| `partial_detector_thrust_data_mc_ratio.png` | PASS |
| `partial_hadronic_yields_by_scan_group.png` | PASS |
| `partial_lineshape_readiness.png` | PASS |
| `partial_partition_chi2_summary.png` | PASS |
| `partial_split_fraction_by_file.png` | PASS |
| `partial_whitened_residuals_all_scan.png` | FAIL A1 |
| `partial_whitened_residuals_peak.png` | FAIL A1 |
| `particle_multiplicity.png` | PASS, carry-forward visual |
| `selected_charged_multiplicity.png` | PASS, carry-forward visual |
| `selected_missing_momentum.png` | PASS, carry-forward visual |
| `selected_sphericity.png` | PASS, carry-forward visual |
| `selected_thrust.png` | PASS, carry-forward visual |
| `selected_visible_momentum.png` | PASS, carry-forward visual |
| `selection_approach_comparison.png` | PASS, carry-forward visual |
| `sphericity.png` | PASS, carry-forward visual |
| `thrust.png` | PASS, carry-forward visual |
| `thrust_closure_pulls.png` | PASS, carry-forward visual |
| `thrust_correction_factors.png` | PASS, carry-forward visual |
| `thrust_covariance_correlation.png` | PASS, carry-forward visual |
| `thrust_expected_distribution.png` | PASS, carry-forward visual |
| `thrust_response_matrix.png` | PASS, carry-forward visual |
| `thrust_stress_tests.png` | PASS, carry-forward visual |
| `thrust_systematic_impacts.png` | PASS, carry-forward visual |
| `visible_momentum.png` | PASS, carry-forward visual |

## Finding Counts

- Category A: 1
- Category B: 0
- Category C: 0
