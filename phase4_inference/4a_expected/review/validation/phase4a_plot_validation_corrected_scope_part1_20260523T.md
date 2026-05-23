# Phase 4a Plot Validation - Corrected Scope Part 1

Reviewer: delegated plot validator subset reviewer
Date: 2026-05-23
Scope: visual inspection only for the seven assigned PNGs under `phase4_inference/4a_expected/outputs/figures/`.
Primary visual aid: `phase4_inference/4a_expected/review/validation/contact_sheets/part1_contact_sheet.png`.

## Process Notes

- The analysis instructions require subagents to use `model: "opus"`, but this tool environment exposes no `opus` model option. This review used the available inherited model.
- I read the plot-validator role definition from `/sandbox/work/jfc/src/agents/plot_validator.md` and the plotting appendix from `/sandbox/work/jfc/src/methodology/appendix-plotting.md`.
- Per redirect, the contact sheet was used as the primary visual inspection aid. The contact sheet was sufficient for all seven assigned figures; no Category A process limitation is assigned for contact-sheet insufficiency.
- This is a bounded subset pass, not the final consolidated Phase 4a review.
- I did not modify analysis code or figures.

## Summary

Category A count: 3
Category B count: 0
Category C count: 0

Overall subset verdict: ITERATE

No ALEPH/Open Data label collision was visible in the assigned contact-sheet panels.

## Figure Findings

### aplanarity.png - VIOLATION

- Category A physics red flag: the rendered figure explicitly reports `chi2/ndf = 14.93; poor`, and the ratio panel shows a sustained data/MC shape disagreement above unity over much of the populated aplanarity tail.
- Failed check: physics red flags / data-MC agreement on validation observable.
- Suggested fix: route this to the Phase 4a physics review/fix loop. Either resolve the modeling discrepancy or document why this observable is not used as an independent validation for the lineshape extraction.

Visual checks otherwise pass: text is readable, axis labels are publication quality, the ratio panel has no visible gap, and no ALEPH/Open label collision is visible.

### archive_cutflow.png - VIOLATION

- Category A label-quality violation: the x-axis tick label `stored passesAll + finite diagnostics` contains a raw camelCase code-style identifier (`passesAll`) visible in the rendered plot.
- Failed check: visible text must use publication-quality names, not code variable names.
- Suggested fix: replace the tick label with publication-quality wording, for example `stored pass + finite diagnostics` or `stored selection + finite diagnostics`.

Other visual checks pass: text remains readable despite the diagonal labels, the experiment label is present, and no legend/data overlap is visible.

### charged_multiplicity.png - VIOLATION

- Category A physics red flag: the rendered figure explicitly reports `chi2/ndf = 36.09; poor`, and the ratio panel shows visible data/MC disagreement in the low- and high-multiplicity regions.
- Failed check: physics red flags / data-MC agreement on validation observable.
- Suggested fix: route this to the Phase 4a physics review/fix loop. Either resolve the charged-multiplicity mismodeling or document its impact and why it does not invalidate the expected-result inference inputs.

Visual checks otherwise pass: labels are readable and publication quality, ratio layout has no visible gap, and no ALEPH/Open label collision is visible.

### energy_coverage.png - PASS

The contact-sheet panel is sufficient for review. Text and tick labels are readable, axes include units where applicable, the log-scale y-axis is appropriate for the event-count range, and no legend/data or ALEPH/Open label collision is visible.

### hadronic_lineshape_readiness.png - PASS

The contact-sheet panel is sufficient for review. The readiness input labels are readable, the axis label is clear, the ALEPH/Open Data label and right-side phase annotation do not collide, and no legend/data overlap requiring confirmation is visible.

### missing_momentum.png - PASS

The contact-sheet panel is sufficient for review. Text is readable, units are present, the ratio panel has no visible gap, the legend does not overlap the plotted data in the populated region, and no ALEPH/Open label collision is visible.

### missing_transverse_momentum.png - PASS

The contact-sheet panel is sufficient for review. Text is readable, units are present, the ratio panel has no visible gap, the legend does not overlap the plotted data in the populated region, and no ALEPH/Open label collision is visible.

