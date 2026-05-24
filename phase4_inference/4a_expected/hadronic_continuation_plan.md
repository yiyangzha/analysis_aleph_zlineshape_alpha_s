# Phase 4a Hadronic Lineshape Continuation Plan

Date: 2026-05-24

## Scope

This continuation corrects the over-broad downstream D19 block. The fully
independent four-channel ALEPH reproduction remains blocked for the current
archived `aftercut` ntuples, and the D19 thrust path remains
`unsupported_downscope_required`. The hadronic archived-data lineshape branch
remains active as a preparation path: selected hadronic yields from archived
data, published ALEPH Table 4 luminosities and beam energies, MC-derived
hadronic efficiency candidates, and explicit background/acceptance status
fields.

No local leptonic channel, local `R_l`, local `Gamma_l`, local `N_nu`, local
`R_l` alpha_s, count-derived luminosity, full-data result, or D19 thrust
alpha_s result will be fabricated.

## Process Limitations To Record

- The repository requires analysis subagents to run with `model: "opus"`, but
  this execution interface exposes no opus override. This executor proceeds
  under the inherited model and records the limitation in the session log.
- No dedicated Read tool is exposed in this interface. Complete-file local
  reads and complete-file structured parsing are used instead; chunk-limited
  `cat`/`sed`/`head`/`tail` inspection patterns are not used.
- `rg` is unavailable, so `find`/`grep` fallbacks are used for repository
  discovery and text search.

## Scripts

1. Add `phase4_inference/src/p4a_hadronic_continuation.py`.
   - Read Phase 3 hadronic selected yields and MC efficiency inputs.
   - Read the transcribed ALEPH CERN-EP-99-104 Table 4 luminosity/energy
     source module.
   - Build a row-by-row hadronic-lineshape input table by assigning local
     archived-data energy rows to same-year Table 4 scan points by nearest
     published energy.
   - Serialize per-row provenance classes using only the required classes
     where applicable: `measured_from_archived_data`, `measured_from_MC`,
     `published_external_input`, and `theory_input`.
   - Serialize row-by-row blockers for cross-section and fit use instead of
     stopping globally.
   - Write split machine-readable status outputs:
     `hadronic_lineshape_status.json`, `d19_thrust_status.json`,
     `phase4c_hadronic_status.json`, `phase4c_thrust_status.json`, and
     `corrected_scope_branch_status.json`.

2. Add `phase4_inference/src/write_hadronic_continuation.py`.
   - Read the new machine-readable continuation products.
   - Write `phase4_inference/4a_expected/outputs/HADRONIC_CONTINUATION.md`
     with active/blocked branch statuses, provenance summary, data-product
     schema, and remaining non-circular input gaps.

3. Update `phase4_inference/src/check_expected_artifact.py`.
   - Validate the new split statuses.
   - Require D19 to block only thrust/human-gate/Phase 4c thrust paths.
   - Require hadronic lineshape continuation to remain active but not quote
     final fit parameters.

4. Update `pixi.toml`.
   - Add `p4a-hadronic-continuation` and `p4a-hadronic-artifact`.
   - Keep a separate intentional D19 downstream gate task.
   - Remove the intentional D19 downstream gate from `all` so the active
     hadronic/corrected-scope chain can run without failing solely because
     thrust is downscoped.

## Outputs

- `phase4_inference/4a_expected/outputs/hadronic_lineshape_input_table.json`
- `phase4_inference/4a_expected/outputs/hadronic_lineshape_input_table.csv`
- `phase4_inference/4a_expected/outputs/results/hadronic_lineshape_status.json`
- `phase4_inference/4a_expected/outputs/results/d19_thrust_status.json`
- `phase4_inference/4a_expected/outputs/results/phase4c_hadronic_status.json`
- `phase4_inference/4a_expected/outputs/results/phase4c_thrust_status.json`
- `phase4_inference/4a_expected/outputs/results/corrected_scope_branch_status.json`
- `phase4_inference/4a_expected/outputs/HADRONIC_CONTINUATION.md`

No figures are planned in this continuation. The requested product is a
machine-readable hadronic lineshape input table and branch-status correction;
existing plot products are checked with `lint-plots`.

## LEP Corpus Check

During execution I will check for visible LEP corpus, RAG, or MCP entry
points in environment variables and local executable names. If no interface is
exposed, the continuation will rely only on the already recovered authoritative
ALEPH/LEP source records and will not invent source values.

## Verification

Run:

```bash
pixi run p3-corrected-scope
pixi run p4a-status
pixi run p4a-hadronic-continuation
pixi run p4a-hadronic-artifact
pixi run p4a-check
pixi run lint-plots
git diff --check
pixi run all
pixi run d19-thrust-downstream-gate
```

The D19 gate is expected to fail intentionally with
`unsupported_downscope_required`; `pixi run all` should not fail for that
intentional thrust-only downscope.
