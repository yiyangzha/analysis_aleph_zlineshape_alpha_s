# Phase 4b v4 Plot Validation

Validator: plot validator spawn for ALEPH z-lineshape alpha-s Phase 4b v4  
Date: 2026-05-24  
Scope: plotted content only. This is not physics approval, not a Phase 4b human-gate approval, and not Phase 4c authorization.

## Interface limitations

- The spawn interface exposed no `model: "opus"` override, despite repository instructions requiring all subagents to run with `model: "opus"`.
- No dedicated Read tool was available in this interface; files were read with repository shell commands and `pixi run py` where needed.
- Poppler/Ghostscript/Python PDF-rendering tools were unavailable or blocked (`pdfinfo`, `pdftotext`, `pdftoppm`, `gs`, `mutool` absent; ImageMagick PDF rendering blocked by security policy; `pypdf`, `PyPDF2`, `fitz`, `pdfplumber` absent in pixi). I verified the compiled PDF file exists and validated the rendered PNG figures directly.

## Inputs

- Markdown: `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v4.md`
- PDF: `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v4.pdf`
- Figure directory: `phase4_inference/4b_partial/outputs/figures/`
- Plotting/source scripts checked: `phase4_inference/src/`, `phase3_selection/src/`, `phase2_exploration/src/`
- Plotting rules: `methodology/appendix-plotting.md`
- Governing prompt template: `/sandbox/work/jfc/src/agents/plot_validator.md`

## Checks run

- Read governing plot-validator template.
- Read plotting rules.
- Read `ANALYSIS_NOTE_4b_v4.md`.
- Checked markdown figure references against existing PDF and PNG files.
- Ran `pixi run lint-plots`.
- Grepped plotting scripts for common mechanical plotting-rule hazards.
- Visually inspected the full rendered PNG inventory via contact sheet.
- Visually inspected the two figures referenced by the v4 note at full rendered PNG size.

`pixi run lint-plots` result:

```text
No plotting violations found in 39 file(s).
```

Markdown figure reference resolution:

| Reference | PDF exists | PNG exists |
|---|---:|---:|
| `figures/partial_split_fraction_by_file.pdf` | yes | yes |
| `figures/partial_hadronic_yields_by_scan_group.pdf` | yes | yes |

## Findings

A findings: 0  
B findings: 0  
C findings: 0

No plotted-content violations were found in the Phase 4b v4 package.

## Referenced figure validation

| Figure | Status | Notes |
|---|---|---|
| `partial_split_fraction_by_file.png` | PASS | ALEPH Open Data label present. Axis labels are readable. Tick labels are rotated and legible. Legend does not overlap the plotted points or error bars. Target line and fixed-seed split points are visually clear. No raw underscored code labels are visible. |
| `partial_hadronic_yields_by_scan_group.png` | PASS | ALEPH Open Data label present. Axis labels and scan-group labels are readable. Legend is in empty space. Log y-axis is appropriate for the selected-yield dynamic range. Data and scaled expectation points are visually distinguishable. No overlap or ratio-panel issue is present. |

## Full PNG inventory

The current `outputs/figures/` inventory contains 41 PNG files. The v4 note references only the two mechanics figures above; the remaining files are legacy or broader package inventory. I inspected the inventory for missing experiment labels, obvious unreadable text, legend-data overlap, raw code labels, ratio-panel gaps, duplicate experiment labels, blank canvases, and severe visual physics red flags.

| Figure | Status |
|---|---|
| `aplanarity.png` | PASS |
| `archive_cutflow.png` | PASS |
| `charged_multiplicity.png` | PASS |
| `energy_coverage.png` | PASS |
| `hadronic_lineshape_readiness.png` | PASS |
| `missing_momentum.png` | PASS |
| `missing_transverse_momentum.png` | PASS |
| `nminus1_charged_multiplicity.png` | PASS |
| `nminus1_missing_momentum.png` | PASS |
| `nminus1_missing_transverse_momentum.png` | PASS |
| `nminus1_visible_momentum.png` | PASS |
| `partial_all_scan_corrected_thrust_pulls.png` | PASS |
| `partial_all_scan_corrected_thrust_vs_expected.png` | PASS |
| `partial_all_scan_detector_thrust_data_mc_ratio.png` | PASS |
| `partial_corrected_thrust_pulls.png` | PASS |
| `partial_corrected_thrust_vs_expected.png` | PASS |
| `partial_covariance_correlation.png` | PASS |
| `partial_detector_thrust_data_mc_ratio.png` | PASS |
| `partial_hadronic_yields_by_scan_group.png` | PASS |
| `partial_lineshape_readiness.png` | PASS |
| `partial_partition_chi2_summary.png` | PASS |
| `partial_split_fraction_by_file.png` | PASS |
| `partial_whitened_residuals_all_scan.png` | PASS |
| `partial_whitened_residuals_peak.png` | PASS |
| `particle_multiplicity.png` | PASS |
| `selected_charged_multiplicity.png` | PASS |
| `selected_missing_momentum.png` | PASS |
| `selected_sphericity.png` | PASS |
| `selected_thrust.png` | PASS |
| `selected_visible_momentum.png` | PASS |
| `selection_approach_comparison.png` | PASS |
| `sphericity.png` | PASS |
| `thrust.png` | PASS |
| `thrust_closure_pulls.png` | PASS |
| `thrust_correction_factors.png` | PASS |
| `thrust_covariance_correlation.png` | PASS |
| `thrust_expected_distribution.png` | PASS |
| `thrust_response_matrix.png` | PASS |
| `thrust_stress_tests.png` | PASS |
| `thrust_systematic_impacts.png` | PASS |
| `visible_momentum.png` | PASS |

## Code-lint summary

The dedicated plot linter reported no violations. Additional grep checks found the expected required plotting patterns in the active plotting scripts:

- `mh.style.use("CMS")` present in plotting scripts.
- Figures saved as PDF and PNG with `bbox_inches="tight"`, `dpi=200`, and `transparent=True`.
- `plt.close(fig)` used after saving.
- `mh.label.exp_label(...)` used for data/MC figures.
- Ratio plots use `sharex=True` and `fig.subplots_adjust(hspace=0)`.
- 2D colorbar calls in the inspected Phase 4 plotting scripts use `cax=` rather than `ax=`.
- No linter-reported `set_title`, numeric `fontsize`, forbidden `tight_layout`, or forbidden colorbar pattern.

## Verdict

PASS for plotted content only. This PASS does not approve the physics interpretation, the Phase 4b human gate, full unblinding, or Phase 4c.
