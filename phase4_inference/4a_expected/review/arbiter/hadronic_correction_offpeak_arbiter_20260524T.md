# Arbiter Verdict: Hadronic Correction/Background and Off-Peak Acceptance Contracts

Date: 2026-05-24 UTC

Role basis: `/sandbox/work/jfc/src/agents/arbiter.md`

Process limitation: repository instructions request subagents with `model: "opus"`, but this spawn interface exposes no opus model override. This limitation is recorded here and in the session log. A dedicated Read tool was not exposed; non-mutating shell reads were used.

## Scope

Artifacts under adjudication:

- `phase4_inference/4a_expected/outputs/HADRONIC_CORRECTION_CONTRACT.md`
- `phase4_inference/4a_expected/outputs/hadronic_correction_contract.json`
- `phase4_inference/4a_expected/outputs/HADRONIC_OFFPEAK_ACCEPTANCE.md`
- `phase4_inference/4a_expected/outputs/hadronic_offpeak_acceptance.json`
- `phase4_inference/src/check_expected_artifact.py`

Reviews read:

- `phase4_inference/4a_expected/review/physics/hadronic_correction_offpeak_physics_review_20260524T.md`
- `phase4_inference/4a_expected/review/critical/hadronic_correction_offpeak_critical_review_20260524T.md`
- `phase4_inference/4a_expected/review/constructive/hadronic_correction_offpeak_constructive_review_20260524T.md`
- `phase4_inference/4a_expected/review/validation/hadronic_correction_offpeak_source_validation_20260524T.md`
- `phase4_inference/4a_expected/review/critical/hadronic_correction_offpeak_rereview_critical_20260524T.md`

Context read:

- `prompt.md`
- `phase4_inference/CLAUDE.md`
- relevant `experiment_log.md` entries
- `phase4_inference/logs/fixer_hadronic_correction_offpeak_guards_20260524T.md`

Fix under adjudication: `6f8e91c` (`fix(phase4a): enforce hadronic phase guards`). Fresh critical re-review was not present at first check; final adjudication waited until it appeared.

## Verdict

PASS for the targeted non-final preparation contracts only.

This PASS does not approve or unblock final hadronic cross sections, `M_Z`, `Gamma_Z`, `sigma0_had`, Phase 4b, Phase 4c, local lepton-channel results, local `R_l`, local `N_nu`, local `alpha_s`, published-input-derived quantities as local measurements, or D19 thrust. The reviewed contracts remain source-preparation and applicability/coverage contracts; they do not authorize a human-gate package, unblinding, or final results.

## Structured Adjudication

| # | Finding | Source | Their Cat | Final Cat | Rationale |
|---|---------|--------|-----------|-----------|-----------|
| 1 | Correction/background and off-peak contracts preserve published ALEPH quantities as candidates only, with no active local correction/subtraction. | Physics, Critical, Source validation | PASS | PASS | Direct artifact checks show all correction/background components remain candidate-only or blocked. JSON final-result and anti-circularity guards are false for active correction, subtraction, final cross sections, and lineshape fits. |
| 2 | Off-peak acceptance remains blocked because local detector-level MC is peak-only and no schema-matched acceptance-vs-energy model is recovered. | Physics, Critical, Source validation | PASS | PASS | The off-peak contract reports local data spanning off-peak energies while local MC is peak-only. EP-99-104 off-peak evidence is retained as official-analysis context, not activated for the local compact archive. |
| 3 | Table 21 agreement, selected-rate ratios, and implied archive fractions must not be used as corrections or independent validation. | Physics, Critical, Constructive, Source validation | PASS / no issue | PASS | Both markdown and JSON contracts explicitly keep these inputs diagnostic-only. `check_expected_artifact.py` scans final-result and anti-tautology guard flags. |
| 4 | Contracts lacked explicit phase-transition guards: source preparation only, no Phase 4b/4c, no human-gate/unblinding package, and no final results. | Constructive | B | Resolved | The finding was valid. Fix `6f8e91c` added matching guard tables/prose to both markdown contracts, `phase_transition_guards` JSON objects to both payloads, and exact enforcement in `p4a-check`. Fresh critical re-review confirms PASS. |
| 5 | Reproduction blocks could prefer named pixi tasks. | Critical | C | C, non-blocking | The reproduction commands already use `pixi run py`, so the process constraint is satisfied. Named tasks exist and are wired into `p4a` and `all`; no re-review is required for this suggestion. |
| 6 | Future external requests could be split into deliverables with acceptance criteria and machine-readable central values/units. | Constructive | C | C, non-blocking | This is useful handoff polish, but it does not affect the current physics boundary because all corrections remain inactive and final cross sections remain blocked. |

## Independent Checks

- `pixi run p4a-check` passed after the guard fix, reporting the Phase 4a forbidden-result consistency check passed.
- Both contracts now contain phase-transition guard prose and guard summaries with `source_preparation_only = true`, `phase4b_authorized = false`, `phase4c_authorized = false`, `human_gate_package_ready = false`, `unblinding_authorized = false`, and `final_results_authorized = false`.
- Both JSON contracts contain matching `phase_transition_guards` objects, and `check_expected_artifact.py` requires exact equality to the expected guard map.
- No reviewed artifact quotes final corrected cross sections or final `M_Z`, `Gamma_Z`, or `sigma0_had`.

## Regression Checklist

- Validation failures without 3 documented remediation attempts: no. The targeted guard validation passes; no failed validation result is accepted.
- Single systematic >80% total uncertainty: N/A. These contracts do not build or quote a final uncertainty budget.
- GoF toy inconsistency: N/A. No fit or GoF toy study is performed in these preparation contracts.
- Flat-prior gate excluding >50% bins: N/A. No fit model with such a gate is used here.
- Tautological comparison as independent validation: no. Table 21/archive-fraction/selected-rate information is explicitly diagnostic-only and not a correction or validation target.
- Visually identical independent distributions: N/A. No figures are produced or adjudicated in this targeted scope.
- Result >30% from reference: N/A. No final physics result is quoted.
- Phase 1 decisions silently replaced: no evidence in this targeted scope. The contracts preserve the hadronic-only, non-final, anti-circularity boundary and do not revive local lepton, `R_l`, `N_nu`, `alpha_s`, or D19 thrust paths.
- Fit chi2 identically zero: N/A. No fit is performed.

No phase regression is triggered.

PASS
