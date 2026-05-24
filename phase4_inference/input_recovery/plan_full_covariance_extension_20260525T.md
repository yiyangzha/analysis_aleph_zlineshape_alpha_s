# Plan: Full-Fit Covariance Source-Recovery Extension

Session timestamp: 2026-05-24T23:48:13Z

Role: Phase 4b executor for a targeted `full_fit_covariance` source-recovery audit.

Model limitation: repository instructions require subagents to use `model: "opus"`, but this API exposes no opus selection. This limitation is recorded here and will be recorded in the output markdown, JSON, experiment log entry, and session log.

## Scope

This is an input-recovery/readiness extension only. I will not run Phase 4b 10% validation, update AN/PDF files, run local fits, derive cross sections, quote final physics results, compute local $R_l$/$N_\nu$, or extract $\alpha_s$.

## Required Context

Read the full contents of the required repository artifacts:

- `prompt.md`
- `AGENTS.md`
- `phase4_inference/CLAUDE.md`
- `COMMITMENTS.md`
- `experiment_log.md`
- `phase4_inference/4a_expected/outputs/HADRONIC_COVARIANCE_CONTRACT.md`
- `phase4_inference/4a_expected/outputs/hadronic_covariance_contract.json`
- Ref. 41/ALEPH 99-086 recovery output and critical review
- Period-luminosity mapping extension output and critical review
- Correction/background applicability extension output and critical review
- `offpeak_acceptance_extension_20260525T*.md` if present; otherwise cite the prior off-peak contract status only
- Phase 4b input-recovery readiness rollup and critical review

Because this interface has no dedicated Read tool, full-file reads will be performed via shell commands without chunking.

## Audit Questions

1. Ref. 41/ALEPH 99-086/PHYSIC 99-033 recoverability: determine whether the local/public evidence now proves final-fit covariance content or remains only a candidate/preparation source.
2. EP-99-104 covariance component status: evaluate Tables 2, 4, 5, 7, and 9 for usable covariance components, including whether they provide final corrected-cross-section covariance semantics or only partial/source component information.
3. Beam-energy Table 2 convention status: assess whether the beam-energy convention is source-proven for covariance/calibration use in the full fit.
4. Correction/background/off-peak applicability: audit whether correction/background covariance and off-peak acceptance applicability are source-proven row-by-row for accepted cross-section rows.
5. Final corrected-cross-section covariance constructability: decide whether all active components, exact row mapping, correction/background/off-peak applicability, beam-energy convention, and full covariance semantics are source-proven and reviewed.

## Planned Outputs

- Markdown artifact: `phase4_inference/input_recovery/outputs/full_covariance_extension_20260525T*.md`
- JSON artifact with guard booleans: `phase4_inference/input_recovery/outputs/full_covariance_extension_20260525T*.json`
- Session log append/create: `phase4_inference/input_recovery/logs/executor_full_covariance_extension_20260525T*.md`
- Concise experiment log entry under a unique heading in `experiment_log.md`

## Guard Requirements

The JSON will set:

- `full_fit_covariance.current_passes=false` unless final full covariance for accepted cross-section rows is source-proven, constructed, PSD/condition-number validated, and reviewed.
- All authorization booleans false for Phase 4b execution, 10% validation, AN/PDF updates, human gate, Phase 4c, full unblinding, final results, cross sections/fits, local $R_l$/$N_\nu$, and $\alpha_s$.
- `table21_used_for_covariance_or_calibration=false`.
- No covariance or luminosity/correction inference from Table 21 or selected-count residuals.
- Provenance labels restricted to `measured_from_archived_data`, `measured_from_MC`, `published_external_input`, and `theory_input`.

## Validation

After writing artifacts, run Pixi-managed JSON/guard checks and `git diff --check`. I will report changed files and the blocker verdict.
