# Critical Review: Phase 4b Input-Recovery Readiness Rollup Refresh

Session: `critical_reviewer_input_recovery_readiness_rollup_20260525T0125Z`

Artifact under review:
`phase4_inference/4b_partial/outputs/PHASE4B_INPUT_RECOVERY_READINESS_ROLLUP_20260525T0125Z.md`

Machine-readable sidecar:
`phase4_inference/4b_partial/outputs/results/phase4b_input_recovery_readiness_rollup_20260525T0125Z.json`

Review scope: focused critical review of a refreshed Phase 4b input-recovery
readiness rollup after Ref. 41 and ISR evidence updates. This is not a review
of a Phase 4b 10 percent validation analysis-note/PDF package.

## Process Limitation

Repository instructions require reviewer and subagent work to use
`model: "opus"`, but this API does not expose `opus` to the orchestrator or
reviewer surface. This review cannot claim opus compliance. Standards were not
softened: the review applied the critical reviewer evidence rules, Phase 4b
readiness expectations, extraction-convention anti-circularity checks, and the
regression checklist.

`rg` is not installed in this environment, and no dedicated Read tool is
exposed. I used full-file shell reads plus `grep`, `find`, and pixi-managed
Python guard checks for structured verification.

## Verdict

PASS for the scoped readiness bookkeeping only.

No Category A, B, or C findings were found. The refreshed rollup correctly keeps
the readiness verdict blocked with all six hadronic lineshape blockers
non-passing, zero passing blockers, and no downstream authorization.

This PASS does not authorize Phase 4b execution, 10 percent validation,
analysis-note/PDF updates, human-gate presentation, Phase 4c, full unblinding,
local or final fits, cross sections, final physics results, event-shape/thrust
work, local lepton results, local `R_l`, local `Gamma_l`, local `N_nu`, local
alpha_s, alpha_s, or final alpha_s.

## Evidence Checks

1. **Readiness verdict and blocker count remain blocked.** The rollup markdown
   states `blocked_no_phase4b_execution_all_six_hadronic_lineshape_blockers_nonpassing`
   and `blockers_currently_passing_count = 0` at
   `PHASE4B_INPUT_RECOVERY_READINESS_ROLLUP_20260525T0125Z.md:26-31`. The JSON
   repeats the same verdict and `blockers_currently_passing_count: 0` at
   `phase4b_input_recovery_readiness_rollup_20260525T0125Z.json:25-26`.
   My pixi guard printed `passing_count 0`.

2. **All six blocker statuses exactly match the requested non-passing states.**
   The markdown blocker ledger lists the six statuses and `false` pass states at
   `PHASE4B_INPUT_RECOVERY_READINESS_ROLLUP_20260525T0125Z.md:116-125`. The JSON
   records the same pairs:
   `blocked_exact_mapping_not_recovered` false at lines 87-99,
   `candidate_only_not_activated` false at lines 102-113,
   `still_blocked_near_peak_candidate_only` false at lines 116-127,
   `STILL BLOCKED` false at lines 130-142,
   `ref41_published_fit_and_input_correlation_package_recovered_local_covariance_not_constructable`
   false at lines 145-160, and
   `partial_builds_dizet_selftest_pass_zfitter_diff_fail_topaz0_unbuilt` false
   at lines 163-176. My pixi guard printed `expected_ok True` for all six
   blocker rows.

3. **Referenced evidence and review paths exist.** The JSON lists the
   refreshed input paths at
   `phase4b_input_recovery_readiness_rollup_20260525T0125Z.json:180-211` and
   evidence paths in each blocker row at lines 90-93, 105-108, 119-122,
   133-136, 150-154, and 168-171. My pixi guard found
   `unique_referenced_paths 22` and `missing []`.

