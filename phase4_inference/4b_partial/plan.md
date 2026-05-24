# Phase 4b Plan: Current Hadronic-Preparation Scope

Executor role, plan-first. This plan follows the Phase 4a v4 arbiter PASS
boundary: the executor may prepare a Phase 4b hadronic status/validation
artifact, but that PASS did not authorize a human-gate package, Phase 4c,
full-data unblinding, final local `M_Z`, `Gamma_Z`, `sigma0_had`, local
lepton-channel quantities, local `R_l`, local `N_nu`, local `R_l` alpha_s,
or any D19 thrust revival.

## Scope And Non-Negotiable Guards

- Treat the existing fixed-seed 10 percent Phase 4b split as the only data
  access for this executor pass. Do not produce full-data Phase 4c outputs.
- Keep D19 thrust as `unsupported_downscope_required`. Existing thrust
  figures and JSONs are reusable only as pre-downscope audit history.
- Do not fabricate e/mu/tau, local `R_l`, local `Gamma_l`, local `N_nu`, or
  local `R_l` alpha_s.
- Keep the hadronic lineshape branch active only as preparation: selected
  hadronic yields, published external luminosity/energy inputs, correction
  candidates, covariance contracts, and ISR model contracts.
- Do not quote final local `M_Z`, `Gamma_Z`, or `sigma0_had` because the
  non-circular input, correction/background, covariance, off-peak acceptance,
  and reviewed model requirements are still incomplete.
- Preserve provenance classes explicitly: archived data, MC, published
  external input, theory input, and missing required source.

## Reusable Existing Phase 4b Outputs

The following existing outputs are valid and reusable:

- `outputs/results/partial_split_manifest.json`: fixed-seed 10 percent split
  contract, seed `2026052304`, fraction `0.10`, selected-key digest.
- `outputs/results/partial_hadronic_yields.json`: 10 percent hadronic
  selected-yield diagnostics by file/year/scan group.
- `outputs/results/blinding_guard.json`: partial-unblinding guard with
  `full_unblinding_performed = false`.
- `outputs/figures/partial_split_fraction_by_file.{pdf,png}` and
  `outputs/figures/partial_hadronic_yields_by_scan_group.{pdf,png}`:
  useful fixed-seed split/yield diagnostics.
- `outputs/figures/partial_lineshape_readiness.{pdf,png}`:
  reusable readiness display if it remains consistent with Phase 4a v4
  contracts.

The following existing outputs are superseded for current-scope gating but
must remain on disk for audit:

- `partial_thrust_data_result.json`,
  `partial_validation_comparisons.json`,
  `partial_covariance_diagnostics.json`,
  `partial_thrust_partition_diagnostics.json`,
  `partial_thrust_arrays.npz`, and thrust-specific Phase 4b figures.
- `ANALYSIS_NOTE_4b_v1/v2/v3.*`, which are reviewed blocked/downscope status
  packages and not a current hadronic human-gate approval package.

## New Script And Machine-Readable Guard

Add `phase4_inference/src/p4b_hadronic_scope_status.py`.

The script will read only existing artifacts:

- Phase 4b fixed-seed split and hadronic-yield JSONs.
- Phase 4a v4 hadronic readiness/contracts:
  `hadronic_lineshape_status.json`,
  `hadronic_covariance_contract.json`,
  `hadronic_isr_model_contract.json`,
  `hadronic_correction_contract.json`,
  `hadronic_offpeak_acceptance.json`, and
  `hadronic_lineshape_input_table.json`.
- Phase 4a v4 arbiter PASS record.

It will write
`phase4_inference/4b_partial/outputs/results/hadronic_phase4b_scope_status.json`
with:

- `phase4b_executor_status = "blocked_status_only_not_human_gate_ready"`.
- `hadronic_10_percent_validation.valid = true` for split/yield mechanics
  only, including total selected counts, scan-group pulls, and the maximum
  absolute split/yield pull.
- `human_gate_package_ready = false`.
- `phase4c_authorized = false`.
- `final_results_authorized = false`.
- Per-branch guards for hadronic lineshape, D19 thrust, local lepton
  channels, local `R_l`, local `N_nu`, and alpha_s.
- A blockers table consolidated from the Phase 4a covariance, correction,
  off-peak acceptance, ISR, and readiness contracts.
- A note-writer handoff block saying the next AN update should present a
  status-only package, not an approval PDF.

No new physics figure is required because the existing split/yield and
readiness figures already cover the valid 10 percent hadronic diagnostic.

## Artifact Update

Update `phase4_inference/src/write_inference_partial_corrected_scope.py` so
`outputs/INFERENCE_PARTIAL.md` becomes a current-scope Phase 4b executor
artifact:

1. Start with a clear executive summary:
   `blocked/status-only; not approval-ready`.
2. Present the valid 10 percent hadronic split/yield validation.
3. Present the hadronic readiness/blocker table from Phase 4a v4 contracts.
4. Move D19/thrust to a legacy audit subsection only.
5. State explicitly that no final lineshape parameters, local leptonic
   quantities, local `R_l`, local `N_nu`, or alpha_s are quoted.
6. Include machine-readable output paths and note-writer instructions.

## Checker And Pixi Tasks

Update `phase4_inference/src/check_partial_artifact.py` to require and
validate `hadronic_phase4b_scope_status.json`:

- exact status string for status-only package;
- false human-gate, Phase 4c, full-unblinding, and final-result guards;
- true fixed-seed 10 percent split/yield validation;
- D19 remains `unsupported_downscope_required`;
- local lepton/`R_l`/`N_nu`/alpha_s branches remain blocked;
- hadronic final fit remains not authorized;
- artifact text includes current-scope status-only language.

Update `pixi.toml`:

- add `p4b-hadronic-status`;
- run it in `p4b` after `p4b-partial` and before plotting/artifact/check;
- run it in `all` in the same place.

## Logging

Maintain:

- `phase4_inference/logs/executor_phase4b_hadronic_scope_20260524T.md`
- `experiment_log.md`

Both logs must record that this spawn interface exposes no `model: "opus"`
override despite repository instructions requiring it.

## Verification

Required commands before final response:

```bash
pixi run p4b-hadronic-status
pixi run p4b
pixi run p4b-check
pixi run p4a-check
pixi run lint-plots
git diff --check
```

If a regenerated artifact changes timestamp-only fields or unrelated legacy
thrust outputs, preserve only changes needed for the current hadronic scope
unless the task chain requires deterministic regeneration.
