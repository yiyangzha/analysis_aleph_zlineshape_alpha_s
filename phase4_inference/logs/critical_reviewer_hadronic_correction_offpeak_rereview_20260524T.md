# Critical Reviewer Session Log: Hadronic Correction/Off-Peak Re-Review

Date: 2026-05-24 UTC

Scope: targeted fresh critical re-review after fix commit `6f8e91c` for the previous constructive Category B finding on phase-transition guards in the hadronic correction/background and off-peak acceptance preparation contracts.

## Process Notes

- Repository instructions request subagents with `model: "opus"`, but this spawn interface exposes no opus model override. I proceeded under the available interface and record this limitation.
- No dedicated Read tool is exposed in this interface. I used complete shell reads for the target files where needed.
- `rg` is not installed in this environment. I used grep-style shell fallbacks for phrase and line checks.
- I did not modify files outside the requested write scope.

## Files Read Or Checked

- `phase4_inference/4a_expected/review/constructive/hadronic_correction_offpeak_constructive_review_20260524T.md`
- `phase4_inference/4a_expected/outputs/HADRONIC_CORRECTION_CONTRACT.md`
- `phase4_inference/4a_expected/outputs/hadronic_correction_contract.json`
- `phase4_inference/4a_expected/outputs/HADRONIC_OFFPEAK_ACCEPTANCE.md`
- `phase4_inference/4a_expected/outputs/hadronic_offpeak_acceptance.json`
- `phase4_inference/src/check_expected_artifact.py`
- `pixi.toml`

## Commands And Outcomes

- `git show --stat --oneline --decorate -1 6f8e91c`: confirmed the fix commit is `HEAD` and includes guard changes to both contracts, both JSON payloads, the checker, and generator scripts.
- Full-file reads of the two markdown contracts confirmed each has a `Phase Transition Guards` section and the required plain-language stop: source preparation only; no Phase 4b; no Phase 4c; no human-gate/unblinding package; no final results.
- Full-file reads of the JSON payloads confirmed each contains `phase_transition_guards`.
- Full-file read of `check_expected_artifact.py` confirmed:
  - `REQUIRED_PHASE_TRANSITION_GUARDS` is defined with the required true/false contract.
  - `require_phase_transition_guards` compares the full guard object exactly.
  - Both `require_hadronic_correction_contract` and `require_hadronic_offpeak_contract` call that guard check.
  - Both markdown phrase lists require the phase-transition sentence and all six guard-summary strings.
- `grep -RIn ...`: confirmed the guard phrases appear in both markdown artifacts and enforcement appears in `check_expected_artifact.py`.
- `pixi run p4a-check`: passed with `Phase 4a forbidden-result consistency check passed`.
- Direct JSON guard assertion through `pixi run py -c ...`: passed for both `hadronic_correction_contract.json` and `hadronic_offpeak_acceptance.json`. An earlier attempt had shell quoting failure only and was rerun successfully.

## Conclusion

The previous Category B blocker is resolved. The re-review verdict is PASS for these targeted source-preparation contracts. This session does not approve final physics results and does not authorize Phase 4b, Phase 4c, a human-gate/unblinding package, or final results.
