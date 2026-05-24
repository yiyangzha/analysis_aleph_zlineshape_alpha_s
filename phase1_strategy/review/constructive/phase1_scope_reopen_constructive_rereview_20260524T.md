# Phase 1 Scope-Reopen Constructive Re-Review

Date: 2026-05-24 UTC

Reviewer role: focused Phase 1 constructive re-reviewer for
`phase1_strategy/outputs/STRATEGY_SCOPE_REOPEN_20260524T.md` after fix commit
`4ff0d0a`.

Verdict: **PASS**.

Human gate remains **blocked**. Phase 4c remains **not authorized**. This
review does not authorize full unblinding, final hadronic lineshape results,
any replacement thrust/event-shape measurement, local lepton-channel results,
local `R_l`, local `Gamma_l`, local `N_nu`, direct D19 revival, Table 21
calibration, or any alpha-s result.

## Process Limitations

Repository instructions require analysis subagents to use `model: "opus"`.
This interface exposes no opus/model override, so this re-review used the
inherited model available here.

The repository also requests a dedicated Read tool for subagent full-file
reads. This interface does not expose that tool, so I used full-file shell
reads and line-numbered shell inspection as the available local fallback.
`rg` was not installed in the environment, so line-numbered evidence checks
used `grep`/`nl`.

## Re-Review Scope

I re-read:

- `phase1_strategy/outputs/STRATEGY_SCOPE_REOPEN_20260524T.md`
- `COMMITMENTS.md`
- `phase1_strategy/review/constructive/phase1_scope_reopen_constructive_review_20260524T.md`
- `phase1_strategy/review/critical/phase1_scope_reopen_critical_review_20260524T.md`

I also checked the constructive reviewer role definition for review framing.
This re-review focuses on whether the prior critical A/B issues and prior
constructive usability concerns were practically resolved for downstream
Phase 3/4 agents.

## Prior Critical Findings

### A1: Replacement thrust/event-shape scope undefined

Resolved.

The corrected addendum now makes D22 support-only, not measurement approval.
It states that thrust/event-shape work is reopened only as a Phase 3 support
question and that no replacement thrust, moment, restricted, calibrated, or
different event-shape measurement is approved or fully defined
(`STRATEGY_SCOPE_REOPEN_20260524T.md:85-92`). It repeats that the current D19
implementation is `unsupported_downscope_required`, cannot be revived
directly, and prior thrust artifacts are audit history
(`STRATEGY_SCOPE_REOPEN_20260524T.md:85-89`).

The support path has a hard promotion guard: before any replacement
event-shape observable enters Phase 4a/4b/4c, a new Phase 1 addendum and
review must define the particle-level observable, reconstructed observable,
references, correction/unfolding method, covariance, acceptance gates, and
systematic plan (`STRATEGY_SCOPE_REOPEN_20260524T.md:159-174`). Because the
current addendum does not define a replacement observable at that depth, every
candidate must carry `measurement_definition_status =
requires_new_phase1_addendum`, and no output may set
`approved_for_phase4a = true` (`STRATEGY_SCOPE_REOPEN_20260524T.md:176-180`).

The machine-readable support artifact schema reinforces the guard with
`approved_for_phase4a = false`, `uses_current_d19_path = false`,
`d19_failure_summary_present = true`, predeclaration before revised 10 percent
residuals, and a no-residual-tuning attestation
(`STRATEGY_SCOPE_REOPEN_20260524T.md:186-200`). This is sufficient to prevent
accidental replacement-event-shape measurement approval under this addendum.

### A2: Hadronic blocker resolutions not actionable

Resolved.

The addendum now requires both markdown and JSON evidence for every blocker,
with required row fields `blocker_id`, `status`, `artifact`, `source_keys`,
`validation_procedure`, `quantitative_result`, and `failure_consequence`
(`STRATEGY_SCOPE_REOPEN_20260524T.md:211-214`). The six blocker rows now name
specific downstream artifacts, passing status values, source/citation
requirements, quantitative acceptance criteria, and failure consequences
(`STRATEGY_SCOPE_REOPEN_20260524T.md:216-223`).

