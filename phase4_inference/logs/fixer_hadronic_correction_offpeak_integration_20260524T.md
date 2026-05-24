# Fixer Session: Hadronic Correction/Off-Peak Integration

## 2026-05-24 UTC

- Fixer role started from `/sandbox/work/jfc/src/agents/fixer.md` for the
  targeted Phase 4a reproducibility/check integration of the newly committed
  hadronic correction/background and off-peak acceptance contracts.
- Process limitation: repository instructions request analysis subagents with
  `model: "opus"`, but this spawn interface exposes no opus model override.
  This fixer proceeded under the inherited model.
- Scope understood: add named pixi tasks for
  `phase4_inference/src/p4a_hadronic_correction_contract.py` and
  `phase4_inference/src/p4a_hadronic_offpeak_acceptance.py`; wire both into
  `p4a` and `all` after the prior hadronic diagnostics and before
  `write_hadronic_continuation.py`/`check_expected_artifact.py`; update
  `phase4_inference/src/check_expected_artifact.py` to require both markdown
  and JSON artifacts and fail stale/wrong final-use states.
- Resolution: added `p4a-hadronic-correction-contract` and
  `p4a-hadronic-offpeak-acceptance` tasks; extended `p4a` and `all`; added
  checker constants, file-existence requirements, JSON loads, final-flag
  guards, correction-contract status checks, off-peak-contract status checks,
  anti-tautology checks, forbidden-result scans, and markdown phrase checks.
- Verification passed:
  `pixi run py -m py_compile phase4_inference/src/check_expected_artifact.py`,
  `pixi run p4a-hadronic-correction-contract`,
  `pixi run p4a-hadronic-offpeak-acceptance`, `pixi run p4a-check`,
  `pixi run p4b-check`, and `git diff --check`.
- The two contract-generation verification tasks only changed regenerated
  `created_utc` fields in their JSON outputs. Those verification side effects
  were restored so the committed fix remains limited to the requested files.
