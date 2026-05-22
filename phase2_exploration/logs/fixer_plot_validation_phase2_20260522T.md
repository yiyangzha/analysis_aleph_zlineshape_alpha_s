# Phase 2 Plot Validation Fixer Log

## 2026-05-22 19:32 UTC

- Input finding: the first Phase 2 plot validation failed with automatic Category A issues: clipped ratio-panel content in eight ratio figures and missing `GeV^-1` density units in three GeV-valued normalized distributions.
- Located the relevant code in `phase2_exploration/src/plot_exploration.py`.
- Implemented `ratio_ylim(...)`, which sets ratio-panel limits from finite displayed interval extents (`ratio ± ratio_err`) with a margin instead of using percentiles of central values only.
- Implemented `density_ylabel(...)`, which labels GeV-valued unit-area densities as `Unit-area density [GeV^-1]` while keeping dimensionless variables as `Unit-area density`.
- Regenerated figures with `pixi run p2-plots`.
- Verification: `pixi run lint-plots` passed with no plotting violations; `git diff --check` passed.
