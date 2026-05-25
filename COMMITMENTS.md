# Commitments Tracking

Created at Phase 4a because the root `COMMITMENTS.md` file was absent at
Phase 4a start. Revised on 2026-05-23 for the corrected hadronic/thrust
continuation scope in `prompt.md` and `phase1_strategy/REGRESSION_TICKET.md`.
Revised on 2026-05-24 after the reviewed Phase 3 regression from the Phase 4a
audit established that D19 thrust support is `unsupported_downscope_required`.
Revised again on 2026-05-24 for the corrected Phase 4 continuation: D19
blocks only the current thrust/D19 downstream path, not the hadronic lineshape
input-table and preparation branch.
Revised again on 2026-05-24 for the Phase 1 scope-reopen addendum in
`phase1_strategy/outputs/STRATEGY_SCOPE_REOPEN_20260524T.md`: the current D19
implementation remains downscoped, while a replacement thrust support path is
active only pending predeclared evidence and review.
Revised again on 2026-05-24 by the Phase 1 scope-reopen fixer: D22 is
support-only. No replacement thrust, moment, restricted, calibrated, or
different event-shape measurement is approved until a fully specified Phase 1
addendum and review define it.

Status codes: `[x]` means enforced as a guard or already satisfied in the
current strategy; `[A]` means active/planned for the corrected scope but not
implemented by this Phase 1 fixer pass; `[D]` means formally downscoped or
blocked with documented evidence. These entries must be revisited by the
downstream re-execution agents.

## Strategy Decisions

