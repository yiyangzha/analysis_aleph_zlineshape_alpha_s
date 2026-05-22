# Phase 4a Note Writer Log

## 2026-05-22 UTC — plan mode start

- Read `agents/note_writer.md` and the required methodology files: `methodology/analysis-note.md`, `methodology/05-artifacts.md`, `methodology/appendix-plotting.md`, `methodology/appendix-checklist.md`, and `methodology/12-downscoping.md`.
- Read the upstream phase artifacts and logs: `phase1_strategy/outputs/STRATEGY.md`, `phase2_exploration/outputs/EXPLORATION.md`, `phase3_selection/outputs/SELECTION.md`, `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED.md`, `COMMITMENTS.md`, `experiment_log.md`, `retrieval_log.md`, and `phase4_inference/logs/executor_phase4a_expected_20260522T.md`.
- Read or parsed the required JSON artifacts from Phase 2, Phase 3, and Phase 4a. Numerical values in the AN will come from these JSON files when available; prose artifacts are used for context and reference-source provenance only.
- Dedicated Read tool is not available in this interface, so complete-file reads and JSON parsing were performed through `pixi run python` snippets without chunked `cat`, `sed`, `head`, or `tail` reads.

## 2026-05-22 UTC — figure inventory and classification

Mandatory inventory command run: `find . -path './.pixi' -prune -o -path './.git' -prune -o -path '*/outputs/figures/*.pdf' -print | sort`.

Required figures for main text because they document the blocked status or final diagnostic selection:

- `phase2_exploration/outputs/figures/energy_coverage.pdf` — required for scan-coverage mismatch.
- `phase2_exploration/outputs/figures/charged_multiplicity.pdf` — required for lepton-channel recoverability failure.
- `phase2_exploration/outputs/figures/particle_multiplicity.pdf` — required for low-multiplicity scarcity.
- `phase3_selection/outputs/figures/archive_cutflow.pdf` — required for stored archive diagnostic selection accounting.
- `phase3_selection/outputs/figures/selection_approach_comparison.pdf` — required for the decision to keep `passesAll` as final diagnostic selection.
- `phase3_selection/outputs/figures/nminus1_charged_multiplicity.pdf`, `nminus1_visible_momentum.pdf`, `nminus1_missing_momentum.pdf`, and `nminus1_missing_transverse_momentum.pdf` — required for per-cut diagnostic motivation.

Required figures for appendices because the note must preserve every selection-variable data/MC diagnostic:

- Phase 2 survey: `aplanarity.pdf`, `missing_momentum.pdf`, `missing_transverse_momentum.pdf`, `sphericity.pdf`, `thrust.pdf`, and `visible_momentum.pdf`.
- Phase 3 final diagnostic comparisons: `selected_charged_multiplicity.pdf`, `selected_missing_momentum.pdf`, `selected_sphericity.pdf`, `selected_thrust.pdf`, and `selected_visible_momentum.pdf`.

Optional exclusions: none. No Phase 4a figures exist, no systematic impact figures exist, and no fit diagnostics exist because the measurement model is blocked. All 20 existing PDFs will be referenced in the AN, with captions explaining that they are diagnostic or recoverability evidence rather than expected physics results.

## 2026-05-22 UTC — AN plan

Output file: `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v1.md`.

Bibliography: create `phase4_inference/4a_expected/outputs/references.bib` only with verified entries corresponding to sources already listed in `STRATEGY.md` or `retrieval_log.md`. The AN will cite reference papers as validation and methodology context, while explicitly avoiding local expected or observed values for `M_Z`, `Gamma_Z`, `sigma0_had`, `R_l`, `N_nu`, or `alpha_s(M_Z)`.

Title/metadata and Change Log:

- YAML title, author/status metadata, bibliography path, and abstract.
- `# Change Log {-}` immediately after metadata/abstract area.
- Phase 4a v1 entry: initial blocked-method AN version; documents that expected physics values are intentionally not quoted.

Required AN section structure:

1. Introduction — physics objective, original measurement contract, and blocked Phase 4a status.
2. Data samples — structured data sample table by archive period and MC sample summary table; luminosity fields marked missing by design because D1 forbids deriving luminosity from event counts.
3. Event selection — lepton-channel recoverability gate, stored archive diagnostic selection, diagnostic cutflows, N-1 figures, and variable-quality decisions.
4. Corrections / unfolding — inactive counting, lineshape, invisible-width, and `R_l` to `alpha_s(M_Z)` contracts with displayed equations. This section will state why no correction factors, response matrices, closure tests, or covariance matrices can be built.
5. Systematic uncertainties — one blocked-source subsection for each Phase 4a systematic completeness source: luminosity; beam energy; selection efficiency/acceptance; lepton ID/category migration/Bhabha treatment; backgrounds; ISR/FSR/EW corrections; hadronization/QCD model; MC statistics; correlated covariance/fit model. Each subsection will use the 4-part template adapted to blocked status.
6. Cross-checks — completed non-result cross-checks: local recovery checks, no-circular-luminosity guard, event-shape-substitution guard, and diagnostic selection stability.
7. Statistical method — intended likelihood/chi2 and covariance contracts marked inactive because required inputs are missing.
8. Results — Phase 4a blocker matrix, null physics-result table, recovery diagnostics, commitments traceability, and explicit statement that Phase 4b should not proceed as a 10% unblinding.
9. Comparison to prior results and theory — reference analyses used as targets only; no local pull or compatibility claim because no local result exists.
10. Conclusions — blocked-method conclusion and allowed interpretation of current diagnostics.
11. Future directions — exact unblocking inputs and priority order using the downscoping protocol from `methodology/12-downscoping.md`.
12. Known limitations and open questions — physicist-facing limitation narrative distinct from the appendix limitation index.
13. Appendices — machine-readable provenance, extraction convention status, systematic completeness table, commitment traceability, figure inventory, limitation index, and reproduction contract.

