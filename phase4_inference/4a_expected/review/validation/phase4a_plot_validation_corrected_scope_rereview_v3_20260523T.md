# Phase 4a Plot Validation - Corrected-Scope Re-review v3

Reviewer: fresh plot-validator re-reviewer  
Date: 2026-05-23  
Verdict: ITERATE

## Scope and Process

Role definition used: `/sandbox/work/jfc/src/agents/plot_validator.md`.
The analysis instructions require spawned analysis subagents to use
`model: "opus"`, but this tool environment exposes no `opus` model selector.
This re-review used the inherited available model and records that limitation
in the session log.

Inputs inspected:

- Plotting standards: `/sandbox/work/jfc/src/methodology/appendix-plotting.md`
- Plotting scripts:
  - `phase2_exploration/src/plot_exploration.py`
  - `phase3_selection/src/plot_hadronic_diagnostics.py`
  - `phase4_inference/src/plot_p4a_expected.py`
- Regenerated PNG/PDF figures in `phase4_inference/4a_expected/outputs/figures/`
- AN PDF/log/source set: `ANALYSIS_NOTE_4a_v3.{pdf,tex,log,md}`
- Prior plot validation:
  `phase4_inference/4a_expected/review/validation/phase4a_plot_validation_corrected_scope_20260523T.md`
- Fixer log:
  `phase4_inference/logs/fixer_phase4a_corrected_scope_20260523T.md`

I visually inspected regenerated PNGs through the original PNG files and local
v3 contact sheets under
`phase4_inference/4a_expected/review/validation/contact_sheets_v3/`.

## Code Linter Result

Mandatory command run from the analysis root:

```text
pixi run lint-plots
```

Result:

```text
Pixi task (lint-plots): python conventions/lint_plots.py .
No plotting violations found in 19 file(s).
```

Code-linter status: PASS.

Additional targeted grep over the named plotting scripts found only compliant
`figsize=(10, 10)` occurrences among the searched mechanical patterns
(`set_title`, numeric `fontsize`, forbidden colorbar calls, `data=False` with
`llabel`, `tight_layout`, `constrained_layout`).

## Counts

| Category | Count |
|---|---:|
| A | 1 |
| B | 1 |
| C | 1 |

## Findings

### A1. `thrust_systematic_impacts.png` Legend Collides With Experiment Label

Category: A, visual readability violation.

The long legend entry `Truth-tree semantics (zero shift; unresolved)` collides
with the rendered `ALEPH Open Simulation` experiment label. In the regenerated
PNG, the red legend marker and text run through the `Open Simulation` label
area, and the legend occupies the same top-left/top-center visual region as the
experiment label. This is a text-text collision in an AN figure and remains a
plot-validator red-flag style failure.

Code evidence: `phase4_inference/src/plot_p4a_expected.py:191-203` lengthens
the truth-tree label and places the legend at `loc="upper right"` after
plotting four sources. `mpl_magic` increases vertical headroom but does not
solve this horizontal collision.

Suggested fix: shorten the visible legend label, for example
`Truth-tree semantics`, and put `(zero shift; unresolved semantic blocker)` in
the caption/AN text; or move the legend to a genuinely empty lower/right region
or outside the axes with verified rendered clearance.

### B1. AN v3 TeX Log Contains Severe Overfull Table Entries

Category: B, PDF/table readability warning.

The TeX log reports overfull hboxes in table rows that contain long
underscore-delimited identifiers. The largest is 203.98163 pt too wide:

```text
Overfull \hbox (203.98163pt too wide) in paragraph at lines 911--911
Overfull \hbox (119.26463pt too wide) in paragraph at lines 914--915
Overfull \hbox (47.1127pt too wide) in paragraph at lines 1253--1259
```

Source evidence in `ANALYSIS_NOTE_4a_v3.tex`:

- line 911:
  `candidate_systematic_blocks_final_alpha_s_without_documentation`
- lines 914-915:
  `validation_only_not_added_to_total_covariance`
- lines 1253-1259:
  repeated `correction_factor_uncertainty`

These are not figure failures, but the overfull table text is a compiled-PDF
readability issue. Replace the long code-style status strings with
publication-quality, line-breakable table text and keep the exact machine keys
in prose or an appendix if needed.

### C1. `selected_missing_momentum.png` Uses a Much Wider X Range Than the Populated Region

Category: C, visual clarity suggestion.

The selected missing-momentum figure still extends to about 90 GeV while the
visually populated region and ratio-panel information are concentrated below
about 20 GeV. This is not blocking because the axis range may reflect the common
diagnostic histogram range, but the figure would be easier to read if the wide
range were explicitly motivated or tightened for the selected diagnostic view.

## Prior 15 Category A Verification

The previous corrected-scope plot validation reported 15 Category A plot
findings. Re-review status:

