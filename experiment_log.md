# Experiment Log

## 2026-05-22 16:34 UTC — Phase 1 strategy start

- Phase 1 strategy executor started from `agents/executor.md` and `phase1_strategy/CLAUDE.md`.
- No dedicated Read tool is exposed in this execution environment, so complete-file reads used `pixi run python -c ...` as a fallback. The fallback avoids `cat`, `sed`, `head`, and `tail`.
- `rg` is unavailable; file discovery uses `find`.
- The project asks orchestrated subagents to use `model: "opus"`, but this session only exposes GPT model names. The executor is proceeding under the strongest available provider override and records this as an orchestration limitation.
- Produced `phase1_strategy/plan.md` before code, figures, or strategy prose.
