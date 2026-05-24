# Critical Re-review: Phase 4a Hadronic Correction-Candidate Addendum

Role: critical re-reviewer  
Session: `hadronic_corrections_critical_rereview_20260524T`  
Date: 2026-05-24  
Scope: fix commit `006975e` (`fix(phase4): align hadronic acceptance provenance`)

## Process Limitations

- The repository requires analysis subagents to run with `model: "opus"`, but this invocation interface exposes no opus override. I proceeded under the inherited model and recorded this limitation in the session log.
- The dedicated Read tool is not exposed here. I used local shell reads and structured JSON parsing through `pixi run py` as fallback.
- `rg` is not installed, so search used `grep` fallback.
- This was a targeted re-review of the previously identified Category B provenance issue and related blocker/status surfaces. I did not modify source or analysis artifact files.

## Verdict

PASS for this Phase 4a hadronic correction-candidate addendum only.

The original Category B issue is resolved in both source and generated output. I find no new Category A or Category B issues in the targeted scope. This PASS does not approve Phase 4b, does not approve Phase 4c, does not authorize a human gate, and does not authorize full-data use or unblinding.

## Finding Closure

### B1. Row-level acceptance provenance contradicts the prose/status provenance contract

Status: RESOLVED.

Evidence in source: `phase4_inference/src/p4a_hadronic_continuation.py` now emits the row-level `acceptance` block with `status = "published_offpeak_evidence_available_not_local_correction"` and `provenance = PROVENANCE_PUBLISHED` at lines 305-306. The adjacent local MC efficiency block remains separately labeled `PROVENANCE_MC` at lines 261-263, so the fix does not relabel the actual MC-derived candidate.

Evidence in generated output: `phase4_inference/4a_expected/outputs/hadronic_lineshape_input_table.json` line 15 now shows the row-level `acceptance.provenance` as `published_external_input`, with line 17 preserving `status = "published_offpeak_evidence_available_not_local_correction"`. A structured check over all rows found:

| Check | Result |
| --- | --- |
| rows in input table | 27 |
| `acceptance.provenance == published_external_input` | 27/27 |
| `acceptance.status == published_offpeak_evidence_available_not_local_correction` | 27/27 |
| `mc_efficiency.provenance == measured_from_MC` | 27/27 |

This directly resolves the machine-readable contradiction identified in the original critical review.

## Blocker Preservation Checks

The fix did not remove blockers or activate the off-peak evidence as a local correction.

Evidence:

| Surface | Evidence |
| --- | --- |
| Published correction candidates remain inactive | Structured check found `published_candidates_not_activated_for_local_aftercut_selection` in 27/27 rows. |
| Off-peak acceptance remains a blocker | Structured check found an off-peak acceptance blocker in 27/27 `row_blocking_reasons`. |
| Cross sections remain unquoted | Structured check found `cross_section.status == not_quoted` in 27/27 rows and all `cross_section.value_nb` values are null. |
| Final fit input remains blocked | Structured check found `fit_input_status == blocked_for_final_fit` in 27/27 rows; the same status appears in the markdown table at `HADRONIC_CONTINUATION.md` lines 83-109. |
| Hadronic Phase 4c remains unauthorized | `phase4_inference/4a_expected/outputs/results/phase4c_hadronic_status.json` has `phase4c_hadronic_status = not_authorized_until_phase4b_hadronic_gate` and `full_data_result_quoted = false`. |

The hadronic status JSON also preserves `phase4b_status = requires_reviewed_non_circular_inputs_before_human_gate` and `phase4c_hadronic_status = not_authorized_until_phase4b_hadronic_gate`.

## Forbidden Result Checks

No final hadronic fit result or local lepton/`R_l` result is quoted.

Evidence:

- `phase4_inference/4a_expected/outputs/results/hadronic_lineshape_status.json` has `fit_quoted = false` and `physics_results = {"Gamma_Z": null, "M_Z": null, "sigma0_had": null}`.
- `phase4_inference/4a_expected/outputs/HADRONIC_CONTINUATION.md` lines 9-10 explicitly state that `M_Z`, `Gamma_Z`, `sigma0_had`, local `R_l`, local `N_nu`, local `Gamma_l`, local `R_l` alpha_s, and full-data results remain unquoted.
- `phase4_inference/4a_expected/outputs/HADRONIC_CONTINUATION.md` line 133 says the remaining blockers must be resolved before an ISR-convoluted Breit-Wigner fit can quote `M_Z`, `Gamma_Z`, or `sigma0_had`.
- `phase4_inference/4a_expected/outputs/results/corrected_scope_branch_status.json` keeps `local_Gamma_l`, `local_N_nu`, `local_R_l`, `local_R_l_alpha_s`, and `local_e_mu_tau_channels` all `blocked`.
- The same combined status limits `R_l`, `N_nu`, and `alpha_s_from_R_l` to external/reference-only status, not local archived-data measurements.

## Verification Commands

| Check | Result |
| --- | --- |
| `pixi run p4a-check` | PASS: Phase 4a forbidden-result consistency check passed. |
| `pixi run p4b-check` | PASS: Phase 4b partial artifact checks passed. This does not constitute Phase 4b approval. |
| `git diff --check` | PASS: no whitespace errors. |
| structured JSON check | PASS: 27/27 acceptance rows use published provenance, 27/27 remain non-activated, 27/27 fit inputs remain blocked, no cross sections or physics results are quoted. |

## Regression Checklist

- Validation failures without remediation: D19 remains blocked/downscoped, not accepted for thrust use.
- Single systematic >80% of total: no active hadronic fit or systematic budget is quoted.
- GoF toy inconsistency: no active hadronic fit GoF is quoted.
- Flat-prior gate excluding >50% of bins: not applicable to this targeted addendum.
- Tautological comparison: no count-derived luminosity, cross-section, or fitted result is formed.
- Visually identical independent distributions: no new figure content is introduced by this targeted fix.
- Result >30% from reference: no result is quoted.
- Binding commitments: provenance is now consistent with D16-style explicit provenance; D1 anti-tautology and downstream D19/local-lepton blockers remain preserved.
- Fit chi2 identically zero: no hadronic fit is run or quoted.

No phase-regression trigger is raised by this re-review.

