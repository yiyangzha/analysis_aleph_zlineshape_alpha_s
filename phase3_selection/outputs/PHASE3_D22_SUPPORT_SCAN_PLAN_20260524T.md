# Phase 3 D22 Replacement Event-Shape Support Scan Plan

Timestamp label: `20260524T`

## Scope

This is a non-destructive Phase 3 support-only scan for D22. It is not a
replacement event-shape measurement, does not choose a final branch, and does
not authorize Phase 4a, Phase 4b, Phase 4c, alpha-s, the human gate, full
unblinding, or final results.

The scan will evaluate every candidate branch in the predeclared detector-level
intersection of `reconstructed_t_data` and `reconstructed_t_mc` from
`phase3_selection/outputs/replacement_event_shape_support.json` and
`phase3_selection/outputs/thrust_branch_validation_corrected_scope.json`.
It will use the frozen D19 tau bins and stored `passesAll` support selection
only for detector-level diagnostics.

## Process Limitations

The orchestrator instructions require subagents to be spawned with
`model: "opus"`, but this execution interface exposes no subagent spawn API or
model override. This executor-equivalent pass will proceed with the inherited
model and record the limitation in
`phase3_selection/logs/executor_d22_support_scan_20260524T.md` and
`experiment_log.md`.

The repository instructions ask subagents to use a dedicated Read tool for
full-file reads. This API exposes no dedicated Read tool, and `rg` is not
installed. Context files were read through scoped shell fallbacks, and this
limitation will be recorded in the session log.

## Scripts

Add `phase3_selection/src/phase3_scope_reopen_event_shape_scan.py`.

The script will:

- read the two predeclared branch inventories and require their shared
  detector-level candidate set to match;
- preserve the D19 failure numbers exactly from
  `phase3_selection/outputs/phase3_regression_d19_status_from_4a.json`;
- discover local ROOT records through the existing Phase 2 sample inventory;
- apply only the stored `passesAll` plus finite-branch support mask;
- compute detector-level normalized tau distributions with
  `tau = 1 - branch` in the frozen D19 `TAU_BINS`;
- compare data partitions `peak`, `1994_near_peak`, and diagnostic
  `all_scan` to the existing single-energy local MC reference;
- compute data and MC entries, normalized distributions, chi2, ndf, p-value,
  max pull, branch ranges, and support outcomes for every shared candidate;
- mark branches with non-measurement-ready semantics, including count-like
  branches and branch names that imply corrected, inverse-corrected,
  missing-momentum, charged-only, or neutral-only variants;
- write a versioned JSON and versioned Markdown summary without changing
  `replacement_event_shape_support.json`.

Add `phase3_selection/src/check_phase3_d22_support_scan.py` if practical.

The checker will:

- assert all guard flags remain false:
  `approved_for_phase4a`, `event_shape_measurement_approved`,
  `alpha_s_authorized`, `phase4c_authorized`, `human_gate_package_ready`, and
  `final_results_authorized`;
- assert no candidate sets `approved_for_phase4a=true` or
  `event_shape_measurement_approved=true`;
- assert D19 peak and 1994 near-peak failure numbers match the source JSON
  exactly for `status`, `chi2`, `ndf`, `chi2_ndf`, `p_value`, and
  `max_abs_pull`;
- assert required provenance labels are exact machine-readable labels:
  `measured_from_archived_data` and `measured_from_MC`;
- assert no Phase 4b residual artifact is read or referenced as a branch
  selection input.

## Outputs

The scan will produce:

- `phase3_selection/outputs/replacement_event_shape_support_scan_20260524T.json`
- `phase3_selection/outputs/REPLACEMENT_EVENT_SHAPE_SUPPORT_SCAN_20260524T.md`
- `phase3_selection/logs/executor_d22_support_scan_20260524T.md`

It will append to `experiment_log.md`.

## Pixi Tasks

Add focused tasks only:

- `p3-d22-support-scan`
- `p3-d22-support-scan-check`

These tasks will not be wired into `p3` or `all`, because running broad phase
tasks would rewrite historical outputs with fresh timestamps and this task is
required to be non-destructive.

## Guardrails

The script must not inspect Phase 4b 10 percent residuals to choose branches,
binning, selections, covariances, or fit ranges. It will not read Phase 4b
partial-data outputs.

The support gate for a branch is passed only when both required partitions
pass:

- `chi2/ndf <= 3`
- `p_value >= 0.05`
- `max_abs_pull <= 5`

Even if a branch passes, its status remains support-only with
`measurement_definition_status = "requires_new_phase1_addendum"` and
`approved_for_phase4a = false`.

## Verification

Run:

- `pixi run p3-d22-support-scan`
- `pixi run p3-d22-support-scan-check`
- `pixi run lint-plots`
- `pixi run py -m py_compile phase3_selection/src/phase3_scope_reopen_event_shape_scan.py phase3_selection/src/check_phase3_d22_support_scan.py`
- `git diff --check`
- `git diff --cached --check`
