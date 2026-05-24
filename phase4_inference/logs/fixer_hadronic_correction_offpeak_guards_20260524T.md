# Fixer Session Log: Hadronic Correction/Off-Peak Phase Guards

Date: 2026-05-24 UTC

Role basis: `/sandbox/work/jfc/src/agents/fixer.md`

Process limitation: repository instructions request subagents with `model: "opus"`, but this spawn interface exposes no opus override. This fixer proceeded under the inherited model.

## Finding

Category B: both hadronic correction/background and off-peak acceptance contracts need explicit phase-transition guards stating source preparation only, no Phase 4b, no Phase 4c, no human-gate/unblinding package, and no final results, with matching JSON booleans and `p4a-check` enforcement.

## Fix Plan

- Add identical `phase_transition_guards` JSON objects to both generator scripts.
- Render concise markdown phase-transition guard tables and prose from the generator scripts.
- Update `p4a-check` to require the exact booleans and corresponding markdown phrases.
- Regenerate generated JSON/markdown artifacts through pixi tasks.

## Fix Applied

- Added `phase_transition_guards` to both generated JSON payloads:
  `source_preparation_only = true`, `phase4b_authorized = false`,
  `phase4c_authorized = false`, `human_gate_package_ready = false`,
  `unblinding_authorized = false`, and `final_results_authorized = false`.
- Added a Phase Transition Guards section to both generated markdown artifacts
  stating source preparation only, no Phase 4b, no Phase 4c, no
  human-gate/unblinding package, and no final results.
- Updated `phase4_inference/src/check_expected_artifact.py` to enforce the
  exact JSON guard object and required markdown phrases for both contracts.

## Neighborhood Check

Verified the existing anti-circularity/final-result guards remain enforced by
`p4a-check`: correction/background components remain inactive and candidate
only, off-peak acceptance remains inactive, Table 21/archive-fraction
diagnostics remain non-correction inputs, and forbidden final-result phrase
scans still run over both markdown contracts.

## Verification

- PASS: `pixi run py -m py_compile phase4_inference/src/p4a_hadronic_correction_contract.py phase4_inference/src/p4a_hadronic_offpeak_acceptance.py phase4_inference/src/check_expected_artifact.py`
- PASS: `pixi run p4a-hadronic-correction-contract`
- PASS: `pixi run p4a-hadronic-offpeak-acceptance`
- PASS: `pixi run py -m json.tool phase4_inference/4a_expected/outputs/hadronic_correction_contract.json`
- PASS: `pixi run py -m json.tool phase4_inference/4a_expected/outputs/hadronic_offpeak_acceptance.json`
- PASS: `pixi run p4a-check`
- PASS: `pixi run p4b-check`
- PASS: `git diff --check`