| Prior issue | v3 status |
|---|---|
| `aplanarity` poor data/MC comparison presented without quarantine | Resolved for plot-validation scope: AN v3 explicitly quarantines it as modelling-warning/blocker evidence rather than validation, and the layout is readable. |
| `charged_multiplicity` poor data/MC comparison presented without quarantine | Resolved for plot-validation scope: AN v3 explicitly quarantines it as blocker evidence rather than validation, and the layout is readable. |
| `particle_multiplicity` ratio panel dominated by low-multiplicity outliers | Resolved: ratio display is readable for the central region, and AN v3 documents the display mask and quarantine. |
| `archive_cutflow` visible `passesAll` tick label | Resolved: the rendered tick label now reads `Stored archive flag + finite diagnostics`. |
| `nminus1_charged_multiplicity` ratio-label crowding | Resolved: `Data/MC` label placement is readable and no longer collides with the main-panel boundary. |
| `nminus1_visible_momentum` loose-threshold line colliding with top label | Resolved: the dashed threshold line is shortened and no longer reaches the experiment-label area. |
| `selected_charged_multiplicity` ratio-label crowding | Resolved: `Data/MC` label placement is readable and no longer collides with the main-panel boundary. |
| `thrust_closure_pulls` top-label collision | Resolved: `Phase 4a` is separated from `ALEPH Open Simulation`. |
| `thrust_correction_factors` top-label collision | Resolved. |
| `thrust_covariance_correlation` top-label collision | Resolved. |
| `thrust_expected_distribution` top-label collision | Resolved. |
| `thrust_response_matrix` top-label collision | Resolved. |
| `thrust_stress_tests` top-label collision | Resolved. |
| `thrust_stress_tests` legend overlap with dashed threshold line | Resolved: legend no longer overlaps the y = 5 dashed line. |
| `thrust_systematic_impacts` top-label collision | Prior collision is resolved, but a new legend-to-experiment-label collision remains as A1. |

The prior Category B concern on the zero truth-tree semantic curve is resolved
for plot-validation scope: the figure, caption, and AN text identify it as
`zero shift; unresolved` and as a semantic blocker rather than as evidence of a
fully validated truth definition.

## Required Special Checks

- `aplanarity`, `charged_multiplicity`, and `particle_multiplicity` are
  quarantined in AN v3 as diagnostics/blockers rather than validation:
  PASS. Visual layouts are readable.
- Phase 3 label fixes:
  - `archive_cutflow`: PASS.
  - `nminus1_charged_multiplicity`: PASS.
  - `nminus1_visible_momentum`: PASS.
  - `selected_charged_multiplicity`: PASS.
- `thrust_stress_tests` legend overlap: PASS, prior overlap resolved.
- TeX overfull hboxes: B1, severe overfull table entries remain.

## Per-PNG Visual Enumeration

Each PNG basename in `phase4_inference/4a_expected/outputs/figures/` is listed
exactly once.

| PNG basename | Status |
|---|---|
| `aplanarity.png` | PASS. Quarantined as diagnostic/blocker evidence in AN v3; visual layout readable. |
| `archive_cutflow.png` | PASS. Prior `passesAll` tick-label issue resolved. |
| `charged_multiplicity.png` | PASS. Quarantined as blocker evidence in AN v3; visual layout readable. |
| `energy_coverage.png` | PASS. |
| `hadronic_lineshape_readiness.png` | PASS. |
| `missing_momentum.png` | PASS. |
| `missing_transverse_momentum.png` | PASS. |
| `nminus1_charged_multiplicity.png` | PASS. Prior ratio-label crowding resolved. |
| `nminus1_missing_momentum.png` | PASS. |
| `nminus1_missing_transverse_momentum.png` | PASS. |
| `nminus1_visible_momentum.png` | PASS. Prior threshold/label collision resolved. |
| `particle_multiplicity.png` | PASS. Prior ratio-panel readability issue resolved and quarantined in AN v3. |
| `selected_charged_multiplicity.png` | PASS. Prior ratio-label crowding resolved. |
| `selected_missing_momentum.png` | Category C: wide x-axis range leaves most visible content below about 20 GeV while the axis extends to about 90 GeV. |
| `selected_sphericity.png` | PASS. |
| `selected_thrust.png` | PASS. |
| `selected_visible_momentum.png` | PASS. |
| `selection_approach_comparison.png` | PASS. |
| `sphericity.png` | PASS. |
| `thrust.png` | PASS. |
| `thrust_closure_pulls.png` | PASS. Prior top-label collision resolved. |
| `thrust_correction_factors.png` | PASS. Prior top-label collision resolved. |
| `thrust_covariance_correlation.png` | PASS. Prior top-label collision resolved. |
| `thrust_expected_distribution.png` | PASS. Prior top-label collision resolved. |
| `thrust_response_matrix.png` | PASS. Prior top-label collision resolved. |
| `thrust_stress_tests.png` | PASS. Prior top-label collision and dashed-threshold legend overlap resolved. |
| `thrust_systematic_impacts.png` | Category A: long legend entry collides with the `ALEPH Open Simulation` experiment label. |
| `visible_momentum.png` | PASS. |

## Gate Conclusion

The deterministic plot linter passes, and 14 of the 15 prior Category A plot
findings are fully resolved. The gate remains ITERATE because
`thrust_systematic_impacts.png` still has a Category A rendered text collision.
