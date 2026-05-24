# Phase 4a v4 Plot Validation

Artifact validated:
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v4.md`
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v4.pdf`
- referenced PDFs/PNGs in `phase4_inference/4a_expected/outputs/figures/`
- plotting scripts under `phase4_inference/src`, `phase3_selection/src`, and `phase2_exploration/src`

Validation scope: plotted content only. This validation does not approve final physics results.

## Verdict

**FAIL.** One Category A visual plot issue remains.

## Process Notes

- Repository instructions request `model: "opus"` for subagents. This spawn interface exposes no model override, so I could not set or verify `model: "opus"` for this validation run.
- `pixi run lint-plots` completed successfully:
  - `No plotting violations found in 38 file(s).`
- Markdown figure reference audit found 35 figure references and 30 unique referenced figure files.
- All referenced PDF files and matching PNG quick-look files exist.
- No duplicate figure labels were found.
- Five figure files are intentionally referenced twice, once in the body and once in Appendix C: `selected_charged_multiplicity`, `selected_missing_momentum`, `selected_sphericity`, `selected_thrust`, and `selected_visible_momentum`.
- Direct PDF rasterization of `ANALYSIS_NOTE_4a_v4.pdf` was not available in this environment: `pdfinfo`/`pdftoppm` were absent and ImageMagick PDF conversion is blocked by policy. Visual inspection therefore used the rendered PNG outputs corresponding to the referenced PDFs, plus markdown/PDF existence checks.

## Category A Findings

1. **Figure:** `figures/thrust_response_matrix.pdf` / `thrust_response_matrix.png`
   - **Check failed:** Readability of required experiment label.
   - **Category:** A, visual red flag.
   - **Evidence:** The `ALEPH Open Simulation` label is rendered in black over the darkest purple region of the response-matrix colormap. At the rendered PNG size the label has poor contrast, and at AN scale it will not be reliably legible.
   - **Likely source:** `phase4_inference/src/plot_p4a_expected.py:99` calls the common label helper with its default inside-axes location; the helper default is `loc=2` at `phase4_inference/src/plot_p4a_expected.py:74`.
   - **Suggested fix:** Move the experiment label outside the colormap or to a light/empty region, for example by calling the helper with an outside/top label location if supported, or otherwise reserve white margin for the mplhep label. Regenerate both PDF and PNG and re-run visual validation.

## Category B Findings

None.

## Category C Findings

None.

## Referenced Figure Inventory

| Figure | References | Visual status |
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
| `thrust_response_matrix` | 1 | FAIL, Category A |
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

## Additional Checks

- Ratio panels: no duplicated experiment labels or visible main/ratio panel gaps were observed in the referenced ratio plots.
- Experiment labels: present on referenced figures; the only failure is the contrast/readability of `thrust_response_matrix`.
- Derived-quantity error bars: no rendered figure showed the obvious sqrt-content error-bar trap. Script checks found explicit `yerr=` on the directly inspected Phase 2 errorbar histplots, and `pixi run lint-plots` reported no derived-quantity violations.
- Physics red flags in plotted content: the large data/MC disagreements visible in several diagnostic distributions are explicitly labeled as poor/diagnostic/quarantined in the AN captions and prose. I did not treat those as plot-validation failures, and this report does not approve the underlying physics interpretation.
