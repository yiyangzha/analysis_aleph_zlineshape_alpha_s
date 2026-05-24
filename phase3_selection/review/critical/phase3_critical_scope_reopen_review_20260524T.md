# Phase 3 Scope-Reopen Critical Review

Date: 2026-05-24 UTC

Role: critical reviewer

Reviewed commit: `bf5f738 feat(phase3): add scope-reopen handoff support artifacts`

Verdict: **PASS for the Phase 3 scope-reopen blocker-handoff/support package only**

This PASS authorizes the orchestrator to proceed only to revised Phase 4a expected-results planning for the hadronic blocker path. It does not authorize a Phase 4b human gate, Phase 4c, full unblinding, final hadronic lineshape results, local lepton results, local `R_l`, local `Gamma_l`, local `N_nu`, D19 revival, a replacement event-shape measurement, or any alpha-s result.

## Process Limitations

The local orchestration spec requires subagents to use `model: "opus"`, but this environment exposes no opus/model override. I proceeded with the inherited model and record that limitation here and in the session log.

The user requested Claude-style Read-tool full-file reads, but this environment exposes no `Read` tool. I used Pixi-managed Python file reads and targeted inspections as the available fallback. `rg` is also unavailable in this container, so targeted text searches used Pixi-managed Python.

## Scope Checks

No unauthorized final result is quoted or authorized. The hadronic handoff markdown states that it does not authorize the Phase 4b human gate, Phase 4c, full unblinding, final lineshape parameters, event-shape measurements, or alpha-s at `phase3_selection/outputs/HADRONIC_BLOCKER_HANDOFF_SCOPE_REOPEN_20260524T.md:3`. The machine-readable handoff keeps `final_results_authorized=false`, `human_gate_package_ready=false`, and `phase4c_authorized=false` at `phase3_selection/outputs/hadronic_blocker_handoff_scope_reopen.json:128-131`.

Table 21 remains validation-only and is not used to tune, calibrate, map luminosity, derive efficiency, or fit. The prose guard is explicit at `phase3_selection/outputs/HADRONIC_BLOCKER_HANDOFF_SCOPE_REOPEN_20260524T.md:5`. The JSON guard sets `table21_used_for_calibration=false` and `table21_used_for_mapping_or_correction=false` at `phase3_selection/outputs/hadronic_blocker_handoff_scope_reopen.json:134-135`; the period-map anti-tautology guard also sets `table21_used_for_mapping_or_correction=false` at `phase3_selection/outputs/hadronic_period_luminosity_map.json:2-7`; the efficiency JSON sets `derive_efficiency_from_table21=false` at `phase3_selection/outputs/hadronic_generated_to_selected_efficiency.json:4-6`.

All six v6 hadronic blockers remain honestly represented as blocked handoff items. The handoff JSON contains the six expected blocker IDs and all have `passes_human_gate=false` and `phase4c_authorized=false` at `phase3_selection/outputs/hadronic_blocker_handoff_scope_reopen.json:2-125`. Quantitatively, the period/luminosity map remains `period_lumi_mapping_blocked`, has 12 diagnostic rows, assigns 2,889,543 selected events only diagnostically, excludes all 2,889,543 from final denominator use, has `unmatched_included_events=0`, and has no recovered official run-boundary mapping (`phase3_selection/outputs/hadronic_period_luminosity_map.json:10-26`, `:879-881`). The generated-to-selected efficiency remains blocked: the candidate efficiency is 0.7506975473649294 from 731,006 / 973,769 MC entries, but scan-wide final efficiency support is false (`phase3_selection/outputs/hadronic_generated_to_selected_efficiency.json:23-34`, `:675-683`, `:689`).

D19 remains unsupported and D22 remains support-only. The replacement event-shape markdown says the artifact is support-only and does not authorize Phase 4a, human gate, Phase 4c, final event-shape results, or alpha-s (`phase3_selection/outputs/REPLACEMENT_EVENT_SHAPE_SUPPORT_20260524T.md:3-5`). The preserved D19 failures match the reviewed source: nominal peak `chi2/ndf=23.23012479024515`, `p=4.1419635703757814e-40`; 1994 near peak `chi2/ndf=22.45166577685869`, `p=1.2225575164546584e-38` (`phase3_selection/outputs/REPLACEMENT_EVENT_SHAPE_SUPPORT_20260524T.md:11-14`; `phase3_selection/outputs/replacement_event_shape_support.json:74-95`). The only candidate has `measurement_definition_status="requires_new_phase1_addendum"`, `approved_for_phase4a=false`, `uses_current_d19_path=false`, and `support_decision="support_only_no_replacement_measurement_approved"` (`phase3_selection/outputs/replacement_event_shape_support.json:49-71`).

