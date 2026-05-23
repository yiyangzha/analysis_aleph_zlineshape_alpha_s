# Phase 4a Corrected-Scope Critical Re-Review v3

Role: critical reviewer  
Session: `critical_corrected_scope_rereview_v3_20260523T`  
Date: 2026-05-23  
Artifact under review: `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v3.pdf`  
Verdict: **ITERATE**

## Scope And Model Limitation

I used the Critical Reviewer role definition from `/sandbox/work/jfc/src/agents/critical_reviewer.md` and applied the Phase 4a corrected scope: no observed-data result, no local lepton channels, no local `R_l`, no local `N_nu`, no local `R_l`-based alpha_s, and no fabricated luminosity. The active path is hadronic-lineshape readiness plus MC-only expected thrust correction, validation, and readiness.

The analysis instructions require subagents to use `model: "opus"`, but this tool environment exposes no `opus` model selector. I proceeded with the inherited available model and recorded the limitation in the session log.

## Verdict Summary

The v3 numerical fixes resolve the previous stress-test, NNLS, page-count, published-reference-recovery, and D1-D21 traceability findings. However, the plot-validation finding is still open because `thrust_systematic_impacts.png` has a visible legend/text/data overlap. The TeX/PDF health check also finds severe overfull table boxes that should be fixed before PASS.

Category counts for this re-review: **1 Category A, 1 Category B, 0 Category C**.

## Previous Arbiter A/B Findings

| Arbiter item | Status | Evidence |
|---|---|---|
| A1 stress validation must use reduced full covariance, with pull RMS and overcoverage discussion | **RESOLVED** | `thrust_validation.json` stores full-covariance stress chi2 values 3.2789, 3.3394, 3.4654, 3.8470 for 9 dof with p-values 0.9522, 0.9493, 0.9430, 0.9212. `ANALYSIS_NOTE_4a_v3.md` table `tbl:stress-tests` reports these as the pass/fail metric and states pull RMS values 0.594, 0.596, 0.602, 0.615, all below 0.7, with `correction_factor_uncertainty` as the dominant variance component. |
| A2 NNLS alternative-method comparison must be non-circular | **RESOLVED** | `thrust_validation.json.alternative_method_cross_check.primary_chi2_covariance` is `stat_density_covariance_reduced_drop_last_bin`; the primary chi2 is 14.4399 for 9 dof with p = 0.1075. `ANALYSIS_NOTE_4a_v3.md` explicitly keeps the old total-covariance p = 0.999573 only as a budget diagnostic, not validation. |
| A3 plot-validation Category A failures | **STILL OPEN** | `pixi run lint-plots` passes, and the previous top-right label collisions are fixed in inspected thrust plots. However, rendered `phase4_inference/4a_expected/outputs/figures/thrust_systematic_impacts.png` still has the legend over the ALEPH/Open Simulation label region and over the plotted peak region. Methodology §6.4.2 classifies legend/text overlap with plotted content as Category A. |
| A4 compiled AN page count below 30 pages | **RESOLVED** | `ANALYSIS_NOTE_4a_v3.log` records `Output written on ANALYSIS_NOTE_4a_v3.xdv (35 pages, 661928 bytes)`, above the hard 30-page gate. |
| B5 published/reference thrust overlay or failed recovery attempt | **RESOLVED** | `published_thrust_reference_recovery.json` documents four searched sources/paths, the HEPData certificate failure, and the conclusion that a same-MC truth comparison is not independent. `ANALYSIS_NOTE_4a_v3.md` states a published overlay remains carry-forward before final thrust alpha_s or observed-data thrust. |
| B6 D1-D21 commitment traceability | **RESOLVED** | `commitment_status_phase4a.json` contains D1 through D21 with no missing labels, plus evidence paths and classes. `ANALYSIS_NOTE_4a_v3.md` renders all D1-D21 rows in Appendix B, and `INFERENCE_EXPECTED.md` repeats the full D1-D21 table. |

## Mandatory Spot Checks

