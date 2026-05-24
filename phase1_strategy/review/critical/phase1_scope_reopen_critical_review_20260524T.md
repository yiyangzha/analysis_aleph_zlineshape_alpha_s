# Phase 1 Scope-Reopen Critical Review

Date: 2026-05-24 UTC

Role: Phase 1 critical reviewer for
`phase1_strategy/outputs/STRATEGY_SCOPE_REOPEN_20260524T.md`.

Process limitation: repository instructions require analysis subagents to run
with `model: "opus"`, but this tool exposes no opus/model override. This review
uses the inherited model available in the interface.

## Findings

Verdict: **ITERATE**.

Human gate is **blocked**. Phase 4c is **not authorized**. Full unblinding,
final hadronic lineshape results, final thrust/event-shape results, local
lepton-channel quantities, local `R_l`, local `Gamma_l`, local `N_nu`, and any
alpha-s result remain **not authorized**.

### A1. Replacement thrust/event-shape scope is not defined at Phase 1 depth

The addendum reopens a "replacement thrust support path", but it defers the
actual observable choice to Phase 3: the future artifact may classify the
replacement as a "thrust distribution, thrust moment, calibrated restricted
observable, or different event-shape observable"
(`STRATEGY_SCOPE_REOPEN_20260524T.md:130-135`). It then requires unfolding
conventions before observed thrust or thrust alpha-s, but does not define the
replacement particle-level observable, detector-level object, binning/moment
definition, phase space, theory target, reference numerical targets, or method
parity for each allowed replacement before Phase 3 starts
(`STRATEGY_SCOPE_REOPEN_20260524T.md:143-152`).

This violates the strategy-level requirement that measurements define
observables and correction strategy in Phase 1 (`methodology/03-phases.md:241-248`)
and the unfolding convention that the precise particle-level definition "must be
stated in the strategy phase and held fixed throughout"
(`conventions/unfolding.md:14-19`). It also weakens method-parity traceability:
the baseline strategy defines D19 for the current thrust implementation
(`STRATEGY.md:38-46`), but that implementation is now explicitly unsupported
(`STRATEGY_SCOPE_REOPEN_20260524T.md:85-88`; `COMMITMENTS.md:42`).

Required fix: either restrict the reopened path to one or more fully defined
Phase 1 candidate observables, with particle-level/reconstructed definitions,
reference targets, correction methods, acceptance gates, and systematic plans;
or state that any moment-level, restricted, or different-event-shape path
requires a new Phase 1 strategy addendum and review before Phase 3 may promote
it.

### A2. The six hadronic lineshape blocker resolutions are work items, not concrete acceptance tests

The addendum lists the six v6 blockers and gives broad required resolutions
(`STRATEGY_SCOPE_REOPEN_20260524T.md:156-170`), but it does not provide
measurable pass/fail criteria, required machine-readable fields, thresholds, or
artifact names for any blocker. For example, "produce a reviewed mapping" does
not define local-run/period coverage, unmatched-event tolerance, energy-matching
criteria, denominator-equivalence criteria, or how conflicting local and ALEPH
Table 4 rows are resolved (`STRATEGY_SCOPE_REOPEN_20260524T.md:164`). "Activate
only source-backed correction and background inputs" does not define the
required applicability proof, central values, uncertainties, covariance, or
failure state (`STRATEGY_SCOPE_REOPEN_20260524T.md:165`). Similar gaps remain
for efficiency semantics, off-peak acceptance, full covariance, and the
ISR-convoluted fit contract (`STRATEGY_SCOPE_REOPEN_20260524T.md:166-169`).

The v6 evidence confirms these are still human-gate blockers, not resolved
tests: all six criteria have `Passes human gate = False`
(`HADRONIC_LINESHAPE_GATE_v6.md:78-85`), and the v6 arbiter passed only a
status/downscope package (`phase4b_v6_arbiter_20260524T.md:7-11`). Phase 1 must
define enough of the technique and systematic plan for downstream agents and
reviewers to decide objectively whether the blockers are cleared
(`methodology/03-phases.md:193-226`; `methodology/06-review.md:158-163`).

Required fix: add a blocker acceptance table with, for each blocker, the
required artifact, machine-readable status value, source/citation requirements,
quantitative thresholds, validation procedure, and explicit failure consequence.
The covariance and fit rows must include PSD/condition-number/full-covariance
checks and an ISR/ZFITTER-equivalent validation or reproduction criterion before
any final `M_Z`, `Gamma_Z`, or `sigma0_had` result can be quoted.

### A3. Corrected-scope convention enumeration is too collapsed to satisfy Phase 1 completeness

The addendum's extraction convention table collapses multiple required sources
and validation checks into broad combined rows
(`STRATEGY_SCOPE_REOPEN_20260524T.md:203-218`). It does not enumerate every
required extraction convention source from `conventions/extraction.md` with a
separate "Will implement" or "Not applicable because" decision. Missing or
under-specified items include the data-derived calibration/scale-factor rule
(`conventions/extraction.md:53-60`), efficiency correlation and MC efficiency
model as separately reviewable sources (`conventions/extraction.md:77-84`), and
the required validation checks as individually testable gates
(`conventions/extraction.md:108-154`).