The table is practical for Phase 3/4 agents. It gives exact artifact paths for
period-luminosity mapping, generated-to-selected efficiency, correction and
background applicability, off-peak acceptance, fit covariance, and ISR fit
contract. It also includes concrete thresholds and guards: unmatched included
events must be zero, selected-denominator-only efficiencies are blocked, peak
MC alone cannot validate off-peak acceptance, covariance must be PSD with
condition number < 1e10 and full-covariance chi2, and toy Lorentzian fits are
diagnostic only (`STRATEGY_SCOPE_REOPEN_20260524T.md:218-223`).

### A3: Convention enumeration too collapsed

Resolved.

The corrected addendum now provides row-by-row convention coverage with
columns for convention item, active branch, status, acceptance test, and
downstream artifact (`STRATEGY_SCOPE_REOPEN_20260524T.md:255-305`). The
extraction table covers the previously missing practical sources, including
data-derived calibration or scale factors, calibration independence,
tag/selection efficiency, efficiency correlation, MC efficiency model,
non-signal contamination, background composition, independent closure,
operating-point stability with GoF, ten percent diagnostic sensitivity,
circular luminosity pitfalls, and correlated uncertainty treatment
(`STRATEGY_SCOPE_REOPEN_20260524T.md:257-284`).

The unfolding table is usable because it explicitly assigns future
replacement measurements to a new Phase 1 addendum before Phase 4 use, while
allowing only support diagnostics under this addendum. It also records the
support source targets and the observable-redefinition guard
(`STRATEGY_SCOPE_REOPEN_20260524T.md:286-305`).

### B1: D-label traceability ambiguous

Resolved.

The addendum now includes a superseded decision map for D1-D22
(`STRATEGY_SCOPE_REOPEN_20260524T.md:116-145`). The map directly resolves the
previous ambiguity around D10, D15, D17, D19, D20, and D22: local `R_l`
alpha-s and current-D19 thrust alpha-s are blocked; current-D19 artifacts are
audit history; unfolding conventions apply only after a future fully specified
replacement addendum; and D22 is a support question only
(`STRATEGY_SCOPE_REOPEN_20260524T.md:133-145`).

`COMMITMENTS.md` is aligned on the dangerous authorization points. It states
that D22 is support-only and that no replacement event-shape measurement is
approved until a fully specified Phase 1 addendum and review define it
(`COMMITMENTS.md:15-18`). It also states that replacement event-shape support
cannot feed Phase 4 until new Phase 1 approval (`COMMITMENTS.md:37`,
`COMMITMENTS.md:49`, `COMMITMENTS.md:83-88`).

## Targeted Checks

### D22 support-only language

Pass.

The support-only language is clear enough for downstream agents. The addendum
separates support inventory from measurement approval, requires
`requires_new_phase1_addendum`, forbids `approved_for_phase4a = true`, and
requires `uses_current_d19_path = false`
(`STRATEGY_SCOPE_REOPEN_20260524T.md:159-200`). `COMMITMENTS.md` repeats the
same guard in D10, D17, D20, and D22 (`COMMITMENTS.md:37`,
`COMMITMENTS.md:44`, `COMMITMENTS.md:47`, `COMMITMENTS.md:49`).

### Blocker gates

Pass.

The blocker gates are actionable for Phase 3/4. They name expected output
locations, passing status values, source/citation requirements, quantitative
acceptance criteria, and failure consequences (`STRATEGY_SCOPE_REOPEN_20260524T.md:211-223`).
The blocker section also explicitly states that the v6 reduced fit remains a
non-final diagnostic and does not authorize a measurement, human gate, Phase
4c, or full unblinding (`STRATEGY_SCOPE_REOPEN_20260524T.md:225-226`).

### Convention enumeration

Pass.

