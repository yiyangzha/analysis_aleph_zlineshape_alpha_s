# Phase 1 Arbiter Re-Review: ALEPH Z Lineshape Strategy, Iteration 1

Arbiter: Phase 1 re-review arbiter  
Date: 2026-05-22  
Artifact: `phase1_strategy/outputs/STRATEGY.md`  
Prior arbiter: `phase1_strategy/review/arbiter/phase1_arbiter_20260522T_phase1.md`  
Fixer log: `phase1_strategy/logs/fixer_phase1_iter1_20260522T.md`

## Scope and RAG Status

I read `agents/arbiter.md` and followed its adjudication template. I also
read the physics prompt, revised strategy, prior arbiter verdict, fixer log,
all listed re-review artifacts, `methodology/06-review.md`,
`methodology/03-phases.md`, `conventions/extraction.md`,
`experiment_log.md`, and `retrieval_log.md`.

No LEP RAG tools are exposed in this session. I did not invent corpus
results. This adjudication relies on the local artifacts, methodology,
convention file, and retrieval history already logged by prior agents.

Phase 1 produced no figures or PDF, so plot-validator and rendering red
flags are not applicable.

## Verdict

**ITERATE.**

The fixer resolved the previous Category A validation-target blocker and the
major prior Category B strategy gaps. One residual Category B remains: the
Phase 2/3 handoff row for lepton-channel recoverability still uses the
undefined phrase "stable high-purity seed selections" as its pass condition.
That gate controls whether the archive can support the requested
event-count extraction of $R_\ell$, $N_\nu$, and $\alpha_s(M_Z)$, so it must
be operational before Phase 1 can pass.

This is not a regression trigger and does not require escalation. It is a
narrow Phase 1 fix followed by re-review.

## Structured Adjudication Table

| # | Finding | Source | Their Cat | Final Cat | Rationale |
|---|---|---:|---:|---:|---|
| 1 | Prior validation-target blocker is resolved: the strategy now gives cited numerical targets for $M_Z$, $\Gamma_Z$, $\sigma^0_\mathrm{had}$, $R_\ell$, $N_\nu$, and $\alpha_s(M_Z)$, and demotes OPAL/L3 to method-context references. | Physics, Critical, Added Critical, Constructive | PASS | None | Reviewers agree. The revised target table covers every requested output, satisfying the prior Category A item and Phase 1 requirement to extract comparison values before inference. |
| 2 | Prior background/control strategy weakness is resolved. | Physics, Critical, Added Critical, Constructive | PASS | None | Reviewers agree. The source-by-source table covers the requested major backgrounds with affected categories, estimate sources, control handles, normalization strategy, and uncertainty sources. |
| 3 | Prior generator/model-comparison weakness is resolved. | Physics, Critical, Added Critical, Constructive | PASS | None | Reviewers agree. The revised [D13] fixes the archived ALEPH MC as the detector-level correction source, names PYTHIA/HERWIG particle-level comparison attempts, and prevents split-MC closure from being overstated as independent model validation. |
| 4 | Luminosity and beam-energy recovery path is resolved. | Physics, Critical, Added Critical, Constructive | PASS | None | Reviewers agree. [D14] makes a machine-readable independent luminosity/beam-energy table mandatory before any absolute cross-section or lineshape measurement, with matching and missing-bin behavior specified. |
| 5 | Phase 4 width and $\alpha_s$ formula contract is resolved for Phase 1. | Physics, Critical, Added Critical, Constructive | PASS | None | Reviewers agree. The strategy now fixes the width algebra, unit-conversion requirement, covariance propagation, and the requirement to retrieve exact N4LO/QCD/EW inputs before quoting $\alpha_s$. |
| 6 | Downscope evidence requirements are resolved. | Critical, Added Critical, Constructive | PASS | None | Reviewers agree. The revised downscope table requires concrete attempted improvements and documented failure criteria before limitations can be accepted. |
| 7 | Category C cleanup from the prior arbiter is resolved. | Critical, Added Critical, Constructive | PASS | None | Reviewers agree. The electron-channel nominal/cross-check boundary, split-sample closure wording, and pixi status prose now match the requested cleanup. |
| 8 | Lepton-channel recoverability gate still uses undefined "stable high-purity seed selections." | Added Critical; Constructive | B, C | B | Reviewers disagree on severity. I side with Category B. The finding is factually correct at `STRATEGY.md:359`: "high-purity" and "stable" have no purity metric, stability metric, minimum support rule, or explicit linkage to a measured closure/stability criterion. Surrounding gates mitigate the risk, especially the next-row four-channel closure pull < 2 sigma and the selection-comparison gate, but they do not define when the lepton-channel recoverability gate itself passes. The prior arbiter explicitly requested pass/fail or action thresholds for this gate, and this fix is well under one hour. Because lepton-channel survival is a known feasibility constraint for $R_\ell$, $N_\nu$, and $\alpha_s(M_Z)$, leaving the first gate subjective weakens the strategy enough to block PASS. |
| 9 | Add a Phase 4a numerical smoke test for the width chain. | Physics | C | C | Valid suggestion. This would catch unit-conversion and covariance-wiring mistakes, but Phase 1 already requires a reviewed numerical module and independent cross-check before results are quoted. |
| 10 | Preserve generator-level object-definition notes for PYTHIA/HERWIG comparisons. | Physics | C | C | Valid suggestion. Phase 2/3 should document stable-particle, tau-decay, ISR/FSR, and visible-particle definitions, but the Phase 1 generator-comparison contract is sufficient to proceed once the Category B gate issue is fixed. |
| 11 | Expand reference-systematics comparison before Phase 4a. | Critical, Constructive | C, C | C | Valid suggestion. The Phase 1 strategy has enough reference and convention coverage to advance after the B fix, but Phase 4a must build the row-by-row completeness table against conventions and reference analyses. |

