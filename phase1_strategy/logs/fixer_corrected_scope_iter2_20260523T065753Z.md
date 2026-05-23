# Phase 1 Fixer Corrected-Scope Iteration 2

Timestamp: 2026-05-23T06:57:53Z
Role: Fixer

Compatibility limitation: repository instructions require subagents to run as
model `opus`, but this execution tool exposes no `opus` selector. Proceeding
with the highest available model and recording the limitation here and in
`experiment_log.md`.

## Plan

1. Read the arbiter verdict, current strategy, commitments, experiment log,
   relevant conventions, and Phase 1/review methodology.
2. Verify public event-shape references from accessible public sources, using
   downloaded arXiv source where available and browser-extracted PDF text for
   ALEPH 2004.
3. Update only `phase1_strategy/outputs/STRATEGY.md` and `COMMITMENTS.md` to
   resolve the Category A/B findings while preserving the corrected
   hadronic/thrust scope and blocked independent lepton-channel status.
4. Append an audit entry to `experiment_log.md` and this session log.
5. Verify with `git diff --check` and text searches for the stale deferral
   phrases named by the arbiter.

## Findings and Fixes

### Category A 1: Particle-Level Thrust Definition

Understand: the active thrust branch lacked a Phase 1 binding definition, so
later phases could redefine the measured observable.

Locate: `STRATEGY.md` Observable Definitions, convention table, and
commitments [D17].

Fix: added [D19] defining normalized $\tau=1-T$, stable particles with
`c tau > 10 mm`, charged/neutral inclusion, neutrinos and photons included,
full particle-level phase space, ISR selection matching, FSR inclusion,
peak-only nominal scope, scan-inclusive cross-check rules, and mapping from
the reconstructed `Thrust` branch to MC `tgen`/`tgenBefore` truth.

Verify: stale deferral phrase `will implement before Phase 4a thrust results`
was removed; `COMMITMENTS.md` now marks the precise particle-level definition
commitment complete for Phase 1.

Neighborhood check: reviewed nearby thrust alpha_s contract, unfolding
convention rows, decisions list, and Phase 2/3 handoff for contradictions.

### Category A 2: Event-Shape Reference Extraction and Method Parity

Understand: the event-shape references were named but not extracted at Phase
1 depth, and no local parity decision chose a thrust correction path.

Locate: `STRATEGY.md` Reference Analyses and Validation Targets and
COMMITMENTS unfolding rows.

Fix: replaced the deferred event-shape metadata table with extracted ALEPH
2004, OPAL 2005, and OPAL 2011 rows covering observable definitions,
correction/response method, validation/covariance/systematics, theory and
hadronization treatment, fit policy, and numerical/distribution targets.
Added [D20]: primary OPAL-style bin-by-bin correction if validation passes,
with iterative/matrix or moment-level correction as mandatory cross-check.

Verify: stale deferral phrase `Phase 4a must extract` no longer appears in
the event-shape reference section. `COMMITMENTS.md` now marks literature
extraction from at least two event-shape references complete for Phase 1.

Neighborhood check: checked the thrust systematic plan and convention rows
for consistency with the OPAL-style primary and alternative-method
cross-check.

### Category B 3: Active Phase 3 Comparison Plan

Understand: the active hadronic/thrust continuation needed concrete Phase 3
option comparisons, not only blocked four-channel alternatives.

Locate: `STRATEGY.md` Candidate Selection Approaches for Phase 3 and active
hadronic/thrust commitments.

Fix: added an Active Phase 3 Comparison Plan for hadronic scan grouping,
hadronic efficiency/acceptance, and thrust correction/unfolding, each with
multiple options where feasible and quantitative metrics: closure pull,
stress-test p-value, covariance condition, data/MC input quality, fit GoF,
and stability of $M_Z$, $\Gamma_Z$, $\sigma^0_\mathrm{had}$, and thrust
alpha_s.

Verify: `COMMITMENTS.md` now carries these downstream active obligations.

Neighborhood check: verified the plan preserves the blocked e/mu/tau
four-channel status and does not claim Phase 3/4 implementation.

### Category B 4: Aftercut Circularity Guard

Understand: the previous wording could be read as using published cross
sections to set the final selection efficiency, which would be circular.

Locate: `STRATEGY.md` Systematic Uncertainty Plan row for
Preselection/archival processing and `COMMITMENTS.md` active hadronic path.

Fix: rewrote the nominal correction path to require detector MC, cited ALEPH
detector corrections, or independently calibrated controls. Published
luminosity times published cross-section back-substitution is now explicitly
diagnostic or labelled external-input-calibrated reproduction only.

Verify: text search finds the new diagnostic-only wording and no nominal
back-substitution path.

Neighborhood check: added active hadronic-background priority table and
nominal corrected-cross-section-points lineshape path to keep the rate
correction story coherent.

### Category B 5: Published-Input Anti-Tautology Rule

Understand: published-input-derived $R_l$ and $N_\nu$ could become same-source
formula reproductions presented as independent validation.

Locate: `STRATEGY.md` validation target table, thrust/width formula region,
Phase 2/3 handoff, and commitments [D18].

Fix: added [D21] requiring every published-input or mixed-provenance
comparison to list inputs and classify itself as independent, partially
correlated/mixed-provenance, or tautological/formula reproduction. Updated
$R_l$ and $N_\nu$ target wording to be conditional or external/mixed
provenance under current files.

Verify: `COMMITMENTS.md` records [D21] as complete for Phase 1.

Neighborhood check: reviewed all nearby $R_l$/$N_\nu$ rows for independent
measurement language and kept the fabricated leptonic-measurement guard.

## Verification Notes

Temporary public-source extraction files were placed under `scratch_refs/`
while researching OPAL arXiv sources and ALEPH public PDFs. They are not part
of the fixer ownership scope and were removed before final status.
