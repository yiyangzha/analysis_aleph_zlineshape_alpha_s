# Regression Ticket: Corrected Hadronic-Only Continuation Scope

Date: 2026-05-23

Investigator scope: investigation only. This ticket identifies the origin,
impact, required fix scope, and downstream cascade. It does not revise
strategy, code, plots, inference, or analysis-note text.

## 1. Origin

The issue originates in Phase 1, specifically the Phase 1 strategy revision
after Phase 2. Phase 2 correctly established that the local ALEPH `aftercut`
ntuples do not support an independent four-channel event-count measurement:
no independent e+e-, mu+mu-, or tau+tau- archived-data measurement can be
made from the local files alone. The Phase 1 revision then overextended that
limitation into a broader success-definition and alpha_s restriction.

The trigger is the corrected project scope recorded in `prompt.md` on
2026-05-23. `prompt.md` now states that fully independent four-channel ALEPH
reproduction is blocked, but the analysis must continue under a hadronic-only
archived-data scope: hadronic selected yields at scan points, published ALEPH
luminosities, documented/published backgrounds, MC-derived hadronic
efficiency, ISR-convoluted Breit-Wigner hadronic lineshape fitting, thrust
unfolding, thrust-based alpha_s, and published-input-derived N_nu/R_l
quantities. It also requires explicit input provenance categories:
measured from archived data, measured from MC, published external input, and
theory input.

Current upstream and downstream artifacts encode the now-wrong broader
blocked conclusion:

- `phase1_strategy/outputs/STRATEGY.md` says the original objective remains
  the goal if missing inputs are recovered, "success is not redefined around a
  smaller hadronic-only result", and decision [D15] says not to redefine
  success around hadronic-only analysis. This conflicts with the corrected
  scope, where hadronic lineshape and thrust alpha_s are part of the continuing
  analysis rather than mere diagnostics.
- `phase1_strategy/outputs/STRATEGY.md` decision [D10] rejects event-shape
  alpha_s as a substitute and says no independent alpha_s result should be
  quoted from the local files alone. That is too broad after the correction:
  R_l-based alpha_s from local event counts remains blocked, but thrust-based
  alpha_s using hadronic data and hadronic MC is now in scope.
- `COMMITMENTS.md` marks D10 implemented because no event-shape alpha_s was
  produced, and marks D15 implemented because Phase 4a labels the original
  measurement blocked instead of replacing it. Both commitments must be
  revised, not merely reworded downstream.
- `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED.md` states that no
  event-shape alpha_s substitute is introduced and that the impact is total for
  Phase 4a physics results. That conclusion is too broad under the corrected
  continuation scope.
- `experiment_log.md` records the corrected-scope reopening and explicitly
  identifies this as a phase-regression issue because Phase 1 decision [D10],
  `COMMITMENTS.md`, and Phase 4a rejected event-shape alpha_s and treated
  hadronic-only work as non-success.

The Phase 2 data archaeology itself remains sound. The error is not the
finding that leptonic channels are absent from local `aftercut` ntuples; the
error is the Phase 1/Phase 4 interpretation that this blocks the whole
analysis rather than blocking only independent local four-channel and local
R_l/Gamma_l measurements.

## 2. Impact Trace

### Phase 1: Strategy

Affected. Must be re-run non-destructively.

Required work:

- Produce a revised strategy artifact version that adopts the corrected scope.
- Replace or formally revise D10 and D15. The corrected strategy must separate
  blocked independent four-channel/R_l/Gamma_l reproduction from feasible
  hadronic lineshape, thrust unfolding, thrust alpha_s, and
  published-input-derived N_nu/R_l work.
- Re-enumerate applicable conventions. Extraction remains applicable for
  hadronic cross sections, lineshape parameters, and published-input-derived
  quantities. Unfolding conventions become applicable for thrust unfolding.
- Rebuild the systematic plan around explicit input provenance categories:
  archived data, MC, published external inputs, and theory inputs.
- Preserve the prohibition on fabricated leptonic measurements.

Can be skipped:

- Repeating the local ROOT inventory solely to prove leptonic absence, unless
  the revised strategy needs additional metadata not already in Phase 2/3.

### Phase 2: Exploration

Mostly reusable. Does not need wholesale re-run.

Reusable content:

- Local data/MC inventory.
- Evidence that local data contain 3,050,610 reconstructed entries and the
  data energy metadata span the Z scan.
- Evidence that local MC contains 771,597 reconstructed entries at one
  nominal energy.
- Evidence that local files are hadronic aftercut ntuples and cannot support
  independent e/mu/tau channel measurements.
- Event-shape variable survey, including thrust-related branches.

Possible targeted additions only if required by the revised Phase 1 strategy:

- A hadronic-scope provenance table that maps every candidate input to
  archived data, MC, published external input, or theory input.
- Additional exploration of thrust/unfolding branch availability if Phase 3
  needs a more detailed response definition than Phase 2 already documented.

Can be skipped:

- Four-channel lepton recovery archaeology, unless a new external input is
  supplied.
- Repeating existing weight/flag/schema audits without a new question.

### Phase 3: Selection/Processing

Partly affected. Must be re-run or extended non-destructively after revised
Phase 1 passes review.

Required work:

- Update Phase 3 scope from "recovery and hadronic diagnostics only" to the
  corrected hadronic measurement scope.
- Define hadronic selected yields by available energy scan point or reviewed
  local-to-published-period mapping.
- Build or plan the hadronic efficiency path using local MC as measured from
  MC, including the limitation that local detector-level MC is single-energy.
- Build the thrust-unfolding processing plan and response/closure strategy
  using hadronic data and hadronic MC.
- Keep the current no-fabrication guard for leptonic measurements.

Reusable content:

- `phase3_selection/outputs/SELECTION.md` hadronic cutflows and stored
  `passesAll` selected yields.
- `phase3_selection/outputs/strategy_blockers.json` and
  `recovery_status.json` as evidence for the blocked independent
  four-channel path. Their conclusion must not remain the conclusion for the
  whole analysis.
- Existing hadronic diagnostic plots and histograms as inputs/checks, subject
  to revised review.

Can be skipped:

- Training four-channel classifiers or building lepton migration matrices,
  unless new validated labels or external samples are provided.

### Phase 4a: Expected Results

Affected. Must be rebuilt from the revised strategy and revised Phase 3.

Required work:

- Replace the total blocked-method expected artifact with an expected model for
  the feasible hadronic scope.
- Build an expected hadronic lineshape model from hadronic scan yields,
  published luminosities, documented/published backgrounds, MC-derived
  hadronic efficiency, and an ISR-convoluted Breit-Wigner fit.
- Build the thrust unfolding expected model and thrust-based alpha_s extraction
  plan, including detector response, closure/stress tests, hadronization/model
  systematics, and theory inputs.
- Define published-input-derived N_nu/R_l quantities separately from local
  independent measurements and label their provenance.
- Produce a revised `COMMITMENTS.md` and Phase 4a commitment status that
  reflects the corrected strategy decisions.

Can be skipped:

- Any attempt to fabricate local independent lepton-channel counts,
  local R_l, or local Gamma_l.
- Reusing the old Phase 4a conclusion that all expected physics outputs are
  null.

### Phase 4b and Later

Blocked until revised Phase 4a passes the required review.

Required before advancement:

- Revised Phase 1 strategy review pass.
- Affected Phase 3 work reviewed.
- Revised Phase 4a expected model, AN update, PDF compilation, and 4-bot+bib
  review pass.

Can be skipped for now:

- Phase 4b 10% data validation, Phase 4c full data results, and Phase 5 final
  documentation. They cannot advance against the stale broad-blocked Phase 4a.

## 3. Scope Of Fix Required

The fix is a non-destructive Phase 1 strategy regression followed by affected
downstream re-execution. Estimated scope: 1-2 agent-hours for revised Phase 1
strategy and commitments, 2-4 agent-hours for revised Phase 3 hadronic/thrust
processing plan and first implementation, and 4-8 agent-hours for rebuilding
Phase 4a expected inference and AN content, depending on available published
input transcription and unfolding complexity.

Corrected measurement scope:

- Hadronic scan yields: measured from archived data. Use local hadronic
  selected event counts by energy/period mapping. Do not use these counts to
  derive luminosity.
- Published luminosities: published external input. Use ALEPH luminosity
  values and uncertainties from cited sources or reviewed transcriptions.
- Published beam energies and correlations: published external input. Use
  ALEPH/LEP energy assignments and covariance where available.
