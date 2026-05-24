# Critical Reviewer Session Log: Hadronic Contracts Re-Review

Date: 2026-05-24 UTC

Reviewer: fresh critical re-reviewer

Fix commit reviewed: `7a92f7b fix(phase4a): validate hadronic covariance contract`

## Process Notes

- Repository instructions request subagents with `model: "opus"`, but this spawn interface exposes no opus override. I could not set or verify an opus model override.
- No dedicated Read tool is exposed in this interface. I used shell fallbacks to read the targeted files.
- `rg` is unavailable in this environment; direct named-file reads and `grep`/`nl` fallbacks were used.
- I did not modify files outside the requested write scope.

## Files Read Or Inspected

- `phase4_inference/src/check_expected_artifact.py`
- `phase4_inference/4a_expected/outputs/HADRONIC_COVARIANCE_CONTRACT.md`
- `phase4_inference/4a_expected/outputs/hadronic_covariance_contract.json`
- `phase4_inference/4a_expected/outputs/HADRONIC_ISR_MODEL_CONTRACT.md`
- `phase4_inference/4a_expected/outputs/hadronic_isr_model_contract.json`
- `phase4_inference/4a_expected/review/critical/hadronic_contracts_critical_review_20260524T.md`
- `pixi.toml` task lines for `p4a-check`, `p4a-hadronic-isr-model`, and `p4a-hadronic-covariance-contract`
- `git show --unified=80 7a92f7b -- phase4_inference/src/check_expected_artifact.py`

## Commands Run

```bash
git status --short
git rev-parse --show-toplevel
git log --oneline -5
git show --stat --oneline 7a92f7b
pixi run p4a-check
grep -n "p4a-check\|p4a-hadronic-covariance\|p4a-hadronic-isr" pixi.toml
pixi run py -c '... focused covariance-contract JSON inspection ...'
git show --name-only --oneline 7a92f7b
git show --unified=80 7a92f7b -- phase4_inference/src/check_expected_artifact.py
nl -ba phase4_inference/src/check_expected_artifact.py
pixi run py - <<'PY'
... in-memory negative checks of require_covariance_contract ...
PY
```

`pixi run p4a-check` passed with the checker message `Phase 4a forbidden-result consistency check passed`.

The in-memory negative checks confirmed `require_covariance_contract` raises on:
- `final_fit_unblocked = True`
- a true `no_final_results` guard
- missing selected-count non-final scope text
- a missing required source carrying a matrix
- inactive beam-energy matrix marked PSD-applicable

## Outcome

The previous Category B blocker is resolved. The targeted re-review passes with no Category A or Category B findings. This does not approve final physics results.
