# Phase 4b v6 Plot Validation

Validator: plot validator
Date: 2026-05-24
Scope: Phase 4b v6 status/downscope note plot-quality validation only.

## Verdict

FAIL.

The rendered figure set is complete and `pixi run lint-plots` passes, but
`hadronic_lineshape_v6_blocker_matrix` has a Category A visual/layout problem:
the legend is drawn on top of the heatmap data region. The same figure also
uses machine-derived criterion labels that are not publication-quality.

This review validates only plot quality. It does not authorize the Phase 4b
human gate, does not authorize Phase 4c, and does not validate the physics
interpretation of the downscope package.

## Process Limitations

| Limitation | Handling |
|---|---|
| Required subagent model override `model: "opus"` is not exposed by this tool. | Used the inherited model and logged the limitation. |
| Dedicated Read tool is not exposed by this tool. | Used full-file shell reads as a fallback and logged the limitation. |
| `rg` is not installed in this environment. | Fell back to `find` and `grep` after the attempted `rg` command failed. |
| Analysis-root `methodology/appendix-plotting.md` and `agents/` were not present. | Read `/sandbox/work/jfc/src/methodology/appendix-plotting.md` and `/sandbox/work/jfc/src/agents/plot_validator.md`. |
| No commit requested. | No commit made. |

## Programmatic Checks

| Check | Result | Evidence |
|---|---:|---|
| Plot validator prompt template read | PASS | `/sandbox/work/jfc/src/agents/plot_validator.md` read in full. |
| Plotting appendix read | PASS | `/sandbox/work/jfc/src/methodology/appendix-plotting.md` read in full. |
| v6 note read | PASS | `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v6.md` read in full. |
| v6 plotting script read | PASS | `phase4_inference/src/plot_p4b_hadronic_lineshape_gate_v6.py` read in full. |
| shared/v5 plotting script read | PASS | `phase4_inference/src/plot_p4b_hadronic_lineshape_gate.py` read in full. |
| inherited partial plotting script read | PASS | `phase4_inference/src/plot_p4b_partial.py` read in full because two v6-note figures come from it. |
| `pixi run lint-plots` | PASS | Output: `No plotting violations found in 43 file(s).` |
| v6 note figure inventory | PASS | Seven figure references found. |
| PDF and PNG existence | PASS | All seven referenced stems have both `.pdf` and `.png` under `phase4_inference/4b_partial/outputs/figures/`. |
| Standard save pattern | PASS | Relevant scripts save both PDF and PNG with `bbox_inches="tight"`, `dpi=200`, `transparent=True`, then close figures. |
| CMS/open-data labeling in code | PASS | Referenced plotting scripts use `mh.style.use("CMS")` and `exp="ALEPH", data=True, llabel="Open Data"`. |
| 2D/colorbar approved pattern | PASS for colorbar plot | `hadronic_lineshape_v6_covariance_correlation` uses `mh.utils.make_square_add_cbar(ax)` and `fig.colorbar(..., cax=cax)`. |
| 2D non-colorbar discrete status plot | FAIL visually | `hadronic_lineshape_v6_blocker_matrix` has no colorbar, but its legend overlaps the heatmap data region. |

## Referenced Figure Artifacts

| Figure stem | PDF | PNG |
|---|---:|---:|
| `partial_split_fraction_by_file` | present | present |
| `partial_hadronic_yields_by_scan_group` | present | present |
| `hadronic_lineshape_v6_row_cross_sections` | present | present |
| `hadronic_lineshape_v6_table21_ratios` | present | present |
| `hadronic_lineshape_v6_covariance_correlation` | present | present |
| `hadronic_lineshape_v6_reduced_fit_residuals` | present | present |
| `hadronic_lineshape_v6_blocker_matrix` | present | present |

## Per-Figure Visual Inspection

| Figure | Status | Visual inspection notes |
|---|---:|---|
| `partial_split_fraction_by_file` | PASS | Experiment label present. Axis labels and file-ID tick labels are readable; no raw underscores visible. Legend is in an empty region and does not overlap data. No clipping observed. |
| `partial_hadronic_yields_by_scan_group` | PASS | Experiment label present. Log-scale selected-yield points and legend are readable; scan-group labels are readable and have no underscores. No overlap or clipping observed. |
| `hadronic_lineshape_v6_row_cross_sections` | PASS | Experiment label present. Axis units are present. Legend is readable and does not overlap plotted points. Error bars are plausible for the plotted quantities. |
| `hadronic_lineshape_v6_table21_ratios` | PASS | Experiment label present. Vertical row labels are readable and contain no raw underscores. The `lcal`/`sical` row tokens are accepted here as data-period detector IDs. Legend and reference line do not obscure data. |
| `hadronic_lineshape_v6_covariance_correlation` | PASS | Experiment label present. Colorbar is full-height and readable. Tick labels are readable with no raw underscores. Approved colorbar helper/pattern is used in code. |
| `hadronic_lineshape_v6_reduced_fit_residuals` | PASS | Experiment label present. Axis units are present. Legend is readable and placed in empty space. Error bars are plausible and no clipping is visible. |
| `hadronic_lineshape_v6_blocker_matrix` | FAIL | Experiment label present, but the legend is placed over the heatmap cells, obscuring plot content and introducing a green legend swatch inside the red data region. Several criterion labels are machine-derived rather than publication-quality, e.g. `offpeak acceptance or detector mc` and `isr convoluted fit implementation`. |

## Findings

### Category A

1. `hadronic_lineshape_v6_blocker_matrix.png`;
   `phase4_inference/src/plot_p4b_hadronic_lineshape_gate_v6.py:170`

   The legend is drawn inside the heatmap area and overlaps the plotted status
   cells. For a matrix heatmap, the colored cells are the plotted data, so this
   violates the no legend/content overlap requirement. The green legend patch
   can also be visually confused with an additional data cell inside the red
   region.

   Suggested fix: move the legend outside the axes with explicit anchoring and
   verify it is not clipped, or replace the legend with a separate discrete
   status key outside the plotted matrix. Re-render and re-inspect the PNG.

2. `hadronic_lineshape_v6_blocker_matrix.png`;
   `phase4_inference/src/plot_p4b_hadronic_lineshape_gate_v6.py:155`

   The y-axis labels are produced by replacing underscores in JSON criterion
   identifiers. This leaves visible machine-derived labels such as `offpeak
   acceptance or detector mc` and `isr convoluted fit implementation`. Plot
   labels must be publication-quality, not transformed code identifiers.

   Suggested fix: map criterion IDs to explicit display strings such as
   `Off-peak acceptance or detector MC`, `ISR-convoluted fit implementation`,
   and `Full generated-to-selected efficiency`. Re-render and re-inspect the
   PNG.

### Category B

None.

### Category C

None.

## Scope Statement

This validation is limited to plot code linting, rendered PNG visual
inspection, and referenced figure artifact existence for the Phase 4b v6
status/downscope note. It does not validate the physics conclusions, does not
approve the human gate, and does not authorize Phase 4c.
