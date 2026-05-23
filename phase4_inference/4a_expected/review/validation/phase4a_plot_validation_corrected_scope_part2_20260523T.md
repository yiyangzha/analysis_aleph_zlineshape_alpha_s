# Phase 4a Plot Validation: Corrected Scope Part 2

Reviewer: plot validator subset reviewer
Date: 2026-05-23
Scope: visual inspection of exactly seven assigned PNGs in `phase4_inference/4a_expected/outputs/figures/`

Primary visual aid: `phase4_inference/4a_expected/review/validation/contact_sheets/part2_contact_sheet.png`

The contact sheet was sufficient to inspect all seven assigned figures. Original PNGs were consulted only to confirm issues that were visible on the sheet. No code or figures were modified.

## Verdict

Overall subset verdict: ITERATE

Category counts:

| Category | Count |
|---|---:|
| A | 4 |
| B | 0 |
| C | 1 |

Process limitations:

| Figure | Limitation |
|---|---|
| None | The contact sheet was sufficient for every assigned figure. |

## Figure Findings

### nminus1_charged_multiplicity.png

Status: VIOLATION

- Category A: Text-text collision / layout readability. The ratio-panel y-axis label `Data / MC` crowds and visually collides with the main-panel boundary and the main-panel `0.00` tick-label region. This is visible on the contact sheet and confirmed in the original rendering.
  - Suggested fix: increase left/bottom spacing for the shared ratio layout or move/shorten the ratio y-axis label so it clears the main-panel zero tick label.

Other checks: experiment label is present and readable; no ALEPH/Open Data collision; legend does not overlap plotted data; axis labels include units where applicable; data and MC markers/error bars are visible.

### nminus1_missing_momentum.png

Status: PASS

No visual violations found in the assigned subset. The ALEPH/Open Data label is readable and does not collide with the right-side run label, legend, or threshold line. The legend is in empty space, the threshold line is distinct, and the ratio panel is readable.

### nminus1_missing_transverse_momentum.png

Status: PASS

No visual violations found in the assigned subset. The experiment label, legend, threshold line, axes, and ratio panel are readable. No ALEPH/Open Data collision is visible.

### nminus1_visible_momentum.png

Status: VIOLATION

- Category A: Annotation/text collision. The red loose-threshold line is drawn through or immediately adjacent to the `Open Data` experiment-label text, making the label area visually ambiguous. This issue was visible on the contact sheet and confirmed in the original rendering.
  - Suggested fix: move the experiment label with `loc=2`/manual label placement, move the threshold annotation style, or choose a threshold-line draw range that starts below the experiment-label block.

Other checks: legend is in empty space and does not overlap data; axis labels include units; data and MC are visible.

### particle_multiplicity.png

Status: VIOLATION

- Category A: Ratio-panel scale is dominated by a low-multiplicity outlier. The ratio panel spans roughly 0 to 20 because of the first few low-stat bins, compressing the physically important central ratio region near 1 and preventing meaningful visual evaluation of the data/MC agreement in the bulk. This is a layout/readability failure for the ratio panel.
  - Suggested fix: use an inset or broken/suppressed outlier treatment with explicit annotation, restrict the displayed ratio range to the analysis-relevant region, or split low-multiplicity bins into a separate diagnostic figure.

Other checks: experiment label is present and readable; no ALEPH/Open Data collision; legend does not overlap the main distribution; axis label text is publication quality.

### selected_charged_multiplicity.png

Status: VIOLATION

- Category A: Text-text collision / layout readability. The ratio-panel y-axis label `Data / MC` crowds and visually collides with the main-panel boundary and the main-panel `0.00` tick-label region. This is visible on the contact sheet and confirmed in the original rendering.
  - Suggested fix: increase spacing/left margin for the shared ratio plot or shorten/move the ratio y-axis label.

Other checks: experiment label is present and readable; no ALEPH/Open Data collision; legend does not overlap data; axis labels are readable.

### selected_missing_momentum.png

Status: PASS with warning

- Category C: The x-axis range extends to about 90 GeV while all visible populated bins are below about 20 GeV, leaving substantial empty horizontal space. This does not prevent interpretation because the full missing-momentum tail may be intentional, but the note caption or plotting choices should make that intent clear.
  - Suggested fix: if the tail range is not physically motivated for this figure, tighten the x-axis or add a small note/caption explanation.

Other checks: experiment label is present and readable; no ALEPH/Open Data collision; legend does not overlap data; ratio panel remains readable.

## ALEPH/Open Simulation Label Collision Check

No assigned figure shows an ALEPH/Open Simulation label collision. The assigned plots display `ALEPH` with `Open Data`; the right-side run label `1992-1995 data; 1994 MC` remains separated from the left experiment label in all seven figures. The only experiment-label-area issue found is the threshold-line collision in `nminus1_visible_momentum.png`.
