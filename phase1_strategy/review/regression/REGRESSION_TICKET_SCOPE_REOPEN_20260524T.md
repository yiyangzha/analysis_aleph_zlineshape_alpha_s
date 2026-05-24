# Regression / Scope-Change Ticket: Reopen Corrected Hadronic-Only Scope

Date: 2026-05-24T18:28:14Z

Investigator scope: investigation only. This ticket traces the current
reviewed state affected by the new user correction. It does not fix code,
revise analysis artifacts, approve the Phase 4b human gate, authorize Phase
4c, or revive any result path directly.

Process limitations:

- The repository requires analysis subagents to be spawned with
  `model: "opus"`, but this execution interface exposes no model override. I
  used the inherited model available in this interface.
- The repository asks subagents to use a dedicated Read tool for full-file
  reads. This interface exposes no dedicated Read tool, so I used safe local
  full-file shell reads and targeted non-mutating inspections as the fallback.
- `rg` is not installed locally; discovery used `find`/`grep` fallbacks.

## 1. Origin

This is a user-triggered scope-change investigation, not a normal
reviewer-triggered regression. It should still be treated like a Phase 1
scope regression because the new correction changes the interpretation of the
current blocked/downscope state.

The new user correction states:

- Fully independent four-channel ALEPH reproduction remains blocked by the
  archived aftercut hadronic ntuples.
- Independent local e/mu/tau, local `R_l`, local `Gamma_l`, local `N_nu`, and
  local `R_l` alpha_s must remain blocked and must not be fabricated.
- Hadronic-only analysis should continue: archived hadronic selected yields,
  published ALEPH luminosities, documented/published background fractions,
  MC-derived hadronic efficiency, and an ISR-convoluted Breit-Wigner path for
  `M_Z`, `Gamma_Z`, and `sigma0_had` if the inputs are sufficient.
- Thrust unfolding and thrust-based alpha_s should be reopened under the
  corrected scope, but only through an evidence-based scope-change and review
  because current D19 is reviewed as unsupported.
- `N_nu`/`R_l` quantities may be published-input-derived only, with explicit
  provenance.
- Input provenance categories must be explicit everywhere:
  `measured_from_archived_data`, `measured_from_MC`,
  `published_external_input`, and `theory_input`.

### Valid blockage that must be preserved

The following blockage is supported by the reviewed record and is not changed
by the new user correction:

- `prompt.md` and `COMMITMENTS.md` correctly preserve that independent local
  e/mu/tau channels, local `R_l`, local `Gamma_l`, local `N_nu`, and local
  `R_l` alpha_s are blocked by the local hadronic-aftercut archive.
- Phase 1 and Phase 3 evidence remains reusable: no recovered local
  lepton-channel labels, no validated compact `pid` mapping, strict
  low-prong data failure, and `process=-1` do not support an independent
  four-channel counting analysis.
- The no-fabrication guard remains binding.

### Potentially over-broad or stale state

The current reviewed state conflicts with the new correction in four places:

1. `prompt.md` has two dated scope statements. The 2026-05-23 correction says
   hadronic lineshape, thrust unfolding, thrust alpha_s, and
   published-input-derived `N_nu`/`R_l` are feasible continuation goals. The
   2026-05-24 correction then states that D19 "must not be revived in this
   continuation pass." The new user correction supersedes that as a
   scope-change trigger: the current D19 path remains unsupported, but thrust
   as a hadronic event-shape objective should be reopened through a reviewed
   replacement support path.

2. `COMMITMENTS.md` now marks D3, D10, D15, D19, D20, and the unfolding
   convention rows as downscoped for the current D19 path. That is valid for
   the reviewed implementation, but too broad if read as a permanent block on
   all thrust unfolding/thrust-alpha_s work. These commitments need a new
   version that separates "current D19 implementation unsupported" from
   "replacement thrust support path may be defined and reviewed."

3. `phase3_selection/outputs/SELECTION_PHASE3_REGRESSION_FROM_4A.md` and
   `phase3_selection/outputs/phase3_regression_d19_status_from_4a.json`
   correctly set `d19_status=unsupported_downscope_required` for the nominal
   stored `passesAll` plus `t/Thrust` support path. This blocks current D19
   Phase 4a/4b/4c use, but it does not prove that every possible hadronic
   event-shape scope is impossible. It requires evidence-based replacement,
   not direct revival.

