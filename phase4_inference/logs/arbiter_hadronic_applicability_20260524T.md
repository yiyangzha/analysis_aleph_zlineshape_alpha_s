# Arbiter Log: Hadronic Applicability Diagnostic

## 2026-05-24 UTC

- Started targeted arbiter review for the Phase 4a hadronic applicability
  diagnostic at commits `bfacd73` and `ffdb45c`.
- Process limitation: repository instructions require analysis subagents to
  run with `model: "opus"`, but this execution interface exposes no opus
  override. This arbiter proceeded under the inherited model.
- Tooling limitation: no dedicated Read tool is exposed in this interface.
  I used local complete-file/focused shell reads and pixi-backed structured
  checks.
- Read `agents/arbiter.md`, `methodology/06-review.md`,
  `conventions/extraction.md`, `COMMITMENTS.md`, `experiment_log.md`, the
  targeted diagnostic artifact, and all listed physics, critical,
  critical re-review, constructive, plot-validation, and source-validation
  review files.
- Checked current repository state: `ffdb45c` is the current HEAD. Existing
  untracked files before this arbiter wrote outputs were the critical
  re-review artifact and its log; I did not modify them.
- Ran `pixi run p4a-check`; it passed with the Phase 4a forbidden-result
  consistency check.
- Ran pixi-backed structured JSON checks on
  `hadronic_applicability_diagnostics.json`: `fit_quoted = false`, final
  `M_Z`/`Gamma_Z`/`sigma0_had` values are null, `calibration_from_table21 =
  false`, `published_cross_sections_use = external_validation_reference_only`,
  and all five model summaries remain
  `incompatible_or_requires_additional_acceptance_semantics`.
- Ran pixi-backed status checks for D19 and Phase 4c split status:
  `d19_thrust_status.status = unsupported_downscope_required`,
  `phase4c_hadronic_status = not_authorized_until_phase4b_hadronic_gate`,
  `phase4c_hadronic_status.blocked_by_d19_thrust_status = false`, and
  `phase4c_thrust_status.blocked_by_d19_thrust_status = true`.
- Adjudicated the two original Category B findings as resolved by fix commit
  `ffdb45c` and accepted the critical re-review PASS.
- Independently ran the AGENTS.md regression checklist for this diagnostic.
  No regression trigger is active because no failed validation is accepted as
  a result, no fit or GoF toy exists, no total systematic model exists, no
  flat-prior/bin-exclusion gate exists, Table 21 is not used tautologically,
  and all large reference deviations are preserved as blocker evidence rather
  than accepted results.
- Wrote
  `phase4_inference/4a_expected/review/arbiter/hadronic_applicability_arbiter_20260524T.md`
  with verdict PASS for this diagnostic only. The verdict explicitly does not
  approve Phase 4b/4c, final `M_Z`/`Gamma_Z`/`sigma0_had`, local lepton or
  local `R_l`, local `N_nu`, local `R_l` alpha_s, or D19 thrust paths.
