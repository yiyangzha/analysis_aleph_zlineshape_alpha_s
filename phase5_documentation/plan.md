# Phase 5 Sub-task 1 Figure Aggregation Plan

## Scope

This sub-task prepares figure assets for the final analysis note. It does
not change Phase 4 artifacts, analysis physics scripts, selections, or
inference results.

Allowed outputs for this session:

- `phase5_documentation/outputs/figures/`
- `phase5_documentation/outputs/PHASE5_FIGURE_INVENTORY.md`
- `phase5_documentation/logs/executor_5_figures_20260525T.md`
- `phase5_documentation/plan.md`
- `experiment_log.md`

## Inputs

The active Phase 4c result is a reference-input hadronic full-data
selected-yield check plus a published-reference lineshape closure. It is
not an independent ALEPH official reproduction. Strict independent ALEPH
reproduction remains blocked by missing local denominator mapping,
off-peak detector MC, full covariance, and local lepton channels. The v6
row-level period/luminosity mapping is retired and should not be used as a
main-result figure. D19 thrust remains blocked unless reopened by a
separate approved strategy revision.

## Execution Steps

1. Create the Phase 5 figure output and log directories if needed.
2. Symlink existing PDF figures from:
   - `phase2_exploration/outputs/figures/`
   - `phase3_selection/outputs/figures/`
   - `phase4_inference/4a_expected/outputs/figures/`
   - `phase4_inference/4b_partial/outputs/figures/`
   - `phase4_inference/4c_observed/outputs/figures/`
3. Preserve provenance by prefixing symlink names with the source phase.
   This avoids filename collisions such as `thrust.pdf` and
   `archive_cutflow.pdf`.
4. Classify figures for final AN usage:
   - Required main text: figures needed to tell the reference-input
     hadronic validation story.
   - Required limitation or audit appendix: retired or blocked-path
     diagnostics that document why the scope changed.
   - Optional appendix: supporting exploration, selection, and diagnostic
     plots.
   - Exclude from main result: obsolete v6 row-level mapping figures and
     D19 thrust final-result-style figures.
5. Write `PHASE5_FIGURE_INVENTORY.md` with source path, Phase 5 symlink
   path, classification, and recommended AN usage.
6. Run available checks:
   - Symlink/path resolution for every Phase 5 figure asset.
   - Duplicate basename audit.
   - Current AN figure-reference check if a Phase 5 AN markdown already
     exists; otherwise record that the check is deferred to Sub-task 2.
   - `pixi run lint-plots`.
7. Append concise entries to the Phase 5 session log and the experiment log.

## Expected Artifact

The output should be a Phase 5 figure asset directory with symlinks to all
usable existing PDF figures, plus an inventory that marks the figures most
appropriate for the final AN and flags retired-path figures as limitation
or audit appendix material only.
