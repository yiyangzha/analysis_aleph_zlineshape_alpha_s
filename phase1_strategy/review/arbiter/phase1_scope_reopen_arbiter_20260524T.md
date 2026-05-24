# Phase 1 Scope-Reopen Arbiter

Date: 2026-05-24 UTC

Role: Phase 1 arbiter for the corrected scope-reopen strategy addendum after
fix commit `4ff0d0a`.

Artifact adjudicated:
`phase1_strategy/outputs/STRATEGY_SCOPE_REOPEN_20260524T.md`

Verdict: **PASS** for Phase 1 scope-reopen acceptance and downstream
non-destructive Phase 3 re-execution/extension only.

This PASS does not authorize the Phase 4b human gate, Phase 4c, full
unblinding, final hadronic lineshape results, any replacement event-shape
measurement, direct D19 revival, local lepton-channel results, local `R_l`,
local `Gamma_l`, local `N_nu`, local `R_l` alpha_s, event-shape alpha_s, or any
final physics result.

## Process Limitations

Repository instructions require analysis subagents to use `model: "opus"`.
This execution interface exposes no opus/model override, so this arbiter used
the inherited model available here and logs that limitation. This is a process
limitation, not an authorization to relax the review outcome.

`rg` is not installed in this environment, so repository discovery and evidence
checks used `grep`/`find`/`nl` fallbacks. The requested mechanical checks were
run with `pixi run py` where applicable, and `git diff --check` was run.

## Inputs Read

- `methodology/06-review.md`
- `conventions/extraction.md`
- `conventions/unfolding.md`
- `phase1_strategy/outputs/STRATEGY_SCOPE_REOPEN_20260524T.md`
- `COMMITMENTS.md`
- `prompt.md`
- original physics, critical, and constructive reviews
- fixer log for the scope-reopen strategy
- focused critical and constructive re-reviews
- `phase1_strategy/review/regression/REGRESSION_TICKET_SCOPE_REOPEN_20260524T.md`
- fix commit metadata and diff for `4ff0d0a`

## Review Record

The original physics review passed the addendum for downstream re-execution
only, with no Category A or B findings. Its two Category C handoff suggestions
were a downstream role field for provenance-bearing inputs and preservation of
D19 failure numbers in future support artifacts. The fixed addendum now
preserves D19 failure rows in the replacement support section and support schema
(`STRATEGY_SCOPE_REOPEN_20260524T.md:149-200`). The role-field suggestion
remains useful downstream but is not a Phase 1 blocker because the addendum
already requires provenance labels, source keys, D21 classification, and
validation-only roles where circular use is dangerous
(`STRATEGY_SCOPE_REOPEN_20260524T.md:94-114`,
`STRATEGY_SCOPE_REOPEN_20260524T.md:211-223`).

The original constructive review passed with no Category A or B findings. Its
Category C suggestions were mostly incorporated by the fixer: the support
artifact schema is now machine-readable (`STRATEGY_SCOPE_REOPEN_20260524T.md:182-200`),
the hadronic blockers now have concrete evidence requirements
(`STRATEGY_SCOPE_REOPEN_20260524T.md:211-223`), the replacement-observable
policy is now support-only and requires a future Phase 1 addendum before
measurement use (`STRATEGY_SCOPE_REOPEN_20260524T.md:159-180`), and the Phase
4a full-data blinding boundary is stated in the extraction convention row
(`STRATEGY_SCOPE_REOPEN_20260524T.md:261`). A future validator for provenance
and D21 rows remains a useful non-blocking implementation suggestion.

The original critical review found A1, A2, A3, B1, and C1. The fixer targeted
all A/B findings in commit `4ff0d0a`, which changed `COMMITMENTS.md`,
`experiment_log.md`, `phase1_strategy/logs/fixer_scope_reopen_strategy_20260524T.md`,
and `phase1_strategy/outputs/STRATEGY_SCOPE_REOPEN_20260524T.md`.

## Critical Finding Adjudication

| Finding | Arbiter status | Evidence |
| --- | --- | --- |
| A1. Replacement thrust/event-shape scope was undefined or unsafe | **Fixed** | The addendum now says event-shape work is only a Phase 3 support question, does not approve any replacement measurement, keeps current D19 `unsupported_downscope_required`, and requires a new fully specified Phase 1 addendum/review before Phase 3 promotion or Phase 4 use (`STRATEGY_SCOPE_REOPEN_20260524T.md:85-92`). The support schema requires `measurement_definition_status = requires_new_phase1_addendum`, `approved_for_phase4a = false`, and `uses_current_d19_path = false` (`STRATEGY_SCOPE_REOPEN_20260524T.md:176-200`). |
| A2. Six hadronic blocker resolutions were work items, not acceptance tests | **Fixed** | Every blocker must now write markdown and JSON evidence with required fields (`STRATEGY_SCOPE_REOPEN_20260524T.md:211-214`). All six blockers have named artifacts, passing statuses, source/citation requirements, quantitative acceptance criteria, and failure consequences (`STRATEGY_SCOPE_REOPEN_20260524T.md:216-223`). The covariance and ISR rows include PSD, condition-number, full-covariance chi2, and ISR/ZFITTER-equivalent reproduction gates. |
| A3. Convention enumeration was too collapsed | **Fixed** | Extraction conventions are row-by-row with active branch, status, acceptance test, and downstream artifact (`STRATEGY_SCOPE_REOPEN_20260524T.md:257-284`). Unfolding conventions are similarly enumerated and correctly assign future event-shape measurements to a new Phase 1 addendum before Phase 4 use (`STRATEGY_SCOPE_REOPEN_20260524T.md:286-305`). |
| B1. D-label traceability was ambiguous | **Fixed** | The addendum now contains a D1-D22 superseded decision map (`STRATEGY_SCOPE_REOPEN_20260524T.md:116-145`). `COMMITMENTS.md` was aligned on D22 support-only status and states that no replacement event-shape measurement is approved until a fully specified Phase 1 addendum/review defines it (`COMMITMENTS.md:15-18`, `COMMITMENTS.md:49`). |
| C1. Event-shape source targets should be exact | **Addressed** | The support schema requires exact source targets: `aleph_2004_event_shapes`, `opal_2005_event_shape_distributions_moments`, and `opal_2011_resummed_nnlo_event_shapes`, plus newly recovered corpus sources if available (`STRATEGY_SCOPE_REOPEN_20260524T.md:200`). |

