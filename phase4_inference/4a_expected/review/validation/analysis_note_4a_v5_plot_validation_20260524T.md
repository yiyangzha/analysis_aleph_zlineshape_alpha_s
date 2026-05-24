# Phase 4a v5 Plot Validation

Artifacts validated:
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v5.md`
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v5.pdf`
- referenced PDFs/PNGs in `phase4_inference/4a_expected/outputs/figures/`
- new scripts `phase4_inference/src/p4a_scope_reopen_status.py` and `phase4_inference/src/check_p4a_scope_reopen_status.py`
- Phase 4a plotting scripts in `phase4_inference/src/`
- `pixi.toml`

Validation scope: plotted content and plotting-rule compliance only. This validation does not approve final physics results.

## Verdict

**PASS.** No Category A or Category B plot findings were found for the v5 package.

Counts:

| Category | Count |
|---|---:|
| A | 0 |
| B | 0 |
| C | 0 |

## Process Notes

- Repository instructions request `model: "opus"` for subagents. The available spawn interface exposed no opus model override, so I could not set or verify `model: "opus"` for this validation run.
- The repository instruction asks subagents to use the Read tool. This interface did not expose a Read tool, so I used safe full-file reads through `pixi run python` and direct image viewing of the rendered PNGs.
- `ANALYSIS_NOTE_4a_v5.md` references exactly the same 30 unique figure files as `ANALYSIS_NOTE_4a_v4.md`; v5 did not add new figure references. I still inspected the current rendered PNG files corresponding to every referenced v5 figure.
- Five figure files are intentionally referenced twice, once in the body and once in Appendix C: `selected_charged_multiplicity`, `selected_missing_momentum`, `selected_sphericity`, `selected_thrust`, and `selected_visible_momentum`.
- The output figure directory contains 35 PDF files and 35 PNG files. The five unreferenced PNG/PDF pairs are not referenced by v5: `thrust_covariance_source_trace`, `thrust_detector_cascade_diagnostic`, `thrust_method_comparison`, `thrust_reduced_covariance_basis`, and `thrust_response_semantics`.
- `pdfinfo` was not available in the pixi environment. PDF existence and nonzero size were confirmed, and visual validation used the required rendered PNG files.

## Checks Run

- `pixi run lint-plots`
  - Result: PASS, `No plotting violations found in 48 file(s).`
- `pixi run python -m py_compile phase4_inference/src/p4a_scope_reopen_status.py phase4_inference/src/check_p4a_scope_reopen_status.py phase4_inference/src/plot_p4a_expected.py phase4_inference/src/plot_p4a_hadronic_applicability.py phase4_inference/src/plot_p4a_hadronic_period_mapping.py`
  - Result: PASS.
- `pixi run git diff --check`
  - Result: PASS.
- Markdown figure-reference audit with `pixi run python`
  - Total markdown image references: 35.
  - Unique referenced figure PDFs: 30.
  - Missing referenced PDFs: 0.
  - Missing matching PNGs for referenced PDFs: 0.
  - Figure labels present: 35 of 35.
  - Duplicate figure labels: 0.
- New-script audit with `pixi run python`
  - `p4a_scope_reopen_status.py`: no `matplotlib`, `mplhep`, `plt`, `savefig`, `subplots`, or `figures/` figure-creation patterns found.
  - `check_p4a_scope_reopen_status.py`: no `matplotlib`, `mplhep`, `plt`, `savefig`, `subplots`, or `figures/` figure-creation patterns found.
- Visual inspection
  - Generated temporary contact sheets under `/tmp/p4a_v5_plot_sheets/` for scanning.
  - Directly inspected every current PNG corresponding to a v5-referenced figure.
  - Re-checked prior v4 problem class figures, including `thrust_response_matrix` and `thrust_covariance_correlation`.

## Code Linter Findings

No violations found.

Specific checks:
- Phase 4a plotting scripts use `mh.style.use("CMS")`.
- Referenced Phase 4a-generated figures use `figsize=(10, 10)` or the ratio-plot equivalent with `figsize=(10, 10)`, `sharex=True`, and `fig.subplots_adjust(hspace=0)`.
- No `ax.set_title()` calls were found in the inspected Phase 4a plotting scripts.
- No raw `plt.colorbar()` or `fig.colorbar(..., ax=...)` violations were found; 2D plots use a dedicated `cax`.
- Save calls write both PDF and PNG with `bbox_inches="tight"`, `dpi=200`, and `transparent=True`; figures are closed with `plt.close(fig)`.
- No `data=False` plus `llabel=` pattern was found.
- No derived-quantity `histtype="errorbar"` sqrt-content trap was found in the inspected Phase 4a plotting scripts.

## Visual Figure Inventory

All listed figures are unchanged in the v5 reference set relative to v4. The statuses below reflect the current rendered PNGs inspected for this v5 review.

| Figure | References in v5 | Current visual status |
|---|---:|---|
| `energy_coverage` | 1 | PASS |
| `charged_multiplicity` | 1 | PASS |
| `particle_multiplicity` | 1 | PASS |
| `archive_cutflow` | 1 | PASS |
| `selection_approach_comparison` | 1 | PASS |
| `nminus1_charged_multiplicity` | 1 | PASS |
| `nminus1_missing_momentum` | 1 | PASS |
| `nminus1_missing_transverse_momentum` | 1 | PASS |
| `nminus1_visible_momentum` | 1 | PASS |
| `selected_charged_multiplicity` | 2 | PASS |
| `selected_missing_momentum` | 2 | PASS |
| `selected_sphericity` | 2 | PASS |
| `selected_thrust` | 2 | PASS |
| `selected_visible_momentum` | 2 | PASS |
| `thrust_response_matrix` | 1 | PASS; prior v4 label-contrast issue remains resolved |
| `thrust_correction_factors` | 1 | PASS |
| `thrust_systematic_impacts` | 1 | PASS |
| `thrust_closure_pulls` | 1 | PASS |
| `thrust_covariance_correlation` | 1 | PASS |
| `thrust_stress_tests` | 1 | PASS |
| `thrust_expected_distribution` | 1 | PASS |
| `hadronic_lineshape_readiness` | 1 | PASS |
| `hadronic_applicability_cross_sections` | 1 | PASS |
| `hadronic_period_mapping_archive_fraction` | 1 | PASS |
| `aplanarity` | 1 | PASS |
| `missing_momentum` | 1 | PASS |
| `missing_transverse_momentum` | 1 | PASS |
| `sphericity` | 1 | PASS |
| `thrust` | 1 | PASS |
| `visible_momentum` | 1 | PASS |

## Additional Notes

- Ratio plots show no duplicated experiment label on the ratio panel and no visible main/ratio panel gap.
- Experiment labels are present on all referenced figures and use the required open-data/open-simulation wording.
- The large data/MC disagreements visible in several diagnostic plots are explicitly described as diagnostic or blocker evidence in the AN. I did not treat those physics-content disagreements as plot-format failures.