4. `phase4_inference/4b_partial/review/arbiter/phase4b_v6_arbiter_20260524T.md`
   and `phase4_inference/4b_partial/outputs/HADRONIC_LINESHAPE_GATE_v6.md`
   pass only a status/downscope package. The six hadronic lineshape blockers
   are real, but the status should now be treated as a work queue for a
   corrected hadronic-only continuation, not as a broad stop to the
   hadronic-lineshape branch.

## 2. Impact Trace

| Phase / artifact | Must change non-destructively | Can be reused |
| --- | --- | --- |
| `prompt.md` | Add a dated correction or scope addendum recording that current local leptonic/R_l/Gamma_l remains blocked, current D19 remains unsupported, but hadronic lineshape and a reviewed replacement thrust path are reopened. | Existing 2026-05-23 and 2026-05-24 entries as audit history. |
| `phase1_strategy/outputs/STRATEGY.md` | New strategy version or addendum must reconcile active thrust language with the later D19 downscope. Define replacement thrust support criteria and keep local lepton blockage. | The 2026-05-23 corrected hadronic/thrust strategy, published reference tables, extraction/unfolding convention analysis, and provenance framework. |
| `COMMITMENTS.md` | Revise D3/D10/D15/D17/D19/D20 and unfolding rows. D19 current implementation remains `[D]`; replacement thrust scope becomes `[A]` pending evidence/review. Preserve D1/D5/D7/D12/D18/D21 guards. | Existing D19 failure evidence, anti-tautology, no-fabrication, and provenance commitments. |
| `phase3_selection/outputs/SELECTION_PHASE3_REGRESSION_FROM_4A.md` | Do not overwrite. A new Phase 3 scope-change artifact must define whether a replacement thrust path is possible without tuning to 10 percent data. | D19 failure diagnostics, branch-mechanics checks, selection-flag audit, composition audit, hadronic selected-yield infrastructure. |
| `phase3_selection/outputs/phase3_regression_d19_status_from_4a.json` | Do not reinterpret as approval. Future artifacts must treat it as evidence that the current D19 path is blocked. | Exact failure numbers and no-tuning metadata. |
| Phase 4a thrust expected artifacts | Supersede for current D19 use. A revised Phase 4a expected model is required if the replacement thrust scope passes Phase 1/3 review. | MC-only response, covariance, closure, and stress-test products as audit inputs only, not as observed-result authorization. |
| Phase 4a hadronic lineshape preparation artifacts | Extend, not discard. Need a new expected model/readiness version if blockers are reduced. | ALEPH input transcriptions, hadronic correction/background/off-peak/ISR/covariance contracts, source-recovery outputs. |
| `phase4_inference/4b_partial/outputs/HADRONIC_LINESHAPE_GATE_v6.md` | Supersede as the latest 10 percent status/downscope gate if Phase 1/3/4a are revised. Do not present v6 as human-gate approval. | Row-level 10 percent candidate diagnostics, generated-before audit, candidate covariance, reduced-fit diagnostic, and six-blocker ledger. |
| `phase4_inference/4b_partial/review/arbiter/phase4b_v6_arbiter_20260524T.md` | Keep as review record only. It does not authorize human gate or Phase 4c. | The PASS boundary, authorization guards, and resolved review findings. |
| `retrieval_log.md` | Needs future append only if new retrieval is performed. Current source status must be carried into revised scope. | ALEPH EP-99-104 public source recovery, LEP EWWG references, event-shape public references, Ref. 41/off-peak/source limitations. |
| `experiment_log.md` and `regression_log.md` | Append this ticket and future cascade actions. | Existing corrected-scope, D19, and v6 status/downscope history. |

## 3. Scope Of Required Fix

Estimated rework scope: 1-2 agent-hours for the Phase 1 strategy/commitment
scope revision, 2-4 agent-hours for Phase 3 replacement thrust and hadronic
handoff planning/diagnostics, 4-8 agent-hours for revised Phase 4a expected
model and AN/PDF update, and 4-8 agent-hours for a revised Phase 4b 10 percent
gate depending on source recovery.

### Phase 1 strategy and commitments

Required tasks:

- Treat the new user correction as a Phase 1 scope-change trigger.
- Preserve the blocked independent local lepton branch exactly: no fabricated
  local e/mu/tau, local `R_l`, local `Gamma_l`, local `N_nu`, or local
  `R_l` alpha_s.
