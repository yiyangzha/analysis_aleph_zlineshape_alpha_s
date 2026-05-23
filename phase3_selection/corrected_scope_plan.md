# Phase 3 Corrected-Scope Re-execution Plan

Date: 2026-05-23

## Scope

This pass non-destructively extends Phase 3 for the corrected active scope in `prompt.md` and `phase1_strategy/outputs/STRATEGY.md`. The previous `SELECTION.md` and JSON outputs remain audit evidence for the blocked independent four-channel path. New corrected-scope outputs will explicitly supersede the stale "diagnostics only" framing for Phase 4a handoff, without quoting final `M_Z`, `Gamma_Z`, `sigma0_had`, `R_l`, `N_nu`, or `alpha_s(M_Z)` values.

## Scripts

1. Add `phase3_selection/src/corrected_scope_processing.py`.
   - Read local data and MC ROOT files through `uproot` using columnar `awkward`/`numpy`.
   - Produce archived-data hadronic selected yields by file, year, local energy value, and coarse scan grouping.
   - Produce MC hadronic efficiency inputs at 91.199997 GeV using reconstructed `t` selected numerator and `tgenBefore` denominator, plus a conservative paired-reconstructed denominator from `t`/`tgen` where useful.
   - Validate thrust branch families in `t`, `tgen`, and `tgenBefore`.
   - Recompute detector-level thrust from reconstructed four-vectors on a documented slice first, then scale only if the slice is cheap enough. The recomputation uses the standard thrust definition over particle three-momenta and records agreement against `t/Thrust`.
   - Prepare detector-to-truth thrust response feasibility summaries for `t -> tgen` and `t -> tgenBefore`.
   - Write machine-readable outputs in `phase3_selection/outputs/`:
     - `hadronic_yields_corrected_scope.json`
     - `hadronic_efficiency_inputs_corrected_scope.json`
     - `thrust_branch_validation_corrected_scope.json`
     - `phase3_comparison_corrected_scope.json`
     - `blocked_lepton_evidence_corrected_scope.json`

2. Add `phase3_selection/src/write_selection_corrected_scope.py`.
   - Read the corrected-scope JSON outputs plus existing recovery/diagnostic JSON.
   - Write `phase3_selection/outputs/SELECTION_CORRECTED_SCOPE.md`.
   - Include provenance labels for all inputs: archived data, MC, published external input, and theory input.
   - Preserve blocked independent lepton, local `R_l`, local `Gamma_l`, local `N_nu`, and local `R_l -> alpha_s` evidence.
   - Provide Phase 4a handoff for hadronic lineshape preparation and thrust response/correction preparation.

## Grouping And Comparisons

- Local scan grouping options:
  - exact rounded local `Energy` values by year and file;
  - coarse scan groups `peak`, `low_scan`, `high_scan`, plus `near_peak_side` for local inventory;
  - published-ALEPH nearest energy assignment only as preparation if the existing Phase 4a mapping JSON is present, never as a luminosity derivation.
- Efficiency and acceptance options:
  - nominal near-peak local MC archive `passesAll` efficiency using `tgenBefore` as denominator;
  - paired reconstructed denominator using `t` entries for selected fraction after finite branch checks;
  - off-peak use marked limited because local detector MC is single-energy.
- Thrust correction options:
  - primary preparation: OPAL-style bin-by-bin correction feasibility from `t/Thrust` and candidate truth thrust;
  - alternative preparation: response-matrix or iterative/matrix unfolding feasibility from detector/truth bin migration;
  - moment-level correction listed as lower-dimensional cross-check for Phase 4 if bin response is poor.

## Figures

No new figures are planned in this pass unless the JSON validations reveal a failure that needs visual diagnosis. The deliverables requested are preparation-level tables and JSON handoffs; existing Phase 2/3 figures already document detector-level data/MC diagnostic differences. If new figures become necessary, they will be produced as PDF and PNG under `outputs/figures/`, follow `appendix-plotting.md`, and `pixi run lint-plots` will be run.

## Pixi Tasks

- Add `p3-corrected-scope = "python phase3_selection/src/corrected_scope_processing.py"`.
- Add `p3-corrected-artifact = "python phase3_selection/src/write_selection_corrected_scope.py"`.
- Update `p3` to run the existing Phase 3 chain followed by the corrected-scope processing and artifact writer.
- Update `all` so the full chain includes the corrected-scope Phase 3 outputs before Phase 4 tasks.

## Verification

- Prototype thrust recomputation on approximately 1000 events first and record runtime/feasibility.
- Run `pixi run p3-corrected-scope`.
- Run `pixi run p3-corrected-artifact`.
- Run `pixi run p3`.
- Run `pixi run all` if runtime remains reasonable; otherwise run targeted Phase 3 and cheap downstream checks and document why full `all` was not rerun.
- Run `pixi run lint-plots` if any new figures are produced, and run it as a cheap global guard even if no figures are produced.
- Run `git diff --check`.

## Open Risks To Document

- `tgen` and `tgenBefore` semantics may not be fully resolvable from branch names alone; the output must identify nominal/cross-check candidates without overclaiming ISR/FSR or neutrino treatment.
- Local MC is single-energy 1994 only, so scan-dependent detector efficiency remains a limitation unless Phase 4 activates published/cited corrections or additional MC.
- Recomputed thrust may not match `t/Thrust` exactly if branch uses archive-specific particle weighting, missing-momentum treatment, or a convention not encoded in the four-vector arrays; any mismatch must be reported rather than hidden.
