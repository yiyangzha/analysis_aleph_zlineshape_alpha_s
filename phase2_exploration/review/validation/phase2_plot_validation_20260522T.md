# Phase 2 Plot Validation

Date: 2026-05-22T19:20:14Z

Role: Phase 2 Plot Validator

Artifact: `phase2_exploration/outputs/EXPLORATION.md`

Figure directory: `phase2_exploration/outputs/figures/`

Verdict: **RED FLAG / FAIL**

Eight rendered ratio figures clip data points and/or uncertainty intervals in the ratio panel. The file inventory, PDF/PNG pairing, experiment labels, ratio-label placement, and artifact references are otherwise complete.

## Required Reads and Commands

- Read `agents/plot_validator.md` in full.
- Read `methodology/appendix-plotting.md` in full.
- Read `phase2_exploration/src/plot_exploration.py` in full.
- Read `phase2_exploration/src/write_exploration.py` in full for artifact figure references.
- Read `phase2_exploration/outputs/EXPLORATION.md` in full.
- Read `phase2_exploration/outputs/figure_captions.json` in full.
- Visually inspected every PNG in `phase2_exploration/outputs/figures/`.
- Ran `pixi run lint-plots`: **PASS**, "No plotting violations found in 5 file(s)."
- Performed independent grep checks for plotting-rule patterns.

## Code Linter Findings

### RED FLAG / Category A: ratio panels clip rendered content

- Location: `phase2_exploration/src/plot_exploration.py:182`
- Check failed: Axis ranges must have no clipped content. The ratio-panel limits are set from the 2nd and 98th percentiles of central ratio values only:
  `rax.set_ylim(max(0.0, center - span), center + span)`.
- Impact: Low-stat tail ratio data points and uncertainty bars are rendered outside the axis limits in eight figures.
- Suggested fix: Compute the displayed ratio y-range from the plotted interval extents, `ratio_values ± ratio_err`, with a margin; or explicitly mask/rebin low-stat tails with a documented bin-count criterion and caption note. Do not draw clipped intervals.

### VIOLATION / Category A: missing density units on normalized GeV distributions

- Location: `phase2_exploration/src/plot_exploration.py:153`
- Check failed: Axis labels must include units where applicable.
- Details: The code computes bin-width-normalized densities, but the shared y-label is `Normalized events`. For `missing_momentum.png`, `missing_transverse_momentum.png`, and `visible_momentum.png`, the plotted quantity has units of `GeV^-1`.
- Suggested fix: Use a conditional y-label such as `Unit-area density [GeV^-1]` for GeV-valued variables and `Unit-area density` or `Normalized events / bin width` for dimensionless variables.

### Passing mechanical checks

- `mh.style.use("CMS")` is applied.
- Figure size is `figsize=(10, 10)` for all single and ratio figures.
- No `ax.set_title()` calls found.
- No absolute numeric `fontsize=` found.
- No forbidden `tight_layout`, `constrained_layout`, `plt.colorbar`, `fig.colorbar(ax=...)`, raw `ax.text`, or raw `ax.annotate` patterns found.
- Ratio plots use `sharex=True` and `fig.subplots_adjust(hspace=0)`.
- Experiment label is called on the main panel only, not on ratio panels.
- `data=True, llabel="Open Data"` is used; no `data=False` plus `llabel` stacking found.
- Both PDF and PNG are saved with `bbox_inches="tight"`, `dpi=200`, and `transparent=True`.
- `plt.close(fig)` is called after saving.
- No `.view()[:]` derived-quantity error-bar trap found.
- Legends use `fontsize="x-small"` and `mh.mpl_magic(ax)`.

## Artifact and File Consistency

- Figures referenced in `EXPLORATION.md`: 9.
- PNG files present: 9.
- PDF files present: 9.
- Missing referenced figures: **none**.
- Missing PDF/PNG pairs: **none**.
- Duplicate PNG content by MD5: **none**.

Referenced figures:

| Referenced PDF | PNG pair | Status |
| --- | --- | --- |
| `figures/aplanarity.pdf` | `aplanarity.png` | present |
| `figures/charged_multiplicity.pdf` | `charged_multiplicity.png` | present |
| `figures/energy_coverage.pdf` | `energy_coverage.png` | present |
| `figures/missing_momentum.pdf` | `missing_momentum.png` | present |
| `figures/missing_transverse_momentum.pdf` | `missing_transverse_momentum.png` | present |
| `figures/particle_multiplicity.pdf` | `particle_multiplicity.png` | present |
| `figures/sphericity.pdf` | `sphericity.png` | present |
| `figures/thrust.pdf` | `thrust.png` | present |
| `figures/visible_momentum.pdf` | `visible_momentum.png` | present |

## Visual Inspection by Figure

The ratio clipping counts below reproduce the rendered issue by applying the plotting script's y-limit rule to the saved histogram arrays and checking whether plotted central values or `ratio ± yerr` intervals fall outside the displayed range.

| Figure | Verdict | Visual findings |
| --- | --- | --- |
| `aplanarity.png` | **RED FLAG / A** | Experiment label present; no ratio-panel experiment label; text is readable; no code identifiers visible. Ratio panel clips 3 of 40 uncertainty intervals at the axis boundary. |
| `charged_multiplicity.png` | **RED FLAG / A** | Experiment label present; no ratio-panel experiment label; text is readable; no code identifiers visible. Ratio panel clips 1 central ratio value and 3 of 48 uncertainty intervals. |
| `energy_coverage.png` | **PASS** | Experiment label present; no ratio panel; legend does not overlap data; text is readable; no code identifiers visible; axis ranges are appropriate; PDF pair present. |
| `missing_momentum.png` | **RED FLAG / A** | Experiment label present; no ratio-panel experiment label; text is readable; no code identifiers visible. Ratio panel clips 14 of 77 uncertainty intervals. Main-panel y-label also omits the `GeV^-1` density unit. |
| `missing_transverse_momentum.png` | **RED FLAG / A** | Experiment label present; no ratio-panel experiment label; text is readable; no code identifiers visible. Ratio panel clips 1 central ratio value and 12 of 66 uncertainty intervals. Main-panel y-label also omits the `GeV^-1` density unit. |
| `particle_multiplicity.png` | **RED FLAG / A** | Experiment label present; no ratio-panel experiment label; text is readable; no code identifiers visible. Ratio panel clips 1 central ratio value and 5 of 63 uncertainty intervals. |
| `sphericity.png` | **RED FLAG / A** | Experiment label present; no ratio-panel experiment label; text is readable; no code identifiers visible. Ratio panel clips 3 of 46 uncertainty intervals. |
| `thrust.png` | **RED FLAG / A** | Experiment label present; no ratio-panel experiment label; text is readable; no code identifiers visible. Ratio panel clips 2 of 44 uncertainty intervals. |
| `visible_momentum.png` | **RED FLAG / A** | Experiment label present; no ratio-panel experiment label; text is readable; no code identifiers visible. Ratio panel clips 1 central ratio value and 5 of 61 uncertainty intervals. Main-panel y-label also omits the `GeV^-1` density unit. |

## Summary

- RED FLAG / Category A findings: 1 issue class affecting 8 figures.
- Additional Category A plot-rule violations: 1 issue class affecting 3 figures.
- Category B findings: 0.
- Category C findings: 0.
- Clean PASS figures: 1 of 9.

The Phase 2 plot set should not pass validation until the ratio-panel clipping and normalized-density unit labels are fixed and the affected figures are regenerated.