- [x] D1: Do not derive luminosity from the same event counts and theory cross sections. -- Guard remains binding for hadronic lineshape and any future four-channel extraction.
- [D] D2: Extract independently measured N_nu through the invisible-width method only when valid sigma0_had and R_l inputs exist; published-input-derived N_nu is allowed as a labelled derived/reference quantity. -- Phase 4a keeps local independent N_nu blocked and writes only labelled external-reference status in `published_reference_quantities.json`.
- [D] D3: Maintain the R_l-based N4LO alpha_s path only for valid R_l inputs. -- Local R_l remains blocked, so local R_l-based alpha_s remains blocked. Current-D19 thrust alpha_s is also blocked by `unsupported_downscope_required`; any replacement event-shape alpha_s is tracked separately in D22 and requires a new fully specified Phase 1 addendum/review after support evidence.
- [x] D4: Use ALEPH 1999 and LEP EWWG 2006 as binding lineshape validation targets and method-parity references. -- Event-shape references have been added to the strategy as additional method-parity sources.
- [x] D5: Do not proceed as if four physics channels are selectable from local aftercut files alone. -- Guard remains binding; Phase 3 hadronic selected-yield preparation remains usable, while prior thrust response preparation is audit history after the D19 downscope.
- [x] D6: Treat MVA-based four-channel classification as infeasible unless external labels or samples are recovered. -- Guard remains binding for the blocked branch.
- [D] D7: Treat local R_l as the nominal counting-ratio extraction only if missing channel inputs are recovered. -- Blocked for local event counts by Phase 2/3 evidence; published R_l may enter only as a cited external input.
- [A] D8: Attempt hadronic lineshape fitting only after scan points, independent published luminosities/beam energies, hadronic background inputs, hadronic efficiency/acceptance corrections, and covariance assumptions are recovered and reviewed. -- The hadronic branch is active for input-table preparation and readiness work. Exact period mapping, background inputs, off-peak acceptance, ISR model, and active covariance are still blocked for final fitted values.
- [x] D9: Do not use direct missing-energy counting as the nominal N_nu path. -- Guard remains binding.
- [D] D10: Formally revised. R_l-based alpha_s from local event counts remains blocked; thrust-based alpha_s using the current local D19 thrust path is also unsupported. -- Phase 4a MC-only thrust correction validation is retained as audit history only. It must not be used for a thrust alpha_s quote, Phase 4b human-gate approval, or Phase 4c. A replacement event-shape support candidate may be investigated only under support-only D22 and cannot feed Phase 4 until a new fully specified Phase 1 addendum/review approves the measurement.
- [x] D11: Size systematic variations from measured or cited uncertainties, not arbitrary inflations. -- Guard remains binding for hadronic lineshape and thrust.
- [D] D12: Use the electron channel in nominal R_l only if Bhabha and s/t-interference correction and covariance are implemented. -- Blocked with the independent local lepton-channel branch.
- [A] D13: Use archived ALEPH MC as detector-level correction source for hadronic efficiency and thrust response; use independent generators or published corrections for model/hadronization comparisons unless detector-simulated alternatives are found. -- Phase 4a resolves the thrust MC correction/readiness part; independent model/hadronization comparisons remain required before alpha_s.
- [D] D14: Require a reviewed machine-readable luminosity/beam-energy/covariance package before quoting absolute cross sections or lineshape parameters. -- Phase 4a writes machine-readable ALEPH source inputs and mapping status, but active fit covariance and exact local period mapping are not complete.
- [A] D15: Formally revised after corrected-scope, D19-regression, and scope-reopen reviews. Preserve the blocked independent four-channel objective if inputs are recovered; keep hadronic-lineshape preparation and published-input-derived N_nu/R_l context separate from both the unsupported current D19 thrust path and any replacement event-shape support candidate. -- Hadronic lineshape remains active through the six v6 blockers; replacement event-shape work is active only as the D22 support question until a new fully specified Phase 1 addendum/review exists.
- [x] D16: Every planned input must carry provenance using exactly one of: `measured_from_archived_data`, `measured_from_MC`, `published_external_input`, or `theory_input`. -- Future machine-readable outputs must use these exact labels; prior prose labels remain audit history only.
- [A] D17: Activate unfolding conventions for any replacement event-shape measurement only after a fully specified Phase 1 addendum/review defines it; require particle-level definition, response, closure/stress tests, covariance, data/MC input validation, and reference-method parity before any observed event-shape or alpha-s result is quoted. -- The current D19 path is unsupported/downscoped, so the Phase 4a MC-only thrust response and validation products are audit artifacts only and cannot support an observed thrust result or alpha-s quote.
- [x] D18: Published-input-derived R_l and N_nu are permitted only as labelled derived/reference quantities. -- Phase 4a writes `published_reference_quantities.json` with D21 labels and no local independent R_l/N_nu claim.
- [D] D19: Binding particle-level thrust definition for the current D19 implementation; current local support status remains `unsupported_downscope_required`. -- Phase 1 fixed normalized tau = 1 - T, stable particles with c tau > 10 mm as cited from the Rivet analyses reference (https://gitlab.com/hepcedar/rivet/-/raw/release-4-1-x/analyses/pluginMC/MC_LEADJETUE.info), neutrinos and photons included, full particle-level phase space, ISR selection matching, FSR inclusion, peak-only nominal alpha_s scope, and reconstructed `Thrust` branch mapping. The reviewed Phase 3 regression supersedes the downstream support claim: nominal peak detector-level `Thrust` fails with chi2/ndf = 23.2301 and p = 4.14e-40, and `1994_near_peak` fails with chi2/ndf = 22.4517 and p = 1.22e-38. This current implementation is not approved.
- [A] D20: Event-shape correction method parity for a future replacement measurement. -- A future replacement measurement must be defined in a new Phase 1 addendum/review, predeclare its correction method, pass unfolding-convention validation, and include an alternative method cross-check. Existing Phase 4a bin-by-bin and non-negative least-squares products remain audit history only for the unsupported current D19 path.
- [x] D21: Published-input anti-tautology rule. -- Every R_l/N_nu/width/alpha_s comparison using published or mixed-provenance inputs must list inputs and classify itself as independent, partially correlated/mixed-provenance, or tautological/formula reproduction.
- [A] D22: Replacement event-shape support question. -- Thrust/event-shape work is reopened only as a Phase 3 support question. No replacement thrust, moment, restricted, calibrated, or different event-shape measurement is approved by the scope-reopen addendum. Any support candidate must be predeclared before revised 10% residuals are inspected, must not tune branch/selection/binning/correction/covariance/systematic/fit choices to existing 10% data, must preserve the D19 failure numbers, and must keep `approved_for_phase4a = false` until a new fully specified Phase 1 addendum/review approves the measurement.

## Blocked Four-Channel Path

- [D] Independent local e+e-, mu+mu-, and tau+tau- counts remain blocked. -- Evidence: Phase 2 found no strict two-prong data events, absent e/mu seeds, constant `process=-1`, and no validated compact-PID mapping.
- [D] Independent local R_l, Gamma_l, local N_nu, and local R_l-based alpha_s remain blocked. -- These require the lepton-channel counts, efficiencies, backgrounds, and covariances above.
- [x] No fabricated leptonic measurements. -- Downstream agents must preserve the local absence evidence rather than inventing channels.

## Hadronic Path And Superseded Thrust Audit

- [x] Hadronic scan yields from archived data. -- Phase 3 corrected-scope JSONs provide selected yields by local energy/group, and Phase 4a reads them as provenance-labelled inputs.
- [A] Published luminosities and beam energies. -- Downstream phases must use cited ALEPH/LEP external inputs and must not derive luminosity from counts.
- [A] Hadronic efficiency and acceptance from MC/cited/control inputs. -- Downstream phases must compare local MC efficiency, cited ALEPH detector correction or independent scale factor, and off-peak/reweighted options where feasible; published cross-section back-substitution is diagnostic only.
- [D] Hadronic backgrounds. -- Phase 4a does not activate a background model; source-specific published/control uncertainties are still required before a lineshape fit.
- [D] ISR-convoluted Breit-Wigner hadronic lineshape. -- Phase 4a keeps the fit blocked until non-circular corrected cross-section inputs and covariance are complete.
- [D] Current-D19 thrust unfolding and thrust-based alpha_s. -- The current local D19 thrust support path is formally downscoped/unsupported by the reviewed Phase 3 regression. Phase 4a/4b thrust artifacts are retained as audit history and must not be used for any human-gate or full-data use.
- [A] Replacement event-shape support path. -- Active only as a Phase 3 support-evidence path under D22; it is not an approval of the current D19 implementation and does not authorize observed thrust, event-shape alpha-s, human gate, Phase 4a use, Phase 4b use, or Phase 4c.
- [x] Published-input-derived R_l/N_nu. -- Phase 4a labels published R_l rows as external references and keeps N_nu uncomputed/local-independent blocked.

## Corrected Phase 4 Branch Split

- [A] Hadronic lineshape continuation is active. -- The continuation product
  is `phase4_inference/4a_expected/outputs/hadronic_lineshape_input_table.json`,
  built from archived selected hadronic yields, published ALEPH Table 4
  luminosities/energies, and MC efficiency candidates with explicit
  provenance.
- [D] Final hadronic lineshape fit values remain blocked. -- `M_Z`,
  `Gamma_Z`, and `sigma0_had` are not quoted until non-circular background,
  full efficiency/acceptance, off-peak modelling, ISR fit, and covariance
  inputs are complete and reviewed.
- [D] D19 thrust remains blocked. -- The separate task
  `pixi run d19-thrust-downstream-gate` intentionally fails while D19 is
  `unsupported_downscope_required`; this is no longer part of the global
  active hadronic `pixi run all` chain.
- [A] Replacement thrust/event-shape branch is reopened as a support question
  only. -- A new Phase 3 artifact must decide whether a physics-defined,
  predeclared, non-tuned replacement support candidate exists. Even if that
  artifact passes review, no replacement event-shape outputs feed
  Phase 4a/4b/4c until a new fully specified Phase 1 addendum/review approves
  the measurement.
- [D] Phase 4c thrust remains blocked by D19. -- Phase 4c hadronic is
  separately not authorized until a hadronic Phase 4b gate exists; it is not
  blocked by D19 thrust status.

## Strict Independent Hadronic Lineshape v6 Blockers

- [A] These blockers remain binding for strict independent ALEPH reproduction.
  They are no longer hard blockers for the corrected Phase 4b
  three-energy-point reference-input hadronic validation contract recorded in
  `phase4_inference/input_recovery/outputs/reference_input_contract_20260525Trefinput.md`.
- [A] `exact_local_period_and_luminosity_denominator_mapping` -- Required
  before strict independent reproduction or final official-style results; no
  luminosity may be derived from selected counts. For the active reference-input
  path, do not use the row-level mapping; use three scan-point grouping and
  published ALEPH luminosities with `published_external_input` provenance.
- [A] `correction_background_applicability` -- Required for strict independent
  reproduction; Table 21 remains validation-only and cannot calibrate or tune
  the local inputs. For the active reference-input path, use published/reference
  correction and background inputs as `published_external_input`.
- [A] `full_generated_to_selected_efficiency` -- Required for strict
  independent reproduction; generated-before semantics and scan-wide
  applicability must be reviewed. For the active reference-input path, local MC
  may be used only for appropriate hadronic selection/thrust checks, with
  published/reference correction inputs used where normalization requires them.
- [A] `offpeak_acceptance_or_detector_mc` -- Required for strict independent
  reproduction; off-peak detector MC or a cited acceptance-versus-energy
  correction with uncertainty/covariance is still needed. For the active
  reference-input path, published ALEPH off-peak acceptance/correction inputs
  may be used with `published_external_input` provenance.
- [A] `full_fit_covariance` -- Required for strict independent reproduction;
  covariance must include all active statistical, luminosity, beam-energy,
  efficiency, background, correction, acceptance, and model terms. For the
  active reference-input path, use published ALEPH/LEP covariance or reference
  uncertainty/correlation inputs and state all approximations.
- [A] `isr_convoluted_fit_implementation` -- Required for strict independent
  reproduction as an exact ZFITTER/TOPAZ0-style implementation. For the active
  reference-input path, implement a cited ISR-convoluted Breit-Wigner validation
  fit and label model ingredients `theory_input`.
- [D] v6 row-level candidate fit -- Retired for the active Phase 4b path. Its
  row-level period/luminosity mapping is not validated and gives large Table 21
  pulls; do not keep trying to make it pass.
- [A] Reference-input Phase 4b authorization -- The three-energy-point
  reference-input hadronic validation path is authorized for 10% Phase 4b
  execution, analysis-note update, PDF preparation, review, and human-gate
  package preparation. It is not an independent ALEPH official reproduction and
  does not by itself authorize Phase 4c, full unblinding, or final results.

## Extraction Convention Commitments

- [x] MC pseudo-data for Phase 4a -- Phase 4a thrust expected correction uses MC-only derivation and validation splits; no real-data result is computed.
- [x] Fixed random seed -- Phase 4a records `RANDOM_SEED = 4202304` for bootstrap and validation reproducibility.
- [A] Per-subperiod granularity -- Required where local-to-published period/energy mapping supports it.
- [A] Counting vs likelihood extraction -- Hadronic lineshape uses likelihood/chi2 fit; local R_l counting remains conditional on recovered lepton inputs.
- [A] Uncertainty propagation -- Phase 4a propagates thrust correction covariance; hadronic lineshape and alpha_s transformations remain blocked.
- [A] Efficiency binning and MC efficiency model -- Required for hadronic efficiency and any future four-channel branch.
- [x] Calibration independence -- Phase 4a uses no back-substitution and no count-derived luminosity.
- [D] Non-signal contamination and background composition -- Still blocked for the hadronic lineshape branch pending measured/cited uncertainties.
- [D] Hadronization model and physics parameters -- Still blocked for thrust alpha_s and any final event-shape extraction.
- [A] Independent closure, parameter sensitivity, operating point stability, per-subperiod consistency, and 10% diagnostic sensitivity -- Phase 4a implements independent split closure for thrust; per-subperiod and 10% diagnostics remain Phase 4b prerequisites after a valid expected model is approved.

## Unfolding Convention Commitments

- [A] Precise particle-level definition for replacement event-shape measurement. -- Fixed in Phase 1 [D19] only for the unsupported current implementation. A replacement thrust, moment, restricted, calibrated, or different event-shape measurement must be formally defined in a new fully specified Phase 1 addendum/review before Phase 3 may promote it beyond support diagnostics.
- [A] Correction procedure with closure and stress-test validation. -- Required for a future replacement measurement after new Phase 1 approval and before observed event-shape or alpha-s use. Phase 4a current-D19 bin-by-bin correction, split closure, and 5%, 10%, 20%, 50% stress tests remain audit history only.
- [A] Statistical, systematic, and total covariance matrix with positive-semi-definite validation. -- Required for a future replacement measurement after new Phase 1 approval and before observed event-shape or alpha-s use. Existing Phase 4a covariance products remain audit history only for the unsupported current D19 thrust path.
- [A] Alternative correction method cross-check or reviewed infeasibility evidence. -- Required for a future replacement measurement after new Phase 1 approval. Existing Phase 4a method cross-checks remain audit history only for the unsupported current D19 thrust path.
- [x] Literature extraction from at least two event-shape references before choosing the final thrust correction and alpha_s fit method. -- Phase 1 strategy now extracts ALEPH 2004, OPAL 2005, and OPAL 2011 at strategy depth.
- [A] Prior/model dependence, covariance validation, full-covariance chi2, and data/MC input validation. -- Phase 4a resolves covariance validation and full-covariance closure chi2 for MC-only thrust; independent generator/model dependence and data/MC validation remain required before observed results.

## Phase 4a Scope-Reopen Status Extension, 2026-05-24

This non-destructive status note records the revised Phase 4a expected-results
extension after the reviewed Phase 3 scope-reopen handoff. It does not change
the status code of any D1-D22 commitment above and does not mark any active
blocker resolved.

- [A] D8 remains active but blocked for final fit values. -- The Phase 4a
  scope-reopen status package keeps all six hadronic lineshape blockers
  non-passing: period/luminosity denominator mapping, correction/background
  applicability, generated-to-selected efficiency, off-peak acceptance or
  detector MC, full fit covariance, and ISR-convoluted fit implementation.
- [x] D16 provenance labels are enforced for new scope-reopen outputs. -- The
  new Phase 4a status JSON accepts only `measured_from_archived_data`,
  `measured_from_MC`, `published_external_input`, and `theory_input`.
- [x] D21 anti-tautology remains active. -- The new Phase 4a status package
  records `luminosity_derived_from_counts=false` and Table 21 as
  validation-only, not calibration, mapping, correction, efficiency, or fit
  input.
- [D] D19 remains `unsupported_downscope_required`. -- The current D19 path is
  not revived by the Phase 4a scope-reopen extension.
- [A] D22 remains support-only. -- `approved_for_phase4a=false` remains
  binding for replacement event-shape support; no replacement event-shape
  measurement, Phase 4b human gate, Phase 4c, alpha-s, or final result is
  authorized.

## Notes For Downstream Re-Execution

This file is a Phase 1 strategy tracker only. It does not claim Phase 3/4
implementation of the corrected scope. Phase 3 and Phase 4a must be
re-executed or extended non-destructively before any 4b validation can resume.
The controlling scope-reopen addendum is
`phase1_strategy/outputs/STRATEGY_SCOPE_REOPEN_20260524T.md`.
