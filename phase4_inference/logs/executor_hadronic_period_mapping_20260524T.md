# Executor Session Log: Hadronic Period Mapping

## 2026-05-24T10:24:36Z - Start and Plan

- Started the targeted Phase 4a executor pass for local period mapping and
  denominator semantics in the corrected-scope ALEPH hadronic lineshape branch.
- Tooling limitation: repository instructions require analysis subagents to
  run as `model: "opus"`, but this execution interface exposes no opus model
  override. This pass proceeds under the inherited model.
- Tooling limitation: no dedicated Read tool is exposed in this session. Full
  local file reads were performed with shell fallback rather than chunk-limited
  `cat`/`sed`/`head`/`tail` inspection.
- `rg` is unavailable in this environment; file discovery/search uses
  `find`/`grep` fallbacks.
- Wrote
  `phase4_inference/4a_expected/hadronic_period_mapping_plan.md` before source
  edits. Scope is diagnostic only: no final `M_Z`, `Gamma_Z`, `sigma0_had`,
  local lepton-channel quantities, local `R_l`, local `Gamma_l`, local
  `N_nu`, local `R_l` alpha_s, observed thrust, D19 thrust, or Phase 4b/4c
  thrust result will be quoted.

## 2026-05-24T10:24:36Z - Code Written

- Added `phase4_inference/src/p4a_hadronic_period_mapping.py` to inspect
  local data `t` tree scalar branch metadata, build file/year/energy/scan/run
  grouping diagnostics, compare local energy groups to ALEPH Table 4 and
  Table 21 external rows, compute diagnostic-only implied archive fractions,
  and write JSON, CSV, and `HADRONIC_PERIOD_MAPPING.md`.
- Added `phase4_inference/src/plot_p4a_hadronic_period_mapping.py` to plot
  the diagnostic implied archive fraction as a derived quantity with explicit
  selected-count statistical uncertainties.
- Updated `pixi.toml` with `p4a-hadronic-period-mapping` and inserted the
  diagnostic into the active `p4a` and `all` chains.
- Extended `phase4_inference/src/check_expected_artifact.py` so `p4a-check`
  requires and guards the new period-mapping artifacts.

## 2026-05-24T10:33:19Z - Execution and Verification

- Ran `pixi run p4a-hadronic-period-mapping`. The scan inspected all six
  local data files with `t` trees and wrote
  `hadronic_period_mapping_diagnostics.{json,csv}`,
  `HADRONIC_PERIOD_MAPPING.md`, and
  `hadronic_period_mapping_archive_fraction.{pdf,png}`.
- Diagnostic conclusion:
  `possible_groupwise_archive_fraction_hypothesis_requires_source_validation`.
  `RunNo` and `EventNo` are present, but no branch proving an ALEPH Table 4
  period label, luminosity denominator, prescale correction, or archive
  subsampling fraction was found.
- Independent-row diagnostic implied archive fractions have global mean
  0.8282 with coefficient of variation 0.2044. Low-scan and high-scan groups
  are separately more stable, but this is only a source-validation hypothesis,
  not a correction.
- Verification passed: `pixi run p4a-hadronic-period-mapping`,
  `pixi run p4a-check`, `pixi run p4b-check`, `pixi run lint-plots`, and
  `git diff --check`.
- `pixi run d19-thrust-downstream-gate` failed as expected with
  `D19 unsupported_downscope_required: downstream Phase 4 rerun is blocked by
  the Phase 3 gate`.
