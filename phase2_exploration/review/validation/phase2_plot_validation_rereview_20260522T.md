# Phase 2 Plot Validation Rereview

Date: 2026-05-22T19:41:18Z

Role: Fresh Phase 2 Plot Validator

Artifact: `phase2_exploration/outputs/EXPLORATION.md`

Figure directory: `phase2_exploration/outputs/figures/`

Prior failed validation: `phase2_exploration/review/validation/phase2_plot_validation_20260522T.md`

Fix log: `phase2_exploration/logs/fixer_plot_validation_phase2_20260522T.md`

Verdict: **PASS**

The prior RED FLAG / Category A findings are resolved. The eight ratio figures no longer clip central values or uncertainty intervals, and the three GeV-valued unit-area density figures now show `GeV^-1` in the main-panel y-axis label. I find no remaining RED FLAG, Category A, Category B, or Category C plot-validation issues.

## Required Reads and Commands

- Read `agents/plot_validator.md`.
- Read `methodology/appendix-plotting.md`.
- Read `phase2_exploration/src/plot_exploration.py`.
- Read `phase2_exploration/outputs/EXPLORATION.md`.
- Read `phase2_exploration/outputs/figure_captions.json`.
- Read prior failed validation `phase2_exploration/review/validation/phase2_plot_validation_20260522T.md`.
- Read fix log `phase2_exploration/logs/fixer_plot_validation_phase2_20260522T.md`.
- Visually inspected all 9 PNGs in `phase2_exploration/outputs/figures/`.
- Ran `pixi run lint-plots`: **PASS**, `No plotting violations found in 5 file(s).`

## Code Linter Rereview

### Passing checks

- `mh.style.use("CMS")` is applied.
- Figure size is `figsize=(10, 10)` for the single-panel energy plot and all ratio plots.
- No `ax.set_title()` calls found.
- No absolute numeric `fontsize=` found.
- No forbidden `tight_layout`, `constrained_layout`, `plt.colorbar`, `fig.colorbar(ax=...)`, raw `ax.text`, or raw `ax.annotate` patterns found by the project linter.
- Ratio plots use `sharex=True` and `fig.subplots_adjust(hspace=0)`.
- Experiment label is called on the main panel only for ratio plots.
- Open-data labeling uses `data=True, llabel="Open Data"`; no `data=False` plus `llabel` stacking is present.
- Both PDF and PNG formats are saved with `bbox_inches="tight"`, `dpi=200`, and `transparent=True`.
- `plt.close(fig)` is called after each figure.
- No `.view()[:]` derived-quantity error-bar trap found.
- Derived normalized-density and ratio plots use explicit propagated `yerr` through `ax.errorbar`.
- Legends use `fontsize="x-small"` and are followed by `mh.mpl_magic(ax)`.

### Previous issue checks

- The GeV density-label fix is present in `density_ylabel(...)`; GeV-valued normalized distributions render as `Unit-area density [GeV^-1]`.
- The ratio-limit fix is present in `ratio_ylim(...)`; limits are computed from finite plotted `ratio +/- ratio_err` intervals with a margin.
- Independent numerical rereview of the plotted bins gives zero central-value clipping and zero uncertainty-interval clipping in every ratio plot:

| Figure | Plotted ratio bins | Clipped central values | Clipped uncertainty intervals |
| --- | ---: | ---: | ---: |
| `aplanarity.png` | 40 | 0 | 0 |
| `charged_multiplicity.png` | 48 | 0 | 0 |
| `missing_momentum.png` | 77 | 0 | 0 |
| `missing_transverse_momentum.png` | 66 | 0 | 0 |
| `particle_multiplicity.png` | 63 | 0 | 0 |
| `sphericity.png` | 46 | 0 | 0 |
| `thrust.png` | 44 | 0 | 0 |
| `visible_momentum.png` | 61 | 0 | 0 |

## Artifact and File Consistency

- Figures referenced in `EXPLORATION.md`: 9.
- PNG files present: 9.
- PDF files present: 9.
- Missing referenced figures: none.
- Missing PDF/PNG pairs: none.
- Duplicate PNG content by MD5: none.

| Referenced PDF | PNG pair | Status |
| --- | --- | --- |
| `figures/aplanarity.pdf` | `aplanarity.png` | PASS |
| `figures/charged_multiplicity.pdf` | `charged_multiplicity.png` | PASS |
| `figures/energy_coverage.pdf` | `energy_coverage.png` | PASS |
| `figures/missing_momentum.pdf` | `missing_momentum.png` | PASS |
| `figures/missing_transverse_momentum.pdf` | `missing_transverse_momentum.png` | PASS |
| `figures/particle_multiplicity.pdf` | `particle_multiplicity.png` | PASS |
| `figures/sphericity.pdf` | `sphericity.png` | PASS |
| `figures/thrust.pdf` | `thrust.png` | PASS |
| `figures/visible_momentum.pdf` | `visible_momentum.png` | PASS |

## Visual Inspection by Figure

| Figure | Verdict | Visual findings |
| --- | --- | --- |
| `aplanarity.png` | **PASS** | Experiment label is present on the main panel only. Text, axis labels, ticks, legend, and annotations are readable; no code identifiers are visible. Ratio central values and error bars are fully inside the ratio panel. |
| `charged_multiplicity.png` | **PASS** | Experiment label is present on the main panel only. Text and tick labels are readable, and the legend does not overlap plotted points. Ratio central values and error bars are fully inside the ratio panel. |
| `energy_coverage.png` | **PASS** | Experiment label is present, the log-scale axis is readable, and the legend sits in empty space. The raw-count y-axis label is appropriate and there is no ratio panel. |
| `missing_momentum.png` | **PASS** | Experiment label is present on the main panel only. The main-panel density label includes `GeV^-1`. Ratio central values and error bars are fully inside the ratio panel. |
| `missing_transverse_momentum.png` | **PASS** | Experiment label is present on the main panel only. The main-panel density label includes `GeV^-1`. Ratio central values and error bars are fully inside the ratio panel. |
| `particle_multiplicity.png` | **PASS** | Experiment label is present on the main panel only. Text and tick labels are readable, no code identifiers are visible, and the high-ratio tail is included without clipping. |
| `sphericity.png` | **PASS** | Experiment label is present on the main panel only. Text and labels are readable, no ratio-panel experiment label or spurious `Axis 0` text is visible, and ratio uncertainties are fully inside the panel. |
| `thrust.png` | **PASS** | Experiment label is present on the main panel only. Text, labels, ticks, and legend are readable; no code identifiers are visible. Ratio central values and error bars are fully inside the ratio panel. |
| `visible_momentum.png` | **PASS** | Experiment label is present on the main panel only. The main-panel density label includes `GeV^-1`. Ratio central values and error bars are fully inside the ratio panel. |

## Classification Summary

- RED FLAG / automatic Category A findings: 0.
- Category A violations: 0.
- Category B warnings: 0.
- Category C suggestions: 0.
- Clean PASS figures: 9 of 9.

The Phase 2 plot set passes rereview.
