# Phase 4a v4 Plot Re-validation, Iteration 2

Artifact validated:
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v4.md`
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v4.pdf`
- `phase4_inference/4a_expected/outputs/figures/*.png`
- `phase4_inference/src/plot_p4a_expected.py`

Validation scope: plotted content only. This re-validation does not approve final physics results.

## Verdict

**PASS.** The three prior Category A plot findings from plot re-review iteration 1 are resolved in the current rendered figure outputs, and `thrust_response_matrix.png` remains legible after the earlier fix.

Counts:

| Category | Count |
|---|---:|
| A | 0 |
| B | 0 |
| C | 0 |

## Process Notes

- Repository instructions request `model: "opus"` for subagents. This spawn interface exposes no model override, so I could not set or verify `model: "opus"` for this re-validation run.
- The repository instruction asks subagents to use the Read tool. This spawn interface does not expose a Read tool, so I used available shell reads and direct image viewing.
- `rg` is not installed in this environment; file searches used `find`/`grep`.

## Checks Run

- `pixi run lint-plots`
  - Result: PASS, `No plotting violations found in 38 file(s).`
- Markdown figure-reference audit with `pixi run py`
  - Total markdown image references: 35.
  - Unique referenced figure PDFs: 30.
  - Missing referenced PDFs: 0.
  - Missing matching PNGs for referenced PDFs: 0.
  - Duplicate figure labels: none.
- Figure inventory audit
  - PNG files in `outputs/figures/`: 35.
  - PDF files in `outputs/figures/`: 35.
  - PNG files without matching PDF: 0.
  - PDF files without matching PNG: 0.
- Visual inspection
  - Directly inspected the three prior-failure PNGs:
    `thrust_detector_cascade_diagnostic.png`,
    `thrust_response_semantics.png`, and
    `thrust_covariance_source_trace.png`.
  - Re-checked `thrust_response_matrix.png`.
  - Scanned the full 35-PNG inventory with a contact sheet generated under `/tmp/aleph_plot_review/`.

## Prior Category A Findings

### A1. `thrust_detector_cascade_diagnostic.png` raw partition labels

**Resolved.** The visible legend now reads `Peak` and `1994 near-peak`. I do not see the raw identifiers `peak` or `1994_near_peak` in the rendered legend. The source maps these values through `partition_labels` before calling `ax.plot(..., label=...)`.

### A2. `thrust_response_semantics.png` raw branch/code labels

**Resolved.** The visible legend now reads `Nominal truth response` and `Matched alternate truth response`. I do not see `t to tgen`, `tgenBefore`, or other raw branch names in the rendered legend. The source uses reader-facing label strings at the plot calls.

### A3. `thrust_covariance_source_trace.png` threshold line crossing legend text

**Resolved.** The dashed 80% audit-threshold line no longer crosses or obscures the legend text. The legend is rendered with an opaque white frame, and the `80% audit threshold` legend entry remains readable at the displayed figure scale.

## Required Re-check

### `thrust_response_matrix.png`

**PASS.** The `ALEPH Open Simulation` label and `Phase 4a` right label are readable in the top margin, not buried in the colormap. Axis labels, tick labels, and the colorbar label remain legible.

## Figure Inventory

| Figure | Referenced in v4 AN | Visual status |
|---|---:|---|
| `aplanarity` | yes | PASS |
| `archive_cutflow` | yes | PASS |
| `charged_multiplicity` | yes | PASS |
| `energy_coverage` | yes | PASS |
| `hadronic_applicability_cross_sections` | yes | PASS |
| `hadronic_lineshape_readiness` | yes | PASS |
| `hadronic_period_mapping_archive_fraction` | yes | PASS |
| `missing_momentum` | yes | PASS |
| `missing_transverse_momentum` | yes | PASS |
| `nminus1_charged_multiplicity` | yes | PASS |
| `nminus1_missing_momentum` | yes | PASS |
| `nminus1_missing_transverse_momentum` | yes | PASS |
| `nminus1_visible_momentum` | yes | PASS |
| `particle_multiplicity` | yes | PASS |
| `selected_charged_multiplicity` | yes | PASS |
| `selected_missing_momentum` | yes | PASS |
| `selected_sphericity` | yes | PASS |
| `selected_thrust` | yes | PASS |
| `selected_visible_momentum` | yes | PASS |
| `selection_approach_comparison` | yes | PASS |
| `sphericity` | yes | PASS |
| `thrust` | yes | PASS |
| `thrust_closure_pulls` | yes | PASS |
| `thrust_correction_factors` | yes | PASS |
| `thrust_covariance_correlation` | yes | PASS |
| `thrust_covariance_source_trace` | no | PASS, prior issue resolved |
| `thrust_detector_cascade_diagnostic` | no | PASS, prior issue resolved |
| `thrust_expected_distribution` | yes | PASS |
| `thrust_method_comparison` | no | PASS |
| `thrust_reduced_covariance_basis` | no | PASS |
| `thrust_response_matrix` | yes | PASS, required re-check passed |
| `thrust_response_semantics` | no | PASS, prior issue resolved |
| `thrust_stress_tests` | yes | PASS |
| `thrust_systematic_impacts` | yes | PASS |
| `visible_momentum` | yes | PASS |

## Additional Notes

- Five figure files are not directly referenced by `ANALYSIS_NOTE_4a_v4.md`: `thrust_covariance_source_trace`, `thrust_detector_cascade_diagnostic`, `thrust_method_comparison`, `thrust_reduced_covariance_basis`, and `thrust_response_semantics`. I still treated them as part of the current Phase 4a figure inventory.
- Some diagnostic plots show poor agreement or large diagnostic values by construction; this plotted-content re-validation does not assess the final physics interpretation.
