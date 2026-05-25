# Critical Review: Ref. 41 Covariance Package Recovery Extension

Date: 2026-05-25 UTC  
Reviewer role: Critical Reviewer  
Artifact:
`phase4_inference/input_recovery/outputs/ref41_covariance_package_recovery_20260525T.md`  
Machine-readable artifact:
`phase4_inference/input_recovery/outputs/ref41_covariance_package_recovery_20260525T.json`

## Review Scope

This is a focused critical review of the Ref. 41 covariance/input package
recovery extension only. It is not a full Phase 4b AN/PDF, plot, BibTeX,
10 percent validation, human-gate, Phase 4c, or final-results review.

Process limitation recorded: repository instructions require subagents and
reviewers to use `model: "opus"`, but this API does not expose an opus model
option. This review therefore cannot claim opus compliance. I did not soften
the review standard because of this limitation.

Tooling limitation recorded: the Read tool is not exposed in this interface.
I used non-mutating full-file shell fallbacks where practical and
pixi-managed structured checks for JSON/CSV consistency. This limitation does
not soften the review.

## Evidence Checked

- Exact source identity is supported. The local CDS record downloaded to
  `/tmp/ref41_covariance_package_20260525T/cds_record.html` contains canonical
  record URL `https://cds.cern.ch/record/647436` and report identifiers
  `CERN-ALEPH-99-086` and `CERN-ALEPH-PHYSIC-99-033` at CDS HTML lines 32,
  96, 98, and 215. The source manifest records the same CDS record and
  attached files with HTTP 200, byte counts, checksums, and `/tmp` paths at
  `source_manifest.json:6-29`, `:31-42`, and `:44-68`.
- The recovered Ref. 41 package semantics are supported by the extracted text:
  `ewnote.ps.extracted_text.txt:2` identifies `ALEPH-99/086 PHYSIC-99/033`,
  says it supplies the full line-shape and lepton forward-backward asymmetry
  measurements with systematic errors and correlation matrices, and states
  that the results use ZFITTER 6.23.
- Extraction limitations are accurately stated in the artifact. The markdown
  says PostScript text was extracted by a Python literal-string extractor, not
  layout-preserving OCR, and that large matrices are inventoried but not
  activated (`ref41_covariance_package_recovery_20260525T.md:78-86`). The
  inventory repeats `text_extracted_not_layout_certified` and
  `inventory_only_large_matrices_not_activated` for the large input/correlation
  tables (`recovered_table_matrix_inventory.json:3-16`).
- The compact published-fit package is internally consistent for the limited
  claim. The 9-parameter fit CSV has nine parameters with central values and
  total errors (`ref41_zfitter623_9_parameter_fit_results.csv:1-10`) and a
  9x9 correlation table (`ref41_zfitter623_9_parameter_correlation.csv:1-10`).
  The 5-parameter fit CSV has five parameters (`ref41_zfitter623_5_parameter_fit_results.csv:1-6`)
  and a 5x5 correlation table (`ref41_zfitter623_5_parameter_correlation.csv:1-6`).
  My pixi-managed check recomputed each derived covariance as
  `rho_ij * sigma_i * sigma_j`: max formula delta was 0.0 for both the 9- and
  5-parameter covariance CSVs, and max symmetry deltas were
  `1.08e-19` and `1.36e-20`.
- The artifact does not overclaim the published fit covariance as a local
  compact-archive likelihood covariance. The markdown says the recovered
  material is a published external covariance/input package, not a reviewed
  local compact-archive covariance (`ref41_covariance_package_recovery_20260525T.md:27-32`),
  and the blocker comparison explicitly marks local covariance, exact local
  period/luminosity mapping, and non-circular hadronic likelihood input as
  non-passing (`ref41_covariance_package_recovery_20260525T.md:104-114`).
- The required non-passing status is justified. The JSON sets
  `sufficient_for_non_circular_hadronic_lineshape_likelihood=false`,
  `current_status="ref41_published_fit_and_input_correlation_package_recovered_local_covariance_not_constructable"`,
  and `current_passes=false`
  (`ref41_covariance_package_recovery_20260525T.json:237-246`). The markdown
  repeats the same status and `current_passes=false`
  (`ref41_covariance_package_recovery_20260525T.md:173-186`).
- Authorization remains closed. The markdown authorization table sets Phase 4b
  execution, 10 percent validation, AN/PDF update, human gate, Phase 4c, full
  unblinding, final results, cross sections, fits, event-shape/thrust path,
  local lepton results, local `R_l`, local `Gamma_l`, local `N_nu`, local
  alpha-s, and final alpha-s flags false
  (`ref41_covariance_package_recovery_20260525T.md:130-161`). The JSON has
  the same false authorization block (`ref41_covariance_package_recovery_20260525T.json:27-60`).
  My pixi-managed guard counted 32 false authorization booleans out of 32, with
  no true authorization flags.