4. **The four unchanged blockers remain supported by their cited reviews.**
   The period/luminosity artifact records
   `current_status = "blocked_exact_mapping_not_recovered"` and
   `current_passes = false` at
   `period_luminosity_mapping_source_extension_20260524T224955Z.md:145-148`;
   its critical review passes only that scoped blocking status at
   `period_luminosity_mapping_source_extension_critical_review_20260524T224955Z.md:21-38`.
   The correction/background artifact records
   `candidate_only_not_activated` and `current_passes = false` at
   `correction_background_applicability_extension_20260524T231945Z.md:109-114`;
   its review checks the same state at
   `correction_background_applicability_extension_critical_review_20260524T231945Z.md:36-47`.
   The generated-efficiency artifact records
   `current_passes = false` and `still_blocked_near_peak_candidate_only` at
   `generated_efficiency_semantics_extension_20260524T232113Z.md:123-127`;
   its review checks the same state at
   `generated_efficiency_semantics_extension_critical_review_20260524T232113Z.md:29-39`.
   The off-peak artifact records `current_status = "STILL BLOCKED"` and
   `current_passes = false` at
   `offpeak_acceptance_extension_20260525T000000Z.md:96-100`; its review checks
   the same state at
   `offpeak_acceptance_extension_critical_review_20260525T000000Z.md:38-51`.

5. **Ref. 41 evidence improved but does not clear full-fit covariance.** The
   Ref. 41 artifact says the package was recovered but remains a published
   external package, not a local compact-archive covariance, at
   `ref41_covariance_package_recovery_20260525T.md:27-32`. It records
   `full_fit_covariance.current_status =
   "ref41_published_fit_and_input_correlation_package_recovered_local_covariance_not_constructable"`
   and `current_passes = false` at lines 185-190. The passing re-review states
   B1 was resolved at the git-tracking boundary, keeps the same non-passing
   blocker status at
   `ref41_covariance_package_recovery_rereview_critical_review_20260525T.md:68-76`,
   and gives PASS only for the corrected Ref. 41 recovery evidence and boundary
   fix at lines 162-170.

6. **ISR evidence improved but does not clear ISR implementation readiness.**
   The ISR artifact states DIZET builds and exact self-tests pass, ZFITTER
   builds only after compatibility changes and fails its exact shipped diff,
   and TOPAZ0 does not build at
   `isr_activation_build_benchmark_20260525T.md:23-33`. The detailed package
   table records ZFITTER `fail_exact_diff`, DIZET exact-diff pass, and TOPAZ0
   unbuilt at lines 108-112. The blocker verdict remains
   `current_status=partial_builds_dizet_selftest_pass_zfitter_diff_fail_topaz0_unbuilt`
   and `current_passes=false` at lines 159-163. The ISR critical review passes
   the scoped evidence artifact only, checks the same status at
   `isr_activation_build_benchmark_critical_review_20260525T.md:25-33` and
   lines 65-66, and states it does not authorize Phase 4b or downstream physics
   results at lines 27-33.

7. **All authorization flags are false.** The markdown authorization table sets
   the requested Phase 4b, 10 percent validation, AN/PDF, human gate, Phase 4c,
   full unblinding, fit, cross-section, event-shape/thrust, local lepton,
   `R_l`, `Gamma_l`, `N_nu`, local alpha_s, alpha_s, and final alpha_s flags to
   `false` at
   `PHASE4B_INPUT_RECOVERY_READINESS_ROLLUP_20260525T0125Z.md:50-85`. The JSON
   authorization block sets the same class of flags false at
   `phase4b_input_recovery_readiness_rollup_20260525T0125Z.json:50-83`. My pixi
   guard counted `authorization_count 34` and `true_values []`.

8. **Provenance labels are restricted to the exact allowed set.** The markdown
   lists only `measured_from_archived_data`, `measured_from_MC`,
   `published_external_input`, and `theory_input` at
   `PHASE4B_INPUT_RECOVERY_READINESS_ROLLUP_20260525T0125Z.md:91-99`. The JSON
   allowed and used lists are at
   `phase4b_input_recovery_readiness_rollup_20260525T0125Z.json:27-37`. My
   pixi guard reported `used_subset_ok True` and
   `blocker_labels_subset_ok True`.