The unfolding table is similarly compressed (`STRATEGY_SCOPE_REOPEN_20260524T.md:219-229`)
and is tied to an undefined replacement path rather than a fixed particle-level
measurement. Phase 1 completeness review explicitly requires convention-source
coverage and treats unjustified omissions as Category A
(`methodology/06-review.md:301-304`); Phase 1 strategy instructions require
enumerating every required source with "Will implement" or "Not applicable
because..." (`methodology/03-phases.md:224-226`).

Required fix: expand the corrected-scope addendum with row-by-row extraction and
unfolding convention coverage. Each row should name the active branch
(hadronic lineshape, replacement event shape, published-input context, blocked
four-channel branch), status, acceptance test, and downstream artifact expected
to satisfy it.

### B1. D-label traceability is improved but still ambiguous across strategy, addendum, and commitments

`COMMITMENTS.md` adds D22 for the replacement thrust support path
(`COMMITMENTS.md:45`) and revises D10/D15/D17/D19/D20. However, the controlling
addendum does not label its replacement-thrust decision as D22 or provide a
decision-supersession map. A reader must reconcile the addendum with stale
baseline strategy lines that still say thrust-based alpha-s is active and D19 is
the active event-shape observable/method (`STRATEGY.md:210`,
`STRATEGY.md:443`, `STRATEGY.md:448`, `STRATEGY.md:452-453`).

The addendum states that it supersedes stale scope language
(`STRATEGY_SCOPE_REOPEN_20260524T.md:5-14`), but it does not explicitly map
D10, D15, D17, D19, D20, and D22 to their current statuses. This is not enough
for clean Phase 1 traceability because later reviews audit binding decision
labels directly.

Required fix: add a compact "superseded decision map" to the addendum, using
the same D labels as `COMMITMENTS.md`, and state which baseline strategy
decisions remain active, revised, downscoped, or replaced by D22.

### C1. Source status is honest, but event-shape replacement sources should be tied to exact targets in the addendum

The addendum honestly records that LEP RAG/corpus tools were unavailable, public
sources were used, and key inputs remain unrecovered
(`STRATEGY_SCOPE_REOPEN_20260524T.md:174-199`; `retrieval_log.md:129-187`).
It also preserves the D19 failure evidence
(`STRATEGY_SCOPE_REOPEN_20260524T.md:114-123`; `phase3_regression_d19_status_from_4a.json:1-170`).

If the replacement event-shape path remains open in this addendum, the source
section should identify the exact reference targets and citation keys that
apply to each allowed replacement class, not just state that ALEPH 2004, OPAL
2005, and OPAL 2011 are "already in the record"
(`STRATEGY_SCOPE_REOPEN_20260524T.md:150-152`).

## Review Checks

Corrected-scope Phase 1 requirements: **ITERATE**. The baseline strategy still
contains motivation, observable definitions, sample inventory, MVA infeasibility
for the blocked four-channel branch, and reference tables
(`STRATEGY.md:21-69`, `STRATEGY.md:71-101`, `STRATEGY.md:152-178`). The
addendum preserves these for audit, but the reopened replacement event-shape
scope is not strategy-defined enough.

Extraction and unfolding conventions: **ITERATE**. The addendum names both
conventions, but the corrected-scope enumeration is too compressed for the
row-by-row Phase 1 completeness requirement.

D labels and commitments: **ITERATE**. The commitments file largely preserves
the corrected statuses, but the addendum needs an explicit D-label map to avoid
stale baseline strategy language being revived.

True blockage and direct D19 revival: **PASS for guard preservation**. The
addendum keeps independent local e/mu/tau, local `R_l`, local `Gamma_l`, local
`N_nu`, and local `R_l` alpha-s blocked
(`STRATEGY_SCOPE_REOPEN_20260524T.md:49-64`) and states that current D19 remains
unsupported and cannot be revived directly
(`STRATEGY_SCOPE_REOPEN_20260524T.md:85-88`).

Replacement thrust and six hadronic blockers: **ITERATE**. Replacement thrust
has a useful no-tuning guard and detector-level alarm thresholds
(`STRATEGY_SCOPE_REOPEN_20260524T.md:124-149`), but it lacks Phase 1 observable
definition. The six hadronic blockers lack concrete acceptance tests.

Numeric input policy and corpus/source status: **PASS with limitations
preserved**. The addendum does not appear to introduce uncited new numeric
constants beyond values carried from the D19 evidence artifacts, and it records
that public-source fallback rather than LEP RAG/corpus retrieval was used. The
unrecovered Ref. 41, off-peak detector MC, local period mapping, and
acceptance-versus-energy limitations remain explicit
(`STRATEGY_SCOPE_REOPEN_20260524T.md:186-199`).

## Final Verdict

**ITERATE.** Do not advance this Phase 1 scope-reopen addendum as-is. Resolve
the Category A findings, update the D-label traceability, and re-review before
any downstream Phase 3/4 work relies on the reopened replacement-thrust or
hadronic-lineshape acceptance criteria.

Human gate remains **blocked**. Phase 4c remains **not authorized**.
