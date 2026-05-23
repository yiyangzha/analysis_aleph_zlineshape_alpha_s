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

## ALEPH Source-Recovery Implementation

Finding: Category A luminosity/beam-energy source recovery was incomplete because the cited ALEPH PDF contains extractable tables.

Planned local changes:

- Add `phase4_inference/src/aleph_ep_99_104_inputs.py` with manually transcribed CERN-EP-99-104 Tables 2, 4, 5-7, and local-year Table 21 rows, with source table/page metadata.
- Extend `phase4_inference/src/write_expected_feasibility.py` to write `aleph_ep_99_104_inputs.json` and `aleph_ep_99_104_mapping.json`.
- Reclassify the luminosity/beam-energy blocker as partial source recovery with incomplete mapping/covariance, not as unrecovered.
- Keep `can_quote` false and preserve the blocked-method conclusion because lepton samples/labels and off-peak detector modelling remain blocked.

Source extraction notes:

- Downloaded `https://cds.cern.ch/record/396345/files/ep-99-104.pdf` and extracted text with `pixi exec --spec poppler pdftotext -layout`.
- Table 2 appears on PDF page 17; Table 4 on PDF page 19; Tables 5-7 on PDF pages 25-27; Table 21 on PDF page 75; Ref. 41 appears on PDF page 95.
- Ref. 41 pointer attempts reached redirects, DNS failure, TLS host-name mismatch, or HTTP 403; the complementary material is documented as not recovered.

Implementation result:

- `pixi run p4a-expected` passed and regenerated `INFERENCE_EXPECTED.md`, `blocker_matrix.json`, `commitment_status.json`, `expected_diagnostics.json`, `aleph_ep_99_104_inputs.json`, and `aleph_ep_99_104_mapping.json`.
- `pixi run p4a-check` passed with the expanded source-recovery checks.
- Mapping summary: all 3,050,610 local entries receive a nearest same-year Table 4 assignment; the residual summaries show incomplete period mapping, with the largest residual 0.48999699999998825 GeV in the merged 1995 file and 0.20900100000000066 GeV in the merged 1994P3 file.
- Neighborhood check: D8, D14, the luminosity/beam-energy blocker row, extraction per-subperiod granularity, luminosity/beam-energy systematic completeness rows, `COMMITMENTS.md`, `retrieval_log.md`, and `experiment_log.md` were updated together to avoid stale "not recovered" language in generated Phase 4a artifacts.

## Continuation After ALEPH Source-Recovery Commit

Resume point: commit `5f51f70 fix(phase4a): recover ALEPH luminosity inputs` is clean and verified. The ALEPH source-recovery chunk will not be redone unless a later verification check exposes a concrete issue.

Remaining targeted fixes:

1. Apply the Phase 3 display-only sparse-bin ratio policy to Phase 2 ratio panels, regenerate Phase 2 plots, and update captions/metadata to state that masked display bins remain included in quantitative diagnostics.
2. Repair BibTeX metadata for ALEPH, OPAL, and L3 Z-pole references using the verified official titles, DOI, journal, volume, page, and issued-year metadata requested by the arbiter.
3. Copy all AN-used Phase 2/3 figure PDFs and PNGs into the Phase 4a output-local `figures/` directory, update AN figure references to `figures/...pdf`, and add the required `COMPOSE:`/`FLAGSHIP` comments.
4. Rebuild the Phase 4a AN/PDF and run the requested verification checks: `pixi run p2-plots`, `pixi run p4a-check`, `pixi run lint-plots`, figure-reference and PNG-pair checks, BibTeX/citation coverage sanity check, PDF/log fixed-string checks, and `git diff --check`.

## Phase 2 Sparse-Ratio Display Fix

Finding: Phase 2 ratio panels carried sparse high-uncertainty tail bins into the visible ratio axis, compressing the readable data/MC comparison in Phase 4a AN figures.

Fix: `phase2_exploration/src/plot_exploration.py` now uses the same display-only ratio mask as Phase 3: finite positive data/MC ratio, at least 25 raw data and MC events in the bin, and relative ratio uncertainty no more than 100%. The mask is applied only to the ratio-panel points and y-axis range; the normalized spectra and Phase 2 `variable_survey.json` chi2/ndf diagnostics are unchanged.

Verification: `pixi run p2-plots` passed and regenerated Phase 2 figures and `figure_captions.json`. The caption metadata now reports displayed, masked, and valid ratio-bin counts for every Phase 2 ratio figure. Neighborhood check: all Phase 2 ratio comparison figures, not only the three named by the arbiter, now carry the display policy and the quantitative-diagnostics preservation statement; the energy-coverage raw-count plot is explicitly left without ratio-display metadata.

## BibTeX Metadata Fix

Finding: the Phase 4a BibTeX validator found an official-record title mismatch for `ALEPHZedometry1999` and missing published DOI/journal metadata for `OPALZedometry2000` and `L3ZPole2000`.

Fix: `phase4_inference/4a_expected/outputs/references.bib` now uses the official ALEPH title `Measurement of the Z Resonance Parameters at LEP` with EPJ C 14, pages 1-50, issued 2000, DOI `10.1007/s100520000319`; OPAL now has DOI `10.1007/s100520100627`, EPJ C 19, pages 587-651, issued 2001; L3 now has DOI `10.1007/s100520050001`, EPJ C 16, pages 1-40, issued 2000.

Neighborhood check: the three Z-pole reference entries were checked together for title, journal, volume, pages, issued year, DOI, arXiv/url retention, and plain-text title formatting compatible with citeproc.

## Orchestrator Packaging Completion

The continuation fixer stalled after copying output-local figures, updating Phase 4a AN figure paths, and rebuilding the note. The orchestrator completed only packaging and typesetting cleanup: rounded long display-only table entries that point to source JSONs, removed stale phase-number wording from carried-forward figure captions, rebuilt `ANALYSIS_NOTE_4a_v1.tex` and `ANALYSIS_NOTE_4a_v1.pdf` through pandoc/postprocess/tectonic, and cleaned generated log whitespace.

Verification after rebuild: `pixi run p4a-check` passed, `pixi run lint-plots` passed, `git diff --check` passed after log cleanup, the TeX log had zero unresolved-reference hits and zero LaTeX blocker hits, and the output-local figure check found 20 PDF references, no missing PDFs, no missing PNG partners, four `COMPOSE:` annotations, and four `FLAGSHIP:` annotations.
