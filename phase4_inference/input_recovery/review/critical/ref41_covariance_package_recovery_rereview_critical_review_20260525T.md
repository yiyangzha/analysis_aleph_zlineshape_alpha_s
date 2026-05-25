# Critical Re-review: Ref. 41 Covariance Package Recovery Boundary Fix

Date: 2026-05-25 UTC  
Reviewer role: Critical Reviewer  
Artifact:
`phase4_inference/input_recovery/outputs/ref41_covariance_package_recovery_20260525T.md`  
Machine-readable artifact:
`phase4_inference/input_recovery/outputs/ref41_covariance_package_recovery_20260525T.json`  
Previous review:
`phase4_inference/input_recovery/review/critical/ref41_covariance_package_recovery_critical_review_20260525T.md`  
Fixer log:
`phase4_inference/input_recovery/logs/fixer_ref41_covariance_package_boundary_20260525T.md`

## Review Scope

This is a post-ITERATE critical re-review of Category B finding B1 only, plus
the requested guard checks around the fixed Ref. 41 recovery package. It is not
a full Phase 4b AN/PDF, 10 percent validation, human-gate, Phase 4c, or final
physics-results review.

Process limitation: repository instructions require subagents and reviewers to
use `model: "opus"`, but this API does not expose opus to the orchestrator or
reviewer surface. This re-review cannot claim opus compliance. I did not soften
the review standard because of this limitation.

Tool limitation: this interface exposes no dedicated Read tool. I used
non-mutating full-file shell fallbacks and pixi-managed structured JSON checks;
`rg` is unavailable locally, so scoped searches used `grep`.

## Evidence Checked

- B1 is resolved at the git-tracking boundary. `git ls-files
  phase4_inference/input_recovery/outputs/ref41_covariance_package_20260525T`
  lists 12 tracked files, and none are
  `ewnote.ps.extracted_text.txt`, `ewnote.ps.extracted_pages.json`,
  `ewnote1.ps.extracted_text.txt`, `ewnote1.ps.extracted_pages.json`,
  `xafits.ps.extracted_text.txt`, or `xafits.ps.extracted_pages.json`. The
  fixed directory listing contains only compact manifests, inventories, and
  CSVs; sizes range from 208 bytes to 5605 bytes for the compact files, with no
  full extracted text/page artifacts present.
- The fixed JSON `derived_file_paths` contains only existing compact repo
  outputs. A pixi-managed structured check found 12 `derived_file_paths`
  entries, 0 missing paths, and 0 banned full extraction filenames. The JSON
  lines that define the fixed list are
  `ref41_covariance_package_recovery_20260525T.json:211-223`; the compact cache
  manifest is included at line 223.
- The exact banned filenames are not retained in the fixed machine-readable
  outputs. A scoped search over the fixed markdown, fixed JSON, source
  manifest, compact cache manifest, and fixer log returned no matches for the
  six banned exact filenames. The old critical review still contains those
  names as audit context, which is acceptable and not a repo-output claim.
- The compact cache manifest records non-repository cache paths without
  embedding full extraction content. It states the purpose is a compact
  manifest that "does not embed full extracted text or page JSON" at
  `ref41_extracted_cache_manifest_20260525T.json:4`, sets
  `cache_dir` to `/tmp/ref41_covariance_package_20260525T` at line 7, sets
  `page_json_cache_paths` to `[]` at line 9, and marks every listed cache file
  with `repo_committed=false` and `content_embedded_in_repo=false`
  (`ref41_extracted_cache_manifest_20260525T.json:16-116`). The structured
  check counted 12 cache entries, 0 paths outside `/tmp/ref41_covariance_package_20260525T`,
  0 entries marked committed/embedded, and 0 banned exact filenames.
- The source manifest keeps the same boundary. It records
  `repo_full_extracted_text_or_page_json_committed=false` at
  `source_manifest.json:86`, lists full extracted text cache paths only under
  `/tmp/ref41_covariance_package_20260525T` at `source_manifest.json:87-91`,
  and has `full_extracted_page_json_cache_paths=[]` at line 92.
- The physics/source claim remains conservative. The markdown states that the
  recovered material is a published external covariance/input package, not a
  reviewed local compact-archive covariance
  (`ref41_covariance_package_recovery_20260525T.md:27-32`). The JSON keeps
  `blocker_verdict.current_status =
  "ref41_published_fit_and_input_correlation_package_recovered_local_covariance_not_constructable"`
  and `current_passes=false`
  (`ref41_covariance_package_recovery_20260525T.json:252-253`). The same
  status is repeated in the markdown at
  `ref41_covariance_package_recovery_20260525T.md:187-190`.
