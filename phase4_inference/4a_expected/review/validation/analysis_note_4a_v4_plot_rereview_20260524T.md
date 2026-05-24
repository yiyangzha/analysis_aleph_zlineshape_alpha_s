# Phase 4a v4 Plot Re-validation

Artifact validated:
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v4.md`
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v4.pdf`
- `phase4_inference/4a_expected/outputs/figures/*.png`
- `phase4_inference/src/plot_p4a_expected.py`

Validation scope: plotted content only. This re-validation does not approve final physics results.

## Verdict

**FAIL.** The previously failing response-matrix label issue is resolved, but three Category A plot-quality violations remain in the current figure inventory.

Counts:

| Category | Count |
|---|---:|
| A | 3 |
| B | 0 |
| C | 0 |

## Process Notes

- Repository instructions request `model: "opus"` for subagents. This spawn interface exposes no model override, so I could not set or verify `model: "opus"` for this re-validation run.
- The repository instruction asks subagents to use the Read tool. This spawn interface does not expose a Read tool, so I used available shell reads and direct image viewing.
- `rg` is not installed in this environment; file searches used `find`/`grep`.
- I accidentally attempted two bare `python` audit snippets; both failed with `python: command not found`. I reran the checks successfully through the required `pixi run py` entry point.

## Checks Run

- `pixi run lint-plots`
  - Result: PASS, `No plotting violations found in 38 file(s).`
- Markdown figure-reference audit with `pixi run py`
  - Total markdown image references: 35.
  - Unique referenced figure PDFs: 30.
  - Missing referenced PDFs: 0.
  - Missing matching PNGs for referenced PDFs: 0.
  - Duplicate figure labels: none.
- Figure inventory audit with `pixi run py`
  - PNG files in `outputs/figures/`: 35.
  - Every PNG has a matching PDF.
- Visual inspection
  - Opened all 35 PNG files in `phase4_inference/4a_expected/outputs/figures/`.
  - Explicitly inspected `thrust_response_matrix.png` and `thrust_covariance_correlation.png`.

## Resolved Prior Failure

### `thrust_response_matrix.png` / `.pdf`

**PASS for the prior Category A issue.** The `ALEPH Open Simulation` label is now in the white top label band, not over the darkest viridis colormap region. Evidence: `phase4_inference/src/plot_p4a_expected.py:99` calls `label(ax, loc=0)`, and direct PNG inspection shows the label rendered black-on-white above the axes with `Phase 4a` at the top right.

### `thrust_covariance_correlation.png` / `.pdf`

**PASS for related 2D colormap readability.** The label remains inside the heatmap, but it sits over pale cells and is legible. The `Phase 4a` right label is in the top margin, axis labels and colorbar label are readable, and no text overlaps with the darkest red/blue cells.

## Category A Findings

### A1. `thrust_detector_cascade_diagnostic.png` uses raw code identifiers in a visible legend

- **Check failed:** Label quality. Visible text must use publication-quality names, not code variable names.
- **Evidence:** Direct PNG inspection shows the legend entries `peak` and `1994_near_peak`; the underscore-delimited `1994_near_peak` is a raw analysis partition identifier. The source is `phase4_inference/src/plot_p4a_expected.py:306-314`, where `label=row["partition"]` is passed directly to the legend.
- **Category:** A.
- **Suggested fix:** Map partition identifiers to display labels before plotting, for example `Peak` and `1994 near-peak`, then regenerate the PDF and PNG.

### A2. `thrust_response_semantics.png` uses raw branch/code names in a visible legend

- **Check failed:** Label quality. Visible text must be publication-quality and avoid code variable names.
- **Evidence:** Direct PNG inspection shows legend entries `t to tgen` and `t to matched tgenBefore`. The camel-case branch name `tgenBefore` and short internal tree names are code-level labels. The source is `phase4_inference/src/plot_p4a_expected.py:254-255`.
- **Category:** A.
- **Suggested fix:** Replace the visible legend text with reader-facing labels such as `Nominal truth response` and `Matched alternate truth response`; keep exact branch names in the caption or AN prose where needed.

### A3. `thrust_covariance_source_trace.png` has the threshold line crossing legend text

- **Check failed:** Legend/readability. The legend must not overlap plotted content, and all text must remain cleanly legible at AN scale.
- **Evidence:** Direct PNG inspection shows the dashed 80% horizontal audit-threshold line running through the legend entry text `80% audit threshold` in the upper-right legend. The source is `phase4_inference/src/plot_p4a_expected.py:235-242`, where the line is drawn at `y=80` and the transparent legend is placed at `loc="upper right"`.
- **Category:** A.
- **Suggested fix:** Move the legend outside the axes, give it an opaque frame, move it away from the threshold line, or label the threshold with a separate annotation in an empty region. Regenerate the PDF and PNG.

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
| `thrust_covariance_source_trace` | no | FAIL, A3 |
| `thrust_detector_cascade_diagnostic` | no | FAIL, A1 |
| `thrust_expected_distribution` | yes | PASS |
| `thrust_method_comparison` | no | PASS |
| `thrust_reduced_covariance_basis` | no | PASS |
| `thrust_response_matrix` | yes | PASS, prior issue resolved |
| `thrust_response_semantics` | no | FAIL, A2 |
| `thrust_stress_tests` | yes | PASS |
| `thrust_systematic_impacts` | yes | PASS |
| `visible_momentum` | yes | PASS |

## Additional Notes

- The five unreferenced figures in the inventory are still required Phase 4a outputs according to `phase4_inference/src/check_expected_artifact.py:664-681`, so I treated them as part of the current figure set rather than ignoring them.
- Referenced ratio plots show no duplicated experiment labels and no visible main/ratio panel gaps. Some diagnostic distributions show poor data/MC agreement, but those are explicitly diagnostic in the artifact; this report does not assess the physics interpretation.