No reviewer Category A finding remains. No reviewer finding is dismissed as
out of scope. The only blocking issue is local to `STRATEGY.md` and is
cheap to repair.

## Specific Disagreement: Lepton Recoverability Gate

The added critical reviewer classifies the undefined "stable high-purity
seed selections" phrase as Category B. The constructive reviewer classifies
the same issue as Category C, arguing that the closure and fail-action gates
are strong enough to prevent unusable labels from advancing.

I assign **Category B**.

The surrounding gates are useful but not sufficient. The next row checks
whether MC truth or data control labels can support a four-channel migration
matrix with split-sample closure pull < 2 sigma. That is a later label/matrix
test. It does not define the first recoverability gate: whether e, mu, and
tau candidates are present with enough purity and stability in the periods
used for $R_\ell$ to support the nominal event-count measurement. Because
this gate decides whether $R_\ell$, $N_\nu$, and $\alpha_s(M_Z)$ can be quoted
as independent archive measurements, it must not depend on an undefined
adjective.

This remains a Phase 1 strategy issue, not a Phase 2 implementation detail,
because Phase 1 is where the objective decision gates are made binding for
later agents.

## Independent Regression and Checklist Audit

- Validation test failures without three documented remediation attempts:
  **not applicable**. Phase 1 has no validation tests or extracted results.
- Single systematic greater than 80% of total uncertainty: **not applicable**.
  No uncertainty budget exists yet.
- GoF toy distribution inconsistent with observed chi2: **not applicable**.
  No fits or toy distributions exist yet.
- Flat-prior gate or bin exclusion greater than 50%: **not applicable**.
  No bin exclusions exist yet.
- Tautological comparison presented as independent validation: **not
  triggered**. The strategy now labels split-MC as split-sample closure and
  keeps circular luminosity derivation blocked by [D1], [D8], and [D14].
- Visually identical distributions that should be independent: **not
  applicable**. No figures were produced.
- Result with greater than 30% relative deviation from a well-measured
  reference value: **not applicable**. Phase 1 defines targets but extracts
  no results.
- Binding [D] traceability: **mostly traceable**. [D1]-[D14] are present and
  the prior A/B fixes are represented in the strategy. The remaining
  traceability weakness is the operational definition of the [D5]/Phase 2
  lepton-channel recoverability gate.
- Circular fit/luminosity risk: **recognized and guarded**. The independent
  luminosity/beam-energy table is required before absolute cross sections or
  lineshape measurements. No circular fit has been performed.
- Fit chi2 identically zero: **not applicable**. No fit has been performed.

No Phase Regression trigger is present.

## Fixer Instructions

Address only the residual Category B unless a directly adjacent sentence
must be updated for consistency.

1. In the Phase 2/3 handoff table, replace the lepton-channel
   recoverability pass condition at `STRATEGY.md:359` with an operational
   rule. Do not leave "stable high-purity seed selections" undefined.

2. The rule must define, before Phase 2 execution, how Phase 2 decides:
   - candidate presence for e+e-, mu+mu-, and tau+tau- in each period used
     for nominal $R_\ell$;
   - seed purity or contamination estimate source, such as MC truth,
     sidebands, or data control regions;
   - stability, using a concrete metric such as per-period corrected seed
     rate or purity chi2/ndf <= 3, or an explicitly justified alternative;
   - what makes a channel "marginal" versus failed;
   - the fail action when no purity estimate or stability test can be made.

3. It is acceptable to avoid an arbitrary absolute purity percentage if the
   strategy instead defines "recoverable" by measurable closure/stability
   criteria, for example requiring the channel seeds to support the next-row
   four-channel migration/control-label gate with split-sample closure pull
   < 2 sigma and period consistency before the channel can enter nominal
   $R_\ell$. If the fixer chooses an absolute purity threshold, it must be
   justified by a cited reference, convention, or explicit Phase 2
   measurement rationale.

4. Keep the existing fail action: if lepton channels are absent or cannot be
   objectively validated, trigger a strategy revision for $R_\ell$, $N_\nu$,
   and $\alpha_s(M_Z)$ and do not quote them as independent event-count
   measurements from the archive.

After this edit, obtain a fresh re-review focused on the updated gate.

## Final Decision

ITERATE.