- All authorization flags remain false. The markdown authorization table keeps
  Phase 4b execution, 10 percent validation, AN/PDF update, human gate,
  Phase 4c, full unblinding, final results, cross sections, fits,
  event-shape/thrust path, local lepton quantities, local alpha_s, alpha_s,
  and final alpha_s false (`ref41_covariance_package_recovery_20260525T.md:142-173`).
  The JSON authorization block contains 32 booleans
  (`ref41_covariance_package_recovery_20260525T.json:32-63`); the structured
  check found 32 false and 0 non-false.
- Table 21 remains validation-only. The markdown says EP-99-104 Table 21 was
  not used for tuning, calibration, luminosity mapping, efficiency/correction
  choice, covariance construction, or fit input
  (`ref41_covariance_package_recovery_20260525T.md:128-132`). The JSON
  `table21_policy` records `role="validation_only"` and all six use flags as
  false (`ref41_covariance_package_recovery_20260525T.json:65-72`).
- Provenance labels remain in the allowed set. The JSON allowed labels are
  `measured_from_archived_data`, `measured_from_MC`,
  `published_external_input`, and `theory_input`
  (`ref41_covariance_package_recovery_20260525T.json:21-26`). Used labels are
  only `measured_from_archived_data` and `published_external_input`
  (`ref41_covariance_package_recovery_20260525T.json:27-30`), and the structured
  check found 0 labels outside the allowed set.
- Plotting review is not applicable to this focused recovery artifact: no new
  figures or AN/PDF rendering products are produced or reviewed here.
- The experiment log entry for the boundary fixer records the same scope guard:
  the six full extraction derivatives were removed from git tracking, the
  compact non-repo cache manifest was added, `current_passes=false` remains,
  and no Phase 4b/human-gate/Phase 4c/unblinding/final-result authorization was
  produced.

## Findings

### Category A

None.

### Category B

None.

### Category C

None.

## B1 Re-review

Previous Category B finding B1 required removing the six full extracted
text/page derivatives from tracked repo outputs, keeping full extraction
material only in `/tmp` or another non-repository cache, retaining checksums and
source provenance, and committing only compact derived tables/inventories/
manifests/summaries.

Status: resolved.

Evidence: `git ls-files` for the Ref. 41 output directory no longer lists any
of the six banned files; the fixed JSON has 12 existing compact
`derived_file_paths` and 0 banned paths; the compact cache manifest lists only
outside-repo `/tmp` cache paths and marks all entries as not committed and not
embedded.

## Regression Checklist

- Validation test failures without three documented remediation attempts: not
  applicable; no validation test was run in this boundary fix.
- Any single systematic > 80 percent of total uncertainty: not applicable; no
  systematic budget or physics uncertainty result was produced.
- GoF toy distribution inconsistent with observed chi2: not applicable; no fit
  or GoF toy was produced.
- Flat-prior gate excluding > 50 percent of bins: not applicable; no bin-gate
  procedure was run.
- Tautological comparison presented as independent validation: no. Table 21
  remains validation-only and explicitly forbidden as tuning, calibration,
  luminosity mapping, efficiency/correction choice, covariance construction,
  or fit input.
- Visually identical distributions that should be independent: not applicable;
  no figures or distributions were produced.
- Result with > 30 percent relative deviation from a well-measured reference:
  not applicable; no local physics result was produced.
- Binding commitments silently replaced: no. The fixed package preserves the
  non-passing local covariance status and does not replace it with published
  external Ref. 41 fit/input correlations.
- Fit chi2 identically zero or within numerical precision: not applicable; no
  local fit was run.

Regression verdict: no regression trigger.

## Verdict

PASS.

This PASS applies only to the corrected Ref. 41 recovery evidence and the B1
extraction-boundary fix. It does not authorize Phase 4b execution, 10 percent
validation, analysis-note/PDF update, human gate, Phase 4c, full unblinding,
final fits, cross sections, event-shape/thrust path, local lepton results,
local `R_l`, local `Gamma_l`, local `N_nu`, local alpha_s, alpha_s, or final
alpha_s.
