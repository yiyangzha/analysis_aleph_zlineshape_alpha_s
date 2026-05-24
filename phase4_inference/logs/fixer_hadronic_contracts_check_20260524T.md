# Fixer Session: Hadronic Contracts Check

## 2026-05-24T12:01:41Z

- Finding: Category B from `phase4_inference/4a_expected/review/critical/hadronic_contracts_critical_review_20260524T.md`; `p4a-check` required and sanity-checked the ISR contract but did not require or validate the hadronic covariance contract, so stale or missing covariance outputs could pass Phase 4a.
- Process limitation: repository instructions request subagents with `model: "opus"`, but this spawn interface exposes no opus override. This fixer proceeded under the inherited model and records the limitation here, in `experiment_log.md`, and in the final response.
- Fix: updated `phase4_inference/src/check_expected_artifact.py` to require `HADRONIC_COVARIANCE_CONTRACT.md` and `hadronic_covariance_contract.json`, parse the JSON, and validate executive status, final-result guards, active preparation-only selected-count and luminosity covariances, expected dimensions, inactive/ambiguous beam-energy status, and missing/blocking correction/background, Ref. 41, and final corrected cross-section covariance statuses.
- Neighborhood check: added the markdown covariance artifact to the existing forbidden-result scan and required key blocked-status phrases, matching the ISR contract guard style in the same checker.
- Verification passed: `pixi run py -m py_compile phase4_inference/src/check_expected_artifact.py`, `pixi run p4a-check`, `pixi run p4b-check`, and `git diff --check`.
