# Phase 4a v4 Plot Fix Iteration 2

## Plan

1. Resolve the three Category A plot re-validation findings with minimum
   changes in `phase4_inference/src/plot_p4a_expected.py`.
2. Regenerate the affected Phase 4a expected figures with `pixi run p4a-plots`.
3. Verify with `pixi run lint-plots`, `pixi run p4a-check`,
   `git diff --check`, and visual inspection of the three PNGs.
4. Commit the scoped fixes with a conventional commit.

## Process Notes

- Repository instructions require analysis subagents with `model: "opus"`.
  This spawn interface exposes no model override, so this fixer proceeded
  under the inherited model and records that limitation here.
- No dedicated Read tool is exposed in this interface. Required context was
  read using complete-file shell fallbacks; `rg` is unavailable in the
  environment.
- Scope is limited to plot display fixes. No physics numbers, final
  lineshape quantities, local lepton-channel quantities, local `R_l`,
  local `N_nu`, `alpha_s`, or D19 observed/full-result paths are changed.

## Findings

- A1: `thrust_detector_cascade_diagnostic` showed raw partition identifiers
  in the visible legend. Fixed by mapping `peak` to `Peak` and
  `1994_near_peak` to `1994 near-peak` before plotting.
- A2: `thrust_response_semantics` showed raw branch/code labels in the
  visible legend. Fixed by using `Nominal truth response` and
  `Matched alternate truth response`.
- A3: `thrust_covariance_source_trace` had the 80% threshold line crossing
  transparent legend text. Fixed by rendering the legend with an opaque
  frame so the label remains legible while preserving the threshold line.

## Neighborhood Check

Checked the other visible labels in the same plotting regions: covariance
source labels are already mapped through `source_labels`, method-comparison
labels are reader-facing, and reduced-covariance labels are reader-facing.

## Verification

- `pixi run p4a-plots`: PASS. Regenerated the Phase 4a expected plot outputs;
  non-target figure changes from the whole-script regeneration were restored,
  leaving only the three requested figure pairs changed.
- `pixi run lint-plots`: PASS. Reported no plotting violations in 38 files.
- `pixi run p4a-check`: PASS. The Phase 4a forbidden-result consistency check
  passed.
- Visual inspection: PASS for
  `thrust_detector_cascade_diagnostic.png`,
  `thrust_response_semantics.png`, and
  `thrust_covariance_source_trace.png`.
- `git diff --check`: PASS.
