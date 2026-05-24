# Critical Review: Phase 4a v4 Analysis Note

Reviewer: Critical reviewer
Artifact: `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v4.pdf`
Source: `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v4.md`
Date: 2026-05-24

## Verdict

**BLOCKED: no PASS for this PDF as written.**

I found no Category A issue in the core scope guard: the note does not quote final local `M_Z`, `Gamma_Z`, `sigma0_had`, local lepton-channel yields, local `R_l`, local `N_nu`, or local `R_l`-based/thrust-based `alpha_s(M_Z)`. The blocking content is weaker but still material: two JSON traceability/status inconsistencies remain in the hadronic readiness and efficiency-source presentation. Because Phase 4a v4 is explicitly a preparation/blocked-method note, its contract tables must be mechanically faithful to the machine-readable sources.

## Findings

### B1. Hadronic readiness table is not a faithful rendering of the source JSON

The readiness table in the AN is presented as coming from `hadronic_lineshape_status.json`, but several rows do not match that JSON:

- AN line 408 captions the table as from `hadronic_lineshape_status.json`.
- AN lines 398-406 list rows for published luminosity, published beam energy, luminosity covariance, exact local period mapping, backgrounds, efficiency/acceptance, off-peak detector modelling, ISR model, and fit covariance.
- JSON `phase4_inference/4a_expected/outputs/results/hadronic_lineshape_status.json` lines 431-445 instead lists `archived selected hadronic yields` as `active`, `hadronic backgrounds` as `partial_candidate_not_activated`, `off-peak detector modelling` as `partial_candidate_not_activated`, and `ISR-convoluted fit model` as `contract_recovered_not_implemented`.
- The AN's off-peak detector-modelling evidence at line 404 says "conditional on events already present in reconstructed aftercut ntuples", which is the efficiency-candidate limitation, not the off-peak detector-modelling evidence. The JSON evidence at lines 442-443 says ALEPH Section 6.2 documents peak/off-peak detector simulation, while accessible local MC remains single-energy near-peak with no matched off-peak local correction.

This is not just wording: the v4 note's main result is a branch-readiness contract. A reader trying to reproduce the status table from the JSON will get a different set of input classes and status labels. Fix by regenerating or manually aligning @tbl:lineshape-readiness with the JSON, including the active archived selected-yield row and the exact partial/contract status wording, or state explicitly that the table is a human-compressed summary and give a complete JSON-faithful table elsewhere.

### B2. Efficiency-options table cites a nonexistent JSON path

AN line 476 states that @tbl:efficiency-options comes from `hadronic_lineshape_status.json.phase3_efficiency_options`. That key is absent: `grep -R phase3_efficiency_options` finds only the AN line itself.

The displayed efficiency numbers are traceable elsewhere:

- `phase3_selection/outputs/hadronic_efficiency_inputs_corrected_scope.json` lines 7-18 gives the 0.9473935 archive-retention candidate and 0.7506975 generated-before candidate.
- `phase4_inference/4a_expected/outputs/hadronic_lineshape_input_table.json` repeats the 0.9473935 candidate values in row-level `mc_efficiency` blocks.

The numbers therefore appear plausible, but the AN's stated source of truth is wrong. In a preparation note whose value is provenance discipline, a nonexistent JSON path is a must-fix traceability error. Fix the caption/source text to cite the actual machine-readable source(s), and if the intention is to carry these options in `hadronic_lineshape_status.json`, regenerate that JSON with the advertised key.

## Checks With No Blocking Finding

- Forbidden final result scan: no regex matches for final `M_Z =`, `Gamma_Z =`, `sigma0_had =`, `N_nu =`, or `alpha_s =` result claims in `ANALYSIS_NOTE_4a_v4.md`.
- JSON guard consistency: `hadronic_lineshape_status.json` lines 225 and 243-246 have `fit_quoted: false` and null `Gamma_Z`, `M_Z`, and `sigma0_had`; `phase4c_hadronic_status.json` line 6 has `not_authorized_until_phase4b_hadronic_gate`.
- D19 guard consistency: `d19_thrust_status.json` reports `unsupported_downscope_required`, nominal peak `chi2/ndf = 23.2301` with `p = 4.14e-40`, and blocks thrust alpha-s, observed thrust, D19 Phase 4b, and Phase 4c thrust. The AN repeats that block at lines 392, 420, 556, and 620.
- Thrust validation spot checks match JSON: split closure full-covariance chi2 is 7.1827/9 with p = 0.618 in `thrust_validation.json` and AN line 334; NNLS statistical-covariance chi2 is 14.4399/9 with p = 0.1075 in JSON and AN line 338; stress-test table values at AN lines 350-353 match the serialized full-covariance values.
- Figures are present: all 35 markdown PDF figure references resolve to files, with PNG counterparts available for visual inspection. The diagnostic data/MC figures show large mismodelling in charged multiplicity, thrust, visible momentum, sphericity, and aplanarity, but the AN explicitly quarantines these as diagnostic/blocker evidence rather than validation inputs.
- Rendering smoke checks passed: `pixi exec --spec poppler pdfinfo` reports a 40-page PDF; grep of `ANALYSIS_NOTE_4a_v4.log` found no unresolved-reference/citation or overfull-hbox warnings.
- Automated checks passed during review: `pixi run p4a-check`, `pixi run lint-plots`, and `git diff --check`.

## Process Notes

Repository instructions request `model: "opus"` for subagents, but this spawn interface exposes no opus override. I recorded that limitation in the session log.

Existing uncommitted plot-validator files were present before I wrote this review. I did not modify or revert them.
