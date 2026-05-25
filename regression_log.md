# Regression Log

## 2026-05-24T18:28:14Z - Scope-change investigation to reopen corrected hadronic-only scope

Investigator: `investigator_scope_reopen_20260524T`.

Process limitation: the analysis process requires subagents to use
`model: "opus"`, but this execution interface exposes no model override. The
investigator proceeded with the inherited model and recorded the limitation in
the ticket and session log. The interface also exposes no dedicated Read tool;
safe local full-file reads and targeted non-mutating inspections were used as
fallbacks. `rg` is not installed locally.

Trigger: the new user correction says the current blocked/downscope conclusion
is too broad. Independent local e/mu/tau, local `R_l`, local `Gamma_l`, local
`N_nu`, and local `R_l` alpha_s remain blocked, but hadronic lineshape,
published-input-derived `N_nu`/`R_l`, and a reviewed replacement path for
thrust unfolding/thrust alpha_s must be reopened under the corrected
hadronic-only scope.

Diagnosis: current D19 remains reviewed as `unsupported_downscope_required`
for the nominal `passesAll` + `t/Thrust` path, and Phase 4b v6 remains a
status/downscope PASS only with six hadronic-lineshape blockers. Those
blockers are valid, but they must not be generalized into a permanent stop on
all hadronic lineshape or all thrust/event-shape work. The conflict originates
in Phase 1 scope/commitment surfaces and must be fixed non-destructively before
downstream reruns.

Ticket:
`phase1_strategy/review/regression/REGRESSION_TICKET_SCOPE_REOPEN_20260524T.md`.

Required cascade: Phase 1 strategy/commitments scope revision and review first;
then Phase 3 hadronic/thrust processing revision; then Phase 4a expected
model/AN/PDF rebuild and review; then a fresh Phase 4b 10 percent validation
and full review before any human gate. Phase 4c remains unauthorized.

## 2026-05-24 UTC - Downstream status propagation for D19 downscope

Fixer: `fixer_downstream_d19_status_20260524T062342Z`.

Process limitation: the analysis process requires subagents to use
`model: "opus"`, but this execution tool exposes no model override. The fixer
proceeded with the inherited model and recorded the limitation in the Phase 4
session log.

Trigger: reviewed Phase 3 regression package
`phase3_selection/outputs/SELECTION_PHASE3_REGRESSION_FROM_4A.md` and
`phase3_selection/outputs/phase3_regression_d19_status_from_4a.json` set D19
to `unsupported_downscope_required`.

Resolution: propagated the D19 downscope into `COMMITMENTS.md`, Phase 4a/4b
status JSONs, Phase 4a/4b executor artifacts, and the small status/artifact
emitters/checkers. Prior Phase 4a thrust correction and Phase 4b fixed-seed 10
percent thrust outputs are retained as audit history only and are explicitly
superseded for thrust alpha_s, observed thrust results, Phase 4b human-gate
approval, and Phase 4c.

Required cascade: a separate downstream scope-change note, typeset PDF, and
review package must replace the stale thrust-support story before any Phase 4b
human-gate presentation or Phase 4c unblinding. The downstream gate still
blocks intentionally with the Phase 3 D19 message.

## 2026-05-24 UTC - Phase 3 regression fix from Phase 4a audit

Fixer: `fixer_phase3_regression_from_4a_20260524T0359Z`.

Process limitation: the analysis process requires subagents to use
`model: "opus"`, but this execution tool exposes no model override. The fixer
proceeded with the inherited model and recorded the limitation in the Phase 3
session log.

Trigger: `phase3_selection/review/regression/REGRESSION_TICKET_PHASE3_FROM_PHASE4A_AUDIT.md`.
The Phase 4a audit assigned the remaining Phase 4b validation failure upstream
to selected detector-level thrust and selection-input modelling.

Resolution: added a non-destructive Phase 3 regression package with
machine-readable branch-semantics, `passesAll`/component-flag, composition,
detector-level tau-ratio, selected event-shape/input, and D19 status outputs,
plus figures and `SELECTION_PHASE3_REGRESSION_FROM_4A.md`.

Diagnosis: D19 is `unsupported_downscope_required` for the current local
archive. Nominal stored `passesAll` with `t/Thrust` fails the peak detector
gate with chi2/ndf = 23.23012479024515 and p = 4.1419635703757814e-40, and
the response-matched 1994 near-peak subset fails with chi2/ndf =
22.45166577685869 and p = 1.2225575164546584e-38. Several selected support
inputs remain poorly modelled.