- Table 21 anti-circularity is preserved. The markdown says EP-99-104 Table
  21 was not used for tuning, calibration, luminosity mapping,
  correction/efficiency choice, covariance construction, or fit input
  (`ref41_covariance_package_recovery_20260525T.md:116-122`). The JSON
  `table21_policy` sets the corresponding flags false
  (`ref41_covariance_package_recovery_20260525T.json:61-68`). Narrow grep over
  the target plan/log/artifact/JSON found Table 21 only in the artifact policy
  block and JSON policy block, not as an input-use procedure.
- Provenance labels are within the allowed vocabulary. The JSON allowed list
  is exactly `measured_from_archived_data`, `measured_from_MC`,
  `published_external_input`, and `theory_input`; used labels are only
  `measured_from_archived_data` and `published_external_input`
  (`ref41_covariance_package_recovery_20260525T.json:17-26`). My structured
  check confirmed the used labels are a subset of the allowed labels.

## Findings

### Category A

None.

### Category B

**B1. Full extracted text/page JSON files are committed despite the stated
small-derived-table boundary.**

The artifact claims raw third-party files stayed in `/tmp` and that only
"small derived text/tables" were written to repository outputs
(`ref41_covariance_package_recovery_20260525T.md:56-58`). The executor plan
also scoped repository outputs to "small derived JSON/CSV inventories" and
explicitly said not to place large raw third-party downloads in the repository
(`plan_ref41_covariance_package_recovery_20260525T.md:48-51`). However,
`git ls-files phase4_inference/input_recovery/outputs/ref41_covariance_package_20260525T`
shows six tracked full extracted text/page files:
`ewnote.ps.extracted_text.txt`, `ewnote.ps.extracted_pages.json`,
`ewnote1.ps.extracted_text.txt`, `ewnote1.ps.extracted_pages.json`,
`xafits.ps.extracted_text.txt`, and `xafits.ps.extracted_pages.json`. File
sizes are 40,923 to 93,812 bytes; the auxiliary `xafits.ps.extracted_text.txt`
alone is 88,051 bytes. The JSON also lists these as derived file paths at
`ref41_covariance_package_recovery_20260525T.json:197-213`, and the markdown
lists "Extracted text/page JSON files" as machine-readable outputs at
`ref41_covariance_package_recovery_20260525T.md:188-201`.

This is too close to committing raw third-party content and exceeds the
executor's intended small-derived-table boundary. It does not change the
physics verdict, but it must be fixed before PASS. Keep the full extracted
text/page JSON only in `/tmp` or another non-repository cache, retain checksums
and source provenance in the manifest, and commit only minimal derived
tables/inventories/snippets needed to audit the limited claim. If the project
intends to keep full extracted text in-repo, the artifact must explicitly
justify that redistribution boundary and update the source-cache policy; the
current artifact does neither.

### Category C

None.

## Regression Checklist

- Validation test failures without three documented remediation attempts: not
  applicable; this input-recovery artifact ran no validation test.
- Any single systematic > 80 percent of total uncertainty: not applicable; no
  systematic budget or physics uncertainty result was produced.
- GoF toy distribution inconsistent with observed chi2: not applicable; no fit
  or GoF toy was produced.
- Flat-prior gate excluding > 50 percent of bins: not applicable; no bin-gate
  procedure was run.
- Tautological comparison presented as independent validation: not introduced.
  Table 21 remains validation-only and forbidden as tuning/calibration/
  covariance/fit input.
- Visually identical distributions that should be independent: not applicable;
  no figures or distributions were produced.
- Result with > 30 percent relative deviation from a well-measured reference:
  not applicable; no local physics result was produced.
- Binding commitments silently replaced: not introduced by this extension.
  The artifact preserves the non-passing local-covariance status and does not
  replace it with published external fit covariance.
- Fit chi2 identically zero or within numerical precision: not applicable; no
  local fit was run.

## Verdict

ITERATE.

The scoped physics/status claim is narrowly correct: the exact Ref. 41 CDS
package was recovered as published external fit/input correlation evidence,
and `current_passes=false` is justified because local compact-archive
covariance remains not constructable. However, Category B finding B1 must be
fixed before PASS.

This ITERATE verdict does not authorize Phase 4b execution, 10 percent
validation, AN/PDF update, human gate, Phase 4c, full unblinding, final fits,
cross sections, event-shape/thrust path, local lepton results, local `R_l`,
local `Gamma_l`, local `N_nu`, local alpha-s, alpha-s, or any final result.
