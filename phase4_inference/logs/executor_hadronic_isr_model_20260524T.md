# Executor Session Log: Hadronic ISR Model Contract

## 2026-05-24T11:38:59Z - Plan Started

- Read the executor definition, phase instructions, prompt, AGENTS
  instructions, hadronic continuation/applicability artifacts, ALEPH
  EP-99-104 source transcription, run-period source recovery artifact,
  commitments, strategy excerpts, and pixi task configuration.
- Process limitation: repository instructions request subagents with
  `model: "opus"`, but this spawn interface exposes no opus model override.
  Proceeding under the inherited model and recording the limitation here, in
  the plan, in `experiment_log.md`, and in the final response.
- Wrote `phase4_inference/4a_expected/plan_hadronic_isr_model.md` before any
  contract artifact or script content.
- Scope guard: no local archived data fit, no ALEPH Table 21 fit, no final
  `M_Z`, `Gamma_Z`, `sigma0_had`, `R_l`, `N_nu`, or `alpha_s` quotation.

## 2026-05-24T11:42:36Z - Contract Script And Artifacts

- Added `phase4_inference/src/p4a_hadronic_isr_model_contract.py`.
- Added pixi task `p4a-hadronic-isr-model` and inserted it into `p4a` and
  `all`.
- Generated
  `phase4_inference/4a_expected/outputs/hadronic_isr_model_contract.json` and
  `phase4_inference/4a_expected/outputs/HADRONIC_ISR_MODEL_CONTRACT.md`.
- The contract status is readiness-only: `contract_recovered`,
  `toy_sanity_only`, `missing_zfitter_equivalent`,
  `missing_full_covariance`, and `blocked_for_final_fit`.
- The toy harness is labelled `toy_not_fit_authorized`, uses only the ALEPH
  Table 4 energy grid as a sourced grid plus dimensionless limiting-case
  software identities, and uses no local yields, no Table 21 cross sections,
  and no final lineshape parameters.

## 2026-05-24T11:44:13Z - Verification

- `pixi run py -m py_compile phase4_inference/src/p4a_hadronic_isr_model_contract.py`
  passed.
- `pixi run p4a-hadronic-isr-model` passed.
- `pixi run py -m json.tool phase4_inference/4a_expected/outputs/hadronic_isr_model_contract.json`
  passed.
- `pixi run p4a-check` passed with the new ISR-model contract guard.
- `pixi run p4b-check` passed.
- `git diff --check` passed.
- Worktree note: untracked covariance files were already present or
  concurrently created outside this task's write scope
  (`plan_hadronic_covariance.md` and `executor_hadronic_covariance_20260524T.md`);
  they are not touched or committed by this executor.
