# Critical Review: Phase 4a Hadronic Continuation

Role: critical reviewer  
Session: `hadronic_continuation_critical_review_20260524T`  
Date: 2026-05-24  
Scope: corrected-scope Phase 4 hadronic continuation branch split and reproducibility

## Process Limitations

- The repository requires analysis subagents to run with `model: "opus"`, but this invocation tool exposes no model override. I proceeded under the inherited model and record this as a tooling limitation.
- The dedicated Read tool is not exposed in this interface. I used complete-file local reads with `nl`/`perl` and avoided chunk-limited `cat`/`sed`/`head`/`tail` inspection.
- `rg` is not installed in this environment, so file discovery/search used `find` and `grep`.
- I did not edit analysis artifacts; this file and the matching session log are review outputs only.

## Verdict

PASS.

No Category A or B issues remain for the corrected hadronic-continuation scope split. D19 thrust is correctly blocked from thrust alpha_s, observed thrust, D19 Phase 4b approval, and Phase 4c thrust, while the hadronic lineshape preparation branch remains active but fit-blocked.

## Findings

### Category A

None.

### Category B

None.

### Category C

C1. Consider adding an explicit `theory_input` row to the prose provenance table in `HADRONIC_CONTINUATION.md`.

Evidence: the prose table lists archived yields, MC efficiency candidates, and ALEPH Table 4 external inputs (`HADRONIC_CONTINUATION.md`:35-39). The machine-readable table correctly declares the full allowed provenance set, including `theory_input` (`hadronic_lineshape_input_table.json`:5-10), and each row labels the unimplemented ISR/Breit-Wigner theory model as `theory_input` (`hadronic_lineshape_input_table.json`:69-72). This is not blocking because the JSON product is explicit and the prose table is active-input focused.

## Scope Split Checks

- The addendum states the D19 block is limited to thrust alpha_s, observed thrust, D19-based Phase 4b approval, and Phase 4c thrust, and explicitly says it does not block hadronic archived-data lineshape preparation (`HADRONIC_CONTINUATION.md`:5-11).
- The machine-readable D19 status has the same boundary: `blocks` contains only thrust/D19 downstream items (`d19_thrust_status.json`:2-7), while `does_not_block` includes hadronic selected-yield preparation, hadronic input-table construction, and external/reference R_l or N_nu context (`d19_thrust_status.json`:10-14).
- Phase 4c hadronic is not blocked by D19: `blocked_by_d19_thrust_status` is false and the status is `not_authorized_until_phase4b_hadronic_gate` (`phase4c_hadronic_status.json`:2-7). Phase 4c thrust is separately blocked by D19 (`phase4c_thrust_status.json`:2-7).
- The combined branch status keeps local lepton/R_l/Gamma_l/N_nu/R_l-alpha_s blocked (`corrected_scope_branch_status.json`:320-327) and labels published-input-derived R_l/N_nu/alpha_s as external/reference only (`corrected_scope_branch_status.json`:344-348).

## Result And Provenance Checks

- No fitted hadronic result is quoted. `hadronic_lineshape_status.json` has `fit_quoted: false`, all physics result fields are null (`M_Z`, `Gamma_Z`, `sigma0_had`), and status is `active_preparation_fit_not_quoted` (`hadronic_lineshape_status.json`:221-243,286).
- The input table has 27 rows, 12 rows with archived selected-yield assignments, 25 measured published luminosity rows, and 2 selected-yield rows whose luminosity status is `indicative_from_selected_hadrons`. All cross-section values are null and all rows are `blocked_for_final_fit` by structured check.
- The continuation preserves D1 anti-tautology: the addendum states no luminosity is derived from archived counts (`HADRONIC_CONTINUATION.md`:41-43), and the status JSON says no local absolute cross-section or lineshape fit is quoted (`hadronic_lineshape_status.json`:218-221).
- Local R_l, local N_nu, local Gamma_l, local R_l alpha_s, fabricated lepton channels, and full-data results are not revived. The addendum says these remain unquoted (`HADRONIC_CONTINUATION.md`:9-11), and COMMITMENTS preserves the blocked local branch (`COMMITMENTS.md`:42-46).

## Task And Reproducibility Checks

- `pixi.toml` defines the new hadronic continuation tasks and includes them in `p4a` and `all` (`pixi.toml`:82-87,95). The intentionally failing D19 downstream gate is a separate task (`pixi.toml`:94), not silently folded into the active all-chain.
- Current commit context shows the work was committed immediately before review: `fbd5b0d chore(analysis): refresh generated artifacts after full chain`, followed by `e35367e feat(phase4): reopen hadronic lineshape continuation`.

| Check | Result |
| --- | --- |
| `pixi run p4a-check` | PASS: Phase 4a forbidden-result consistency check passed. |
| `pixi run p4b-check` | PASS: Phase 4b partial artifact checks passed. |
| `pixi run lint-plots` | PASS: no plotting violations found in 29 files. |
| `git diff --check` | PASS: no whitespace errors. |
| `pixi run d19-thrust-downstream-gate` | Expected nonzero exit: `D19 unsupported_downscope_required: downstream Phase 4 rerun is blocked by the Phase 3 gate`. |

## Regression Checklist

- Validation failure without remediation: D19 has severe detector-level failures, but they are not accepted as a result. They are the reason for `unsupported_downscope_required`, with downstream thrust approval and Phase 4c thrust blocked (`d19_thrust_status.json`:16-29).
- Single systematic >80% of total: no active hadronic fit/systematic result is quoted in this continuation package.
- GoF toy inconsistency: no active hadronic fit GoF is presented.
- Flat-prior/bin exclusion: no flat-prior gate or bin exclusion is used here.
- Tautological comparison: no count-derived luminosity, cross section, or fitted lineshape parameter is formed.
- Visually identical independent distributions: no new figure content is introduced by this continuation addendum; `lint-plots` passes.
- Result >30% from reference: no active extracted result is quoted.
- Binding commitments: D1, D5, D7, D8, D15, D16, D18, D19, and D21 are either preserved, active for preparation, or formally downscoped in `COMMITMENTS.md` (`COMMITMENTS.md`:20-40,58-75).
- Fit chi2 identically zero: no fit is run or quoted.

The existing D19 failure remains a block for thrust downstream use, not a regression trigger against the hadronic input-table preparation branch.
