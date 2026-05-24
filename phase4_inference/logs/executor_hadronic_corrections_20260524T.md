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