- Revise the current downscope wording so "D19 current support path is
  unsupported" does not become "all thrust unfolding/thrust alpha_s is
  impossible."
- Define a replacement thrust support path with predeclared acceptance tests.
  It must be evidence-based, reviewed, and independent of tuning to the Phase
  4b 10 percent residuals.
- Define how the hadronic lineshape branch continues from v6 blockers:
  exact period/luminosity denominator mapping, correction/background
  applicability, full generated-to-selected efficiency, off-peak acceptance or
  detector MC, final covariance, and ISR-convoluted fit implementation.
- Make provenance labels mandatory in strategy tables and all machine-readable
  outputs using the exact categories:
  `measured_from_archived_data`, `measured_from_MC`,
  `published_external_input`, and `theory_input`.
- Keep published-input-derived `R_l`/`N_nu` as labelled derived/reference
  quantities only, with D21 independence/tautology classification.
- Re-review Phase 1 with the required strategy panel before downstream work.

### Phase 3 hadronic and thrust processing

Required tasks:

- Hadronic lineshape processing must continue using archived selected
  hadronic yields and reviewed local-to-published period mapping. The v6
  denominator/mapping blockers become explicit acceptance tests, not final
  stopping language.
- MC-derived hadronic efficiency must remain `measured_from_MC`; published
  ALEPH luminosities, energies, background/correction candidates, and
  covariance inputs must remain `published_external_input`.
- The replacement thrust task must not revive the current D19 nominal
  `passesAll` + `t/Thrust` support path without new evidence. It must define
  candidate support paths before any new 10 percent validation comparison is
  used.
- At minimum, Phase 3 must decide whether a restricted peak-only,
  documented-branch, coarser-bin, calibrated, or moment-level thrust path can
  satisfy unfolding-convention and method-parity tests. If it cannot, it must
  document the required remediation attempts and leave thrust blocked
  narrowly.
- Existing D19 failure numbers must remain visible: nominal peak
  chi2/ndf = 23.2301 with p = 4.14e-40, and 1994 near-peak
  chi2/ndf = 22.4517 with p = 1.22e-38.
- No replacement branch, binning, correction method, covariance size,
  systematic magnitude, or fit range may be chosen to improve the existing
  Phase 4b 10 percent residuals.

### Phase 4a expected model

Required tasks:

- Rebuild or extend Phase 4a expected inference after the revised Phase 1 and
  Phase 3 artifacts pass review.
- Hadronic lineshape expected model must use only non-circular inputs:
  archived selected yields (`measured_from_archived_data`), MC efficiency
  (`measured_from_MC`), ALEPH luminosity/energy/background/correction
  candidates (`published_external_input`), and radiative/fit model inputs
  (`theory_input`).
- Final `M_Z`, `Gamma_Z`, or `sigma0_had` must remain unquoted until all v6
  blocker criteria are satisfied and reviewed.
- Thrust expected model may be reopened only for the replacement support path.
  It must include reconstructed/particle-level definitions, response or
  correction method, closure/stress tests, covariance, hadronization/model
  uncertainty, perturbative theory inputs, fit-range policy, and reference
  parity.
- Published-input-derived `R_l`/`N_nu` may be carried as provenance-labelled
  reference quantities only. No local independent `R_l`, `Gamma_l`, or
  invisible-width measurement is authorized.
- AN/PDF must be regenerated and reviewed before any revised 4b validation.

### Phase 4b gate

Required tasks:

- Do not reuse v6 as a human-gate package. V6 is a reviewed
  status/downscope package only.
- After revised Phase 4a PASS, rerun Phase 4b 10 percent validation against
  the revised expected model. Keep the fixed-seed 10 percent split discipline
  and no-tuning guard.
- The 4b package must compare hadronic lineshape and any reopened thrust path
  to expected results, publish the provenance of every input, regenerate
  AN/PDF, and pass full Phase 4b 4-bot+bib review.
- Only after that PASS may the orchestrator present the compiled PDF to the
  human gate. This ticket does not approve the human gate.

### LEP corpus / web source status

Current status from `retrieval_log.md`:

- The requested LEP RAG/corpus tools have not been exposed in the recorded
  executor sessions. Public web retrieval was used as fallback.
