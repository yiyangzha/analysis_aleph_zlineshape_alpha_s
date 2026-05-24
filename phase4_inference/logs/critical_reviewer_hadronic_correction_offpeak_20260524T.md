# Critical Reviewer Session Log: Hadronic Correction/Off-Peak Contracts

Session: `critical_reviewer_hadronic_correction_offpeak_20260524T`

## Process Limitations

- Repository instructions request subagents with `model: "opus"`, but this spawn interface exposes no opus override. This review proceeded under the inherited model.
- No dedicated Read tool is exposed in this interface. I used shell reads and `pixi run py` checks.
- `rg` is unavailable in the local environment (`/bin/bash: rg: command not found`), so repository discovery used `find`, `grep`, `sed`, `wc`, and `nl`.

## Scope

Reviewed targeted Phase 4a preparation contracts:

- `phase4_inference/4a_expected/outputs/HADRONIC_CORRECTION_CONTRACT.md`
- `phase4_inference/4a_expected/outputs/hadronic_correction_contract.json`
- `phase4_inference/src/p4a_hadronic_correction_contract.py`
- `phase4_inference/4a_expected/outputs/HADRONIC_OFFPEAK_ACCEPTANCE.md`
- `phase4_inference/4a_expected/outputs/hadronic_offpeak_acceptance.json`
- `phase4_inference/src/p4a_hadronic_offpeak_acceptance.py`
- `phase4_inference/src/check_expected_artifact.py`
- relevant `pixi.toml` task entries

Context read:

- `/sandbox/work/jfc/src/agents/critical_reviewer.md`
- `/sandbox/work/jfc/src/methodology/06-review.md` sections 6.3 and 6.4
- `prompt.md`
- `phase4_inference/CLAUDE.md`
- `phase4_inference/4a_expected/outputs/HADRONIC_CONTINUATION.md`
- `phase4_inference/4a_expected/outputs/HADRONIC_APPLICABILITY.md`
- relevant entries from `experiment_log.md`

## Checks Performed

- Read the two markdown contracts and their generator scripts.
- Inspected the JSON contract structure and compared key component counts against markdown coverage.
- Checked anti-tautology and final-result guards in JSON and markdown.
- Checked `pixi.toml` for named tasks and inclusion in `p4a` and `all`.
- Ran `pixi run p4a-check`; it passed.
- Exercised the checker in memory with intentionally bad states:
  - correction activation flag set true,
  - Table 21 correction guard set true,
  - correction executive blocked flag set false,
  - off-peak correction activated in scope,
  - off-peak activation decision changed away from blocked,
  - row-level off-peak correction activated.
  Each mutation raised a `RuntimeError` as expected.
- Searched the reviewed scripts for bare `print(` calls; none were found.

## Key Evidence

- Correction markdown keeps all six published/source-evidence components candidate-only or future-contract-only and blocked for final cross sections.
- Correction JSON guards keep `derive_correction_from_table21_agreement=false`, `derive_correction_from_local_archive_fraction=false`, and `derive_luminosity_from_counts=false`.
- Off-peak markdown reports 27 published Table 4 rows, 12 local candidate rows, and 4 local off-peak rows; all four local off-peak rows remain `missing_local_offpeak_mc`.
- Off-peak JSON guards keep `uses_table21_agreement_for_correction=false`, `uses_archive_fraction_for_correction=false`, `derives_luminosity_from_counts=false`, and `applies_ep_99_104_offpeak_decrease_to_local_archive=false`.
- `pixi.toml` defines `p4a-hadronic-correction-contract` and `p4a-hadronic-offpeak-acceptance`; both are included in `p4a` and `all`.

## Outcome

Wrote review:

- `phase4_inference/4a_expected/review/critical/hadronic_correction_offpeak_critical_review_20260524T.md`

Verdict: PASS for the targeted preparation-contract scope, with no Category A or B blockers. This does not approve final results.
