# Ref41 Covariance Package Boundary Fixer Log

Session: `fixer_ref41_covariance_package_boundary_20260525T`

## Start

- Role definition: `/sandbox/work/jfc/src/agents/fixer.md`.
- Review finding: Category B B1 in `phase4_inference/input_recovery/review/critical/ref41_covariance_package_recovery_critical_review_20260525T.md`.
- Model limitation: repository instructions require subagents to use `model: "opus"`, but this API does not expose opus to the orchestrator. This fixer records the limitation explicitly and does not soften review or verification standards because of it.
- Finding restatement: six full extracted text/page JSON files from ALEPH Ref. 41 were committed under repo outputs. Fixed means removing those files from git-tracked outputs, keeping only compact derived tables/manifests/summaries, and recording full extraction cache provenance outside the repo.
- Scope guard: keep blocker status `ref41_published_fit_and_input_correlation_package_recovered_local_covariance_not_constructable`, keep `current_passes=false`, keep all authorization flags false, do not authorize Phase 4b, human gate, Phase 4c, unblinding, final fits, local lepton quantities, local alpha-s, or alpha-s.

## Fix

- Removed the six full extracted text/page derivative files from git tracking with `git rm`.
- Added a compact cache manifest at `phase4_inference/input_recovery/outputs/ref41_covariance_package_20260525T/ref41_extracted_cache_manifest_20260525T.json`. It records `/tmp/ref41_covariance_package_20260525T` cache paths, existence, sizes, and checksums without embedding full extracted text or page JSON.
- Updated the recovery markdown to state that full extracted text/page JSON is not a committed machine-readable repo output and must remain in `/tmp` or another external cache if regenerated.
- Updated the recovery JSON so `derived_file_paths` lists only existing compact derived repo files plus the compact cache manifest.
- Updated `source_manifest.json` so the cache policy excludes full extracted text/page derivatives from repo outputs.

## Neighborhood Check

- Checked the surrounding machine-readable output list and source-cache policy rather than only deleting files. The compact tables, covariance CSVs, source manifest, blocker verdict, Table 21 validation-only policy, and authorization guards were left unchanged except for the extraction-boundary metadata.

## Verification

- `git ls-files phase4_inference/input_recovery/outputs/ref41_covariance_package_20260525T` no longer lists the six full extracted text/page derivatives.
- Pixi-managed JSON guard passed: blocker status/pass unchanged, all authorization flags false, provenance labels allowed, every repo `derived_file_paths` entry exists and is compact, banned extraction derivatives are not tracked as repo output paths or referenced by updated machine-readable outputs, extracted cache references point outside the repo, and no final physics product is authorized.
- `git diff --check` passed.
- Audit note: the original critical review file still contains the reviewed filenames as finding text. The updated output artifacts and tracked output path list no longer retain those files or list them as committed derivatives.