The focused critical re-review independently passed the A/B fixes and found no
new A/B issues. The focused constructive re-review also passed, while carrying
one non-blocking Category C suggestion to clean up legacy thrust-readiness
wording in `COMMITMENTS.md` during a future maintenance pass.

## Arbiter Checks

The corrected addendum still blocks the local leptonic branch. It explicitly
blocks independent local e+e-, mu+mu-, tau+tau- classification, local `R_l`,
local `Gamma_l`, local `N_nu`, and local `R_l` alpha_s, and preserves the
evidence for the block (`STRATEGY_SCOPE_REOPEN_20260524T.md:49-64`;
`COMMITMENTS.md:51-55`).

The corrected addendum keeps the current D19 implementation unsupported and
does not revive it. D19 is mapped as downscoped/replaced by D22 for future
support only (`STRATEGY_SCOPE_REOPEN_20260524T.md:142`), the current D19
failure numbers remain attached (`STRATEGY_SCOPE_REOPEN_20260524T.md:149-157`),
and D22 is explicitly support-only (`STRATEGY_SCOPE_REOPEN_20260524T.md:159-180`;
`COMMITMENTS.md:46-49`).

The hadronic lineshape branch is active only as preparation and blocker
resolution. Final local `M_Z`, `Gamma_Z`, and `sigma0_had` remain blocked until
all blocker criteria are satisfied and reviewed (`STRATEGY_SCOPE_REOPEN_20260524T.md:80-83`,
`STRATEGY_SCOPE_REOPEN_20260524T.md:207-226`; `COMMITMENTS.md:93-115`).

Published-input-derived `R_l` and `N_nu` remain context/reference quantities
only, with required provenance and D21 independence/tautology classification
(`STRATEGY_SCOPE_REOPEN_20260524T.md:94-98`; `COMMITMENTS.md:45`, `COMMITMENTS.md:48`).

The addendum does not authorize the human gate or Phase 4c. It says this at
the top, in the downstream boundary, in the v6 diagnostic warning, and in the
downstream cascade (`STRATEGY_SCOPE_REOPEN_20260524T.md:12-14`,
`STRATEGY_SCOPE_REOPEN_20260524T.md:37-45`,
`STRATEGY_SCOPE_REOPEN_20260524T.md:225-226`,
`STRATEGY_SCOPE_REOPEN_20260524T.md:307-324`).

## Mechanical Checks

`pixi run py` text checks passed. They checked the no-gate/no-Phase-4c
boundary, blocked local lepton/R_l/Gamma_l/N_nu/local-R_l-alpha_s language,
D19 unsupported status, D22 support-only language, D1-D22 presence, blocker
status phrases, exact provenance labels, and unsafe `approved_for_phase4a =
true` wording.

`git diff --check` passed with no whitespace errors.

Commit `4ff0d0a` was inspected. It is titled `fix(phase1): tighten scope
reopen strategy` and modified the strategy addendum, `COMMITMENTS.md`, the
fixer log, and `experiment_log.md`.

## Regression Checklist

- Validation test failures without documented remediation attempts: **not
  triggered at Phase 1 scope**. D19 failures are not accepted as measurements;
  they are preserved as blockers and require a new support path plus review.
- Any single systematic greater than 80 percent of total uncertainty: **not
  applicable**. No uncertainty budget or final result is accepted here.
- GoF toy distribution inconsistent with observed chi2: **not applicable**.
  Existing poor-fit diagnostics remain blockers, not accepted results.
- Flat-prior gate excluding more than 50 percent of bins: **not applicable**.
- Tautological comparison presented as independent validation: **not
  triggered**. D21 classification is active, Table 21 is validation-only, and
  count-derived luminosity/back-substitution are diagnostic only.
- Visually identical distributions that should be independent: **not
  applicable**. Phase 1 scope addendum has no figures.
- Result with more than 30 percent relative deviation from a well-measured
  reference: **not applicable**. No final physics result is accepted.
- Binding commitments D1-D22 fulfilled or explicitly revised: **pass at Phase
  1 strategy depth**. The D1-D22 map is present and aligned with
  `COMMITMENTS.md`, especially D1, D16, D19, D21, and D22.
- Fit chi2 identically zero or numerically trivial: **not applicable**. No
  final fit is accepted; toy/reduced fits remain diagnostics only.

No additional regression ticket is required from this arbiter pass.

## Downstream Status

Phase 1 scope-reopen status: **PASS**.

Downstream may proceed only to non-destructive Phase 3 re-execution or
extension under this corrected scope:

- hadronic handoff/blocker-resolution artifacts may be produced and reviewed;
- replacement event-shape work may produce only a support artifact under D22;
- any replacement event-shape measurement requires a future fully specified
  Phase 1 addendum and review before it can feed Phase 4a/4b/4c;
- revised Phase 4a and Phase 4b must still be executed and reviewed under the
  normal process before any human-gate package exists.

Human gate remains **blocked**. Phase 4c remains **not authorized**.