Provenance labels are present and use the required strings where this package introduces hadronic input values. The period map labels archived values as `measured_from_archived_data` and published luminosity rows as `published_external_input` (`phase3_selection/outputs/hadronic_period_luminosity_map.json:17-18`, `:45-50`). The efficiency candidates are labelled `measured_from_MC` (`phase3_selection/outputs/hadronic_generated_to_selected_efficiency.json:17`, `:31`, `:45`, `:59`). I found no new invalid provenance label in the scope-reopen JSONs.

Strategy decision traceability is sufficient for this extension. The scope-reopen strategy and `COMMITMENTS.md` both contain D1-D22. Relevant controls are D1 anti-circularity, D8 six-blocker hadronic gating, D16 exact provenance labels, D19 unsupported current thrust, D21 anti-tautology, and D22 support-only event-shape handling (`phase1_strategy/outputs/STRATEGY_SCOPE_REOPEN_20260524T.md:124-145`; `COMMITMENTS.md:28-49`). The extension implements these as blocker handoff/support evidence rather than silently replacing them with final measurement choices.

## Code And Task Checks

The new scripts use logging and have no bare `print()` calls by AST inspection. `py_compile` passed for:

- `phase3_selection/src/phase3_scope_reopen_hadronic_handoff.py`
- `phase3_selection/src/phase3_scope_reopen_event_shape_support.py`
- `phase3_selection/src/check_phase3_scope_reopen.py`

The Pixi tasks are present at `pixi.toml:78-81`. The `p3` aggregate includes the scope-reopen tasks at `pixi.toml:82`, and `all` includes the Phase 3 regression tasks before the scope-reopen tasks at `pixi.toml:111`. I did not run broad `p3` or `all` because those would rewrite historical Phase 2-4 artifacts and were not necessary for this scoped review.

Verification commands rerun:

| Command | Result |
| --- | --- |
| `pixi run p3-scope-reopen-hadronic` | PASS; deterministic except timestamp fields |
| `pixi run p3-scope-reopen-eventshape` | PASS; deterministic except timestamp fields |
| `pixi run p3-scope-reopen-check` | PASS: Phase 3 scope-reopen checks passed |
| `pixi run p3-scope-reopen` | PASS: scripts and checker completed |
| `pixi run lint-plots` | PASS: no plotting violations in 46 files |
| `pixi run py -m py_compile ...` | PASS |
| `git diff --check` | PASS |

The script reruns updated only timestamp fields in four JSON outputs. I restored those timestamp-only changes to the committed values, and `git status --short` was clean before writing this review.

## Findings

Category A findings: **none**.

Category B findings: **none**.

Non-blocking residual risk: `pixi run p3` still does not include the D19 regression regeneration tasks, while `pixi run all` does. This does not block this review because the full reproducibility `all` chain has the correct order and the scope-reopen checker compares copied D19 numbers against the committed D19 status artifact.

## Regression Checklist

| Required check | Assessment |
| --- | --- |
| Any validation test failures without 3 documented remediation attempts? | No approval-path validation failure is accepted. D19 failures are preserved as blockers with `unsupported_downscope_required`; hadronic blocker failures remain blocked handoff items. |
| Any single systematic greater than 80 percent of total uncertainty? | Not applicable. This Phase 3 extension quotes no systematic budget or final result. |
| Any GoF toy distribution inconsistent with observed chi2? | Not applicable here. D19 poor chi2 values and v6 poor-fit status are not accepted as final validation. |
| Any flat-prior gate excluding more than 50 percent of bins? | Not applicable. |
| Any tautological comparison presented as independent validation? | No. Luminosity is not derived from counts, Table 21 is validation-only, and all selected events are excluded from final luminosity-denominator use. |
| Any visually identical distributions that should be independent? | Not applicable to the new extension; it introduces no new figures. Existing D19 figure products are audit history only. |
| Any result with more than 30 percent relative deviation from a well-measured reference? | No final physics result is accepted or quoted. Large discrepancies remain blockers/status evidence. |
| All binding commitments D1-D22 fulfilled or explicitly blocked? | Yes for this Phase 3 extension depth. D1, D8, D16, D19, D21, and D22 are explicitly enforced or blocked. |
| Is the fit chi2 identically zero or algebraically trivial? | Not applicable. Phase 3 implements no fit and authorizes no final fit. |

No regression ticket is required from this review.

## Final Verdict

**PASS** for the Phase 3 scope-reopen extension as a non-destructive blocker handoff/support package.

The orchestrator may proceed to revised Phase 4a expected-results planning only under the same guards: no human gate, no Phase 4c, no full unblinding, no final lineshape parameters, no local leptonic/`R_l`/`Gamma_l`/`N_nu`, no D19 revival, no replacement event-shape measurement approval, and no alpha-s result.