- Backgrounds: published external input and/or measured from MC/control
  regions. Any background fraction must come from a cited ALEPH/documented
  source, sideband fit, or MC/control measurement with uncertainty, not an
  arbitrary inflation.
- Hadronic selection efficiency: measured from MC, with systematic handling
  for single-energy MC and any acceptance-versus-energy correction. If a
  correction uses published cross sections or detector studies, label that
  input as published external input.
- ISR-convoluted Breit-Wigner fit: theory input plus published external
  inputs and archived-data yields. The fit model must state the Z propagator
  convention, ISR/radiative-correction treatment, units, parameterization, and
  covariance assumptions. It must not be circular in luminosity.
- Thrust unfolding: archived data for measured reconstructed thrust; MC for
  response, efficiency, and closure; theory/published inputs for perturbative
  predictions, non-perturbative corrections, and alpha_s extraction method.
  Unfolding conventions must be activated.
- Thrust-based alpha_s: in scope as a distinct hadronic event-shape
  measurement. It must not be described as an R_l substitute. Its systematics
  differ from R_l-based alpha_s and must be planned accordingly.
- Published-input-derived N_nu/R_l: in scope only as derived/reference
  quantities from published ALEPH/LEP inputs. They must be clearly separated
  from independent local archived-data measurements.
- Leptonic measurements: must not be fabricated. Independent local e+e-,
  mu+mu-, tau+tau-, R_l, and Gamma_l measurements remain blocked unless new
  validated samples, labels, counts, efficiencies, and covariances are
  supplied.

## 4. Downstream Cascade

The cascade should be non-destructive: create new artifact versions or clearly
dated revised artifacts, preserve old artifacts for audit, and update the
analysis note body to tell the current corrected physics story while the
change log records the regression.

Required cascade:

1. Phase 1: revise `STRATEGY.md` and `COMMITMENTS.md` decisions to adopt the
   corrected scope. Re-review with the Phase 1 panel because the physics goal
   and applicable conventions changed.
2. Phase 2: reuse the existing data archaeology unless the revised strategy
   identifies a targeted missing thrust/unfolding/provenance check. Any
   targeted addition should be appended as a revised exploration artifact or
   addendum and reviewed under the normal Phase 2 self/plot rules if figures
   change.
3. Phase 3: re-run or extend selection/processing for hadronic scan yields,
   provenance tables, efficiency inputs, and thrust-unfolding planning. Existing
   hadronic cutflow infrastructure can be reused, but the artifact must no
   longer frame hadronic work as diagnostics only.
4. Phase 4a: rebuild expected inference and AN content for hadronic lineshape,
   thrust unfolding, thrust alpha_s, and published-input-derived N_nu/R_l.
   Recompile the PDF before review. The old null-result blocked artifact is
   stale for the corrected scope.
5. Phase 4b: remain blocked until revised Phase 4a passes review. Then perform
   10% validation against the revised expected model and present the compiled
   PDF to the human gate.
6. Phase 4c and Phase 5: re-run only after revised 4b approval. They must
   compare full data to both revised expected and revised 10% results.

## 5. Regression Triggers Met

This regression is triggered by a human-corrected project scope, equivalent to
a REGRESS(1) instruction under the human-gate protocol: a fundamental issue is
traced to Phase 1 and requires non-destructive downstream cascade.

Applicable methodology triggers and rules:

- `methodology/06-review.md` section 6.7: phase regression procedure applies
  when an upstream issue is identified; the investigator must trace the origin
  artifact forward, produce a regression ticket, and define affected phases.
- Section 6.7 upstream improvement cascade applies because a corrected scope
  changes downstream consumers of Phase 1 decisions D10 and D15.
- Human gate protocol section 6.6 applies by analogy: the user identified a
  fundamental issue traced to Phase 1 and explicitly requested investigation,
  ticketing, and a non-destructive cascade.
- The orchestrator regression checklist binding-commitment item is implicated:
  Phase 1 decisions and Phase 4a commitments are now inconsistent with the
  corrected prompt. Silent continuation with the stale D10/D15 interpretation
  would be a Category A process failure.

This is not a local Phase 4 prose tweak. The stale conclusion is encoded in
the origin strategy, commitment tracking, Phase 3 scope language, and Phase 4a
expected-results artifact. Fixing only the Phase 4a note would leave upstream
binding decisions and downstream process artifacts contradictory.