Required cascade: stop the narrow Phase 4a/4b rerun path. A separate approved
scope must update the analysis note, typeset the changed story, and run the
appropriate reviews for the D19 downscope before any Phase 4b human-gate
package or Phase 4c unblinding.

## 2026-05-23T06:06:37Z - Corrected hadronic-only continuation scope

Investigator: corrected-scope regression investigation.

Trigger: the user corrected the project scope on 2026-05-23. The local ALEPH
`aftercut` ntuples still block independent four-channel reproduction and local
independent R_l/Gamma_l measurements, but they do not block the whole analysis.
Hadronic lineshape, thrust unfolding, thrust-based alpha_s, and
published-input-derived N_nu/R_l quantities must continue with explicit input
provenance.

Origin: Phase 1 strategy revision after Phase 2, especially decisions D10 and
D15 in `phase1_strategy/outputs/STRATEGY.md`. The stale conclusion propagated
to `COMMITMENTS.md`, `phase3_selection/outputs/SELECTION.md`, and
`phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED.md`.

Ticket: `phase1_strategy/REGRESSION_TICKET.md`.

Required cascade: revise Phase 1 strategy/commitments non-destructively and
re-review; reuse Phase 2 archaeology except for targeted thrust/provenance
additions if needed; extend/re-run Phase 3 for hadronic scan yields,
efficiency/provenance, and thrust-unfolding planning; rebuild Phase 4a expected
inference and AN/PDF under the corrected scope; do not advance Phase 4b until
the revised 4a passes review.

## 2026-05-23 UTC - Phase 4b regression investigation

Investigator: `investigator_phase4b_regression_20260523T`.

Trigger: Phase 4b 10 percent corrected-thrust validation failed with chi2 =
34.800622 for 9 dof, chi2/ndf = 3.866736, p = 6.460568e-05, max pull =
2.959619, and status `review_required_chi2_alarm`. The arbiter classified this
as a section 6.7 regression trigger and blocked the human gate.

Diagnosis: the first fix phase is Phase 4b sample definition/application. The
current implementation aggregates all fixed-seed selected data across scan
groups and applies frozen Phase 4a near-peak correction factors and covariance.
This conflicts with the D19 peak-response commitment unless partition
diagnostics show the scan-inclusive comparison is only a labelled cross-check.
The investigation cannot yet assign the underlying physics origin uniquely;
the ticket defines a stop-point diagnostic sequence that escalates to Phase 4a
or Phase 3 only if peak-matched diagnostics still fail or point upstream.

Ticket: `phase4_inference/4b_partial/review/regression/REGRESSION_TICKET.md`.

Required cascade: add fixed-seed partition thrust diagnostics and no-tuning
metadata in Phase 4b, fix the pull-plot legend overlap, regenerate Phase 4b
artifact/AN/PDF, and re-run fresh Phase 4b 4-bot+bib review before human gate.
Phase 4c remains blocked.

## 2026-05-24 UTC - Phase 4a regression investigation from Phase 4b v2

Investigator: `investigator_phase4a_from_4b_v2_20260523T`.

Process limitation: the analysis process requires subagents to use
`model: "opus"`, but this execution tool exposes no model override. The
investigator proceeded with the inherited model and recorded this limitation in
the ticket and session log.

Trigger: Phase 4b v2 arbiter verdict
`phase4_inference/4b_partial/review/arbiter/phase4b_arbiter_v2_20260523T.md`
is `REGRESS(4a)`. The D19 Phase 4b sample-scope issue is fixed in v2: `peak`
is primary and `all_scan` is cross-check only. The primary `peak` corrected
thrust validation still fails with chi2/ndf = 35.54895677015289/9, p =
4.7657858758371144e-05, max abs pull = 3.0181394759920512, and status
`review_required_chi2_alarm`. The `1994_near_peak` diagnostic also fails with
chi2/ndf = 38.14345019943581/9 and p = 1.642807796952022e-05.

Diagnosis: the next origin phase to fix is Phase 4a response/covariance
modeling. The fixer must audit `tgen` versus `tgenBefore` semantics, the D19
particle-level definition, bin-by-bin correction adequacy, reduced covariance
handling, named covariance-source decomposition, stress/alternative-method
coverage, and detector-level peak data/MC diagnostics. Cascade to Phase 3 only
if the Phase 4a audit shows a detector-level branch, selection, energy,
sample-composition, or data/MC modeling origin.

