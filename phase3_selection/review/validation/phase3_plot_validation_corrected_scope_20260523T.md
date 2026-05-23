# Phase 3 Plot Validation: Corrected Scope

Validator: Phase 3 plot validator  
Artifact: `phase3_selection/outputs/SELECTION_CORRECTED_SCOPE.md`  
Session: `phase3_plot_validation_corrected_scope_20260523T`

## Process Notes

- Compatibility limitation: the repository process requires subagents to run with `model: "opus"`, but this spawned environment exposes no model override. This validation used the inherited model.
- Read-tool fallback: no dedicated full-file Read tool is exposed in this environment. I used complete-file reads via `perl -0pe ''` for the requested markdown and source inputs, avoiding `cat`, `sed`, `head`, and `tail` chunk reads. `rg` is also unavailable, so filesystem/search checks used `find` and `grep`.
- Scope note: `SELECTION_CORRECTED_SCOPE.md` states that corrected-scope Phase 3 produced no new figures, but existing Phase 2/3 diagnostic figures were regenerated. I validated all rendered PNGs present in `phase3_selection/outputs/figures/`.

## Inputs Read

- `phase3_selection/outputs/SELECTION_CORRECTED_SCOPE.md`
- `phase3_selection/src/plot_hadronic_diagnostics.py`
- `phase3_selection/src/corrected_scope_processing.py`
- `phase3_selection/src/write_selection_corrected_scope.py`
- `methodology/appendix-plotting.md`
- `agents/plot_validator.md`

Additional discovery found that `phase3_selection/src/plot_hadronic_diagnostics.py` is the only Phase 3 source file importing `matplotlib`/`mplhep` or writing figures. `write_selection.py` and `write_selection_corrected_scope.py` reference figures only in prose/task descriptions.

## Programmatic Checks

Repository linter:

- `pixi run lint-plots` completed successfully.
- Output: `No plotting violations found in 15 file(s).`

Manual grep/code checks:

- CMS style: PASS. `mh.style.use("CMS")` is applied in `plot_hadronic_diagnostics.py`.
- Figure size: PASS. Ratio plots and single-panel plots use `figsize=(10, 10)`.
- Titles: PASS. No `set_title(` calls found.
- Axis labels and units: PASS. Visible momentum and missing momentum labels carry `[GeV]`; density labels use `[GeV^-1]` where applicable.
- Save format: PASS. `save_figure` writes both PDF and PNG.
- Save options: PASS. `bbox_inches="tight"`, `dpi=200`, and `transparent=True` are used.
- Close figures: PASS. `plt.close(fig)` is called after saving.
- Experiment labels: PASS. `mh.label.exp_label` is called for every figure through `add_open_data_label`.
- Open-data labeling: PASS. The mixed data/MC diagnostic plots are labeled `ALEPH Open Data` with right label `1992-1995 data; 1994 MC`.
- Ratio plot structure: PASS. Ratio plots use `sharex=True` and `fig.subplots_adjust(hspace=0)`.
- Ratio experiment label: PASS. The experiment label is applied only to the main panel, not the ratio panel.
- Colorbar calls: PASS. No `plt.colorbar` or `fig.colorbar(..., ax=...)` calls found.
- Forbidden layout calls: PASS. No `tight_layout` or `constrained_layout` calls found.
- Numeric font sizes: PASS. No `fontsize=<number>` calls found; legends use `fontsize="x-small"`.
- Legend handling: PASS. Legends use explicit locations and `mh.mpl_magic(ax, soft_fail=True)`.
- Derived-quantity error-bar trap: PASS. No `.view()[:] =` or `.view()[:] +=` assignments found in plotting scripts; derived densities/ratios are plotted with explicit `yerr`.
- Raw-code labels: PASS. Grep found no underscored code identifiers in label strings, x labels, or y labels.
- Figure references in corrected-scope artifact: PASS. `SELECTION_CORRECTED_SCOPE.md` contains no `figures/`, image markdown, `.png`, or `.pdf` figure references, so there are no missing corrected-scope figure references.
- PNG/PDF pairing: PASS. Every rendered PNG has a same-basename PDF pair.
- Duplicate filenames: PASS. No duplicate basenames with different content were found.

## Rendered Figure Inventory

All rendered Phase 3 PNGs present under `phase3_selection/outputs/figures/` were inspected:

1. `archive_cutflow.png`
2. `nminus1_charged_multiplicity.png`
3. `nminus1_missing_momentum.png`
4. `nminus1_missing_transverse_momentum.png`
5. `nminus1_visible_momentum.png`
6. `selected_charged_multiplicity.png`
7. `selected_missing_momentum.png`
8. `selected_sphericity.png`
9. `selected_thrust.png`
10. `selected_visible_momentum.png`
11. `selection_approach_comparison.png`

## Visual Validation By Figure

### `archive_cutflow.png` — PASS

- Experiment label is present and readable.
- Axis labels and tick labels are readable.
- Rotated cutflow-step labels are long but not clipped or incoherently overlapping.
- Legend does not overlap plotted points.
- No spurious text artifacts observed.

