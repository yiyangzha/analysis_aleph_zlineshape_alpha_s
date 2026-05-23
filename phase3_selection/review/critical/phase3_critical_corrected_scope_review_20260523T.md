# Phase 3 Critical Review: Corrected Scope

Reviewer: critical reviewer
Date: 2026-05-23
Artifact reviewed: `phase3_selection/outputs/SELECTION_CORRECTED_SCOPE.md`

## Verdict

PASS. I found no Category A or Category B issues in the corrected-scope Phase 3 artifact. The artifact satisfies the corrected Phase 3 processing gate as a preparation artifact: it prepares hadronic selected yields, MC efficiency candidates, thrust response inputs, and blocked-lepton evidence without quoting final physics results or deriving luminosity/cross sections from local counts.

## Compatibility And Read Limitations

- The repository process requires subagents to use `model: "opus"`, but this environment exposes no `opus` model override. This review ran with the inherited model.
- No dedicated Read tool is exposed here. I used complete-file reads and full-file JSON parsers as fallback, avoiding `cat`, `sed`, `head`, and `tail` chunk reads.
- The LEP RAG/corpus interface referenced by the reviewer template is not exposed. I used the local strategy, commitments, methodology, conventions, scripts, and machine-readable outputs supplied for this review.

## Category A Findings

None.

## Category B Findings

None.

## Category C Suggestions

1. Persist the `t -> tgen` event-key alignment check in the Phase 4 response-preparation output. The Phase 3 script currently uses equal `t`/`tgen` entry counts as the serialized basis for entry-order pairing (`corrected_scope_processing.py` lines 456-463), and the artifact states that pairing basis at `SELECTION_CORRECTED_SCOPE.md` line 73. I ran a read-only pixi-backed check of `RunNo/EventNo` alignment across all 40 MC files and found 0 mismatches out of 771,597 compared entries, so this is not a blocking issue. Serializing that number would make the response audit trail stronger.

2. In Phase 4, build a key-matched `t -> tgenBefore` cross-check if semantics allow it. The Phase 3 artifact correctly avoids using `tgenBefore` nominally before semantic review (`SELECTION_CORRECTED_SCOPE.md` lines 73 and 138), but the JSON evidence is stronger than "unmatched population" alone: the full-file parser found `tgenBefore` has 973,769 unique keys and all 771,597 reconstructed `t` keys are present, with per-file match fraction 1.0. This supports a possible matched-denominator or alternative-response cross-check after ISR/FSR and particle-definition semantics are settled.

3. If the `passesISR` candidate is retained, state explicitly that it is numerically identical to the stored `passesAll` selected numerator in this MC. `hadronic_efficiency_inputs_corrected_scope.json` gives both `archive_selection_retention_conditional_on_reconstructed_t` and `isr_selected_reconstructed_candidate` as 731,006 / 771,597 = 0.9473935228. That is acceptable because the artifact labels it as "selection-level ISR flag accounting only" (`SELECTION_CORRECTED_SCOPE.md` line 51), but the identity is a useful Phase 4 caveat.

## Evidence Checks

### Phase 3 Gate Under Corrected Scope

The Phase 3 methodology requires selection/correction infrastructure rather than final inference: response dimensions, diagonal fraction, efficiency, binning justification, and method-health assessment are the relevant checks for measurements (`methodology/03-phases.md` lines 428-443 and 477-527). Under the user-provided corrected scope, closure, stress tests, covariance construction, and alpha_s extraction are Phase 4 handoffs rather than claimed Phase 3 results.

The artifact meets that scope. It provides:

- Hadronic selected yields with selected/unselected counts by file and scan group (`SELECTION_CORRECTED_SCOPE.md` lines 20-40).
- MC efficiency candidates with explicit numerator, denominator, statistical uncertainty, and limitations (`SELECTION_CORRECTED_SCOPE.md` lines 42-53).
- Thrust branch validation and a preparation-level response diagonal fraction (`SELECTION_CORRECTED_SCOPE.md` lines 55-75).
- Active comparison options for exact local energy grouping, coarse scan grouping, nearest published-point assignment, bin-by-bin correction, response/unfolding cross-check, moment cross-check, and `tgenBefore` candidate handling (`SELECTION_CORRECTED_SCOPE.md` lines 77-94).
- A method-health section that explicitly defers final unfolding, closure, stress tests, covariance, and alpha_s extraction to Phase 4 (`SELECTION_CORRECTED_SCOPE.md` lines 110-117 and 134-140).

### Convention Applicability

`conventions/unfolding.md` applies to the thrust branch because it covers any detector-level distribution corrected to particle level, regardless of method (`unfolding.md` lines 6-10). The artifact does not yet claim an unfolded result, and it carries the required gates forward: particle-level definition is inherited from D19, response inputs are prepared, and split-sample closure/stress/covariance/alternative method are listed as Phase 4 requirements (`SELECTION_CORRECTED_SCOPE.md` lines 87-92 and 134-139).

