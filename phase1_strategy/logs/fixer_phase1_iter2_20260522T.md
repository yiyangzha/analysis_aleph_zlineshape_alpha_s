# Phase 1 Fixer Iteration 2

## Scope

- Residual Category B from `phase1_strategy/review/arbiter/phase1_arbiter_rereview_20260522T_iter1.md`: the Phase 2/3 handoff table left "stable high-purity seed selections" undefined for lepton-channel recoverability.
- Owned files: `phase1_strategy/outputs/STRATEGY.md`, `experiment_log.md`, and this session log.

## Understand

The lepton recoverability gate decides whether e+e-, mu+mu-, and tau+tau- channels can enter the nominal event-count extraction of $R_\ell$, and therefore derived $N_\nu$ and $\alpha_s(M_Z)$. The current strategy used subjective adjectives without defining candidate support, purity/contamination evidence, stability, marginal status, or failed status.

## Locate

- `phase1_strategy/outputs/STRATEGY.md`, "Phase 2 and Phase 3 Handoff" table, row "Lepton-channel recoverability".

## Fix

- Replaced the undefined "stable high-purity seed selections" pass condition with an operational gate:
  - e+e-, mu+mu-, and tau+tau- seed candidates must be present in every period entering nominal $R_\ell$.
  - Each channel-period needs a purity or contamination estimate from MC truth labels, or from independent data sidebands/control regions if truth labels are unavailable.
  - Stability is defined by per-period corrected seed-rate or purity chi2/ndf <= 3, with a pre-declared exact-binomial/toy GoF allowed when chi2 is inappropriate.
  - Marginal and failed states are explicitly defined.
  - Failure preserves the existing strategy-revision action for $R_\ell$, $N_\nu$, and $\alpha_s(M_Z)$.

## Neighborhood Check

- Checked the adjacent migration/control-label gate and selection-quality gates. The revised recoverability row now explicitly feeds the next-row four-channel closure gate and uses chi2/ndf thresholds consistent with the neighboring MVA-input and operating-point gates.

## Verify

- `pixi run all` passed. The current `all` task remains the Phase 1 no-op placeholder `true`.
- `git diff --check` passed with no whitespace errors.

## Status

- RESOLVED: residual Category B lepton recoverability gate.
