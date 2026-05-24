# Phase 1 Scope-Reopen Constructive Review

Date: 2026-05-24 UTC

Reviewer role: Phase 1 constructive reviewer for
`phase1_strategy/outputs/STRATEGY_SCOPE_REOPEN_20260524T.md`

Verdict: **PASS**

Human gate is **blocked**. Phase 4c is **not authorized**. Full unblinding,
final local hadronic lineshape parameters, local lepton results, local
`R_l`, local `Gamma_l`, local `N_nu`, any alpha-s result, and direct D19
revival are **not authorized** by this review.

## Process Limitations

Repository instructions require analysis subagents to use `model: "opus"`.
This tool exposes no opus/model override, so this constructive review used the
inherited model available in the current interface. The repository also asks
subagents to use a dedicated Read tool for full-file reads; this interface
does not expose that tool, so I used full-file reads through `pixi run py` as
the available local fallback.

## Scope Assessment

The reopened scope is understandable and actionable enough for downstream
Phase 3/4 agents. The addendum separates the blocked local four-channel branch
from the active hadronic-only continuation: local e/mu/tau, local `R_l`,
local `Gamma_l`, local `N_nu`, and local `R_l` alpha-s remain blocked
(`STRATEGY_SCOPE_REOPEN_20260524T.md` lines 49-64), while the active branch is
limited to archived selected hadronic yields, MC-derived hadronic efficiency
or response candidates, published ALEPH/LEP inputs, and theory inputs (lines
66-83). The prompt now carries the same split and repeats that no final
result, Phase 4b human gate, Phase 4c, full unblinding, local lepton result,
local `R_l`, local `N_nu`, or alpha-s result is authorized (`prompt.md` lines
78-110).

The provenance labels are concrete. The addendum defines exactly four
machine-readable labels and forbids older prose labels in new outputs
(`STRATEGY_SCOPE_REOPEN_20260524T.md` lines 96-110). The prompt repeats the
same strings (`prompt.md` lines 104-106), and `COMMITMENTS.md` D16 binds
future machine-readable outputs to them (`COMMITMENTS.md` line 39).

The D19 and replacement-thrust boundary is clear enough to prevent direct D19
revival. The addendum records the current D19 path as not approved and says
existing Phase 4a/4b thrust artifacts are audit history only
(`STRATEGY_SCOPE_REOPEN_20260524T.md` lines 85-88). The replacement path has
predeclared scope, branch/selection semantics, detector-level gates, no-tuning
language, unfolding-convention requirements, reference-parity requirements,
and a narrow-block fallback (lines 112-154). The underlying D19 status JSON
supports the block with `d19_status = unsupported_downscope_required`, nominal
peak `chi2/ndf = 23.2301`, `p = 4.14e-40`, and maximum pull 8.68
(`phase3_selection/outputs/phase3_regression_d19_status_from_4a.json` lines
1-4 and 80-149).

The hadronic blocker-resolution path preserves the v6 blockers and does not
turn them into approval. The six blockers are listed with required resolutions
before human gate or final result (`STRATEGY_SCOPE_REOPEN_20260524T.md` lines
156-172). The v6 gate artifact independently keeps all six human-gate rows
failed and states that Table 21 is validation-only, not calibration, tuning,
luminosity, correction, efficiency, or fit input
(`phase4_inference/4b_partial/outputs/HADRONIC_LINESHAPE_GATE_v6.md` lines
5 and 72-88). The v6 arbiter also passed only a status/downscope package and
kept human gate, Phase 4c, full unblinding, and final results unauthorized
(`phase4_inference/4b_partial/review/arbiter/phase4b_v6_arbiter_20260524T.md`
lines 7-11 and 142-149).

## Findings

### Category A

No Category A finding.

I did not find ambiguity that would presently allow fabricated local leptonic
measurements, direct D19 revival, Table 21 calibration, or premature Phase 4c
or human-gate authorization. The blocking language is repeated in the strategy
addendum, prompt, commitments, D19 status artifact, v6 gate, and v6 arbiter.

### Category B

No Category B finding.

The remaining clarity gaps weaken downstream ergonomics but do not block this
Phase 1 scope-reopen addendum because the dangerous paths are already
explicitly disabled and downstream Phase 3, 4a, and 4b re-execution/review are
required before any human-gate package.

### Category C

