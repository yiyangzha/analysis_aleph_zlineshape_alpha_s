# Plot Validator Log: Corrected Scope 20260523T

## Incremental Log

- Started Phase 3 corrected-scope plot validation for `phase3_selection/outputs/SELECTION_CORRECTED_SCOPE.md`.
- Recorded compatibility limitation: process requires `model: "opus"`, but this environment exposes no model override; validation used inherited model.
- Recorded read-tool fallback: no dedicated full-file Read tool is exposed. Used complete-file reads via `perl -0pe ''` for requested markdown/source/methodology inputs; did not use `cat`, `sed`, `head`, or `tail` chunk reads.
- `rg` is unavailable in this environment; used `find` and `grep` for file discovery and mechanical searches.
- Read governing template `agents/plot_validator.md` and plotting standards `methodology/appendix-plotting.md`.
- Read requested Phase 3 artifact and scripts:
  - `phase3_selection/outputs/SELECTION_CORRECTED_SCOPE.md`
  - `phase3_selection/src/plot_hadronic_diagnostics.py`
  - `phase3_selection/src/corrected_scope_processing.py`
  - `phase3_selection/src/write_selection_corrected_scope.py`
- Found `plot_hadronic_diagnostics.py` is the only Phase 3 source importing `matplotlib`/`mplhep` or writing figure files.
- Ran `pixi run lint-plots`; it reported no plotting violations.
- Performed manual grep checks for required plotting standards: CMS style, `figsize=(10, 10)`, no titles, axis labels, PDF+PNG saving, tight bbox, close calls, experiment labels, ratio `sharex=True`, ratio `hspace=0`, no forbidden colorbar calls, no numeric font sizes, no `.view()[:]` derived-errorbar trap, no `data=False` with `llabel`.
- Checked corrected-scope artifact for figure references; no `figures/`, markdown image, `.png`, or `.pdf` references were present.
- Enumerated rendered figures: 11 PNGs and matching 11 PDFs under `phase3_selection/outputs/figures/`.
- Visually inspected every PNG using the image viewer:
  - `archive_cutflow.png`
  - `selection_approach_comparison.png`
  - `selected_charged_multiplicity.png`
  - `selected_visible_momentum.png`
  - `selected_missing_momentum.png`
  - `selected_thrust.png`
  - `selected_sphericity.png`
  - `nminus1_charged_multiplicity.png`
  - `nminus1_visible_momentum.png`
  - `nminus1_missing_momentum.png`
  - `nminus1_missing_transverse_momentum.png`
- Found a recurring Category A visual layout violation in all nine ratio plots: the main-panel lower-bound y tick label at the shared boundary crowds/overlaps the lower-panel `Data / MC` y-axis label area.
- No missing labels, duplicate experiment labels, `Axis 0` artifacts, raw code identifiers, or obvious legend-data overlap observed.
- Wrote validation report to `phase3_selection/review/validation/phase3_plot_validation_corrected_scope_20260523T.md`.
- Verdict: ITERATE.

