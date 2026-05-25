# Critical Reviewer Session Log: Ref. 41 Covariance Package Recovery

Date: 2026-05-25 UTC  
Session: `critical_reviewer_ref41_covariance_package_recovery_20260525T`

## Process Notes

- Role: Critical Reviewer for the targeted Phase 4b input-recovery artifact
  `ref41_covariance_package_recovery_20260525T`.
- Repository instructions require subagents/reviewers to use `model: "opus"`,
  but this API does not expose an opus model option. This review cannot claim
  opus compliance. I did not soften the review because of this limitation.
- The Read tool is not exposed in this interface. I used non-mutating full-file
  shell reads where practical and pixi-managed structured checks for JSON/CSV
  consistency. The local environment also reports `rg` unavailable in the
  reviewed artifacts, so shell fallbacks were used for narrow searches.
- Read the defined critical reviewer role from
  `/sandbox/work/jfc/src/agents/critical_reviewer.md` and applied its
  evidence-based, adversarial review standard.
- Read methodology inputs: `methodology/06-review.md`,
  `methodology/03-phases.md`, `methodology/03a-orchestration.md`, and
  `conventions/extraction.md`.
- Read target markdown, JSON, plan, executor log, derived-table files, prior
  blocker artifacts/reviews, the Phase 4b readiness rollup, and
  `experiment_log.md`.

## Checks Performed

- Verified CDS provenance evidence from the local downloaded CDS record:
  record 647436 identifies `CERN-ALEPH-99-086` and
  `CERN-ALEPH-PHYSIC-99-033`.
- Verified extracted Ref. 41 text includes `ALEPH-99/086 PHYSIC-99/033`,
  states the package supplies the full set of line-shape and lepton
  forward-backward asymmetry measurements with systematic errors and
  correlation matrices, and states ZFITTER 6.23.
- Checked the compact 9-parameter and 5-parameter CSV transcriptions against
  the extracted-text evidence at the level needed for the limited claim.
- Ran a pixi-managed structured guard over the JSON and derived covariance
  CSVs. It reported 32/32 authorization booleans false, no unauthorized true
  flags, allowed provenance labels only, no missing derived paths, exact
  covariance formula agreement for both compact matrices, and symmetric
  covariance matrices within floating precision.
- Checked git-tracked derived files. The repository tracks full extracted
  text/page JSON files for `ewnote.ps`, `ewnote1.ps`, and auxiliary
  `xafits.ps`; these range from 40,923 to 93,812 bytes and go beyond the
  stated small-derived-table boundary.

## Outcome

- Wrote review artifact:
  `phase4_inference/input_recovery/review/critical/ref41_covariance_package_recovery_critical_review_20260525T.md`.
- Verdict: ITERATE.
- Blocking item: Category B. Remove or untrack full extracted text/page JSON
  files from repository outputs, or replace them with a minimal derived
  evidence package and keep full extracted text only in `/tmp`/external cache.
