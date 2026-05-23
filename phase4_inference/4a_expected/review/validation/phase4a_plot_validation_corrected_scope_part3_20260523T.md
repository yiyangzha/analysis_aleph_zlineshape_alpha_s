# Phase 4a Plot Validation - Corrected Scope Part 3

Reviewer: plot validator subset reviewer  
Date: 2026-05-23  
Scope: visual validation only for the seven assigned PNG figures. This is a bounded subset pass, not the final consolidated plot-validation report.  
Model limitation: the analysis instructions require `model: "opus"` for subagents, but this tool environment exposes no opus model option. This review used the available inherited model.

## Inputs Read

- Plot Validator role definition: `/sandbox/work/jfc/src/agents/plot_validator.md`
- Plotting appendix: `/sandbox/work/jfc/src/methodology/appendix-plotting.md`
- Primary visual inspection aid: `phase4_inference/4a_expected/review/validation/contact_sheets/part3_contact_sheet.png`

The contact sheet was sufficient for all seven assigned figures. No assigned figure is marked as a process limitation for insufficient contact-sheet resolution.

## Figure Findings

### selected_sphericity.png

PASS.

- Text and tick labels are readable on the contact sheet.
- ALEPH/Open Data label is present and not colliding with the right-side run label.
- Legend does not overlap plotted data or error bars.
- Ratio panel label and reference line are readable; no experiment label appears on the ratio panel.
- No visual physics red flag beyond the expected high-sphericity ratio excursion shown with large uncertainties.

### selected_thrust.png

PASS.

- Text and tick labels are readable.
- ALEPH/Open Data label is present without label collision.
- Legend is in empty plot area and does not overlap the data.
- Ratio panel has no visible gap from the main panel and no duplicate experiment label.
- Error bars are visually plausible for sparse tail bins.

### selected_visible_momentum.png

PASS.

- Text and axis labels are readable.
- ALEPH/Open Data label is present and not colliding.
- Legend does not overlap the distribution.
- Ratio panel is readable and does not carry a duplicate experiment label.
- The large reported chi2/ndf is a physics/content feature, not a visual plotting violation in this subset review.

### selection_approach_comparison.png

PASS.

- Text and tick labels are readable.
- ALEPH/Open Data label is present and not colliding.
- Legend is readable and does not overlap the three plotted points.
- Axis labels are publication-quality and contain no visible code variable names.
- The plot has substantial empty space, but the three-point diagnostic is still readable and not misleading in this visual subset scope.

### sphericity.png

PASS.

- Text and tick labels are readable.
- ALEPH/Open Data label is present and not colliding.
- Legend is in empty area and does not overlap the distribution.
- Ratio panel has no visible gap and no duplicate experiment label.
- The `chi2/ndf = 5.84; poor` annotation is readable and does not collide with the legend.

### thrust.png

PASS.

- Text and tick labels are readable.
- ALEPH/Open Data label is present and not colliding.
- Legend placement is clear and does not cover data points or error bars.
- Ratio panel is readable, attached to the main panel, and has no duplicate experiment label.
- The `chi2/ndf = 7.80; poor` annotation is readable and does not collide with the legend.

### thrust_closure_pulls.png

VIOLATION.

1. Figure: `thrust_closure_pulls.png`
2. Failed check: overlap / text-text collision. The top label line visibly collides: `ALEPH Open Simulation` runs into the `Phase 4a, sqrt(s) ~ 91.2 GeV` annotation on the contact sheet.
3. Category: RED FLAG, Category A. Plot-validator role marks experiment-label/text collisions as Category A visual failures.
4. Suggested fix: separate the experiment label from the phase/energy annotation. For example, shorten the right-side text, move it below the top label with `mh.label.add_text`, or adjust the label placement so `ALEPH Open Simulation` and the phase/energy label have clear horizontal separation. Re-render and re-check the PNG.

Other checks for this figure: axes and pulls are readable, error bars are visually plausible, and the legend does not overlap the plotted pull points. The blocking issue is the top-label collision.

## Category Counts

- Category A: 1
- Category B: 0
- Category C: 0
- Process limitations due to insufficient contact sheet: 0

## Overall Subset Verdict

ITERATE.

This subset cannot pass until the Category A label collision in `thrust_closure_pulls.png` is fixed and the corrected rendered PNG is visually rechecked.
