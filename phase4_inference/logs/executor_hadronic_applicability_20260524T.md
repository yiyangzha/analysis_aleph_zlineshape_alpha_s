# Executor Session Log: Hadronic Applicability Diagnostic

## 2026-05-24 UTC - Start

- Started targeted Phase 4a executor pass for the corrected-scope ALEPH
  hadronic lineshape branch.
- Tooling limitation: repository instructions require analysis subagents to
  run as `model: "opus"`, but this execution interface exposes no opus model
  override. Proceeding under the inherited model and recording the limitation
  here for audit.
- Tooling limitation: no dedicated Read tool is exposed in this session.
  Complete-file local reads were used as fallback without chunk-limited
  `cat`/`sed`/`head`/`tail` inspection patterns.
- Scope guard: D19 thrust remains `unsupported_downscope_required`; local
  lepton channels, local `R_l`, local `Gamma_l`, local `N_nu`, and local
  `R_l` alpha_s remain blocked. This pass will produce diagnostic readiness
  evidence only, not final lineshape fit values.

## 2026-05-24 UTC - Plan

- Wrote `phase4_inference/4a_expected/hadronic_applicability_plan.md` before
  analysis code edits.
- Planned a non-final diagnostic script that compares raw selected rates and
  candidate-corrected local-MC rates to ALEPH Table 21 as an external
  validation target only.

## 2026-05-24 UTC - Implementation

- Added `phase4_inference/src/p4a_hadronic_applicability.py` to write
  machine-readable row/model diagnostics and
  `phase4_inference/4a_expected/outputs/HADRONIC_APPLICABILITY.md`.
- Added `phase4_inference/src/plot_p4a_hadronic_applicability.py` to render
  the diagnostic cross-section and ratio figure from the JSON artifact.
- Added pixi task `p4a-hadronic-applicability` and included the diagnostic in
  the active `p4a` and `all` chains after the hadronic continuation table.
- Updated `phase4_inference/src/check_expected_artifact.py` to require the new
  diagnostic outputs and preserve the anti-tautology guards.

## 2026-05-24 UTC - Diagnostic Outcome

- `pixi run p4a-hadronic-applicability` completed and wrote
  `hadronic_applicability_diagnostics.{json,csv}`,
  `HADRONIC_APPLICABILITY.md`, and
  `figures/hadronic_applicability_cross_sections.{pdf,png}`.
- Diagnostic conclusion:
  `no_local_candidate_clears_semantic_review`.
- The generated-before-to-selected candidate is closest by mean scale
  (`mean_ratio_to_table21 = 1.1032`) but fails the diagonal pull diagnostic
  (`max_abs_pull_diagonal = 132.66`), so it remains
  `incompatible_or_requires_additional_acceptance_semantics`, not a readiness
  candidate.
- Published ALEPH Table 9 charged-track/calorimeter efficiency/background
  values were retained as reference candidates and not applied because the
  local compact aftercut denominator is not proven to match the official ALEPH
  generated-to-selected denominator.

## 2026-05-24 UTC - Verification

- Passed: `pixi run p4a-hadronic-applicability`.
- Passed: `pixi run p4a-check`.
- Passed: `pixi run p4b-check`.
- Passed: `pixi run lint-plots`.
- Passed: `git diff --check`.
- Expected failure: `pixi run d19-thrust-downstream-gate` exited nonzero with
  `D19 unsupported_downscope_required: downstream Phase 4 rerun is blocked by
  the Phase 3 gate`.
