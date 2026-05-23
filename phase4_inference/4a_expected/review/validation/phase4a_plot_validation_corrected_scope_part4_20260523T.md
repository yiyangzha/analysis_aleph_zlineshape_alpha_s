# Phase 4a Plot Validation: Corrected Scope Part 4

Reviewer: delegated plot-validator subset reviewer  
Scope: contact-sheet-based visual inspection of the seven assigned PNGs in `phase4_inference/4a_expected/outputs/figures/`  
Primary visual aid: `phase4_inference/4a_expected/review/validation/contact_sheets/part4_contact_sheet.png`  
Criteria: `/sandbox/work/jfc/src/agents/plot_validator.md` and `/sandbox/work/jfc/src/methodology/appendix-plotting.md`

## Subset Verdict

ITERATE.

The contact sheet was sufficient for every assigned figure: all seven assigned basenames were present, and the rendered labels, legends, axes, and plotted content were readable enough for this bounded visual pass. No Category A process-limitation findings are assigned for contact-sheet insufficiency.

The six thrust Phase 4a Open Simulation figures have a repeated Category A text collision: the left experiment label `ALEPH Open Simulation` runs into the right-side phase/energy label. This is visible on the contact sheet as `Open SimulationPhase 4a, sqrt(s) ...` across the top margin. The plot-validator role treats experiment-label collisions and text-text collisions as Category A.

Counts in this subset:

| Category | Count |
|---|---:|
| A | 7 |
| B | 1 |
| C | 0 |

## Figure Findings

### `thrust_correction_factors.png` — VIOLATIONS

- Category A: experiment-label/text collision. `ALEPH Open Simulation` overlaps/runs into `Phase 4a, sqrt(s) approx 91.2 GeV` at the top of the figure.
  Suggested fix: shorten or relocate the right label, or move the experiment label placement so the open-simulation label and phase/energy text are separated.

### `thrust_covariance_correlation.png` — VIOLATIONS

- Category A: experiment-label/text collision. The top label components collide, producing `Open SimulationPhase 4a...`.
  Suggested fix: shorten or relocate the right label, or move the experiment label placement so the open-simulation label and phase/energy text are separated.

### `thrust_expected_distribution.png` — VIOLATIONS

- Category A: experiment-label/text collision. The top label components collide, producing `Open SimulationPhase 4a...`.
  Suggested fix: shorten or relocate the right label, or move the experiment label placement so the open-simulation label and phase/energy text are separated.

### `thrust_response_matrix.png` — VIOLATIONS

- Category A: experiment-label/text collision. The top label components collide, producing `Open SimulationPhase 4a...`.
  Suggested fix: shorten or relocate the right label, or move the experiment label placement so the open-simulation label and phase/energy text are separated.

### `thrust_stress_tests.png` — VIOLATIONS

- Category A: experiment-label/text collision. The top label components collide, producing `Open SimulationPhase 4a...`.
  Suggested fix: shorten or relocate the right label, or move the experiment label placement so the open-simulation label and phase/energy text are separated.
- Category A: legend/reference-line overlap. The legend entry for `Maximum absolute pull` is drawn directly over the dashed horizontal threshold line near y = 5, so the legend overlaps plotted content.
  Suggested fix: move the legend to a region clear of the threshold line, split the legend, or place the threshold-line label away from the legend.

### `thrust_systematic_impacts.png` — VIOLATIONS

- Category A: experiment-label/text collision. The top label components collide, producing `Open SimulationPhase 4a...`.
  Suggested fix: shorten or relocate the right label, or move the experiment label placement so the open-simulation label and phase/energy text are separated.
- Category B: physics visual red flag. The `Truth-tree semantics` systematic is exactly flat at zero across the displayed bins. This may be genuine, but the visual checklist requires suspicious flat or visually null independent variations to be verified rather than silently accepted.
  Suggested fix: document why this source has zero impact in Phase 4a, or fix the variation if the zero line reflects a dropped or non-applied systematic.

### `visible_momentum.png` — PASS

No visual violations found in this bounded pass. The `ALEPH Open Data` label is readable and separated from the right-side run/MC annotation; the main and ratio panels are legible, and no experiment label appears on the ratio panel.

## Scope Notes

This was a bounded subset pass over exactly the requested figures using the contact sheet as the primary visual inspection aid. I did not perform the full plot-validator code-linter pass, did not inspect unassigned figures, and did not modify code or figure outputs.