- ALEPH EP-99-104 / EPJ C 14 source material has been recovered and
  transcribed for Table 4 luminosities/energies, Table 2 energy-covariance
  context, Tables 5-7 luminosity systematic/correlation inputs, Table 21
  validation cross sections, and hadronic correction/fit-contract candidates.
- ALEPH Ref. 41 / ALEPH 99-086 / PHYSIC 99-033 complementary covariance
  material remains unrecovered from public URLs.
- Public source recovery has not found schema-matched off-peak detector-level
  MC, exact local ROOT archive sampling/period mapping, or an
  acceptance-vs-energy correction with uncertainties and covariance for the
  local compact aftercut schema.
- Event-shape references and method-parity sources exist in the strategy
  record (ALEPH 2004, OPAL 2005, OPAL 2011, Rivet/HEPData context), but they
  do not by themselves repair the reviewed D19 local support failure.
- Future executors should retry LEP corpus/RAG retrieval if tools become
  available; otherwise they must continue using cited public sources and log
  the limitation.

## 4. Downstream Cascade

The cascade must be non-destructive and reviewed:

1. Phase 1 fixer/executor writes a new prompt/strategy/commitments scope
   revision or versioned addendum. It must define the replacement thrust
   support path and updated hadronic-lineshape continuation criteria.
2. Phase 1 receives the required strategy review panel. Unresolved A/B
   findings block advancement.
3. Phase 3 executor re-runs or extends the hadronic/thrust processing handoff
   under the revised strategy. Existing hadronic yield and D19 diagnostic code
   may be reused, but a new artifact must state what is supported, what is
   narrowly blocked, and why.
4. Phase 3 receives its required review. Any thrust support replacement must
   pass data/MC, closure/stress, method-health, and no-tuning checks before it
   can feed Phase 4a.
5. Phase 4a expected inference and AN/PDF are rebuilt under the revised scope.
   The full 4a review panel must review the compiled PDF.
6. Phase 4b 10 percent validation is rerun only after revised Phase 4a PASS.
   It must receive the full 4b 4-bot+bib review and compiled-PDF handling.
7. Only after revised Phase 4b PASS may the human gate be presented.
8. Phase 4c remains unauthorized. No full-data unblinding may occur from this
   ticket or from the v6 status/downscope PASS.

Phases/artifacts that can be reused should be reused as inputs and audit
history, not overwritten.

## 5. Regression / Scope Triggers Met

The following triggers are met:

- User correction: the user explicitly states the current blocked/downscope
  conclusion is too broad and asks to reopen the corrected hadronic-only
  scope.
- Conflict with prompt/commitments: `prompt.md` contains the older active
  hadronic/thrust correction and the newer "do not revive D19" correction;
  `COMMITMENTS.md` now downscopes the current D19 path and can be read too
  broadly unless revised.
- Binding-commitment traceability: Phase 1 strategy language still contains an
  active thrust branch, while later reviewed commitment/status surfaces block
  current D19. This contradiction must be resolved formally, not silently.
- D19 reviewed downscope: `phase3_regression_d19_status_from_4a.json` and
  `SELECTION_PHASE3_REGRESSION_FROM_4A.md` review the current D19 support as
  `unsupported_downscope_required`; any replacement must be evidence-based and
  reviewed.
- V6 downscope preserving six blockers: the Phase 4b v6 arbiter passed only a
  status/downscope package and explicitly preserved the six hadronic
  lineshape blockers, human-gate block, and Phase 4c block.
- Phase-regression methodology by analogy: this is equivalent to a
  user-triggered `REGRESS(1)` scope correction. The origin is Phase 1 scope
  and commitment state, with downstream Phase 3/4 consequences.

This ticket does not negate the D19 failure or the v6 blockers. It prevents
those reviewed blockers from being overgeneralized into a permanent stop on
all hadronic lineshape and all thrust/event-shape work.

## 6. Fastest Compliant Next Step

The fastest compliant next step is a Phase 1 strategy fixer/executor, not
direct Phase 4b human-gate presentation and not Phase 4c.

That fixer should update the current prompt/strategy/commitment surfaces
non-destructively, explicitly preserve the blocked local lepton/R_l/Gamma_l
branch, define the hadronic-lineshape blocker-resolution path, and specify a
reviewable replacement thrust support path. Only after Phase 1 review PASS
should Phase 3 and Phase 4 be rerun.
