# Critical Review: Period/Luminosity Mapping Extension

Date: 2026-05-25 UTC  
Reviewer role: Critical Reviewer  
Artifact:
`phase4_inference/input_recovery/outputs/period_luminosity_mapping_extension_20260525T0145Z.md`  
JSON sidecar:
`phase4_inference/input_recovery/outputs/period_luminosity_mapping_extension_20260525T0145Z.json`

## Process Limitation

Repository instructions require review subagents to use `model: "opus"`.
This API does not expose opus to the orchestrator or reviewer, so this review
cannot claim opus-subagent compliance. This limitation is recorded here and in
the session log. It does not soften the blocker standard or the review
classification.

No LEP RAG/corpus MCP interface or dedicated Read tool was exposed in this
session. I used the critical reviewer definition, local methodology files,
the extraction convention, the experiment log, the target artifact/JSON,
derived diagnostics, executor plan/log, the prior period/luminosity
artifact/review, and the latest readiness rollup available on disk.

## Verdict

PASS for the scoped source-audit artifact.

This PASS is only for the targeted period/luminosity mapping source audit. It
does not authorize Phase 4b execution, 10 percent validation, unblinding,
local fits, cross sections, final results, local lepton quantities, local
`R_l`, local `Gamma_l`, local `N_nu`, local `alpha_s`, or any alpha-s result.

## Evidence Checks

1. **New evidence is reported honestly.** The artifact states that the new
   useful evidence is the 2025 FCC Physics Workshop ALEPH-to-EDM4hep deck and
   local metadata overlap diagnostics, while no official compact ROOT
   filename/`RunNo`/year/`Energy` to EP-99-104 Table 4 luminosity-denominator
   mapping was recovered. Evidence: markdown lines 10-17 identify the new
   deck/diagnostic and the unrecovered exact mapping; lines 63-84 describe the
   2025 deck as Mini-DST/run-record preservation context only; lines 121-143
   list what is new and what remains unproven. The JSON records the same new
   evidence in `prior_comparison.new_evidence` and unrecovered items in
   `still_unproven` at lines 172-186.

2. **The blocker remains nonpassing.** The markdown sets
   `exact_local_period_and_luminosity_denominator_mapping.current_status =
   "blocked_exact_mapping_not_recovered"` and `current_passes = false` at
   lines 19-24. The JSON sets the same values at lines 13-16 and the guard
   report repeats `blocker_status = "blocked_exact_mapping_not_recovered"`,
   `blocker_current_passes = false` at guard lines 2-4.

3. **No luminosity, archive fraction, correction, or Table 21 input is
   inferred from counts.** The JSON blocker guard has
   `luminosity_derived_from_counts=false`,
   `table21_used_for_mapping_or_correction=false`, and
   `archive_fraction_used_for_mapping_or_correction=false` at lines 23-25.
   The diagnostic JSON independently sets `luminosity_derived_from_counts=false`
   at line 13 and `table21_used_for_mapping_or_correction=false` at line 115.
   The markdown says Table 21 remains validation-only and was not used for
   tuning, calibration, luminosity mapping, correction choice, covariance,
   benchmark selection, or fit input at lines 183-185.

4. **Run-overlap diagnostics are not promoted into mapping proof.** The
   artifact labels both source-mentioned subsets `candidate_only_not_activated`
   at markdown lines 104-107. It then states the local counts do not match
   source subset counts and that the sources do not provide a conversion to
   local compact ROOT files, run records, Table 4 rows, luminosity denominators,
   archive fractions, or selection contracts at lines 114-119. The diagnostic
   JSON uses the same interpretation for the 89 GeV subset at lines 20-22 and
   for the 91 GeV subset at lines 65-67.

5. **Source manifest, derived paths, and provenance labels are acceptable.**
   The source manifest exists at
   `phase4_inference/input_recovery/outputs/period_luminosity_mapping_20260525T0145Z/source_manifest.json`
   and records `cache_directory_outside_repo =
   /tmp/aleph_period_lumi_20260525T0145Z` plus
   `large_raw_third_party_files_committed_to_repo=false` at lines 1-4. Each
   source entry records `stored_in_repo=false` at manifest lines 15, 31, 47,
   63, and 79. The derived diagnostic paths exist and are listed in the
   artifact at markdown lines 109-112 and JSON lines 124-125. My independent
   JSON/path check found 12/12 evidence paths present, 22/22 authorization
   booleans false, and provenance used only
   `measured_from_archived_data` and `published_external_input`, both allowed
   by JSON lines 51-60. `find phase4_inference/input_recovery` and
   `git ls-files phase4_inference/input_recovery` found no committed or local
   raw `.pdf`, `.root`, `.ps`, or `.gz` third-party files under
   `phase4_inference/input_recovery`.

6. **Authorization flags are false.** The markdown lists all relevant flags
   false at lines 159-181, including Phase 4b execution/10 percent validation,
   Phase 4c, full unblinding, local fit, final results, cross sections,
   event-shape/thrust, local lepton, local `R_l`, local `Gamma_l`, local
   `N_nu`, local `alpha_s`, and alpha-s. The JSON authorization block sets all
   22 flags false at lines 27-50. The latest readiness rollup remains stricter
   globally: zero of six hadronic lineshape blockers pass and Phase 4b remains
   unauthorized.

7. **Regression checklist.** No regression trigger fires for this scoped
   source audit. There are no validation tests, fits, GoF toys, flat-prior
   gates, result comparisons, systematic totals, or distributions in this
   artifact. The specific reviewed risks are all negative: no luminosity from
   counts, no Table 21 activation, no local fit, no cross sections, no final
   result, and no unblinding. The exact mapping blocker remains nonpassing,
   which preserves rather than bypasses the upstream blocker.

## Category A Findings

None.

## Category B Findings

None.

## Category C Suggestions

None for this scoped artifact.

## Final Classification

PASS.

Again, this PASS is only for the scoped source audit. It does not authorize
Phase 4b execution, 10 percent validation, human-gate presentation, Phase 4c,
unblinding, fits, cross sections, final results, local lepton quantities,
local `R_l`, local `Gamma_l`, local `N_nu`, local `alpha_s`, or alpha-s.
