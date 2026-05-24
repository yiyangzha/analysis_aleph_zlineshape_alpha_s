# Executor Session Log: Hadronic Correction Candidates

## 2026-05-24T00:00:00Z Setup

- Scope: targeted Phase 4a executor pass for corrected hadronic-only
  lineshape continuation.
- Tooling limitation: repository instructions require subagents to run with
  `model: "opus"`, but this environment exposes no subagent spawn tool or opus
  model override. This pass is executed directly in the current Codex session.
- Tooling limitation: the requested Read tool is not exposed in this
  environment. Files were read through pixi-managed Python helpers or shell
  inspection without using `cat`, `sed`, `head`, or `tail`.
- Plan artifact written to
  `phase4_inference/4a_expected/hadronic_corrections_plan.md` before analysis
  code edits.

## 2026-05-24T00:05:00Z Source Extraction

- Downloaded CERN-EP-99-104 from the CERN CDS PDF URL into a temporary
  untracked work directory.
- Extracted text with `pixi exec --spec poppler pdftotext -layout`.
- Located relevant source material in Sections 6.2, 8.1, 8.2, 8.3, 12, and
  13, including Table 9 and the ISR-convoluted fit equations.

## 2026-05-24T00:15:00Z Candidate Implementation

- Added citable published ALEPH hadronic correction candidate structures to
  `phase4_inference/src/aleph_ep_99_104_inputs.py`.
- Added focused recovery artifacts:
  `phase4_inference/input_recovery/outputs/hadronic_correction_candidates_ep_99_104.json`
  and `.md`.
- Updated the hadronic continuation builder so the output table distinguishes
  the local MC efficiency candidate from published ALEPH correction
  candidates.
- Refreshed `phase4_inference/4a_expected/outputs/aleph_ep_99_104_inputs.json`
  from the updated source module as part of the hadronic continuation task.
- Kept final-fit blockers in place. No final `M_Z`, `Gamma_Z`, or
  `sigma0_had` is quoted.

## 2026-05-24T00:25:00Z Verification

- `pixi run p4a-hadronic-continuation`: passed.
- `pixi run p4a-hadronic-artifact`: passed.
- `pixi run p4a-check`: passed.
- `pixi run p4b-check`: passed.
- `pixi run lint-plots`: passed with no plotting violations.
- `git diff --check`: passed after forcing generated CSV line terminators to
  LF.
- `pixi run d19-thrust-downstream-gate`: failed as expected with
  `D19 unsupported_downscope_required`, confirming the D19 downstream block.

## 2026-05-24T12:13:46Z - Applicability Contract Plan Produced

- Read the executor definition, root instructions, Phase 4 instructions,
  physics prompt, current hadronic continuation/applicability/period/covariance
  artifacts, input-recovery outputs, ALEPH EP-99-104 transcription module,
  commitments, and strategy context.
- Wrote the plan artifact at
  `phase4_inference/4a_expected/plan_hadronic_corrections.md`.
- Process limitation: repository instructions request subagents with
  `model: "opus"`, but this spawn interface exposes no model override.
- Tooling limitation: no dedicated Read tool is exposed in this interface, and
  `rg` is not installed locally; repository discovery fell back to `find` and
  shell reads.
- Initial decision: produce a source-traced non-final applicability contract
  and keep all correction/background components candidate-only unless current
  sources prove local denominator equivalence.

## 2026-05-24T12:16:00Z - Applicability Generator Script Added

- Added `phase4_inference/src/p4a_hadronic_correction_contract.py`.
- The script reads the recovered ALEPH correction candidates, run-period
  source recovery, local run/period metadata, covariance contract, and the
  transcribed EP-99-104 inputs.
- The script is designed to write the markdown and JSON contract without
  deriving any correction from Table 21 agreement or local archive fractions.

## 2026-05-24T12:18:00Z - Applicability Contract Generated And Checked

- Ran `pixi run py -m py_compile
  phase4_inference/src/p4a_hadronic_correction_contract.py`.
- Ran `pixi run py phase4_inference/src/p4a_hadronic_correction_contract.py`
  and generated `HADRONIC_CORRECTION_CONTRACT.md` and
  `hadronic_correction_contract.json`.
- Validated JSON with `pixi run py -m json.tool
  phase4_inference/4a_expected/outputs/hadronic_correction_contract.json`.
- Ran `pixi run p4a-check`, `pixi run p4b-check`, and `git diff --check`;
  all passed.
- Decision: no correction/background component became active. All official
  ALEPH candidates remain candidate-only for the local compact archive because
  local denominator equivalence and background applicability are not proven.
