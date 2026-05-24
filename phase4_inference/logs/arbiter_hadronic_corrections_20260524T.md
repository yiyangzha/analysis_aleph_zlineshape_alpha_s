# Arbiter Session Log: Hadronic Corrections Addendum

Session: `hadronic_corrections_arbiter_20260524T`  
Date: 2026-05-24  
Role: arbiter

## Inputs Read

- `agents/arbiter.md`
- `methodology/06-review.md`
- `conventions/extraction.md`
- `COMMITMENTS.md`
- `experiment_log.md`
- `phase4_inference/4a_expected/outputs/HADRONIC_CONTINUATION.md`
- `phase4_inference/input_recovery/outputs/hadronic_correction_candidates_ep_99_104.md`
- `phase4_inference/input_recovery/outputs/hadronic_correction_candidates_ep_99_104.json`
- `phase4_inference/4a_expected/outputs/hadronic_lineshape_input_table.json`
- `phase4_inference/4a_expected/outputs/results/hadronic_lineshape_status.json`
- `phase4_inference/4a_expected/outputs/results/corrected_scope_branch_status.json`
- `phase4_inference/4a_expected/outputs/results/d19_thrust_status.json`
- `phase4_inference/4a_expected/outputs/results/phase4c_hadronic_status.json`
- `phase4_inference/4a_expected/outputs/results/phase4c_thrust_status.json`
- Physics, critical, critical re-review, constructive, artifact validation, and source validation review outputs listed in the user request.

## Tooling Limitations

- Repository instructions require analysis subagents to use `model: "opus"`,
  but this interface exposes no `opus` override. I proceeded under the
  available inherited model and record this limitation here.
- `rg` is not installed in this environment, so file discovery and searches
  used shell fallbacks.
- The dedicated subagent Read tool is not exposed in this interface. I used
  local file reads and pixi-backed structured JSON inspection.

## Checks Run

- `pixi run p4a-check`: PASS.
- `pixi run p4b-check`: PASS mechanically; not treated as Phase 4b approval.
- `pixi run lint-plots`: PASS.
- `git diff --check`: PASS.
- Structured JSON inspection:
  - 27 rows in `hadronic_lineshape_input_table.json`.
  - 27/27 `acceptance.provenance == published_external_input`.
  - 27/27 `acceptance.status == published_offpeak_evidence_available_not_local_correction`.
  - 27/27 `mc_efficiency.provenance == measured_from_MC`.
  - 27/27 `fit_input_status == blocked_for_final_fit`.
  - 27/27 `cross_section.status == not_quoted`.
  - 0 non-null row-level cross-section values.
  - 27/27 rows retain off-peak acceptance blockers.

## Adjudication Notes

- Accepted the original critical Category B provenance finding as valid.
- Accepted the critical re-review PASS after independent structured checks
  confirmed the provenance fix and blocker preservation.
- No Category A or B findings remain open for the targeted addendum.
- No phase-regression trigger is raised by the independent regression
  checklist.

## Verdict

PASS for this targeted hadronic correction-candidate addendum only. This does
not approve Phase 4b or Phase 4c, does not approve final `M_Z`, `Gamma_Z`, or
`sigma0_had`, and does not unblock local lepton/`R_l` or D19 thrust paths.
