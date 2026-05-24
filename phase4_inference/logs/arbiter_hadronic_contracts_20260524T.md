# Arbiter Log: Hadronic Covariance and ISR Contracts

## 2026-05-24 UTC

- Started targeted arbiter review for the Phase 4a hadronic covariance and
  ISR model preparation contracts after fix `7a92f7b fix(phase4a): validate
  hadronic covariance contract`.
- Process limitation: repository instructions request analysis subagents with
  `model: "opus"`, but this spawn interface exposes no opus override. This
  arbiter proceeded under the inherited model.
- Tooling limitation: no dedicated Read tool is exposed in this interface. I
  used complete-file and focused shell fallbacks, plus pixi-backed structured
  checks. I did not modify files outside the arbiter write scope.
- Checked for the fresh critical re-review file. It was initially missing, so
  I waited until
  `phase4_inference/4a_expected/review/critical/hadronic_contracts_rereview_critical_20260524T.md`
  appeared before final adjudication.
- Read `/sandbox/work/jfc/src/agents/arbiter.md` and used its adjudication
  framework.
- Read the required context: `prompt.md`, `phase4_inference/CLAUDE.md`, and
  `experiment_log.md`.
- Read review-methodology and convention context from
  `/sandbox/work/jfc/src/methodology/06-review.md` and
  `/sandbox/work/jfc/src/conventions/extraction.md`.
- Read the artifacts under adjudication:
  `HADRONIC_COVARIANCE_CONTRACT.md`,
  `hadronic_covariance_contract.json`,
  `HADRONIC_ISR_MODEL_CONTRACT.md`,
  `hadronic_isr_model_contract.json`, and
  `phase4_inference/src/check_expected_artifact.py`.
- Read all listed reviews:
  physics, constructive, original critical, source validation, and fresh
  critical re-review.
- Verified `git show 7a92f7b` changed `check_expected_artifact.py`, the fixer
  log, and `experiment_log.md`. The code change integrates covariance-contract
  validation into `p4a-check`.
- Ran `pixi run p4a-check`; it passed with the Phase 4a forbidden-result
  consistency check.
- Ran a pixi-backed structured JSON summary check. It confirmed covariance
  executive status, false final-fit/final-result guards, preparation-only
  active matrix statuses and dimensions, missing final covariance blockers,
  ISR blocked-for-final-fit status, false fit/result flags, false
  anti-tautology guards, and toy harness non-use of archived yields, final
  lineshape parameters, or local/published cross sections.
- Adjudicated the original critical Category B finding as resolved. Evidence:
  covariance files are now defined and required in `check_expected_artifact.py`,
  the covariance JSON is loaded, `require_covariance_contract` is called, and
  the covariance markdown is scanned for forbidden result claims and required
  blocker phrases.
- Accepted all Category C suggestions as carry-forward hardening:
  phase-transition booleans, acceptance tests for external requests, compact
  decision tables, and possible cleanup of nested JSON blocker history.
- Independently ran the mandatory regression checklist. No trigger is active:
  no final result, fit, chi2, GoF toy, flat-prior gate, systematic budget, or
  independent distribution comparison is produced, and the contracts preserve
  Phase 1 anti-circularity and no-final-fit commitments.
- Wrote
  `phase4_inference/4a_expected/review/arbiter/hadronic_contracts_arbiter_20260524T.md`
  and this session log.
- Verdict: PASS for the targeted non-final preparation contracts only. This
  does not approve or unblock final hadronic cross sections, `M_Z`, `Gamma_Z`,
  `sigma0_had`, Phase 4b, Phase 4c, local lepton-channel results, local
  `R_l`, local `N_nu`, local `R_l` alpha_s, or D19 thrust.