9. **Table 21 remains validation-only and is not used as an input.** The
   markdown says EP-99-104 Table 21 is not used for tuning, calibration,
   luminosity mapping, efficiency/correction choice, covariance construction,
   benchmark selection, or fit input at
   `PHASE4B_INPUT_RECOVERY_READINESS_ROLLUP_20260525T0125Z.md:100-102`. The JSON
   sets all seven Table 21 use flags false at
   `phase4b_input_recovery_readiness_rollup_20260525T0125Z.json:39-47`. The
   ISR artifact also states Table 21 was not used for benchmarking or fit input
   at `isr_activation_build_benchmark_20260525T.md:84-89`, and the Ref. 41
   artifact states Table 21 was not used for covariance construction or fit
   input at `ref41_covariance_package_recovery_20260525T.md:128-132`.

10. **No banned full Ref. 41 extracted text/page output product is tracked.**
    The Ref. 41 cache manifest says full extracted text/page derivatives and
    raw third-party content are not committed, page JSON cache paths are empty,
    and six full extraction derivatives were removed from repo tracking
    (`ref41_extracted_cache_manifest_20260525T.json:2-10` and `:121-123`). The
    boundary fixer log records that `git ls-files` no longer lists the six full
    extracted text/page derivatives at
    `fixer_ref41_covariance_package_boundary_20260525T.md:23-28`. My repository
    search found only the compact cache manifest matching the broad
    `ref41*extract*` pattern, and the pixi guard reported
    `banned_ref41_tracked_candidates []`.

11. **No Phase 4b execution product was created by this rollup.** The markdown
    opening states the rollup is status aggregation only and does not run 10
    percent validation, update AN/PDF files, run fits, derive cross sections,
    prepare a human gate, authorize Phase 4c/full unblinding, or quote physics
    results at
    `PHASE4B_INPUT_RECOVERY_READINESS_ROLLUP_20260525T0125Z.md:6-13`. The JSON
    process limitations set `rollup_only`, `no_phase4b_execution_performed`,
    `no_local_fit_performed`, `no_cross_sections_derived`,
    `no_analysis_note_or_pdf_update`, and `no_final_physics_result` at
    `phase4b_input_recovery_readiness_rollup_20260525T0125Z.json:17-22`.
    The executor log says the guard checked zero banned extracted products and
    34 of 34 authorization flags false at
    `executor_input_recovery_readiness_rollup_20260525T0125Z.md:25-29`.

## Regression Checklist

| Check | Result |
| --- | --- |
| Validation test failures without 3 documented remediation attempts? | No trigger. The rollup does not run validation tests; it blocks execution. |
| Any single systematic > 80 percent of total uncertainty? | Not applicable. No systematic budget or result is computed. |
| GoF toy distribution inconsistent with observed chi2? | Not applicable. No fit, GoF, toy distribution, or chi2 is produced. |
| Flat-prior gate excluding > 50 percent of bins? | Not applicable. No bin gate or measurement fit is run. |
| Tautological comparison presented as independent validation? | No. Table 21 and selected-count residuals remain forbidden as calibration/input sources, with all use flags false. |
| Visually identical distributions that should be independent? | Not applicable. No figures or distributions are produced. |
| Result with > 30 percent relative deviation from a well-measured reference? | Not applicable. No local physics result is quoted. |
| Binding commitments silently replaced? | No. The anti-circular blockers remain non-passing, Ref. 41 published inputs are not substituted for local covariance, and ISR package self-tests are not substituted for a local ISR-convoluted fit. |
| Fit chi2 identically zero or numerically circular? | Not applicable. No local fit is executed; `local_fit_executed=false`. |

Regression verdict: no regression trigger. This rollup remains a blocking
readiness artifact rather than a Phase 4b execution or unblinding artifact.

## Findings

No Category A findings.

No Category B findings.

No Category C findings.

## Final Verdict

PASS for readiness bookkeeping only.

This PASS does not authorize Phase 4b execution, 10 percent validation,
analysis-note/PDF updates, human-gate presentation, Phase 4c, full unblinding,
local or final fits, cross sections, final physics results, event-shape/thrust
work, local lepton results, local `R_l`, local `Gamma_l`, local `N_nu`, local
alpha_s, alpha_s, or final alpha_s. All six hadronic lineshape blockers remain
non-passing.
