# Phase 2 Plot Lint Fixer

## 2026-05-22 19:05 UTC

- Finding: `pixi run lint-plots` reported multiple literal `exp_label()` calls in `phase2_exploration/src/plot_exploration.py` while the file contains shared-x ratio figures.
- Fix: added `add_open_data_label(ax)` and replaced the two repeated label blocks with calls to that helper. The ratio plots still label only the main panel; the ratio axes remain unlabeled by `exp_label`.
- Regenerated outputs: `pixi run p2-plots`.
- Verification: `pixi run lint-plots` passed with no plotting violations; `git diff --check` passed.
