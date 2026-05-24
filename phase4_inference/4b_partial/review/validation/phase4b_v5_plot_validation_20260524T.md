# Phase 4b v5 Plot Validation

Validator: plot validator
Date: 2026-05-24
Scope: plotted content only for `ANALYSIS_NOTE_4b_v5.md`/PDF, referenced figures, and `candidate_hadronic*.png` diagnostics. This is not physics approval, human-gate approval, or Phase 4c authorization.

## Verdict

FAIL

Category counts:

| Category | Count |
|---|---:|
| A | 2 |
| B | 0 |
| C | 0 |

## Checks Run

- Read governing prompt template: `/sandbox/work/jfc/src/agents/plot_validator.md`.
- Read plotting rules: `methodology/appendix-plotting.md`.
- Read artifact: `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v5.md`.
- Read relevant plotting scripts:
  - `phase4_inference/src/plot_p4b_hadronic_lineshape_gate.py`
  - `phase4_inference/src/plot_p4b_partial.py`
- Confirmed all five Markdown figure references resolve to both PDF and PNG files.
- Inspected the five referenced PNGs and the uncited candidate image:
  - `partial_split_fraction_by_file.png`
  - `partial_hadronic_yields_by_scan_group.png`
  - `candidate_hadronic_scan_group_cross_sections.png`
  - `candidate_hadronic_covariance_correlation.png`
  - `candidate_hadronic_fit_residuals.png`
  - `candidate_hadronic_cross_sections.png`
- Ran `pixi run lint-plots`: PASS, `No plotting violations found in 41 file(s).`

Environment limitations:

- The spawn interface did not expose a `model: "opus"` override, despite repository instructions requiring it.
- This interface did not expose the Claude Read tool named in the repository subagent instructions; files were read through shell commands and `pixi run py` where needed.
- An accidental bare `python` reference was attempted for figure-reference extraction and failed because `python` was not on PATH. The successful extraction was rerun with `pixi run py`; no analysis output or file edit came from the failed attempt.

## Figure Reference Resolution

| Figure reference | PDF exists | PNG exists |
|---|---:|---:|
| `figures/partial_split_fraction_by_file.pdf` | yes | yes |
| `figures/partial_hadronic_yields_by_scan_group.pdf` | yes | yes |
| `figures/candidate_hadronic_scan_group_cross_sections.pdf` | yes | yes |
| `figures/candidate_hadronic_covariance_correlation.pdf` | yes | yes |
| `figures/candidate_hadronic_fit_residuals.pdf` | yes | yes |

Additional candidate figure inspected:

| Candidate PNG | Referenced by v5 note |
|---|---:|
| `candidate_hadronic_cross_sections.png` | no |

## Findings

### A1: Raw code identifiers and misleading axis labeling in covariance figure

- Figure: `candidate_hadronic_covariance_correlation.png`
- Source: `phase4_inference/src/plot_p4b_hadronic_lineshape_gate.py:119-125`
- Category: RED FLAG / Category A
- Failed checks:
  - Visible text must use publication-quality names, not code identifiers.
  - Axis/tick labels must not be misleading.
- Details: The rendered covariance figure shows `low_scan` and `high_scan` as tick labels. These are raw identifier-style labels with underscores. The axes are labelled `ALEPH Table 4 row`, but the rendered tick labels are scan-group aggregate labels (`low_scan`, `peak`, `high_scan`), not Table 4 rows.
- Suggested fix: Convert labels before plotting, e.g. `low_scan -> Low scan`, `peak -> Peak`, `high_scan -> High scan`, and update the axis labels to reflect scan-group aggregates rather than Table 4 rows.

### A2: Covariance colorbar uses an unsupported manual axes pattern

- Figure/script: `candidate_hadronic_covariance_correlation`, `phase4_inference/src/plot_p4b_hadronic_lineshape_gate.py:128-129`
- Category: VIOLATION / Category A
- Failed check: 2D plots with colorbars must use `mh.hist2dplot(..., cbarextend=True)`, `mh.utils.make_square_add_cbar(ax)`, or `mh.utils.append_axes(ax, extend=True)` before `fig.colorbar(..., cax=cax)`.
- Details: The script creates the colorbar axis manually with `fig.add_axes([0.92, 0.18, 0.03, 0.64])`. The rendered image is readable, but the plotting appendix requires one of the maintained mplhep helper patterns to preserve square plot geometry and consistent colorbar sizing.
- Suggested fix: Replace the manual `fig.add_axes` call with `cax = mh.utils.make_square_add_cbar(ax)` or `cax = mh.utils.append_axes(ax, extend=True)` and then call `fig.colorbar(im, cax=cax)`.

## Per-Figure Visual Inspection

| Figure | Status | Notes |
|---|---|---|
| `partial_split_fraction_by_file.png` | PASS | Text is readable, experiment label present, no overlap observed, no final-result framing. X-axis file identifiers are readable and match the figure's archived-file diagnostic purpose. |
| `partial_hadronic_yields_by_scan_group.png` | PASS | Text is readable, experiment label present, legend is clear, no overlap observed, scan-group labels are human-readable. Diagnostic/mechanics framing is not misleading. |
| `candidate_hadronic_scan_group_cross_sections.png` | PASS | Text is readable, experiment label present, legend does not overlap data, and labels clearly say candidate/validation only. |
| `candidate_hadronic_covariance_correlation.png` | FAIL | Raw code identifiers `low_scan` and `high_scan` are visible; axis label says Table 4 row although the ticks are scan-group aggregates. See A1. |
| `candidate_hadronic_fit_residuals.png` | PASS | Text is readable, experiment label present, no overlap observed, and the axis/legend keep the diagnostic residual/pull framing visible. |
| `candidate_hadronic_cross_sections.png` | PASS | Unreferenced in v5 note but inspected because it matches `candidate_hadronic*.png`. Text is readable, experiment label present, labels use candidate wording, and no overlap or final-result framing was observed. |

## Scope Boundary

This FAIL is scoped to plotted content and plotting-rule compliance only. It does not approve or reject the underlying hadronic candidate physics, does not authorize a Phase 4b human gate, and does not authorize Phase 4c.
