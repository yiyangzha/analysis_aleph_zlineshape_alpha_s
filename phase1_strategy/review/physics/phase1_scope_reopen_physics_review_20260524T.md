# Phase 1 Scope-Reopen Physics Review

Date: 2026-05-24 UTC

Role: Phase 1 physics reviewer for the scope-reopen strategy addendum.

Artifact reviewed: `phase1_strategy/outputs/STRATEGY_SCOPE_REOPEN_20260524T.md`

Verdict: **PASS** for downstream re-execution only.

This PASS does not authorize publication, the Phase 4b human gate, Phase 4c,
full unblinding, final hadronic lineshape results, final thrust results, local
lepton results, local `R_l`, local `Gamma_l`, local `N_nu`, or any alpha_s
result.

## Process Limitation

Repository instructions require analysis subagents to use `model: "opus"`.
This execution interface exposes no opus/model override, so this physics
review used the inherited model available here. I did not read methodology or
conventions, per the user instruction for this physics-merits-only review.

## Review Scope

I read:

- `prompt.md`
- `phase1_strategy/outputs/STRATEGY_SCOPE_REOPEN_20260524T.md`
- `phase1_strategy/outputs/STRATEGY.md`
- `COMMITMENTS.md`
- `phase3_selection/outputs/SELECTION_PHASE3_REGRESSION_FROM_4A.md`
- `phase3_selection/outputs/phase3_regression_d19_status_from_4a.json`
- `phase4_inference/4b_partial/review/arbiter/phase4b_v6_arbiter_20260524T.md`

I evaluate only physics merits and scope soundness.

## Physics Assessment

The corrected scope is physically sound for a Phase 1 reopen. It cleanly
separates the blocked local four-channel branch from the still-viable hadronic
archive program. The addendum keeps independent local e+e-, mu+mu-, tau+tau-,
local `R_l`, local `Gamma_l`, local `N_nu`, and local `R_l` alpha_s blocked.
That is the right physics conclusion for hadronic-aftercut ntuples with no
validated lepton-channel labels, no compact PID calibration, no strict
low-prong data support, and `process = -1` in the local archive.

The hadronic lineshape branch is framed correctly as active preparation, not
as an approved measurement. Its blockers are the physically necessary ones:
exact local-period to published-luminosity denominator mapping,
correction/background applicability, full generated-to-selected efficiency,
off-peak acceptance or detector MC, complete covariance, and an
ISR-convoluted Breit-Wigner or equivalent fit. The addendum preserves the
anti-circularity requirement that luminosity must not be derived from selected
counts and that published cross-section material such as ALEPH Table 21 may be
validation-only, not calibration or tuning.

The current D19 thrust path is correctly not revived. The Phase 3 regression
evidence is decisive for the nominal stored `passesAll` plus `t/Thrust` path:
the peak gate has chi2/ndf = 23.2301 with p = 4.14e-40, and the 1994 near-peak
gate has chi2/ndf = 22.4517 with p = 1.22e-38. The regression artifact also
shows max pulls above the predeclared gate and poor modelling in support
variables. The addendum's requirement that any replacement event-shape path be
predeclared, supported by new Phase 3 evidence, protected by a no-tuning guard,
and reviewed before Phase 4 use is physically appropriate.

The provenance categories are sufficient for reopening the strategy:
`measured_from_archived_data`, `measured_from_MC`, `published_external_input`,
and `theory_input`. Together with D1 anti-circularity and D21
independence/tautology classification, these categories are enough to prevent
the main circular-calibration failure mode at the strategy level. Downstream
artifacts must still use them strictly, because `published_external_input` can
contain both legitimate external calibration inputs and validation targets.

## Findings

### Category A

None.

### Category B

None.

### Category C

C1. Downstream input ledgers should add a physics-role field in addition to
the provenance category.

Evidence: the addendum correctly requires exact provenance labels and states
that Table 21 is validation-only. However, the single
`published_external_input` category can include luminosities, beam energies,
background/correction candidates, covariance inputs, and published reference
results. These do not all have the same role. Future Phase 3/4 tables should
separate at least `calibration_or_fit_input`, `validation_reference`, and
`diagnostic_only` roles to make circular uses visible. This is a handoff
clarification, not a blocker to re-execution.

C2. The replacement thrust/event-shape branch should keep the D19 failure
numbers attached to any future support artifact.

Evidence: the addendum already requires the D19 failure evidence to remain
visible and prohibits direct revival. A future replacement support artifact
should repeat the peak and 1994 near-peak failure summary next to the proposed
observable definition so reviewers can verify that the new path is a
physics-defined replacement, not a retuned version of the failed path.

## Required Status To Carry Forward

Human gate remains blocked.

Phase 4c remains unauthorized.

The current D19 thrust path remains `unsupported_downscope_required`.

Final `M_Z`, `Gamma_Z`, `sigma0_had`, thrust, `R_l`, `Gamma_l`, `N_nu`, and
alpha_s results remain unauthorized until the relevant downstream evidence,
review, and gate requirements are satisfied.

## Verdict

**PASS** for the Phase 1 scope-reopen strategy addendum as a basis for
non-destructive downstream re-execution.

This is not a publication approval and not a human-gate approval.
