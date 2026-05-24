# Hadronic Period Mapping Plot Validation

Session: 2026-05-24T
Role: plot_validator
Target commit: `6f8889a feat(phase4): add hadronic period mapping diagnostics`
Diagnostic scope: targeted Phase 4a hadronic period-mapping figure and plot code only

Verdict: PASS for this diagnostic only

## Process Notes

- Governing role definition read: `agents/plot_validator.md`.
- Plotting standards read: `methodology/appendix-plotting.md`.
- Model limitation recorded: repository instructions require analysis subagents to run with `model: "opus"`, but this interface exposes no model override. I proceeded under the inherited model as instructed.
- `rg` was unavailable in this environment, so I used `find`/`grep` fallback commands for file discovery and code checks.
- I did not leave source or analysis artifact modifications. `pixi run p4a-hadronic-period-mapping` regenerated two tracked artifacts as a side effect; I restored those side-effect changes before writing this review output and log.

## Inputs Checked

- Figure PNG: `phase4_inference/4a_expected/outputs/figures/hadronic_period_mapping_archive_fraction.png`
- Figure PDF: `phase4_inference/4a_expected/outputs/figures/hadronic_period_mapping_archive_fraction.pdf`
- Plot script: `phase4_inference/src/plot_p4a_hadronic_period_mapping.py`
- Artifact reference: `phase4_inference/4a_expected/outputs/HADRONIC_PERIOD_MAPPING.md`

## Automated Checks

| Check | Result |
| --- | --- |
| `pixi run p4a-hadronic-period-mapping` | PASS: completed and wrote the requested diagnostic figure |
| `pixi run lint-plots` | PASS: no plotting violations found in 33 files |
| PNG/PDF existence | PASS: both requested output formats exist |
| Artifact reference | PASS: `HADRONIC_PERIOD_MAPPING.md` references `figures/hadronic_period_mapping_archive_fraction.pdf` |

## Code Linter Findings

No Category A, B, or C findings.

Relevant checks in `phase4_inference/src/plot_p4a_hadronic_period_mapping.py`:

| Check | Evidence | Result |
| --- | --- | --- |
| CMS mplhep style | line 52: `mh.style.use("CMS")` | PASS |
| Locked figure size | line 53: `figsize=(10, 10)` | PASS |
| No figure title | no `set_title` call | PASS |
| Axis labels | lines 83-84 set y and x labels | PASS |
| No numeric font sizes | legend uses `fontsize="x-small"` on line 86; no numeric `fontsize=` | PASS |
| Legend handling | line 86 sets legend location and line 95 calls `mh.mpl_magic(ax)` | PASS |
| Experiment label | lines 87-94 call `mh.label.exp_label(...)` | PASS |
| Open-data label | line 90 uses `llabel="Open Data"` with `data=True` on line 89 | PASS |
| Save formats | lines 99-100 save PDF and PNG | PASS |
| Save options | lines 99-100 use `bbox_inches="tight"`, `dpi=200`, `transparent=True` | PASS |
| Figure close | line 101 calls `plt.close(fig)` | PASS |
| Derived-quantity error bars | line 71 uses `ax.errorbar(...)`; line 74 passes explicit `yerr=yerr` | PASS |
| Colorbar / ratio rules | no 2D colorbar or ratio subplot in this script | Not applicable |
| Forbidden layout helpers | no `tight_layout` or `constrained_layout` use | PASS |
| Code variable names in visible labels | visible labels are publication-quality scan labels and table-row labels | PASS |

## Visual Inspection

### `hadronic_period_mapping_archive_fraction.png`

Status: PASS

- Experiment label: PASS. The rendered label reads `ALEPH Open Data`; it does not imply an official ALEPH collaboration result.
- Right-side energy label: PASS. The rendered `sqrt(s) approx 89-93 GeV` label is legible and does not collide with the left label.
- Legend overlap: PASS. The legend sits in the upper-right empty region after y-axis expansion and does not cover points or error bars.
- Axis labels: PASS. The x-axis identifies the ALEPH Table 4 row, and the y-axis gives the dimensionless ratio definition. No unit is required for this ratio.
- Tick labels: PASS. The rotated Table 4 row labels are readable in the rendered PNG and are not clipped.
- Error bars: PASS. The plotted uncertainties are small, consistent with selected-count statistical uncertainties for large selected counts; there is no visible sign of the mplhep sqrt-of-derived-value trap.
- Misleading-result check: PASS. The y-axis ratio and artifact caption frame the quantity as `Selected / (L_Table4 sigma_Table21)`. The figure does not show a correction curve, fitted result, or final alpha-s/lineshape observable, and the artifact text explicitly states the quantity is diagnostic-only and not a correction, calibration, or fit input.

## Classification Summary

| Category | Findings |
| --- | --- |
| A | None |
| B | None |
| C | None |

PASS for this diagnostic only.
