# Critical Reviewer Session Log: Hadronic Contracts

Date: 2026-05-24 UTC

Role: critical reviewer

Scope: targeted Phase 4a review of the hadronic covariance contract and ISR model contract.

## Process Notes

- Repository instructions request `model: "opus"` for subagents, but this spawn interface exposes no opus override. I proceeded under the inherited model and recorded the limitation in the review output.
- No dedicated Read tool is available in this interface. I used shell fallbacks for file inspection. `rg` is unavailable locally, so I used `find`, `grep`, `nl`, and `pixi run py` checks.
- I observed pre-existing untracked constructive-review files in `git status --short` and did not modify them.

## Files Read

- `/sandbox/work/jfc/src/agents/critical_reviewer.md`
- `prompt.md`
- `phase4_inference/CLAUDE.md`
- `phase4_inference/4a_expected/outputs/HADRONIC_CONTINUATION.md`
- `phase4_inference/input_recovery/outputs/run_period_source_recovery.md`
- `experiment_log.md`
- `phase4_inference/4a_expected/outputs/HADRONIC_COVARIANCE_CONTRACT.md`
- `phase4_inference/4a_expected/outputs/hadronic_covariance_contract.json`
- `phase4_inference/src/p4a_hadronic_covariance_contract.py`
- `phase4_inference/4a_expected/outputs/HADRONIC_ISR_MODEL_CONTRACT.md`
- `phase4_inference/4a_expected/outputs/hadronic_isr_model_contract.json`
- `phase4_inference/src/p4a_hadronic_isr_model_contract.py`
- `phase4_inference/src/check_expected_artifact.py`
- `phase4_inference/src/aleph_ep_99_104_inputs.py`
- `pixi.toml`

## Commands Run

- `wc -l` on context, contract, script, and pixi files.
- `nl -ba` on context, contract, script, checker, and pixi files for line-referenced review evidence.
- `grep` searches for contract integration, opus limitation records, executor log entries, and bare `print(` usage.
- `pixi run py -m json.tool phase4_inference/4a_expected/outputs/hadronic_covariance_contract.json`
- `pixi run py -m json.tool phase4_inference/4a_expected/outputs/hadronic_isr_model_contract.json`
- `pixi run py -m py_compile phase4_inference/src/p4a_hadronic_covariance_contract.py phase4_inference/src/p4a_hadronic_isr_model_contract.py phase4_inference/src/check_expected_artifact.py`
- `pixi run p4a-check`
- `pixi run py - <<'PY' ...` summaries for matrix validation and markdown/JSON consistency checks.

## Review Outcome

I found one Category B issue: `check_expected_artifact.py` requires and sanity-checks the ISR contract but does not require or sanity-check the covariance contract. The covariance generation task is present in `pixi.toml`, including the `p4a` and `all` chains, but the Phase 4a checker would not catch missing or stale covariance contract outputs.

No Category A issues were found in the contract content. The contracts correctly keep final hadronic lineshape results blocked, keep the ambiguous beam-energy convention inactive, present ISR as toy-only, and maintain source traceability for the preparation-contract scope.

Review output written to:
`phase4_inference/4a_expected/review/critical/hadronic_contracts_critical_review_20260524T.md`
