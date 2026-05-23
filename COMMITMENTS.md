# Commitments Tracking

Created at Phase 4a because the root `COMMITMENTS.md` file was absent at
Phase 4a start. Revised on 2026-05-23 for the corrected hadronic/thrust
continuation scope in `prompt.md` and `phase1_strategy/REGRESSION_TICKET.md`.

Status codes: `[x]` means enforced as a guard or already satisfied in the
current strategy; `[A]` means active/planned for the corrected scope but not
implemented by this Phase 1 fixer pass; `[D]` means formally downscoped or
blocked with documented evidence. These entries must be revisited by the
downstream re-execution agents.

## Strategy Decisions

- [x] D1: Do not derive luminosity from the same event counts and theory cross sections. -- Guard remains binding for hadronic lineshape and any future four-channel extraction.
- [A] D2: Extract independently measured N_nu through the invisible-width method only when valid sigma0_had and R_l inputs exist; published-input-derived N_nu is allowed as a labelled derived/reference quantity. -- Corrected scope separates local independent measurement from published-input derivation.
- [A] D3: Maintain the R_l-based N4LO alpha_s path only for valid R_l inputs, and add the active thrust-based alpha_s path as a distinct event-shape measurement. -- R_l path remains blocked locally; thrust path now requires downstream implementation.
- [x] D4: Use ALEPH 1999 and LEP EWWG 2006 as binding lineshape validation targets and method-parity references. -- Event-shape references have been added to the strategy as additional method-parity sources.
- [x] D5: Do not proceed as if four physics channels are selectable from local aftercut files alone. -- Guard remains binding; active Phase 3 scope changes to hadronic selected yields and thrust response preparation.
- [x] D6: Treat MVA-based four-channel classification as infeasible unless external labels or samples are recovered. -- Guard remains binding for the blocked branch.
- [D] D7: Treat local R_l as the nominal counting-ratio extraction only if missing channel inputs are recovered. -- Blocked for local event counts by Phase 2/3 evidence; published R_l may enter only as a cited external input.
- [A] D8: Attempt hadronic lineshape fitting only after scan points, independent published luminosities/beam energies, hadronic background inputs, hadronic efficiency/acceptance corrections, and covariance assumptions are recovered and reviewed. -- Phase 4a transcribed source inputs, but exact local mapping/covariance and corrections remain downstream work.
- [x] D9: Do not use direct missing-energy counting as the nominal N_nu path. -- Guard remains binding.
- [A] D10: Formally revised. R_l-based alpha_s from local event counts remains blocked, but thrust-based alpha_s using hadronic data and MC is explicitly in scope as a distinct measurement. -- The previous stale blocked-scope status is replaced.
- [x] D11: Size systematic variations from measured or cited uncertainties, not arbitrary inflations. -- Guard remains binding for hadronic lineshape and thrust.
- [D] D12: Use the electron channel in nominal R_l only if Bhabha and s/t-interference correction and covariance are implemented. -- Blocked with the independent local lepton-channel branch.
- [A] D13: Use archived ALEPH MC as detector-level correction source for hadronic efficiency and thrust response; use independent generators or published corrections for model/hadronization comparisons unless detector-simulated alternatives are found. -- Downstream implementation required.
- [A] D14: Require a reviewed machine-readable luminosity/beam-energy/covariance package before quoting absolute cross sections or lineshape parameters. -- Published ALEPH PDF inputs are partially transcribed, but activation is not complete.
- [A] D15: Formally revised. Preserve the blocked independent four-channel objective if inputs are recovered, but define the active success scope as hadronic lineshape, thrust unfolding, thrust alpha_s, and published-input-derived N_nu/R_l quantities. -- The previous stale blocked-scope status is replaced.
- [A] D16: Every planned input must carry provenance: measured from archived data, measured from MC, published external input, or theory input. -- Added by corrected strategy; downstream artifacts must implement this table.
- [A] D17: Activate unfolding conventions for thrust and require particle-level definition, response, closure/stress tests, covariance, and reference-method parity before thrust alpha_s is quoted. -- Phase 1 now fixes the particle-level thrust definition and method-parity references; downstream implementation remains active.
- [A] D18: Published-input-derived R_l and N_nu are permitted only as labelled derived/reference quantities. -- Added by corrected strategy; must not be presented as independent local archived-data measurements.
- [x] D19: Binding particle-level thrust definition. -- Phase 1 now fixes normalized tau = 1 - T, stable particles with c tau > 10 mm as cited from the Rivet analyses reference (https://gitlab.com/hepcedar/rivet/-/raw/release-4-1-x/analyses/pluginMC/MC_LEADJETUE.info), neutrinos and photons included, full particle-level phase space, ISR selection matching, FSR inclusion, peak-only nominal alpha_s scope, and reconstructed `Thrust` branch mapping.
- [A] D20: Thrust correction method parity. -- Primary method is OPAL-style bin-by-bin correction if validation passes; iterative/matrix unfolding or moment-level correction is the required alternative cross-check.
- [x] D21: Published-input anti-tautology rule. -- Every R_l/N_nu/width/alpha_s comparison using published or mixed-provenance inputs must list inputs and classify itself as independent, partially correlated/mixed-provenance, or tautological/formula reproduction.

## Blocked Four-Channel Path

- [D] Independent local e+e-, mu+mu-, and tau+tau- counts remain blocked. -- Evidence: Phase 2 found no strict two-prong data events, absent e/mu seeds, constant `process=-1`, and no validated compact-PID mapping.
- [D] Independent local R_l, Gamma_l, local N_nu, and local R_l-based alpha_s remain blocked. -- These require the lepton-channel counts, efficiencies, backgrounds, and covariances above.
- [x] No fabricated leptonic measurements. -- Downstream agents must preserve the local absence evidence rather than inventing channels.

## Active Hadronic/Thrust Path

- [A] Hadronic scan yields from archived data. -- Downstream Phase 3 must build selected yields by reviewed energy/period mapping and compare published-point grouping against local Energy-cluster grouping.
- [A] Published luminosities and beam energies. -- Downstream phases must use cited ALEPH/LEP external inputs and must not derive luminosity from counts.
- [A] Hadronic efficiency and acceptance from MC/cited/control inputs. -- Downstream phases must compare local MC efficiency, cited ALEPH detector correction or independent scale factor, and off-peak/reweighted options where feasible; published cross-section back-substitution is diagnostic only.
- [A] Hadronic backgrounds. -- Background fractions must come from cited ALEPH/documented sources, MC/control measurements, or sideband fits with uncertainties; active priority is preselection/acceptance, two-photon/non-collision, tau/lepton leakage, and ISR/radiative-return acceptance.
- [A] ISR-convoluted Breit-Wigner hadronic lineshape. -- Nominal path is corrected cross-section points followed by pseudo-observable fit; direct corrected-count fit with luminosity/efficiency/background nuisance terms is the cross-check when correlations are non-trivial.
- [A] Thrust unfolding and thrust-based alpha_s. -- Particle-level definition and reference-method extraction are fixed in Phase 1; downstream phases must implement response, covariance, theory inputs, nonperturbative corrections, and method-parity checks before quoting alpha_s.
- [A] Published-input-derived R_l/N_nu. -- Allowed only with provenance labels, propagated published/theory uncertainties, and [D21] independence classification.

## Extraction Convention Commitments

- [A] MC pseudo-data for Phase 4a -- Required for active expected models; real data must not be used for Phase 4a expected results.
- [A] Fixed random seed -- Required for pseudo-data, MC splits, unfolding validation, and 10% data selection.
- [A] Per-subperiod granularity -- Required where local-to-published period/energy mapping supports it.
- [A] Counting vs likelihood extraction -- Hadronic lineshape uses likelihood/chi2 fit; local R_l counting remains conditional on recovered lepton inputs.
- [A] Uncertainty propagation -- Required for hadronic lineshape, published-input-derived quantities, and alpha_s transformations.
- [A] Efficiency binning and MC efficiency model -- Required for hadronic efficiency and any future four-channel branch.
- [A] Calibration independence -- No correction may assume the final target value.
- [A] Non-signal contamination and background composition -- Required with measured/cited uncertainties.
- [A] Hadronization model and physics parameters -- Required where they affect hadronic efficiency or thrust alpha_s.
- [A] Independent closure, parameter sensitivity, operating point stability, per-subperiod consistency, and 10% diagnostic sensitivity -- Required downstream; no closure or stability result is claimed in this Phase 1 fixer pass.

## Unfolding Convention Commitments

- [x] Precise particle-level thrust definition. -- Fixed in Phase 1 [D19]; downstream changes require formal strategy revision.
- [A] Correction procedure with closure and stress-test validation. -- Primary bin-by-bin and alternative iterative/matrix or moment-level cross-check required by [D20].
- [A] Statistical, systematic, and total covariance matrix with positive-semi-definite validation.
- [A] Alternative correction method cross-check or reviewed infeasibility evidence.
- [x] Literature extraction from at least two event-shape references before choosing the final thrust correction and alpha_s fit method. -- Phase 1 strategy now extracts ALEPH 2004, OPAL 2005, and OPAL 2011 at strategy depth.
- [A] Prior/model dependence, covariance validation, full-covariance chi2, and data/MC input validation.

## Notes For Downstream Re-Execution

This file is a Phase 1 strategy tracker only. It does not claim Phase 3/4
implementation of the corrected scope. Phase 3 and Phase 4a must be
re-executed or extended non-destructively before any 4b validation can resume.
