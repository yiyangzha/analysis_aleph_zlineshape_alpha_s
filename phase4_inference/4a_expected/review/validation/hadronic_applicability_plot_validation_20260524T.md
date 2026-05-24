# Hadronic Applicability Plot Validation

Validator: Plot Validator  
Scope: targeted Phase 4a hadronic applicability diagnostic  
Target commit: `bfacd73 feat(phase4): add hadronic applicability diagnostics`  
Validated figure: `phase4_inference/4a_expected/outputs/figures/hadronic_applicability_cross_sections.png` and `.pdf`  
Validated script: `phase4_inference/src/plot_p4a_hadronic_applicability.py`  
Artifact checked: `phase4_inference/4a_expected/outputs/HADRONIC_APPLICABILITY.md`

## Verdict

PASS for this diagnostic only.

No Category A or Category B plot-validation findings were found. One Category C polish suggestion is recorded below.

## Tooling Note

The repository instructions require subagents to use `model: "opus"`, but this execution interface does not expose a model override. This limitation is recorded here and in the session log.

## Commands

| Command | Result |
| --- | --- |
| `pixi run p4a-hadronic-applicability` | PASS. Regenerated diagnostic JSON/CSV/markdown and wrote the PDF/PNG figure. The task emitted mplhep overlap diagnostics ending with `Overlap count: 0` after legend adjustment. |
| `pixi run lint-plots` | PASS. Output: `No plotting violations found in 31 file(s).` |

The reproduction task refreshed timestamped generated outputs. Those non-validation artifact changes were restored after inspection so this validation leaves only the requested review/log files modified.

## Code Linter

Script checked: `phase4_inference/src/plot_p4a_hadronic_applicability.py`

| Check | Evidence | Status |
| --- | --- | --- |
| CMS mplhep style applied | line 21: `mh.style.use("CMS")` | PASS |
| Ratio figure size locked to `(10, 10)` | line 64 | PASS |
| Ratio plot uses `sharex=True` | line 66 | PASS |
| Ratio plot uses `fig.subplots_adjust(hspace=0)` | line 68 | PASS |
| No `ax.set_title()` | grep check found none | PASS |
| Axis labels present with units where applicable | lines 121-123 | PASS |
| No absolute numeric font sizes | grep check found none | PASS |
| Legend font size relative | line 134: `fontsize="x-small"` | PASS |
| Legend overlap mitigation | line 135: `mh.mpl_magic(ax)` | PASS |
| Experiment label present | lines 136-144 | PASS |
| Experiment label on main panel only | single `exp_label` call uses `ax=ax`; no ratio-panel call | PASS |
| Open-data labeling | line 140 `data=True`, line 141 `llabel="Open Data"` | PASS |
| No `data=False` plus `llabel` stacking trap | grep check found none | PASS |
| Explicit uncertainties for derived quantities | `ax.errorbar(..., yerr=...)` on lines 74-82, 101-110, 111-119 | PASS |
| No `.view()[:]` plus `histtype="errorbar"` trap | grep check found none | PASS |
| Saves both PDF and PNG with `bbox_inches="tight"`, `dpi=200`, `transparent=True` | lines 147-148 | PASS |
| Closes figure after saving | line 149 | PASS |
| Artifact references target figures | `HADRONIC_APPLICABILITY.md` references `.pdf` in the figure and lists both `.pdf` and `.png` outputs | PASS |
| Duplicate figure filenames in target scope | only the requested PDF/PNG pair found for this diagnostic | PASS |

No code-lint A/B violations were found.

## Visual Validation

### `hadronic_applicability_cross_sections.png`

Status: PASS.

Observed checks:

| Visual check | Status |
| --- | --- |
| PNG rendered and non-empty | PASS. File is `1763 x 1818` RGBA. |
| Text legibility at rendered size | PASS. Axis labels, tick labels, legend, and experiment label are readable. |
| Ratio-panel hspace/sharex visual result | PASS. Main and ratio panels share the x-axis with no visible gap. |
| Experiment label placement | PASS. `ALEPH Open Data` appears on the main panel only. No label appears on the ratio panel. |
| Open-data label quality | PASS. The figure does not use bare `ALEPH`; it explicitly says `Open Data`. |
| Legend overlap | PASS. The legend sits in the upper-right empty region above the plotted points. |
| Axis labels | PASS. Main y-axis has nb units, x-axis has GeV units, ratio axis is dimensionless. |
| Error-bar reasonableness | PASS. Error bars are small relative to the high-statistics cross-section points and ratios, consistent with the diagnostic uncertainties; no sqrt(content) trap is visually indicated. |
| Misleading final-result implication | PASS. The y-axis and legend repeatedly use `candidate`, and the artifact caption identifies the figure as a diagnostic with non-final denominator semantics. The figure does not quote final fit parameters or imply an unblinded final result. |
| Spurious text artifacts | PASS. No visible `Axis 0` or duplicate label artifacts. |
| Clipped or overlapping tick labels | PASS. No visible clipping or boundary tick collision. |

## Findings

No Category A findings.

No Category B findings.

Category C:

1. Figure: `hadronic_applicability_cross_sections.png`  
   Check: label specificity  
   Category: WARNING (C)  
   Detail: the ratio-panel y-axis label is simply `Ratio`. It is acceptable with the current caption, but `Candidate / Table 21` would be more self-contained if this figure is later promoted into the analysis note without nearby explanatory text.  
   Suggested fix: optionally change line 122 to a more explicit dimensionless label, such as `Candidate / Table 21`.