Ticket:
`phase4_inference/4a_expected/review/regression/REGRESSION_TICKET_PHASE4A_FROM_4B_V2.md`.

Required cascade: rebuild and review Phase 4a expected outputs as needed, then
rerun Phase 4b with the same fixed 10 percent split and D19 partitioning,
regenerate the Phase 4b artifact/AN/PDF/JSONs/figures, fix local whitened
residual plot overlap, and run a fresh full Phase 4b 4-bot+bib review before
human-gate presentation. Phase 4c remains blocked.

## 2026-05-24 UTC - Phase 4a audit recommends Phase 3 cascade

Fixer: `fixer_phase4a_regression_20260524T011553Z`.

Process limitation: the analysis process requires subagents to use
`model: "opus"`, but this execution tool exposes no model override. The fixer
proceeded with the inherited model and recorded the limitation in
`phase4_inference/logs/fixer_phase4a_regression_20260524T011553Z.md`.

Trigger: the Phase 4a response/covariance audit completed after the Phase 4b v2
`REGRESS(4a)` verdict. The audit added named response, covariance, reduced
covariance, stress, alternative-method, and detector-level cascade diagnostics.

Diagnosis: Phase 4a does not have a no-tuning-consistent correction/covariance
change that explains the Phase 4b failure. The detector-level 10 percent
diagnostic shows the tail deficit before correction: `peak` data/MC ratios are
0.9344491250464941 in 0.16-0.20 and 0.9615299114614473 in 0.20-0.30; the
`1994_near_peak` diagnostic ratios are 0.931589151707906 and
0.9497182987614535. Phase 3 already reports selected detector-level thrust as
poor diagnostic modeling with chi2/ndf = 6.57.

Ticket:
`phase4_inference/4a_expected/review/regression/REGRESSION_TICKET_PHASE3_FROM_PHASE4A_AUDIT.md`.

Required cascade: open a Phase 3 regression for selected detector-level thrust
semantics, archive selection behavior, period/sample-composition matching, and
data/MC thrust-tail modeling. Do not tune selections or Phase 4 correction
choices using the 10 percent data. This fixer stopped without modifying Phase
3. Phase 4b human gate and Phase 4c remain blocked.

## 2026-05-24 UTC - Phase 3 regression investigation from Phase 4a audit

Investigator: `investigator_phase3_from_phase4a_20260524T`.

Process limitation: the analysis process requires subagents to use
`model: "opus"`, but this execution tool exposes no model override. The
investigator proceeded with the inherited model and recorded the limitation in
the ticket and session log.

Trigger: Phase 4a regression audit committed in `d1d6abb` recommends a Phase 3
cascade after finding that the Phase 4b tail deficit is already visible at
detector level before Phase 4a correction. The 10 percent `peak` detector-level
ratios are 0.9344491250464941 in tau 0.16-0.20 and 0.9615299114614473 in tau
0.20-0.30; `1994_near_peak` has 0.931589151707906 and 0.9497182987614535.

Diagnosis: the scoped origin hypothesis is Phase 3 selected detector-level
thrust and selection-input modeling, not Phase 4a correction tuning. Phase 3
already records selected `Thrust` as poor diagnostic modeling with chi2/ndf =
6.571503312047378, and selected event/input variables including `nParticle`,
visible momentum, charged multiplicity, missing momentum, and aplanarity have
large normalized-shape discrepancies. The corrected-scope Phase 3 handoff
validates branch mechanics and prepares `t -> tgen`, but it does not settle
full selected detector-level thrust modeling, `passesAll` versus component-flag
behavior, year/file/energy composition matching, or whether thrust must be
unsupported/downscoped if the local archive cannot validate it.

Ticket:
`phase3_selection/review/regression/REGRESSION_TICKET_PHASE3_FROM_PHASE4A_AUDIT.md`.

Required cascade: re-run and re-review Phase 3 with explicit D19
support/downscope status; rebuild and re-review Phase 4a expected inference;
rerun Phase 4b fixed-seed validation with the same 10 percent split and full
review; present the compiled Phase 4b PDF to the human gate only after PASS.
Phase 4c remains blocked.
