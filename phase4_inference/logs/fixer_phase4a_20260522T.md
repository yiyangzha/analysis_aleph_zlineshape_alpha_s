# Phase 4a Fixer Log

Session: `fixer_phase4a_20260522T`  
Role: targeted Phase 4a fixer  
Start: 2026-05-22T00:00:00Z

## Initial Plan

Inputs read so far:

- `agents/fixer.md`
- `phase4_inference/4a_expected/review/arbiter/phase4a_arbiter_20260522T.md`
- Phase 4a physics, critical, constructive, plot-validation, and BibTeX-validation reviews
- `pixi.toml`

Execution constraints:

- Make targeted fixes only; preserve the blocked-method conclusion unless source recovery genuinely changes a blocker.
- Do not fit a Z lineshape or infer luminosity from local event counts.
- Run analysis/build commands through `pixi`.
- Append `experiment_log.md` and `retrieval_log.md` where the fix changes source-recovery or analysis status.
- Commit this plan before implementation, then commit each finding or tightly coupled group.

Findings and planned fixes:

1. ALEPH luminosity/beam-energy source recovery and downscope evidence (Category A)
   - Locate the current blocker/status generation in `phase4_inference/src/write_expected_feasibility.py` and the existing Phase 4a JSON/AN artifacts.
   - Fetch or use a local copy of `https://cds.cern.ch/record/396345/files/ep-99-104.pdf`.
   - Extract the relevant published information into a machine-readable Phase 4a artifact: Table 4 energies/luminosities, Table 2 scan-point energy covariance content, Tables 5-7 luminosity systematic/correlation content, and Table 21 cross-section material only as consistency/source context.
   - Pursue and document the complementary covariance pointer if reachable.
   - Add a mapping test against local file/year/period/energy metadata without deriving luminosity from event counts.
   - Update `blocker_matrix.json`, `commitment_status.json`, `expected_diagnostics.json`, `COMMITMENTS.md`, `INFERENCE_EXPECTED.md`, the AN, `experiment_log.md`, and `retrieval_log.md` with recovered/mapped/unmapped/remaining-blocker status.

2. Phase 2 sparse-ratio display policy (Category A)
   - Apply the Phase 3 display-only sparse-bin ratio mask to `phase2_exploration/src/plot_exploration.py`.
   - Preserve quantitative diagnostics and document that omitted ratio-panel bins remain included in diagnostics if true.
   - Regenerate Phase 2 figures with `pixi run p2-plots`.

3. BibTeX metadata (Category A/B)
   - Correct `ALEPHZedometry1999` title to `Measurement of the Z Resonance Parameters at LEP` and add verified DOI/publication metadata.
   - Add OPAL and L3 DOI, journal, volume, pages, and publication year metadata.

4. AN figure packaging/grouping (Category B)
   - Copy used Phase 2/3 figure PDFs and PNGs into `phase4_inference/4a_expected/outputs/figures/`.
   - Update AN markdown references to output-local `figures/...pdf` paths.
   - Add required `COMPOSE:` annotations for Phase 2 variable survey, Phase 3 N-1 figures, selected-variable diagnostics, and appendix event-shape/momentum diagnostics; add `FLAGSHIP` comments for core figures.

5. Rebuild and verification
   - Regenerate Phase 4a artifacts and rebuild the AN/PDF.
   - Run at minimum `pixi run p4a-check`, `pixi run lint-plots`, `git diff --check`, a TeX/PDF build/log check, a figure-reference check, and a BibTeX/citation coverage sanity check.
   - Leave the worktree clean.
