# Critical Review: Phase 4a Hadronic Correction-Candidate Addendum

Role: critical reviewer  
Session: `hadronic_corrections_critical_review_20260524T`  
Date: 2026-05-24  
Scope: commit `e216f4b` (`feat(phase4): add hadronic correction source candidates`)

## Process Limitations

- The repository requires analysis subagents to run with `model: "opus"`, but this invocation interface exposes no opus override. I proceeded under the inherited model and record this as a tooling limitation.
- The dedicated Read tool is not exposed here. I used complete-file local reads via `perl -0777 -pe ''` and structured JSON parsing through `pixi run py`; I did not use `cat`, `sed`, `head`, or `tail` to inspect the requested files.
- `rg` is not installed, so discovery/search used `find` and `grep`.
- RAG/LEP corpus tools are not exposed in this environment. This review therefore checks the addendum against the existing source-recovery artifacts and their cited ALEPH/LEP provenance, rather than performing a fresh corpus query.
- I did not modify source or analysis artifact files. This file and the matching session log are review outputs only.

## Verdict

ITERATE for this addendum.

There are no Category A findings. There is one Category B provenance inconsistency in the machine-readable table that must be fixed before PASS for this addendum. Phase 4b, Phase 4c, full-data use, and any human-gate approval are not approved by this review.

## Findings

### Category A

None.

### Category B

B1. Row-level acceptance provenance contradicts the prose/status provenance contract.

Evidence: the addendum prose says the local MC efficiency candidate is `measured_from_MC`, while ALEPH published correction candidates are `published_external_input` (`phase4_inference/4a_expected/outputs/HADRONIC_CONTINUATION.md`:38-40). The status JSON says the same for active inputs (`phase4_inference/4a_expected/outputs/results/hadronic_lineshape_status.json`:8-17). However, every row in `hadronic_lineshape_input_table.json` has an `acceptance` block whose `candidate_source` is ALEPH CERN-EP-99-104 Sections 6.2 and 8.1, whose `status` is `published_offpeak_evidence_available_not_local_correction`, but whose `provenance` is `measured_from_MC` (`phase4_inference/4a_expected/outputs/hadronic_lineshape_input_table.json`:13-17, repeated in all 27 rows by structured check). The generator source is `phase4_inference/src/p4a_hadronic_continuation.py`:304-307, where this published off-peak evidence block is emitted with `PROVENANCE_MC`.

Impact: D16 requires explicit provenance everywhere. This is not a final-fit activation and does not fabricate a result, so I do not classify it as Category A. But it is a machine-readable contradiction that can mislead downstream agents into treating published ALEPH off-peak evidence as a locally measured MC correction. Fix by either setting this row-level acceptance evidence to `published_external_input`, or splitting the field into a local MC acceptance candidate and a separate published ALEPH off-peak evidence candidate, both still blocked/not activated.

### Category C

None.

## Checks Performed

- Published numerical candidate provenance: all six candidate groups in `phase4_inference/input_recovery/outputs/hadronic_correction_candidates_ep_99_104.json` have a source location and a non-activated local-use label. The structured check found:
  - trigger: 99.7%, 99.999%, and 0.001%, source page 9, `candidate_only`;
  - charged-track selection: 97.48%, 0.32%, 78 ± 12 pb, 0.26%, 0.087%, source Sections 8.1/Table 9 pages 23-26, `candidate_only`;
  - calorimeter selection: 99.07%, 0.44%, 48 ± 9 pb, 0.16%, 23 ± 8 pb, 0.08%, 0.116%, source Section 8.2/Table 9 pages 26-28, `candidate_only`;
  - combined systematics: 0.071%, 96%, 72%, 28%, 68%, 95%, source Section 8.3/Table 9 pages 26 and 28-29, `candidate_only`;
  - off-peak evidence: about 1,000,000 peak, 300,000 off-peak, 200,000 HERWIG, 200,000 ARIADNE, <0.1%, source Sections 6.2/8.1 pages 12-13 and 23-24, `source_evidence_only`;
  - fit contract: ZFITTER 6.10, TOPAZ0 4.4, 0.16%, about 5 MeV, source Section 13 pages 71-74, `future_model_contract_not_implemented`.
- Candidate activation guard: source JSON status is `published_candidates_not_activated_for_local_aftercut_selection` and `blockers_removed` is empty. The input table repeats `published_candidates_not_activated_for_local_aftercut_selection` for all 27 rows.
- Fit blockers: structured check found 27 rows, 12 with archived selected-yield assignment and 25 measured published luminosity rows. Every row has `cross_section.status = not_quoted`, `cross_section.value_nb = null`, and `fit_input_status = blocked_for_final_fit`. Every row includes blockers for background, full generated-to-selected efficiency, off-peak acceptance, covariance, and ISR-convoluted model.
- No final result: `hadronic_lineshape_status.json` has `fit_quoted: false` and null `M_Z`, `Gamma_Z`, and `sigma0_had` (`phase4_inference/4a_expected/outputs/results/hadronic_lineshape_status.json`:222-246).
- Blocked paths remain blocked: local `R_l`, `Gamma_l`, `N_nu`, and `R_l` alpha_s remain blocked in the combined branch status (`phase4_inference/src/p4a_hadronic_continuation.py`:478-488), and the D19 status remains `unsupported_downscope_required` with thrust downstream paths blocked (`phase4_inference/src/p4a_hadronic_continuation.py`:420-428).
- D1 anti-tautology guard is preserved: the addendum says no luminosity is derived from archived counts (`phase4_inference/4a_expected/outputs/HADRONIC_CONTINUATION.md`:43), and the input table says published luminosities are never back-calculated from selected archived counts (`phase4_inference/4a_expected/outputs/hadronic_lineshape_input_table.json`:2).
- Prompt modification: no process finding. `prompt.md` was modified by appending a dated corrected-scope section, not by deleting the founding prompt (`prompt.md`:58-75). The original goal remains at `prompt.md`:1-16, so audit traceability is weakened less than if the founding prompt had been overwritten.

## Verification Commands

| Check | Result |
| --- | --- |
| `pixi run p4a-check` | PASS: Phase 4a forbidden-result consistency check passed. |
| `pixi run p4b-check` | PASS: Phase 4b partial artifact checks passed. |
| `git diff --check` | PASS: no whitespace errors. |

## Regression Checklist

- Validation failures without remediation: D19 failures remain blocked/downscoped, not accepted for thrust use.
- Single systematic >80% of total: no active hadronic fit or systematic budget is quoted.
- GoF toy inconsistency: no active hadronic fit GoF is quoted.
- Flat-prior gate excluding >50% of bins: not applicable to this addendum.
- Tautological comparison: no count-derived luminosity, cross-section, or fitted result is formed.
- Visually identical independent distributions: no new figure content is introduced by this addendum.
- Result >30% from reference: no result is quoted.
- Binding commitments: D1, D8, D11, D14, D16, and hadronic-path blockers are preserved except for the B1 row-level provenance inconsistency under D16. D19 thrust remains unsupported/downscoped.
- Fit chi2 identically zero: no fit is run or quoted.

No phase-regression trigger is raised by this addendum review. The required action is a local provenance fix and re-review.
