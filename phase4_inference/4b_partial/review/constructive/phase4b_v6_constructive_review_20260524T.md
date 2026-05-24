# Phase 4b v6 Constructive Review

Reviewer: constructive  
Date: 2026-05-24 UTC  
Package: `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v6.{md,tex,pdf}`,
`phase4_inference/4b_partial/outputs/HADRONIC_LINESHAPE_GATE_v6.md`, and
v6 JSON/figure outputs under `phase4_inference/4b_partial/outputs/`

## Verdict

**PASS** for the Phase 4b v6 **status/downscope package only**.

This pass does not authorize the Phase 4b human gate, Phase 4c, full
unblinding, final local hadronic lineshape parameters, local lepton-channel
quantities, local `R_l`, local `Gamma_l`, local `N_nu`, alpha-s, or D19 thrust
revival.

Human gate remains **blocked**. Phase 4c remains **unauthorized**.

## Process Limitations

The repository requires review subagents to be spawned with `model: "opus"`,
but this interface exposes no opus/model override. I used the inherited model
available in this tool and record that limitation here.

The repository also asks reviewers to use a dedicated Read tool for full-file
reads. No Read tool is exposed in this interface. I used non-mutating full-file
shell reads and Pixi-managed structured JSON inspection as the available
fallback. `rg`, `pdftotext`, and `pdfinfo` are also unavailable here; I
inspected the compiled TeX/log, file inventory, and rendered PNG counterparts
for the referenced PDF figures.

## Evidence Summary

- Scope boundary is explicit in the AN abstract: the note says it is not a
  human-gate approval package, does not request full unblinding, does not
  authorize Phase 4c, and does not authorize final results
  (`ANALYSIS_NOTE_4b_v6.md:11-19`).
- The global guard table carries `human_gate_package_ready=false`,
  `phase4c_authorized=false`, `final_results_authorized=false`,
  `derives_luminosity_from_counts=false`, and
  `uses_table21_or_archive_fraction_for_correction=false`
  (`ANALYSIS_NOTE_4b_v6.md:72-92`). The same values are serialized in
  `hadronic_lineshape_gate_v6_status.json`.
- Table 21 is correctly framed as validation-only, not calibration,
  luminosity, correction, efficiency, or fit input
  (`ANALYSIS_NOTE_4b_v6.md:182-185`, `:209-222`). The v6 row JSON also has
  `table21_used_for_calibration=false` for all rows.
- The row-level candidate table reports twelve candidate inputs and marks the
  two non-independent luminosity rows as excluded from the reduced toy
  diagnostic (`ANALYSIS_NOTE_4b_v6.md:187-205`), matching
  `hadronic_lineshape_row_inputs_v6.json`.
- The reduced fit is honestly described as a non-final toy diagnostic with
  `n_points=10`, `n_parameters=1`, `ndf=9`, `chi2=5327.12`, `p-value=0.0`,
  poor GoF, and no final resonance parameter quotation
  (`ANALYSIS_NOTE_4b_v6.md:305-329`). This matches
  `hadronic_lineshape_reduced_fit_v6.json`.
- The blocker/action table lists the six remaining required inputs before any
  human-gate package and states the next action is reviewed downscope or
  external-input recovery, not Phase 4c authorization
  (`ANALYSIS_NOTE_4b_v6.md:339-360`).
- The compiled log includes the seven referenced figure PDFs and reports an
  11-page output (`ANALYSIS_NOTE_4b_v6.log:920-944`). Grep checks found no
  warnings, errors, overfull boxes, undefined references, or citation
  diagnostics.
- Visual inspection of the referenced PNG counterparts found the figures
  readable and consistently labelled as candidate/diagnostic/status material.
- Checks run: `pixi run p4b-check` passed, `pixi run p4a-check` passed, and
  `pixi run lint-plots` passed with no plotting violations.

## Findings

| ID | Category | Finding | Evidence | Suggested improvement |
|---|---|---|---|---|
| A/B | None | I found no Category A or B issue in the v6 status/downscope package. The package is honest that it is blocked and diagnostic-only. | Guard text and tables at `ANALYSIS_NOTE_4b_v6.md:11-28`, `:72-92`, `:339-366`; v6 status JSONs; `pixi run p4b-check` PASS. | None required before arbiter for the status/downscope package. |
| C1 | C | The blocker matrix could be made harder to misread in isolation. The table and figure include one green/pass diagnostic row for `fit_triviality_alarm_for_diagnostic`, while the actual gate remains blocked by the first six rows. The AN caption explains this, but the primary artifact's shorter caption is less explicit. | AN table/caption: `ANALYSIS_NOTE_4b_v6.md:347-366`; primary artifact table/caption: `HADRONIC_LINESHAPE_GATE_v6.md:78-88`; visual inspection of `hadronic_lineshape_v6_blocker_matrix.png`. | Rename the plotted x-axis/column from "Passes human gate" to "Criterion passes?" or "Diagnostic criterion status", and add "not gate approval" directly in the figure or primary-artifact caption. |
| C2 | C | Required external inputs/actions are concrete enough for a reviewer to understand the block, but the handoff would be more operational if each blocker had an explicit acceptance test. | Required inputs are listed in `ANALYSIS_NOTE_4b_v6.md:349-354` and `hadronic_lineshape_unblockability_matrix_v6.json.required_external_inputs`; the note states the next action at `ANALYSIS_NOTE_4b_v6.md:341-345`. | Add a future "Evidence needed to retire blocker" field, e.g. exact run-range/luminosity denominator table, reviewed selection-equivalence/correction covariance, schema-matched off-peak acceptance covariance, Ref. 41-equivalent covariance, and maintained ISR/EW fit implementation validation. |

## Suggested Improvements

1. Keep the v6 package as a status/downscope artifact, not a human-gate
   package. The current language is appropriately conservative.
2. Before any future approval package, convert the blocker matrix into an
   explicit evidence checklist with machine-readable acceptance criteria.
3. Make the standalone blocker figure impossible to read as a partial gate
   pass by labelling the green row as "diagnostic-only pass, not gate pass."

## Human Gate And Phase 4c

Human gate remains **blocked**. Phase 4c remains **unauthorized**.

The next valid action is formal review/adjudication of this downscope package
or recovery of the required external inputs. This review does not approve full
unblinding or any final result path.