`conventions/extraction.md` is not the primary convention for the current Phase 3 hadronic lineshape preparation because its "When this applies" section is double-tag or hemisphere-counting closed-form extraction (`extraction.md` lines 8-22). Its calibration-independence and circularity warnings are still relevant; the artifact respects them by forbidding published cross-section back-substitution as a nominal efficiency calibration (`SELECTION_CORRECTED_SCOPE.md` line 53) and by stating that no luminosity, cross section, or lineshape parameter is derived from local counts (`SELECTION_CORRECTED_SCOPE.md` line 116).

### Hadronic Yields

The selected-yield totals are internally consistent across the artifact, JSON, and upstream Phase 2 evidence:

- Artifact total: 2,889,543 selected out of 3,050,610 reconstructed data events (`SELECTION_CORRECTED_SCOPE.md` line 7).
- File rows sum to 3,050,610 entries, 2,889,543 selected, and 161,067 unselected (`SELECTION_CORRECTED_SCOPE.md` lines 24-31).
- `hadronic_yields_corrected_scope.json` totals at key path `totals` match those same values: entries 3,050,610; selected 2,889,543; unselected 161,067.
- The complete JSON parser showed file rows, exact local-energy rows, and scan-group rows all sum to the same totals. The exact local-energy table has 506 rows spanning 89.377998 to 93.043999 GeV, matching the Phase 2 corrected handoff that data include scan metadata (`EXPLORATION_CORRECTED_SCOPE_ADDENDUM.md` lines 50-52).

No luminosity or cross-section value is computed from these counts. The JSON guard states, at key `anti_tautology_guard`, "Luminosity is not derived from counts; these are pre-correction selected yields only."

### MC Efficiency Candidates

The efficiency candidates are internally consistent and properly limited:

- `hadronic_efficiency_inputs_corrected_scope.json` reports 40 MC tree summaries with totals: reconstructed `t` entries 771,597; `passesAll` 731,006; `passesISR` 763,978; `tgen` entries 771,597; `tgenBefore` entries 973,769.
- The artifact rows match the JSON efficiency options: 731,006 / 771,597 = 94.739% for the conditional reconstructed retention, 731,006 / 973,769 = 75.070% for the `tgenBefore` denominator candidate, and 731,006 / 771,597 = 94.739% for the paired-`tgen` and ISR-selected candidates (`SELECTION_CORRECTED_SCOPE.md` lines 46-51).
- The artifact does not overclaim a generated-to-selected efficiency. It labels the reconstructed retention as conditional on aftercut reconstructed entries and labels `tgenBefore` as requiring semantic validation (`SELECTION_CORRECTED_SCOPE.md` lines 48-50).
- Single-energy MC is carried as a limitation: local MC reconstructed `Energy` is 91.199997 GeV only, and off-peak use requires cited acceptance-versus-energy handling or additional MC (`SELECTION_CORRECTED_SCOPE.md` line 44).

### Thrust Response Inputs

The thrust preparation is consistent with the corrected scope and does not quote alpha_s:

- D19's active observable is `tau = 1 - Thrust`; the artifact states that Phase 3 validates branch mechanics and response preparation only, with no unfolded thrust or thrust-based alpha_s quote (`SELECTION_CORRECTED_SCOPE.md` line 57).
- Recomputed detector-level thrust agrees with the archive branch on documented slices: data has 952 selected valid entries compared with median absolute delta 1.03e-05 and max 0.000108; MC has 954 compared with median absolute delta 1.08e-05 and max 0.000571 (`SELECTION_CORRECTED_SCOPE.md` lines 66-71 and `thrust_branch_validation_corrected_scope.json` key `recompute_slice`).
- The `t -> tgen` migration preparation has 731,006 selected finite in-bin entries, diagonal count 430,534, and diagonal fraction 0.5889609661. This passes the early diagonal-fraction gate of 50% in `methodology/03-phases.md` lines 431-440, so "usable_for_phase4_closure_tests" is a justified preparation status.
- The artifact handles `tgenBefore` conservatively. It says `tgenBefore` has more entries than `t` and must not be used nominally without semantic review (`SELECTION_CORRECTED_SCOPE.md` lines 73-75 and 138).

### Blocked Lepton Branch And No Fabricated R_l

The blocked-branch evidence is preserved and consistent:

- Artifact seed counts are strict two charged: data 0, MC 19; low multiplicity: data 15, MC 13; electron PID diagnostic: 0/0; muon PID diagnostic: 0/0; tau topology diagnostic: data 10,607, MC 1,054 (`SELECTION_CORRECTED_SCOPE.md` lines 100-106).
- `blocked_lepton_evidence_corrected_scope.json` key `evidence.phase2_seed_counts` matches those values and reports process counts `-1` for all 3,050,610 data entries and all 771,597 MC entries.
- The artifact blocks independent local e+e-, mu+mu-, tau+tau-, local event-count R_l, local Gamma_l, local invisible-width N_nu, and local R_l-based alpha_s(M_Z) (`SELECTION_CORRECTED_SCOPE.md` line 108).
- Published-input-derived R_l and N_nu are allowed only as labelled derived/reference quantities with D21 independence classification (`SELECTION_CORRECTED_SCOPE.md` lines 18 and 108).

