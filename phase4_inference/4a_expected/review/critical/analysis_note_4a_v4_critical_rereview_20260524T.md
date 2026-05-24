# Critical Re-review: Phase 4a v4 Analysis Note

Reviewer: Fresh critical re-reviewer
Artifact: `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v4.pdf`
Source: `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v4.md`
Fix commit reviewed: `dc6b503`
Date: 2026-05-24

## Verdict

**PASS for Phase 4a preparation only.**

Category counts: A = 0, B = 0, C = 0.

This PASS does not authorize Phase 4b, Phase 4c, unblinding, a final hadronic fit, local lepton-channel quantities, local `R_l`, local `N_nu`, or any `alpha_s(M_Z)` result. It only means the targeted Phase 4a v4 traceability fixes from the prior critical review are resolved and did not introduce a new Category A/B issue in the checked neighborhood.

## Original Finding Verification

### B1: Hadronic readiness table fidelity -- RESOLVED

The markdown readiness table now exactly renders the eight `hadronic_lineshape_status.json.requirements` rows:

- `published luminosity` has status `partial`.
- `published beam energy` has status `partial`.
- `archived selected hadronic yields` is present and has status `active`.
- `hadronic backgrounds` has status `partial_candidate_not_activated`.
- `hadronic efficiency and acceptance` has status `partial`.
- `off-peak detector modelling` has status `partial_candidate_not_activated`.
- `ISR-convoluted fit model` has status `contract_recovered_not_implemented`.
- `full fit covariance` has status `blocked`.

Evidence: the structured check matched all eight exact markdown rows against `phase4_inference/4a_expected/outputs/results/hadronic_lineshape_status.json`; the corresponding markdown rows are at `ANALYSIS_NOTE_4a_v4.md` lines 398-407. The active archived selected-yield row is at line 400. The off-peak detector-modelling evidence at line 403 now matches the JSON evidence at `hadronic_lineshape_status.json` lines 443-446: ALEPH Section 6.2 documents peak/off-peak detector simulation, while the accessible local detector MC remains single-energy near-peak and no matched off-peak local correction is activated.

The generated TeX also contains the corrected table entries (`ANALYSIS_NOTE_4a_v4.tex` lines 1422-1444), and `pdftotext` finds the same readiness table in the compiled PDF, including `archived selected hadronic yields active` and `off-peak detector modelling partial_candidate_not_activated`.

### B2: Efficiency-options source path -- RESOLVED

The nonexistent path `hadronic_lineshape_status.json.phase3_efficiency_options` is absent from the v4 markdown, generated TeX, and the checked source JSON files. A targeted recursive search returned no matches.

The table caption now cites the actual machine-readable sources at `ANALYSIS_NOTE_4a_v4.md` line 475:

- `phase3_selection/outputs/hadronic_efficiency_inputs_corrected_scope.json`
- row-level `mc_efficiency` blocks in `phase4_inference/4a_expected/outputs/hadronic_lineshape_input_table.json`

Evidence: `phase3_selection/outputs/hadronic_efficiency_inputs_corrected_scope.json` contains four efficiency options, including the 0.9473935227845625 archive-retention candidate and 0.7506975473649294 generated-before candidate. `phase4_inference/4a_expected/outputs/hadronic_lineshape_input_table.json` has 27 rows; all row-level `mc_efficiency.source` values are `phase3_selection/outputs/hadronic_efficiency_inputs_corrected_scope.json`, all row-level values are 0.9473935227845625, and all row-level statuses are `candidate_only_not_full_generated_to_selected_efficiency`.

## Neighborhood Check

I checked the surrounding hadronic-lineshape, phase-transition, covariance, applicability, and efficiency sections for stale status/provenance mismatches. No new Category A/B mismatch was found.

Specific checks:

- Lineshape status: `hadronic_lineshape_status.json.status` is `active_preparation_fit_not_quoted`, `fit_quoted` is `false`, and `physics_results` has null `Gamma_Z`, `M_Z`, and `sigma0_had`. The AN states those guards at `ANALYSIS_NOTE_4a_v4.md` line 394.
- Phase guards: the section states Phase 4c hadronic is `not_authorized_until_phase4b_hadronic_gate` at line 421. The same status is present in `hadronic_lineshape_status.json.phase4c_hadronic_status`.
- Correction/off-peak guards: the AN states the contracts do not authorize Phase 4b, Phase 4c, human-gate package, unblinding, or final results at lines 425 and 432.
- Status-label neighborhood: table rows outside `@tbl:lineshape-readiness` that mention `hadronic backgrounds`, `off-peak detector modelling`, `ISR-convoluted fit model`, or `full fit covariance` are blocker/open-issue summaries, not contradictory readiness-status renderings.
- Forbidden final-result scan: no markdown or generated-TeX matches for final `M_Z =`, `Gamma_Z =`, `sigma0_had =`, `N_nu =`, or `alpha_s =` result claims. Mentions of count-derived luminosity are guard/blocker text only, e.g. line 319 says it is forbidden and not used.

## Checks Run

- `pixi run p4a-check` -- passed.
- `git diff --check` -- passed.
- `pixi exec --spec poppler pdfinfo phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v4.pdf` -- PDF is 41 pages.
- PDF text smoke check with `pdftotext` -- corrected readiness rows appear in the compiled PDF; no stale `phase3_efficiency_options` hit was found in the PDF text search.
- Log smoke check on `ANALYSIS_NOTE_4a_v4.log` -- zero unresolved references/citations, zero undefined diagnostics, zero overfull hboxes, and zero LaTeX warnings in the checked patterns.

## Process Notes

Repository instructions require analysis subagents to be spawned with `model: "opus"`, but this spawn interface exposes no model override. I recorded that limitation in the session log.

No files outside the review artifact and session log were edited.