### `selection_approach_comparison.png` — PASS

- Experiment label is present and readable.
- Axis labels are readable and publication quality.
- Legend does not overlap the plotted markers.
- Axis range is acceptable for the three-point diagnostic comparison.
- No spurious text artifacts observed.

### `selected_charged_multiplicity.png` — VIOLATION (Category A)

- Failed check: text-text collision/layout readability. The main-panel bottom y tick label at the shared ratio boundary overlaps/crowds the lower-panel `Data / MC` y-axis label area.
- Evidence: visible `0.00` tick text from the main panel intrudes into the lower-panel label region.
- Suggested fix: in `plot_ratio_distribution`, suppress the main-panel lower-bound y tick label or choose main-panel y ticks that exclude the shared boundary after `ax.set_ylim(0.0, main_ymax)`. Keep `sharex=True` and `hspace=0`.

### `selected_visible_momentum.png` — VIOLATION (Category A)

- Failed check: text-text collision/layout readability. The main-panel bottom y tick label at the shared ratio boundary overlaps/crowds the lower-panel `Data / MC` y-axis label area.
- Suggested fix: same as `selected_charged_multiplicity.png`; remove or hide the boundary y tick label on the main panel for ratio plots.

### `selected_missing_momentum.png` — VIOLATION (Category A)

- Failed check: text-text collision/layout readability. The shared boundary shows the same `0.00` main-panel y tick collision with the ratio-panel y-label region.
- Suggested fix: same boundary tick suppression in `plot_ratio_distribution`.

### `selected_thrust.png` — VIOLATION (Category A)

- Failed check: text-text collision/layout readability. The shared boundary shows the same main-panel lower y tick collision with the ratio-panel y-label region.
- Suggested fix: same boundary tick suppression in `plot_ratio_distribution`.

### `selected_sphericity.png` — VIOLATION (Category A)

- Failed check: text-text collision/layout readability. The shared boundary shows the same main-panel lower y tick collision with the ratio-panel y-label region.
- Suggested fix: same boundary tick suppression in `plot_ratio_distribution`.

### `nminus1_charged_multiplicity.png` — VIOLATION (Category A)

- Failed check: text-text collision/layout readability. The main-panel bottom y tick label at the shared ratio boundary overlaps/crowds the lower-panel `Data / MC` y-axis label area.
- Other checks: threshold line, labels, and legend are readable and do not overlap plotted data.
- Suggested fix: same boundary tick suppression in `plot_ratio_distribution`.

### `nminus1_visible_momentum.png` — VIOLATION (Category A)

- Failed check: text-text collision/layout readability. The shared boundary shows the same main-panel lower y tick collision with the ratio-panel y-label region.
- Other checks: threshold line, labels, and legend are readable and do not overlap plotted data.
- Suggested fix: same boundary tick suppression in `plot_ratio_distribution`.

### `nminus1_missing_momentum.png` — VIOLATION (Category A)

- Failed check: text-text collision/layout readability. The shared boundary shows the same main-panel lower y tick collision with the ratio-panel y-label region.
- Other checks: threshold line, labels, and legend are readable and do not overlap plotted data.
- Suggested fix: same boundary tick suppression in `plot_ratio_distribution`.

### `nminus1_missing_transverse_momentum.png` — VIOLATION (Category A)

- Failed check: text-text collision/layout readability. The shared boundary shows the same main-panel lower y tick collision with the ratio-panel y-label region.
- Other checks: threshold line, labels, and legend are readable and do not overlap plotted data.
- Suggested fix: same boundary tick suppression in `plot_ratio_distribution`.

## Findings

### A1. Ratio-panel boundary text collision in all ratio diagnostic figures

- Files/figures: all nine ratio plots listed above.
- Code location: `phase3_selection/src/plot_hadronic_diagnostics.py`, in `plot_ratio_distribution`.
- Specific failed check: visual text collision/readability at the main/ratio shared boundary. The main panel is forced to start at `0.0`, which produces a lower-bound y tick label exactly at the boundary; this crowds/overlaps the lower panel's vertical `Data / MC` label area in the rendered PNGs.
- Category: VIOLATION (A). The plot validator template classifies text-text collision and layout readability failures as Category A.
- Suggested fix: after setting the main-panel y range, suppress the main-panel lower-bound y tick label or set main-panel y ticks to exclude the boundary tick. Do not add vertical spacing between panels; `hspace=0` is still required. Re-render all ratio plots and visually re-check.

## Checks With No Issues

- No missing PNGs: all tracked/referenced Phase 3 figure files have PNG and PDF versions.
- No missing corrected-scope artifact figures: the corrected-scope artifact does not reference any figure path.
- No missing experiment labels.
- No duplicate experiment labels or `Axis 0` artifacts observed.
- No visible raw code variable names.
- No obvious legend-data overlap.
- No suspicious derived-quantity error bars beyond the documented sparse-bin ratio behavior.

## Verdict

ITERATE

