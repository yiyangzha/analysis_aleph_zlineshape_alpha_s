# Phase 3 Scope-Reopen Plot Validation

Session: `phase3_plot_validation_scope_reopen_20260524T`

Reviewed commit: `bf5f738` (`feat(phase3): add scope-reopen handoff support artifacts`)

Verdict: PASS

Unresolved Category A findings: 0

Unresolved Category B findings: 0

## Process Notes

- Model limitation recorded: the repository requires subagents to be spawned with `model: "opus"`, but this environment exposes no opus model override. This validation proceeded with the inherited available model.
- Tooling limitation recorded: this interface does not expose the dedicated Read tool requested by the repository instructions. Required files were read in full with non-mutating shell fallbacks; no executor artifact or code was modified.
- Review scope was validation-only. No Phase 3 executor outputs, scripts, or figure files were changed by this reviewer.

## Inputs Reviewed

Required context read:

- `AGENTS.md`
- `phase3_selection/CLAUDE.md`
- `/sandbox/work/jfc/src/agents/plot_validator.md`
- `/sandbox/work/jfc/src/methodology/appendix-plotting.md`
- `/sandbox/work/jfc/src/methodology/06-review.md`
- `experiment_log.md`

Scope-reopen artifacts reviewed:

- `phase3_selection/outputs/PHASE3_SCOPE_REOPEN_PLAN_20260524T.md`
- `phase3_selection/outputs/HADRONIC_BLOCKER_HANDOFF_SCOPE_REOPEN_20260524T.md`
- `phase3_selection/outputs/REPLACEMENT_EVENT_SHAPE_SUPPORT_20260524T.md`

Scripts and tasks inspected:

- `phase3_selection/src/phase3_scope_reopen_hadronic_handoff.py`
- `phase3_selection/src/phase3_scope_reopen_event_shape_support.py`
- `phase3_selection/src/check_phase3_scope_reopen.py`
- `pixi.toml`
- Existing Phase 3 plotting scripts:
  `phase3_selection/src/plot_hadronic_diagnostics.py` and
  `phase3_selection/src/plot_phase3_regression_from_4a.py`

## Scope-Reopen Plotting Impact

The scope-reopen commit did not add new figures and did not modify
`phase3_selection/outputs/figures/` or the existing Phase 3 plotting scripts.
`git show --name-only bf5f738 -- phase3_selection/outputs/figures
phase3_selection/src/plot_hadronic_diagnostics.py
phase3_selection/src/plot_phase3_regression_from_4a.py` returned no paths.

The new scope-reopen scripts do not import `matplotlib` or `mplhep`, do not
call `savefig`, and do not create figures. Their Pixi tasks are handoff/check
tasks only:

- `p3-scope-reopen-hadronic`
- `p3-scope-reopen-eventshape`
- `p3-scope-reopen-check`
- `p3-scope-reopen`

The reviewed markdown artifacts contain no embedded markdown image references.
The only `figures/` mention is the plan's conditional statement that any future
support diagnostic would be versioned under `phase3_selection/outputs/figures/`.
No current figure existence failure is introduced.

## Programmatic Checks

Commands run:

```bash
pixi run lint-plots
pixi run p3-scope-reopen-check
git diff --check
```

Results:

- `pixi run lint-plots`: PASS, "No plotting violations found in 46 file(s)."
- `pixi run p3-scope-reopen-check`: PASS, "Phase 3 scope-reopen checks passed."
- `git diff --check`: PASS, no whitespace errors reported.

Manual code inspection found no plotting-rule violation in the new
scope-reopen scripts. Existing Phase 3 plotting scripts retain CMS mplhep
style, `(10, 10)` figures, PDF+PNG saves with `bbox_inches="tight"`,
`dpi=200`, `transparent=True`, and figure closure.

## Figure Enumeration

The role template requires visual enumeration of every PNG in
`phase3_selection/outputs/figures/`. All files below are unchanged by
`bf5f738`; I rely on prior Phase 3 plot review for unchanged physics and
presentation decisions unless a current rendering failure is visible.

| PNG | Status |
| --- | --- |
| `archive_cutflow.png` | PASS in this scope; unchanged. Visual inspection: labels and legend are readable, experiment label present, no scope-reopen rendering failure. |
| `nminus1_charged_multiplicity.png` | PASS in this scope; unchanged. Visual inspection: ratio panel has no visible gap, labels readable, experiment label present. |
| `nminus1_missing_momentum.png` | PASS in this scope; unchanged. Visual inspection: labels readable, threshold legend clear, experiment label present. |
| `nminus1_missing_transverse_momentum.png` | PASS in this scope; unchanged. Visual inspection: labels readable, threshold legend clear, experiment label present. |
| `nminus1_visible_momentum.png` | PASS in this scope; unchanged. Visual inspection: labels readable, threshold legend clear, experiment label present. |
| `phase3_regression_branch_tail_ratios.png` | PASS in this scope; unchanged. Visual inspection: external legend readable, experiment label present, no new rendering failure. |
| `phase3_regression_composition_tail_ratios.png` | PASS in this scope; unchanged. Visual inspection: x labels are dense but readable at high resolution; no scope-reopen change. |
| `phase3_regression_nominal_tau_ratio.png` | PASS in this scope; unchanged. Visual inspection: legend and labels readable, no new rendering failure. |
| `phase3_regression_selection_tail_ratios.png` | PASS in this scope; unchanged. Visual inspection: labels readable, legend clear, no new rendering failure. |
| `phase3_regression_variable_quality.png` | PASS in this scope; unchanged. Visual inspection: labels readable; large chi2 values are intended diagnostic content from prior regression, not a new rendering issue. |
| `selected_charged_multiplicity.png` | PASS in this scope; unchanged. Visual inspection: ratio panel readable; high chi2 is prior diagnostic content. |
| `selected_missing_momentum.png` | PASS in this scope; unchanged. Visual inspection: labels readable, ratio panel readable, no scope-reopen rendering failure. |
| `selected_sphericity.png` | PASS in this scope; unchanged. Visual inspection: labels readable; large main-panel whitespace follows the pre-existing distribution scale and was not introduced by this extension. |
| `selected_thrust.png` | PASS in this scope; unchanged. Visual inspection: labels readable; large main-panel whitespace follows the pre-existing distribution scale and was not introduced by this extension. |
| `selected_visible_momentum.png` | PASS in this scope; unchanged. Visual inspection: labels readable; high chi2 and ratio structure are prior diagnostic content. |
| `selection_approach_comparison.png` | PASS in this scope; unchanged. Visual inspection: labels, legend, and experiment label readable; no scope-reopen rendering failure. |

## Findings

No Category A findings.

No Category B findings.

Category C suggestions: none.

## Conclusion

The Phase 3 scope-reopen extension committed at `bf5f738` does not add new
figures, does not modify existing Phase 3 plotting code, does not introduce
missing figure references, and passes the requested Pixi validation checks.
The existing Phase 3 figure directory contains no new unreviewed rendering
failure attributable to the scope-reopen extension.