| Check | JSON/source value | AN/artifact value | Status |
|---|---:|---:|---|
| NNLS primary chi2/p | `thrust_validation.json`: chi2 = 14.4399017518, ndf = 9, p = 0.1075150017 | `ANALYSIS_NOTE_4a_v3.md`: chi2 14.440, ndf 9, p-value 0.108; `INFERENCE_EXPECTED.md`: 14.44, 9, 0.108 | Match |
| NNLS total-covariance diagnostic | `thrust_validation.json`: chi2 = 0.9352327485, p = 0.9995728270 | `ANALYSIS_NOTE_4a_v3.md`: chi2 0.935, p-value 0.999573, labelled diagnostic-only | Match; no stale PASS language |
| Stress p-values | `thrust_validation.json`: 0.9522045037, 0.9493088605, 0.9429593707, 0.9211889126 | AN stress table: 0.952, 0.949, 0.943, 0.921 | Match |
| Stress pull RMS | `thrust_validation.json`: `pull_rms_reduced` = 0.5936324010, 0.5962873313, 0.6017574107, 0.6152062974 | AN stress table: 0.594, 0.596, 0.602, 0.615 | Match |
| Page count | `ANALYSIS_NOTE_4a_v3.log`: 35 pages | PDF artifact exists at 649 KiB; v3 log page count is 35 | Pass |
| D1-D21 coverage | JSON has all D1-D21 and no missing D labels | AN Appendix B and `INFERENCE_EXPECTED.md` render all D1-D21 rows | Pass |

## PDF And TeX Health

The PDF exists and the TeX log records a 35-page output. I found no undefined-reference or undefined-citation diagnostics in `ANALYSIS_NOTE_4a_v3.log`; the only `Rerun` line is the loaded `rerunfilecheck` package description.

**Category B:** severe overfull table boxes remain. The log reports overfull hboxes of 203.98163 pt, 119.26463 pt, and repeated 47.1127 pt entries. The corresponding TeX rows are long audit-table/status strings, including `candidate_systematic_blocks_final_alpha_s_without_documentation`, `validation_only_not_added_to_total_covariance`, and repeated `correction_factor_uncertainty` rows. This does not invalidate the physics numbers, but the analysis-note table-format rule says tables should be kept narrow to avoid overflow, and these warnings are too large to ignore before PASS.

## Figure Inspection

I inspected contact sheets for the arbiter-listed Phase 2/3 and thrust figures, then opened the key thrust figures individually.

Resolved plot items:

- `archive_cutflow.png` no longer shows `passesAll` as a visible tick label.
- `nminus1_charged_multiplicity.png` and `selected_charged_multiplicity.png` have readable `Data/MC` ratio labels.
- `nminus1_visible_momentum.png` no longer has the threshold line running through the experiment label.
- `thrust_stress_tests.png` no longer has a legend colliding with the dashed p = 0.05 threshold line.
- The thrust top-right phase label no longer collides with the ALEPH/Open Simulation labels in the inspected thrust plots.

Blocking plot item:

- **Category A:** `thrust_systematic_impacts.png` has a legend drawn across the ALEPH/Open Simulation label region and over the large early-bin correction-method peak. This is a rendered-figure red flag under methodology §6.4.2: legend/text overlap with plotted content is Category A. Move the legend outside the plotted data region or reduce/reflow it so both the experiment label and all plotted curves are readable.

## Corrected-Scope Checks

The corrected-scope boundaries are respected in v3. `ANALYSIS_NOTE_4a_v3.md` states no observed-data result, local `R_l`, local `N_nu`, local `R_l`-based alpha_s, count-derived luminosity, or local lepton-channel yield is presented. `INFERENCE_EXPECTED.md` repeats the same guard, and `pixi run p4a-check` passed the forbidden-result consistency check.

The truth-tree semantic source is correctly not treated as resolved by its zero binned impact: `figure_captions.json`, `INFERENCE_EXPECTED.md`, and the AN caption all state the zero curve remains an unresolved semantic blocker for final thrust alpha_s.

## Commands Run

| Command | Result |
|---|---|
| `pixi run p4a-check` | PASS: forbidden-result consistency check passed |
| `pixi run lint-plots` | PASS: no plotting violations found in 19 files |
| `git diff --check` | PASS: no whitespace errors |

## Final Findings

### Category A

1. `thrust_systematic_impacts.png` still has a blocking rendered legend/text/data overlap. This keeps the prior plot-validation finding open.

### Category B

1. `ANALYSIS_NOTE_4a_v3.log` still contains severe overfull table boxes, up to 203.98163 pt, from long audit/status strings. Reflow or shorten these tables before PASS.

### Category C

None.
