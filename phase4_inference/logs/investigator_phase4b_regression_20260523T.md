# Investigator Session Log: Phase 4b Regression

Session: `investigator_phase4b_regression_20260523T`  
Date: 2026-05-23  
Role: regression investigator  
Scope: diagnosis only; no code fixes

## Environment Limitations

- The analysis instructions require subagents to use `model: "opus"`, but this tool environment exposes no `opus` model option. I proceeded with the available inherited model as explicitly authorized by the user.
- The agent instructions ask subagents to use a Read tool for full-file reads, but this tool environment does not expose that Read tool. I used shell file-reading commands instead.
- `rg` was not installed. I used `find`, `grep`, `sed`, `nl`, and `pixi run py` fallbacks.

## Inputs Read

- Investigator definition: `/sandbox/work/jfc/src/agents/investigator.md`
- Methodology: `/sandbox/work/jfc/src/methodology/06-review.md` section 6.7 and `/sandbox/work/jfc/src/methodology/03-phases.md` Phase 4b
- Triggering review files:
  - `phase4_inference/4b_partial/review/arbiter/phase4b_arbiter_20260523T.md`
  - `phase4_inference/4b_partial/review/physics/phase4b_physics_review_20260523T.md`
  - `phase4_inference/4b_partial/review/critical/phase4b_critical_review_20260523T.md`
  - `phase4_inference/4b_partial/review/constructive/phase4b_constructive_review_20260523T.md`
  - `phase4_inference/4b_partial/review/validation/phase4b_plot_validation_20260523T.md`
- Strategy and upstream artifacts:
  - `phase1_strategy/outputs/STRATEGY.md`
  - `phase3_selection/outputs/SELECTION_CORRECTED_SCOPE.md`
  - `phase3_selection/outputs/hadronic_yields_corrected_scope.json`
  - `phase3_selection/outputs/thrust_branch_validation_corrected_scope.json`
  - `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED.md`
  - `phase4_inference/4a_expected/outputs/results/thrust_expected_result.json`
  - `phase4_inference/4a_expected/outputs/results/thrust_validation.json`
  - `phase4_inference/4a_expected/outputs/results/thrust_systematics.json`
  - `phase4_inference/4b_partial/outputs/INFERENCE_PARTIAL.md`
  - Phase 4b result JSONs and selected AN excerpts
- Code inspected:
  - `phase4_inference/src/p4b_partial_data.py`
  - `phase4_inference/src/plot_p4b_partial.py`
  - `phase4_inference/src/write_inference_partial_corrected_scope.py`
  - `phase4_inference/src/p4a_expected_thrust.py`
- Logs:
  - `experiment_log.md`
  - `regression_log.md`

## Findings

1. The primary Phase 4b validation fails: chi2 = 34.800622 for 9 dof, chi2/ndf = 3.866736, p = 6.460568e-05, max pull = 2.959619, status `review_required_chi2_alarm`.
2. The failure is a section 6.7 regression trigger: validation p < 0.05 without a documented remediation sequence.
3. Phase 1 D19 requires the nominal thrust alpha_s path to use peak data only with the local 1994/near-peak response unless scan-dependent response closure passes. Scan-inclusive thrust is allowed only as a separately labelled cross-check.
4. Phase 4b currently aggregates one global thrust spectrum across all fixed-seed selected data and applies frozen Phase 4a correction factors/covariance to that aggregate.
5. Existing Phase 4b outputs record scan-group yields but do not serialize scan-group thrust spectra, corrected residuals, or chi2 diagnostics.
6. Phase 4a MC-only split closure passes, so Phase 4a is not invalidated by existing evidence alone. It becomes the fix phase if peak-matched Phase 4b diagnostics still fail.
7. Phase 3 selection/thrust branch outputs are not invalidated by existing evidence alone. They become the fix phase if detector-level peak diagnostics point to selection/input modelling.
8. `partial_corrected_thrust_pulls.png` has a required local legend-overlap fix, but this is not the physics regression origin.

## Outputs Written

- `phase4_inference/4b_partial/review/regression/REGRESSION_TICKET.md`
- Appended `regression_log.md`
- Appended this session log

## Recommendation

Use Phase 4b as the first fix phase. Add fixed-seed partition diagnostics using only the already-unblinded 10 percent sample, keep the no-tuning rule explicit, regenerate Phase 4b artifacts and the compiled PDF, and re-review before human gate. Escalate to Phase 4a only if peak-matched diagnostics fail; escalate to Phase 3 only if detector-level peak diagnostics trace the discrepancy to selection/input modelling.
