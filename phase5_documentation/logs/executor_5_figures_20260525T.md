# Phase 5 Figure Aggregation Session Log

## 2026-05-25T00:00:00Z - Instructions loaded

Read the executor role definition and Phase 5 documentation instructions.
Created the Phase 5 figure aggregation plan before performing aggregation.
The active contract is reference-input hadronic validation, not independent
ALEPH reproduction; v6 row-level mapping and D19 thrust final-result paths
remain excluded from main-result usage.

## 2026-05-25T00:05:00Z - Figure symlinks created

Created `phase5_documentation/outputs/figures/` and symlinked all existing
Phase 2, Phase 3, Phase 4a, Phase 4b, and Phase 4c PDF figures using
phase-prefixed asset names. The prefixing preserves provenance and avoids
collisions for repeated basenames such as `thrust.pdf` and
`archive_cutflow.pdf`.

## 2026-05-25T00:10:00Z - Inventory written

Wrote `phase5_documentation/outputs/PHASE5_FIGURE_INVENTORY.md`. The
inventory classifies 20 figures as required main-text candidates, 42 as
required limitation/audit appendix candidates, and 52 as optional appendix
or supporting figures. The Phase 4c full-data reference-input figures are
main-result assets. The v6 row-level figures and D19-thrust-style figures
are explicitly restricted to limitation/audit appendix use.

## 2026-05-25T00:15:00Z - Checks completed

Checks passed:

- Symlink resolution: 114 Phase 5 PDF assets, 0 unresolved symlinks.
- Inventory asset references: 114 phase-prefixed figure references, 0
  missing files.
- Phase 5 AN figure-reference check: deferred because
  `ANALYSIS_NOTE_5_v*.md` does not exist until Sub-task 2.
- `pixi run lint-plots`: no plotting violations in 57 files.
- `git diff --check`: no whitespace errors.

## 2026-05-25T05:57:00Z - Ref-style comparison figures

Added user-requested `ref.pdf`-style comparison figures under
`phase5_documentation/outputs/figures/`:

- `ref_method_lineshape_fit.{pdf,png}` shows the local corrected cross sections
  and the ref.pdf-method three-parameter ISR-convoluted Breit-Wigner fit.
- `ref_style_pull_comparison.{pdf,png}` adds this work's fitted
  `sigma0_had`, `Gamma_Z`, and `M_Z` pulls to the horizontal pull format used
  by `ref.pdf` Figure 36.
- `ref_style_alpha_s_context.{pdf,png}` reproduces the `ref.pdf` alpha-s
  comparison context and adds this work's computed `R_l`-inversion
  `alpha_s(M_Z)` result.
- `ref_style_nnu_context.{pdf,png}` reproduces the `ref.pdf` Nnu comparison
  context and adds this work's computed derived-width `N_nu` result.

Wrote the transcription/provenance payload to
`phase5_documentation/outputs/ref_style_comparison_values.json`. The plots use
`ref.pdf` as the method and comparison-format source. This work's
lineshape, alpha-s, and Nnu points are recomputed from local selected-yield
data, local MC selection efficiency, and stated published reference inputs; the
transcribed `ref.pdf` values are comparison rows only.
