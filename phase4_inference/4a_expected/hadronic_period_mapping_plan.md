# Phase 4a Hadronic Period Mapping Plan

## Scope

This executor pass is a targeted, non-final diagnostic for the corrected-scope
ALEPH hadronic lineshape preparation branch. It will not quote final `M_Z`,
`Gamma_Z`, `sigma0_had`, local lepton-channel quantities, local `R_l`, local
`Gamma_l`, local `N_nu`, local `R_l` alpha_s, observed thrust, D19 thrust, or
Phase 4b/4c thrust results.

The purpose is to test whether the mismatch found by
`HADRONIC_APPLICABILITY.md` can be explained by local archive metadata,
run/period identifiers, energy clustering, subsampling, or denominator
semantics. Any archive fraction inferred from published Table 21 cross
sections will be labelled diagnostic only, not used as a correction,
calibration, or fit input.

## Inputs

- Local data ROOT files discovered from `phase2_exploration/outputs/sample_inventory.json`
- Phase 3 selected-yield and efficiency artifacts:
  `hadronic_yields_corrected_scope.json` and
  `hadronic_efficiency_inputs_corrected_scope.json`
- Phase 4a hadronic artifacts:
  `hadronic_lineshape_input_table.json`,
  `hadronic_applicability_diagnostics.json`,
  `aleph_ep_99_104_mapping.json`, and
  `results/hadronic_lineshape_status.json`
- ALEPH Table 4 and Table 21 transcriptions from
  `phase4_inference/src/aleph_ep_99_104_inputs.py`

## Script Plan

Add `phase4_inference/src/p4a_hadronic_period_mapping.py`.

The script will:

1. Discover local archived data files with a `t` tree through the sample
   inventory and inspect `t` tree branch keys, branch titles, typenames, and
   interpretations.
2. Classify scalar branches and summarize relevant ranges, finite counts,
   unique-value counts, and small unique-value samples, with special attention
   to run/event/period/year/energy/selection/weight/prescale/luminosity-like
   branches.
3. Build grouping diagnostics by file, year, local energy, scan group, and any
   detected run/period branch. Each grouping records total entries, stored
   selected entries, and finite-selection entries with provenance
   `measured_from_archived_data`.
4. Compare local groups to ALEPH Table 4 periods and Table 21 rows using only
   published energies, luminosities, and cross sections as external inputs.
   The comparison records nearest-match residuals, many-to-one assignments,
   rows with no local coverage, and whether coarse three-scan aggregation is
   more stable than exact row assignment.
5. Compute diagnostic implied archive fractions
   `N_selected / (L_pub * sigma_Table21)` for independent rows and summarize
   their spread by file, year, and scan group. These values will be serialized
   as `diagnostic_implied_archive_fraction_from_external_reference` only.
6. Write machine-readable outputs:
   `hadronic_period_mapping_diagnostics.json` and
   `hadronic_period_mapping_diagnostics.csv`.
7. Produce one diagnostic figure, if plotting dependencies are available,
   showing implied archive fraction and mapping residuals by row/scan group.
   Save both PDF and PNG under `phase4_inference/4a_expected/outputs/figures/`
   using the ALEPH Open Data label.
8. Write `HADRONIC_PERIOD_MAPPING.md` with the branch metadata findings,
   mapping conclusions, denominator/subsampling hypotheses, figure caption,
   reproduction command, and remaining blockers.

## Guard and Task Updates

- Add pixi task `p4a-hadronic-period-mapping`.
- Include the task in the active `p4a` and `all` chains after hadronic
  applicability and before hadronic continuation artifact writing.
- Extend `phase4_inference/src/check_expected_artifact.py` so `p4a-check`
  requires the new JSON, CSV, markdown artifact, and figure files, rejects
  forbidden final/local result quotes in `HADRONIC_PERIOD_MAPPING.md`, and
  requires explicit diagnostic-only/archive-fraction wording.

## Verification

Run:

```bash
pixi run p4a-hadronic-period-mapping
pixi run p4a-check
pixi run p4b-check
pixi run lint-plots
git diff --check
pixi run d19-thrust-downstream-gate
```

The final command is expected to fail with `D19 unsupported_downscope_required`.

## Tooling Limitations

Repository instructions require subagents to run as `model: "opus"`, but this
execution interface exposes no opus model override. This pass proceeds under
the inherited model and records the limitation in the session log. This
interface also exposes no dedicated Read tool; complete-file local shell reads
were used as the available fallback.
