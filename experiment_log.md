# Experiment Log

## 2026-05-22 16:34 UTC — Phase 1 strategy start

- Phase 1 strategy executor started from `agents/executor.md` and `phase1_strategy/CLAUDE.md`.
- No dedicated Read tool is exposed in this execution environment, so complete-file reads used `pixi run python -c ...` as a fallback. The fallback avoids `cat`, `sed`, `head`, and `tail`.
- `rg` is unavailable; file discovery uses `find`.
- The project asks orchestrated subagents to use `model: "opus"`, but this session only exposes GPT model names. The executor is proceeding under the strongest available provider override and records this as an orchestration limitation.
- Produced `phase1_strategy/plan.md` before code, figures, or strategy prose.

## 2026-05-22 16:45 UTC — Phase 1 data and MC inventory

- Metadata inspection used `pixi run python -c ...` with `uproot`. No event selection or analysis code was written.
- Data inventory: six usable data ROOT files with `t` trees and one `Something.root` file with no `t` tree. Total `t` entries in usable data: 3,050,610.
- Data `Energy` metadata show recoverable scan structure: 1993 ranges from 89.377998 to 93.043999 GeV and 1995 ranges from 89.417999 to 92.985001 GeV; 1992 and 1994 files are near peak with smaller energy ranges.
- MC inventory: 40 usable 1994 ROOT files with `t`, `tgen`, and `tgenBefore` trees. Total reconstructed `t` entries: 771,597. All MC files have `Energy` 91.199997 GeV only.
- Constraint identified [A1]: scan data appear present in data, but MC is single-energy and published per-energy luminosities must be recovered before any cross-section or lineshape fit can be a measurement.
- Constraint identified [A2]: local data/MC metadata do not yet prove that e+e-, mu+mu-, and tau+tau- candidate samples survived the `aftercut` ntuple production. Phase 2 must verify lepton-channel recoverability before `R_l`, `N_nu`, or `alpha_s(M_Z)` can be extracted from archived events.

## 2026-05-22 16:52 UTC — Phase 1 retrieval fallback

- RAG tools requested by the phase instructions are unavailable in this session, so web retrieval was used.
- Retrieved and cited: ALEPH final Z resonance parameter paper, LEP/SLD Electroweak Working Group final combination, OPAL final Zedometry paper, L3 final cross-section/asymmetry paper, PDG live Z-boson listing, PDG QCD review, and Baikov-Chetyrkin-Kuehn/Rittinger QCD O(alpha_s^4) papers.
- DECISION [D1]: the strategy will not use derived luminosity from event counts and theory cross sections. Published or independently measured luminosity per period/energy point is a required input for any absolute cross-section and lineshape result.

## 2026-05-22 17:08 UTC — Phase 1 artifact and pixi status

- Wrote `phase1_strategy/outputs/STRATEGY.md`.
- Added `all = "true"` to `pixi.toml` as the current no-op full-chain placeholder because no persistent Phase 1 analysis scripts were written yet.
- Verified `pixi run all` and `git diff --check` both pass.
- Corrected the ALEPH validation values in `STRATEGY.md` to the five-parameter ZFITTER fit values from the ALEPH paper.
