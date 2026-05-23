# Phase 4a Plot Validation - Corrected Scope Consolidated Report

Reviewer: final plot-validation consolidator  
Date: 2026-05-23  
Verdict: ITERATE

## Scope and Process

This report consolidates the corrected-scope Phase 4a plot-validation gate for `phase4_inference/4a_expected/outputs/figures/`. The analysis instructions require subagents to use `model: "opus"`, but this tool environment exposes no `opus` model option; this consolidation used the available inherited model as directed and records that limitation in the session log.

Visual inspection was completed through four bounded subset reports, which together enumerated all 28 PNG basenames:

- `phase4_inference/4a_expected/review/validation/phase4a_plot_validation_corrected_scope_part1_20260523T.md`
- `phase4_inference/4a_expected/review/validation/phase4a_plot_validation_corrected_scope_part2_20260523T.md`
- `phase4_inference/4a_expected/review/validation/phase4a_plot_validation_corrected_scope_part3_20260523T.md`
- `phase4_inference/4a_expected/review/validation/phase4a_plot_validation_corrected_scope_part4_20260523T.md`

The subset validators used the contact sheets under `phase4_inference/4a_expected/review/validation/contact_sheets/` as primary visual evidence and consulted original PNGs where needed. No subset reported an insufficient-contact-sheet process limitation.

## Code Linter Result

Command run from the analysis root:

```text
pixi run lint-plots
```

Result:

```text
Pixi task (lint-plots): python conventions/lint_plots.py .
No plotting violations found in 19 file(s).
```

Code-linter status: PASS.

## Aggregate Counts

The subset report counts were verified:

| Source | Category A | Category B | Category C |
|---|---:|---:|---:|
| Part 1 | 3 | 0 | 0 |
| Part 2 | 4 | 0 | 1 |
| Part 3 | 1 | 0 | 0 |
| Part 4 | 7 | 1 | 0 |
| Total | 15 | 1 | 1 |

## Visual Validation Summary

Rows marked `RED FLAG` are plot-validator red flags. Red flags are automatic Category A findings and cannot be downgraded by the plot validator.

| PNG basename | Status |
|---|---|
| `aplanarity.png` | Category A violation: rendered `chi2/ndf = 14.93; poor` and sustained data/MC shape disagreement in the ratio tail. |
| `archive_cutflow.png` | Category A violation: visible code-style identifier `passesAll` in the x-axis tick label. |
| `charged_multiplicity.png` | Category A violation: rendered `chi2/ndf = 36.09; poor` and visible data/MC disagreement in low- and high-multiplicity regions. |
| `energy_coverage.png` | PASS. |
| `hadronic_lineshape_readiness.png` | PASS. |
| `missing_momentum.png` | PASS. |
| `missing_transverse_momentum.png` | PASS. |
| `nminus1_charged_multiplicity.png` | Category A violation: ratio-panel `Data / MC` y-axis label crowds/collides with the main-panel boundary and main-panel tick-label region. |
| `nminus1_missing_momentum.png` | PASS. |
| `nminus1_missing_transverse_momentum.png` | PASS. |
| `nminus1_visible_momentum.png` | Category A violation: loose-threshold line collides with or runs through the `Open Data` experiment-label area. |
| `particle_multiplicity.png` | Category A violation: ratio-panel scale is dominated by low-multiplicity outliers, compressing the central region near unity and preventing meaningful visual evaluation. |
| `selected_charged_multiplicity.png` | Category A violation: ratio-panel `Data / MC` y-axis label crowds/collides with the main-panel boundary and main-panel tick-label region. |
| `selected_missing_momentum.png` | PASS with Category C warning: x-axis extends to about 90 GeV while visible populated bins are mostly below about 20 GeV; clarify intent or tighten if not physically motivated. |
| `selected_sphericity.png` | PASS. |
| `selected_thrust.png` | PASS. |
| `selected_visible_momentum.png` | PASS. |
| `selection_approach_comparison.png` | PASS. |
| `sphericity.png` | PASS. |
| `thrust.png` | PASS. |
| `thrust_closure_pulls.png` | RED FLAG, Category A: top-label text collision where `ALEPH Open Simulation` runs into the phase/energy annotation. |
| `thrust_correction_factors.png` | RED FLAG, Category A: experiment-label/text collision between `ALEPH Open Simulation` and the phase/energy label. |
| `thrust_covariance_correlation.png` | RED FLAG, Category A: experiment-label/text collision producing `Open SimulationPhase 4a...` at the top margin. |
| `thrust_expected_distribution.png` | RED FLAG, Category A: experiment-label/text collision producing `Open SimulationPhase 4a...` at the top margin. |
| `thrust_response_matrix.png` | RED FLAG, Category A: experiment-label/text collision producing `Open SimulationPhase 4a...` at the top margin. |
| `thrust_stress_tests.png` | RED FLAG, Category A: experiment-label/text collision between `ALEPH Open Simulation` and the phase/energy label; Category A violation: legend entry for `Maximum absolute pull` overlaps the dashed threshold line near y = 5. |
| `thrust_systematic_impacts.png` | RED FLAG, Category A: experiment-label/text collision between `ALEPH Open Simulation` and the phase/energy label; Category B warning: `Truth-tree semantics` systematic is exactly flat at zero and requires documentation or correction. |
| `visible_momentum.png` | PASS. |

## Gate Conclusion

The deterministic linter passes, but the visual validation gate does not. The consolidated corrected-scope Phase 4a plot-validation verdict is ITERATE because the subset reports contain 15 Category A findings, including automatic plot-validator red flags from text collisions in the rendered figures, plus one Category B and one Category C finding.