The corrected convention enumeration is usable and no longer ambiguous at the
scope-reopen level. Each row has an active branch, a status, an acceptance
test, and a downstream artifact. It also distinguishes hadronic lineshape,
published-input context, blocked four-channel work, replacement support
diagnostics, and future replacement measurements (`STRATEGY_SCOPE_REOPEN_20260524T.md:257-305`).

### Fabricated leptons, direct D19 revival, Table 21 calibration, and premature gate risk

Pass.

I did not find a remaining practical ambiguity that would authorize fabricated
lepton-channel results. The addendum says local e/mu/tau classification,
local `R_l`, local `Gamma_l`, local `N_nu`, and local `R_l` alpha-s remain
blocked and must not be fabricated, with the absence evidence repeated
(`STRATEGY_SCOPE_REOPEN_20260524T.md:49-64`). `COMMITMENTS.md` repeats the
same no-fabrication guard (`COMMITMENTS.md:51-55`).

I did not find a practical path for direct D19 revival. The addendum and
commitments both keep current D19 unsupported and require any support artifact
to include the D19 failure rows and `uses_current_d19_path = false`
(`STRATEGY_SCOPE_REOPEN_20260524T.md:149-157`,
`STRATEGY_SCOPE_REOPEN_20260524T.md:190-193`, `COMMITMENTS.md:46`,
`COMMITMENTS.md:79-88`).

I did not find a practical Table 21 calibration loophole. The hadronic
blocker table requires `not_table21_calibration = true` and allows Table 21
only with `role = validation_reference`
(`STRATEGY_SCOPE_REOPEN_20260524T.md:219`). The convention enumeration also
states that Table 21 agreement, target cross-section back-substitution, and
count-derived luminosity are diagnostic only and never calibration
(`STRATEGY_SCOPE_REOPEN_20260524T.md:268`). `COMMITMENTS.md` repeats that
Table 21 remains validation-only and cannot calibrate or tune local inputs
(`COMMITMENTS.md:98-100`).

I did not find a practical premature human-gate or Phase 4c path. The
addendum blocks Phase 4b human gate and Phase 4c at the top, requires
non-destructive Phase 3/4 re-execution before revised 4b validation, and says
human gate occurs only after revised Phase 4b 4-bot+bib PASS with a compiled
PDF package (`STRATEGY_SCOPE_REOPEN_20260524T.md:12-14`,
`STRATEGY_SCOPE_REOPEN_20260524T.md:37-45`,
`STRATEGY_SCOPE_REOPEN_20260524T.md:307-324`). `COMMITMENTS.md` separately
blocks final hadronic authorization, human gate, Phase 4c, full unblinding,
and final results (`COMMITMENTS.md:113-115`).

## Findings

### Category A

No Category A findings.

The prior critical Category A issues were practically resolved. I found no
remaining ambiguity that would authorize a replacement event-shape
measurement, fabricated local leptons, direct D19 revival, Table 21
calibration, premature human gate, or Phase 4c.

### Category B

No Category B findings.

The corrected addendum is usable enough for downstream Phase 3/4 agents and
for subsequent review.

### Category C

**C1. Clean up legacy thrust-readiness wording in `COMMITMENTS.md` during the
next maintenance pass.** `COMMITMENTS.md` contains a few legacy phrases saying
that Phase 4a "resolves" thrust correction/readiness or covariance
(`COMMITMENTS.md:40`, `COMMITMENTS.md:119`, `COMMITMENTS.md:123`,
`COMMITMENTS.md:137`). These lines are surrounded by stronger D19/D22
blocking language and do not create an approval path, but changing them to
say "retained only as audit history for the unsupported current-D19 path"
would reduce grep-level ambiguity for downstream agents.

## Conclusion

**PASS**. The corrected scope addendum after commit `4ff0d0a` is fit for
Phase 1 scope-reopen acceptance from a constructive-review standpoint. The
prior critical A/B issues have been practically resolved, and the remaining
Category C cleanup is non-blocking.

Human gate remains **blocked**. Phase 4c remains **not authorized**.
