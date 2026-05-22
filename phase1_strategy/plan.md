# Phase 1 Strategy Executor Plan

Session: `phase1_strategy_executor_20260522T163413Z`

## Governing Inputs

- Executor role definition: `/sandbox/work/jfc/src/agents/executor.md`.
- Phase instructions: `phase1_strategy/CLAUDE.md`.
- Physics prompt: `prompt.md`.
- Methodology: principles, inputs, Phase 1 requirements, artifacts, tools, and downscoping.
- Conventions: `conventions/extraction.md` is applicable because the prompt defines counting ratios, invisible-width extraction, and parameter extraction from yields/width ratios. `conventions/unfolding.md` will be recorded as not applicable because no detector-level distribution is corrected to a particle-level spectrum in Phase 1's nominal technique.

## Retrieval Plan

The requested LEP RAG tools are not exposed in this session. I will use web retrieval as the fallback and log the limitation in `retrieval_log.md`. Queries will target:

- ALEPH and LEP electroweak working group Z lineshape results.
- Invisible width and number of light neutrino species at LEP.
- Hadronic pole cross-section, leptonic ratios, and published ALEPH inputs.
- QCD corrections connecting `R_l` or hadronic/leptonic widths to `alpha_s(M_Z)`, including the N4LO path requested in the prompt.

Every numerical constant or reference value included in `STRATEGY.md` will carry a citation. Values not recovered from a citable source will be omitted or explicitly flagged as unresolved inputs for Phase 2/4 lookup.

## Sample Inventory Plan

- List data files under `/sandbox/work/data` and MC files under `/sandbox/work/mc`.
- Use `pixi run ...` with `uproot` for ROOT metadata only: file sizes, top-level keys, tree names, branch names/counts, and entry counts. This is inventory only, not event selection.
- Record whether the available files appear to contain multiple years and whether recoverable scan-point information is visible in branches or file metadata.

## Strategy Artifact Structure

`phase1_strategy/outputs/STRATEGY.md` will contain:

1. Executive summary and scope.
2. Physics motivation and observable definitions.
3. External references and published validation targets.
4. Data/MC inventory.
5. Background taxonomy with expected importance.
6. Candidate selection approaches, including a cut-based and MVA-based approach to test later.
7. Technique selection and alternatives: counting `R_l`, conditional lineshape fit, invisible-width path for `N_nu`, and N4LO QCD path for `alpha_s(M_Z)`.
8. Systematic plan with explicit extraction-convention enumeration.
9. Binding decisions `[D]`, constraints `[A]`, and limitations `[L]`.
10. Reference analysis table with systematic programs.
11. Flagship figure and methodology diagram list.
12. Phase 2/3 handoff checklist, including scan-point and luminosity recovery requirements.

## Logging and Commits

- Append material actions and decisions to `experiment_log.md`.
- Maintain incremental session notes in `phase1_strategy/logs/executor_phase1_strategy_20260522T163413Z.md`.
- Commit after the plan/log scaffold, then again after the final strategy artifact and logs are complete.

## Self-Check Before Artifact

Before writing `STRATEGY.md`, I will check the executor checklist for Phase 1 relevance: no uncited numbers, no circular luminosity plan, explicit decisions and limitations, convention enumeration complete, reference methods compared, and future phases given reproducible inputs.
