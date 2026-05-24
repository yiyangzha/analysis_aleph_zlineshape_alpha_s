# Plot Validator Session Log: Phase 4b v6 Status/Downscope Package

Validator: plot validator
Date: 2026-05-24
Scope: code linting and visual inspection of every rendered PNG referenced in
`phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v6.md`.

## Process Notes

- Repository process requires subagents to be spawned with `model: "opus"`,
  but this tool interface does not expose a model override. I used the
  inherited model available to this session.
- Repository process asks subagents to use the Read tool for full-file reads.
  This interface does not expose a dedicated Read tool, so I used full-file
  shell reads with `cat` plus targeted `grep`/`find` checks. I did not use
  chunked `head`, `tail`, or partial file reads.
- `rg` was attempted first per local engineering guidance but is not installed
  in this environment. I fell back to `find` and `grep`.
- The analysis root does not contain `agents/` or
  `methodology/appendix-plotting.md`. I read the corresponding source files at
  `/sandbox/work/jfc/src/agents/plot_validator.md` and
  `/sandbox/work/jfc/src/methodology/appendix-plotting.md`.
- The first inline `pixi run py -c` helper command for extracting figure
  references failed due to shell quoting. I did not use that failed helper as a
  validation result; I extracted references with `grep` and checked artifacts
  with `find`.
- No commit was made.

## Files Read or Inspected

- `/sandbox/work/jfc/src/agents/plot_validator.md`
- `/sandbox/work/jfc/src/methodology/appendix-plotting.md`
- `phase4_inference/src/plot_p4b_hadronic_lineshape_gate_v6.py`
- `phase4_inference/src/plot_p4b_hadronic_lineshape_gate.py`
- `phase4_inference/src/plot_p4b_partial.py`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v6.md`
- `phase4_inference/4b_partial/outputs/figures/partial_split_fraction_by_file.png`
- `phase4_inference/4b_partial/outputs/figures/partial_hadronic_yields_by_scan_group.png`
- `phase4_inference/4b_partial/outputs/figures/hadronic_lineshape_v6_row_cross_sections.png`
- `phase4_inference/4b_partial/outputs/figures/hadronic_lineshape_v6_table21_ratios.png`
- `phase4_inference/4b_partial/outputs/figures/hadronic_lineshape_v6_covariance_correlation.png`
- `phase4_inference/4b_partial/outputs/figures/hadronic_lineshape_v6_reduced_fit_residuals.png`
- `phase4_inference/4b_partial/outputs/figures/hadronic_lineshape_v6_blocker_matrix.png`

## Commands and Results

| Command/check | Result |
|---|---|
| `git status --short` before review | Clean worktree at start. |
| `pixi run lint-plots` | PASS: `No plotting violations found in 43 file(s).` |
| v6 note figure grep | Found seven figure references. |
| referenced figure artifact check | All seven referenced stems have both PDF and PNG outputs. |
| v6 script grep for save/style/label/colorbar/legend patterns | Standard save helper and open-data labels present; covariance colorbar uses `make_square_add_cbar` with `cax`; blocker matrix uses an in-axes legend. |
| partial plotting script grep for inherited figures | Standard save helper and open-data label helper present for the two inherited mechanics figures. |

## Visual Inspection Summary

| Figure | Result | Notes |
|---|---:|---|
| `partial_split_fraction_by_file.png` | PASS | Labels readable, no raw underscores, legend clear. |
| `partial_hadronic_yields_by_scan_group.png` | PASS | Labels readable, no raw underscores, legend clear. |
| `hadronic_lineshape_v6_row_cross_sections.png` | PASS | Labels and legend readable; no overlap. |
| `hadronic_lineshape_v6_table21_ratios.png` | PASS | Long row labels are readable; no raw underscores. |
| `hadronic_lineshape_v6_covariance_correlation.png` | PASS | Colorbar readable and properly attached; labels readable. |
| `hadronic_lineshape_v6_reduced_fit_residuals.png` | PASS | Labels and legend readable; no overlap. |
| `hadronic_lineshape_v6_blocker_matrix.png` | FAIL | Legend overlaps heatmap cells; criterion labels are machine-derived in places. |

## Outcome

Verdict: FAIL for plot quality.

Blocking findings were written to
`phase4_inference/4b_partial/review/validation/phase4b_v6_plot_validation_20260524T.md`.

This session validates only plot quality. It does not authorize the Phase 4b
human gate and does not authorize Phase 4c.