**C1. Add a one-page downstream handoff schema for the replacement thrust
support artifact.** The current addendum says Phase 3 must produce a
non-destructive support artifact and lists acceptance tests
(`STRATEGY_SCOPE_REOPEN_20260524T.md` lines 130-154), but it does not name the
minimum fields that Phase 4a should consume. Add a small table requiring fields
such as `candidate_id`, `observable_definition`, `branch_semantics_source`,
`predeclared_before_4b_residual_inspection`, `uses_current_d19_path`,
`partitions_tested`, `chi2_ndf`, `p_value`, `max_pull`, `closure_status`,
`stress_status`, `covariance_status`, `no_tuning_attestation`, and
`approved_for_phase4a`. This would make the no-direct-D19 and no-tuning guard
machine-checkable instead of prose-only.

**C2. Expand the six hadronic blockers into evidence requirements.** The
blocker table is correct but compact (`STRATEGY_SCOPE_REOPEN_20260524T.md`
lines 162-169). Add expected evidence for each blocker: for period mapping,
row-level local group, source row, luminosity denominator, energy, split
fraction, and mapping status; for correction/background, central value,
uncertainty, covariance key, applicability source, and a
`not_table21_calibration` flag; for generated-to-selected efficiency,
denominator semantics and scan-wide applicability; for off-peak acceptance,
source coverage and covariance; for fit covariance, component list plus PSD
and condition number; for the ISR fit, source citation and model contract.
This would reduce Phase 3/4 handoff ambiguity without changing the physics
scope.

**C3. Clarify the replacement-observable policy for event shapes.** The
addendum allows a replacement scope to be a thrust distribution, thrust
moment, calibrated restricted observable, or different event-shape observable
(`STRATEGY_SCOPE_REOPEN_20260524T.md` lines 133-135) and requires it not be
tuned to residuals (lines 124-128 and 143-145). Add that candidate observables
must be enumerated before any revised 10 percent comparison is inspected, that
trying multiple candidates until one passes must be reported as such, and that
switching from thrust to a moment or a different event shape changes the
analysis scope/name and requires matching particle-level definition,
covariance, theory, hadronization, and alpha-s extraction references. This
prevents "replacement path" from becoming unreviewed observable shopping.

**C4. Turn provenance and D21 checks into a validator task.** The strategy's
local verification only greps for expected text (`STRATEGY_SCOPE_REOPEN_20260524T.md`
lines 249-286). Add or require a future `pixi` check that fails if any new
JSON/table row lacks one of the four provenance labels or if a
published-input-derived `R_l`, `N_nu`, width, or alpha-s context row lacks the
D21 independence/tautology classification. This is an easy way to prevent
quiet reintroduction of mixed-provenance claims.

**C5. Make the Phase 4a blinding boundary for archived hadronic yields
one sentence more explicit.** The active branch includes archived selected
hadronic yields (`STRATEGY_SCOPE_REOPEN_20260524T.md` lines 68-71), while the
extraction convention row says Phase 4a must not compute final expected values
from real data (lines 205-208). Add that full archived-data selected yields
may be carried as Phase 3 bookkeeping/readiness inputs only, and that Phase 4a
expected central values, optimization choices, and approval decisions must not
be derived from full data yields. Ten percent data use resumes only in a
reviewed Phase 4b package after revised Phase 4a PASS (lines 241-245).

## Reviewer Checklist

- Applicable conventions: covered at strategy-addendum level. Extraction
  items are enumerated with status under corrected scope
  (`STRATEGY_SCOPE_REOPEN_20260524T.md` lines 201-218), and unfolding items are
  enumerated for any replacement thrust path (lines 219-229).
- Reference analyses and method parity: the addendum points to ALEPH/LEP
  lineshape references and ALEPH/OPAL event-shape references as already in the
  strategy record (lines 174-199 and 150-152). I did not re-review the full
  original reference table here because this task is the scope-reopen
  addendum, but the addendum does not remove the existing Phase 1 reference
  obligations.
- Honest uncertainties: no new uncertainty values are assigned in this
  addendum. It blocks arbitrary final results until correction/background,
  efficiency, off-peak acceptance, covariance, and fit-model inputs are
  resolved and reviewed (lines 156-172).
- Limitations accepted without attempted improvement: source limitations are
  carried explicitly from `retrieval_log.md`, including unrecovered Ref. 41,
  schema-matched off-peak detector MC, exact period mapping, and local lepton
  inputs (`STRATEGY_SCOPE_REOPEN_20260524T.md` lines 186-199).
- Result context: no result is quoted. Published-input-derived quantities are
  allowed only as labelled context/reference with D21 classification (lines
  90-94).

## Conclusion

**PASS** for the Phase 1 scope-reopen strategy addendum. The addendum is
actionable enough for Phase 3/4 re-execution and preserves the key safety
guards. The Category C suggestions should be folded into the next fixer or
downstream handoff because they would make the continuation easier to audit,
but they do not block Phase 1 scope-reopen acceptance.

Human gate remains **blocked**. Phase 4c remains **unauthorized**.