### No Final Physics Result Is Quoted

The artifact explicitly says no final `M_Z`, `Gamma_Z`, `sigma0_had`, `R_l`, `N_nu`, or `alpha_s(M_Z)` result is quoted (`SELECTION_CORRECTED_SCOPE.md` line 5). A full-file text search found no `M_Z =` or `Gamma_Z =` assignments in the artifact. All `alpha_s` mentions are blockers or handoffs: no final result line, no unfolded thrust value, and no R_l-based local alpha_s measurement.

### Anti-Tautology And Provenance Guards

The anti-tautology guard is sufficient for Phase 3:

- The provenance table classifies hadronic selected yields as archived data, efficiency inputs as MC, luminosities/beam energies as published external inputs, and theory as theory input (`SELECTION_CORRECTED_SCOPE.md` lines 9-18), satisfying D16 in `COMMITMENTS.md` lines 30 and 45-51.
- The artifact forbids cross-section back-substitution for nominal efficiency calibration (`SELECTION_CORRECTED_SCOPE.md` line 53).
- The method-health section says no luminosity, cross section, or lineshape parameter is derived from local counts (`SELECTION_CORRECTED_SCOPE.md` line 116).
- `corrected_scope_processing.py` only writes count, efficiency, branch, and response-preparation JSON; the only luminosity/cross-section strings in the script are guards or limitations (`corrected_scope_processing.py` lines 219, 222, 343, and 583).

### Off-Peak Limitations

The artifact avoids overclaiming off-peak detector modeling:

- It states MC is single-energy 1994 MC at 91.199997 GeV and nominal Phase 4 use must remain near peak unless a cited acceptance-versus-energy correction, off-peak MC, or reviewed reweighting uncertainty is activated (`SELECTION_CORRECTED_SCOPE.md` line 44).
- The nearest published ALEPH Table 4 assignment is preparation-only; the artifact notes residuals in merged 1994/1995 files, missing exact period labels, unrecovered full covariance, absent lepton inputs, and blocked off-peak detector-level modeling (`SELECTION_CORRECTED_SCOPE.md` line 85).
- The full JSON parser found same-year nearest published mapping residuals up to 0.48999699999998825 GeV, so the caution about exact period mapping is quantitatively justified.

### Commitments D10/D15/D16-D21

- D10: The local R_l-based alpha_s path remains blocked, while thrust-based alpha_s is in scope as a distinct event-shape measurement (`COMMITMENTS.md` line 24). The artifact prepares thrust response inputs and does not describe thrust as a substitute for R_l (`SELECTION_CORRECTED_SCOPE.md` lines 55-75 and 108).
- D15: Corrected success scope includes hadronic lineshape, thrust unfolding, thrust alpha_s, and published-input-derived N_nu/R_l (`COMMITMENTS.md` line 29). The artifact implements that Phase 3 preparation scope (`SELECTION_CORRECTED_SCOPE.md` lines 5 and 119-125).
- D16: Input provenance is implemented in the artifact table (`SELECTION_CORRECTED_SCOPE.md` lines 9-18).
- D17: Unfolding conventions are activated for thrust, with particle-level definition inherited and closure/stress/covariance/alternative method handed to Phase 4 (`SELECTION_CORRECTED_SCOPE.md` lines 57, 87-92, and 134-139).
- D18: Published-input-derived R_l/N_nu are labelled as non-independent local quantities (`SELECTION_CORRECTED_SCOPE.md` lines 18 and 108).
- D19: `tau = 1 - Thrust` is used and branch mechanics are validated (`SELECTION_CORRECTED_SCOPE.md` lines 57-75). The unresolved particle semantics are explicitly handed to Phase 4 (`SELECTION_CORRECTED_SCOPE.md` lines 75 and 138).
- D20: OPAL-style bin-by-bin correction and mandatory alternative response/unfolding or moment-level cross-check are listed (`SELECTION_CORRECTED_SCOPE.md` lines 87-92).
- D21: Published-input anti-tautology classification is not exercised because no such quantity is computed in Phase 3, but it is preserved as a Phase 4 requirement (`SELECTION_CORRECTED_SCOPE.md` lines 18 and 108).

### Figure Physics Checks

No new figures are produced by this corrected-scope artifact (`SELECTION_CORRECTED_SCOPE.md` line 117). Therefore there are no new data/MC comparison figures to visually inspect in this review. Existing Phase 2/3 plots are outside the corrected artifact's new deliverable set and are covered by the separate plot-validation workflow.

## Regression Trigger Check

No regression trigger is raised from this review. There is no claimed closure result, no final physics result, no GoF result, no wholesale bin exclusion, no systematic breakdown, and no new figure pair that appears visually identical. The only potential upstream concern, `t -> tgen` pairing, was checked read-only by event keys and had 0 mismatches across 771,597 entries.
