# Fixer Plan: Corrected Hadronic-Only Continuation Scope

Date: 2026-05-23 06:14 UTC

Compatibility limitation: repository instructions require analysis subagents
to run as model `opus`, but this execution tool exposes no `opus` selector.
This fixer proceeds with the highest available model and records the
limitation here for audit.

Ownership scope for this pass:

- `phase1_strategy/outputs/STRATEGY.md`
- `COMMITMENTS.md`
- `experiment_log.md`
- `phase1_strategy/logs/fixer_corrected_scope_20260523T061427Z.md`

No Phase 2/3/4 code, plots, inference artifacts, AN files, `pixi.toml`, or
review artifacts will be modified.

## Findings To Resolve

1. The strategy overextended the local lepton-channel blocker into a broader
   statement that hadronic-only work is not a success path.
2. Decisions [D10] and [D15] incorrectly exclude event-shape alpha_s and
   hadronic-only continuation under the corrected prompt.
3. The strategy currently activates extraction conventions only; thrust
   unfolding now requires `conventions/unfolding.md` activation.
4. The strategy lacks an explicit input-provenance table for the corrected
   hadronic lineshape, thrust unfolding/alpha_s, and published-input-derived
   quantities.
5. `COMMITMENTS.md` tracks stale D10/D15 meanings and must separate the
   blocked independent four-channel path from the active hadronic/thrust path.

## Planned Edits

- `STRATEGY.md`
  - Revise the Summary and "Revision after Phase 2" sections to state the
    corrected scope: independent local e/mu/tau, R_l, Gamma_l, and fully
    independent four-channel reproduction remain blocked, while hadronic
    lineshape, thrust unfolding, thrust alpha_s, and published-input-derived
    N_nu/R_l remain feasible goals.
  - Revise Observable Definitions for R_l, N_nu, and alpha_s so R_l-based
    local alpha_s remains blocked unless lepton inputs are recovered, while
    thrust-based alpha_s is explicitly in scope as a distinct measurement.
  - Update Reference Analyses to include hadronic event-shape/thrust sources
    with only verified source metadata and source-needs caveats where details
    are not yet extracted.
  - Add an Input Provenance table categorizing planned inputs as archived
    data, MC, published external input, or theory input.
  - Replace the convention enumeration with separate extraction and unfolding
    tables, each using "Will implement" or "Not applicable because..."
  - Revise the systematic plan into hadronic lineshape and thrust
    unfolding/alpha_s components, preserving the no-arbitrary-variations rule.
  - Formally revise [D10] and [D15], add coherent new labels as needed, and
    update constraints, limitations, Phase 3 handoff, flagship figures, and
    methodology diagrams so stale blocked statements cannot be misread.
- `COMMITMENTS.md`
  - Update D2/D3/D8/D10/D13/D14/D15 statuses for corrected scope.
  - Add or revise commitments for thrust unfolding and event-shape alpha_s.
  - Add unfolding convention commitments.
- `experiment_log.md`
  - Append a dated entry summarizing the Phase 1 regression fix and noting
    that no downstream implementation was performed in this pass.

## Verification Plan

- Run `git diff --check`.
- Run cheap artifact sanity checks with text search for stale D10/D15 broad
  blocked phrases and for required corrected-scope terms.
