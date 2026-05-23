# Fixer Log: Input Recovery Reproducibility

## 2026-05-23T03:59Z - Targeted Fix

- Ran as a targeted FIXER using `agents/fixer.md` as the governing template.
- Compatibility limitation: repository instructions require subagents to use
  `model: "opus"`, but this tool exposes no opus model selector. Proceeded
  under the available execution model and recorded the limitation here.
- Finding: `analysis_repo_candidates_count` in the local archive recovery
  outputs changed from 114 to 115 when generated analysis documentation/logs
  gained additional search terms. This made an informational count drift for
  irrelevant repo-local artifacts.
- Fix: `phase4_inference/input_recovery/src/local_archive_scan.py` now skips
  `/sandbox/work/jfc` before text term matching. The archive-side auxiliary
  scan remains rooted at `/sandbox/work` but only considers files outside the
  JFC framework/analysis tree. The retained analysis-repo count is fixed at 0
  and the markdown report states the excluded tree instead of reporting a
  changing generated-artifact count.
- Scientific conclusions were not changed: no additional archive-side
  auxiliary documentation was recovered, all blocker statuses remain as before,
  and Phase 4b was not advanced.
- Pixi update: `all` now includes `p4-input-recovery` after Phase 4a expected
  generation and `p4a-check`.
- Verification started with `pixi run p4-input-recovery`, which regenerated
  local recovery outputs with archive-side candidate count 0 and
  `analysis_repo_candidates_count` 0.
- Verification completed:
  - `pixi run p4-input-recovery` passed.
  - `pixi run p4a-check` passed.
  - `pixi run lint-plots` passed with no plotting violations in 13 files.
  - `git diff --check` passed.

## Neighborhood Check

- Checked the surrounding auxiliary-search summary fields and markdown
  rendering. The unstable generated-artifact line was removed from markdown,
  and the remaining archive-side count is tied to the same excluded-tree scan
  boundary used for candidate collection.

## Orchestrator Follow-Up

- Removed volatile `created_utc` fields from the generated local recovery JSON
  outputs after a verification rerun showed the timestamp was the only
  remaining source of output drift.
- Reran `pixi run p4-input-recovery` twice after the change; the second run
  introduced no new differences beyond the intended timestamp-field removal.
- Reran `pixi run p4a-check`, `pixi run lint-plots`, and `git diff --check`;
  all passed.