Tables planned:

- Data sample summary: one row per local data archive file, with preselection events from `phase2_exploration/outputs/sample_inventory.json`/`yields.json`, year information from `yields.json`, local energy coverage from Phase 1/2 artifacts and Phase 3 recovery JSON, and luminosity marked unknown/missing.
- MC sample summary: one row for the 40 local 1994 detector-level MC files, with reconstructed entries from `yields.json` and energy coverage from `recovery_status.json`; generator/cross-section/k-factor marked unavailable in current artifacts.
- Lepton-channel recoverability seed table from `yields.json` and `event_summary.json`.
- Phase 4a blocker matrix from `blocker_matrix.json`.
- Strategy decision traceability from `commitment_status.json`.
- Extraction convention status from `commitment_status.json`.
- Systematic completeness table from `commitment_status.json`.
- Phase 3 approach comparison from `selection_comparison.json`.
- Phase 3 variable-quality table from `variable_quality.json`.
- Null physics-result table from `expected_diagnostics.json`.

Figure placement:

- Data samples: Phase 2 energy coverage.
- Event selection: Phase 2 multiplicity recoverability plots; Phase 3 archive cutflow; Phase 3 approach comparison; Phase 3 N-1 per-cut diagnostics.
- Cross-checks: Phase 3 selected diagnostic distributions.
- Appendix: all remaining Phase 2 and Phase 3 diagnostic figures not already shown in the main text, with cross-references from the relevant sections.

Systematic/source subsections:

- Luminosity — physical origin: absolute normalization; status blocked by missing independent luminosity table.
- Beam energy — physical origin: scan point and lineshape calibration; status blocked by missing beam-energy uncertainties/correlations.
- Selection efficiency and acceptance — physical origin: detector and cut acceptance; status blocked for full measurement because local inputs only support diagnostics.
- Lepton ID, category migration, and Bhabha treatment — physical origin: four-channel classification and electron-channel t-channel correction; status blocked by missing lepton samples, labels, PID mapping, and correction covariance.
- Background normalization and composition — physical origin: non-signal contamination; status blocked by missing channel model and control regions.
- ISR, FSR, and electroweak radiative corrections — physical origin: conversion from raw counts/cross sections to pseudo-observables; status blocked because no corrected cross sections or `R_l` input exist.
- Hadronization and QCD model for `alpha_s(M_Z)` — physical origin: `R_l` to QCD extraction; status blocked because `R_l` is unavailable and exact theory contract remains downstream.
- MC statistics — physical origin: finite simulated samples; status blocked because no efficiency/background estimate is derived.
- Correlated covariance and fit model — physical origin: joint uncertainty propagation; status blocked because no likelihood/chi2 model exists.

Self-check plan:

- Run a pixi figure-path existence check for every AN figure target.
- Run a pixi markdown sanity check for raw HTML, lowercase `[gev]`, forbidden result-claim phrases, missing bibliography path, and rough counts.
- Report display equation count, figure references, tables, word count, and deviations from the 50-100 page target due to the blocked scope.

## 2026-05-22 UTC — AN draft written

- Wrote `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v1.md`.
- Wrote `phase4_inference/4a_expected/outputs/references.bib` with verified source entries corresponding to references already listed in `STRATEGY.md` and `retrieval_log.md`.
- The draft keeps the Phase 4a scientific status blocked: all requested physics-result fields remain null, no luminosity is derived, and no prior ALEPH/LEP value is presented as a local result.

## 2026-05-22 UTC — self-checks

- First figure-path check found one non-existent reference to `selected_missing_transverse_momentum.pdf`; removed that figure reference because Phase 3 did not produce that PDF.
- Fixed an inline math typo in the lepton/category-migration systematic subsection.
- Reran the pixi markdown sanity check. Results: 20 figure references, 0 missing figures, 0 raw HTML blocks, 0 lowercase `[gev]` instances, 0 forbidden `Measured alpha_s` or `fitted M_Z` phrases, 9 display equations, 17 labelled table captions, 9,765 words, 0 forbidden standalone math tokens, 0 short captions, and 0 `\mathrm` instances in headings or captions.
- Ran `pixi run p4a-check`: passed. This verifies the Phase 4a expected-result artifact still has null physics-result fields and no forbidden result-claim phrases.
- Ran `git diff --check`: passed.
