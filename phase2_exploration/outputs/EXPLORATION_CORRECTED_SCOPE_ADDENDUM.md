# Phase 2 Corrected-Scope Addendum

Date: 2026-05-23

## Summary

This addendum updates the Phase 2 handoff after the corrected Phase 1 hadronic/thrust regression PASS. The original Phase 2 data archaeology remains valid: the local ALEPH `aftercut` ntuples are hadronic-preselected, contain no recoverable independent e+e-, mu+mu-, or tau+tau- event-count samples, and cannot support a local independent four-channel `R_l`, `Gamma_l`, `N_nu`, or `R_l`-based `alpha_s(M_Z)` measurement. The corrected scope supersedes only the broader interpretation that this blocks the whole analysis. Phase 3 may now proceed on the active hadronic lineshape and thrust branches, with explicit input provenance and without fabricating leptonic channels.

No Phase 2 figures were modified and no new Phase 2 script or pixi task was added. Existing Phase 2 machine-readable outputs are sufficient for this targeted addendum. A narrow pixi-backed metadata read of `schema_summary.json` was used only to spell out the thrust-like branch map for Phase 3.

## Reused Phase 2 Evidence

The corrected scope reuses the following Phase 2 evidence without rerunning exploration:

| Evidence | Existing source | Corrected-scope use |
|---|---|---|
| Local sample inventory | `sample_inventory.json`, `schema_summary.json`, `EXPLORATION.md` | Defines available archived data and MC files, trees, branch schemas, and truth-tree coverage. |
| Archived data entries | `event_summary.json`, `yields.json` | Data contain 3,050,610 reconstructed `t` entries across 1992, 1993, 1994, and 1995. |
| Hadronic selected yield proxy | `event_summary.json`, `yields.json` | Phase 2 `hadronic_seed` count is 2,889,543 in data and 731,006 in MC. This is archived-data/MC evidence for hadronic selected-yield preparation, not a corrected cross section. |
| Energy metadata | `event_summary.json`, `EXPLORATION.md` | Data include Z-scan metadata with local `Energy` spanning about 89.378 to 93.044 GeV; local MC is fixed at 91.199997 GeV. |
| Lepton-channel absence | `event_summary.json`, `yields.json`, `EXPLORATION.md` | No data events have `nChargedHadrons <= 2`; electron and muon PID seeds are zero; `process` is constant at `-1`; compact `pid` is not validated as ALEPH lepton ID. |
| Event-shape availability | `schema_summary.json`, `variable_survey.json`, `EXPLORATION.md` | Reconstructed `Thrust` exists in data and MC; MC truth trees exist for response studies; Phase 2 observed thrust data/MC shape disagreement that must be handled by correction and validation. |
| Truth-tree limitation | `event_summary.json`, `schema_summary.json` | MC has `tgen` and `tgenBefore`, but no non-trivial process/channel labels; truth information supports hadronic response studies, not four-channel classification. |
| Local MC limitation | `event_summary.json`, `sample_inventory.json` | Detector-level MC is 1994-only and single-energy, so it cannot by itself provide off-peak detector response across the scan. |

## Superseded Phase 2 Conclusions

The following Phase 2 conclusions are superseded in scope, not in evidence:

| Original Phase 2 framing | Corrected interpretation |
|---|---|
| The archive can support hadronic-Z diagnostics but not the requested measurement without additional inputs. | The archive supports an active hadronic-data branch: hadronic selected yields, hadronic lineshape preparation using published luminosities and corrections, and thrust unfolding/alpha_s using hadronic data and MC. |
| Absolute lineshape measurements remain blocked because Phase 2 did not recover a machine-readable published luminosity table. | Phase 2 still did not recover or validate the luminosity table, but corrected Phase 1 allows Phase 3/4 to use reviewed published luminosity and beam-energy inputs as external inputs. Phase 2 must not be read as a permanent global block. |
| If proceeding as hadronic-only diagnostic, Phase 3 must define a revised objective. | Phase 1 has now revised the objective: hadronic lineshape, thrust unfolding, thrust-based `alpha_s`, and published-input-derived `R_l`/`N_nu` quantities are active continuation goals. |

The following Phase 2 conclusions are not superseded:

| Preserved conclusion | Status |
|---|---|
| Independent local e+e-, mu+mu-, and tau+tau- event-count measurements are blocked for the provided `aftercut` files. | Binding. Do not fabricate leptonic channels. |
| Local independent `R_l`, local `Gamma_l`, local `N_nu`, and local `R_l`-based `alpha_s(M_Z)` are blocked unless new validated lepton inputs are supplied. | Binding. Published-input-derived quantities must be labelled as such. |
| Single-energy local detector MC is a limitation for scan-dependent detector corrections. | Binding. Off-peak lineshape corrections require published/cited corrections, off-peak MC, or a validated acceptance-versus-energy treatment. |

## Input-Provenance Handoff

Phase 3 and later artifacts must classify every input as archived data, MC, published external input, or theory input under Phase 1 decision [D16].

| Input | Provenance class | Phase 2 evidence or status | Phase 3 handoff |
|---|---|---|---|
| Hadronic selected yields | Archived data | Phase 2 reports 2,889,543 data `hadronic_seed` events and 3,050,610 total data `t` entries. | Build selected yields by reviewed energy/period grouping. Treat as counts before luminosity, efficiency, background, and covariance corrections. |
| Data energy metadata | Archived data | Local data `Energy` metadata span about 89.378 to 93.044 GeV, with years 1992-1995 present. | Use to construct local scan-point or period grouping, then match to published beam-energy/luminosity tables. |
| Reconstructed thrust | Archived data and MC | `t/Thrust` exists in data and MC; Phase 2 survey used it and found data/MC chi2/ndf = 7.795. | Use `1 - Thrust` as detector-level candidate only after Phase 3 recomputes thrust from reconstructed four-vectors on a documented slice. |
| MC hadronic selected yield and response sample | MC | Phase 2 reports 731,006 MC `hadronic_seed` events and 771,597 reconstructed MC `t` entries. | Use for near-peak hadronic efficiency, response, closure, and stress tests. Do not extrapolate off peak without a validated correction or uncertainty. |
| MC energy coverage | MC | Local MC `Energy` is 91.199997 GeV only and year metadata are 1994 only. | Nominal thrust `alpha_s` should be peak/near-peak unless Phase 3 validates scan-dependent response. Hadronic lineshape needs external or cited handling of off-peak acceptance. |
| Truth thrust and response branches | MC | `tgen` and `tgenBefore` are present in all 40 MC files; `tgen` has 771,597 entries and `tgenBefore` has 973,769 entries. Both include thrust-like event-shape branches. | Build candidate detector-to-particle response using `t/Thrust` to `tgen/Thrust` or `tgenBefore/Thrust`; choose the truth tree only after validating which matches the D19 particle-level and ISR/FSR convention. |
| Local lepton-channel samples | Archived data and MC | Absent for independent four-channel measurement: data strict two-charged count is 0, e/mu seeds are 0, `process=-1`, and compact `pid` lacks validation. | Preserve as blocker evidence. Do not quote local independent lepton counts, `R_l`, `Gamma_l`, `N_nu`, or `R_l`-based `alpha_s`. |
| Published luminosities | Published external input | Phase 2 did not recover a machine-readable luminosity table. Revised Phase 1 and later source-recovery work identify this as required external input, not something to derive from counts. | Use only reviewed published ALEPH luminosities with uncertainties and period matching. Never back-calculate luminosity from local hadronic counts and target cross sections. |
| Published beam energies and covariance | Published external input | Phase 2 found local energy metadata but did not validate published beam-energy assignments or covariance. | Match local energy/period grouping to reviewed published beam-energy inputs before quoting lineshape parameters. |
| Hadronic backgrounds | Published external input and/or MC/control input | Phase 2 did not estimate final backgrounds; local files are aftercut hadronic ntuples. | Use documented/published ALEPH fractions, MC/control estimates, or sideband fits with measured uncertainties. No arbitrary background inflation. |
| Hadronic selection efficiency | MC and/or published external input | Local MC can support near-peak efficiency studies; Phase 2 found single-energy limitation. | Derive MC efficiency where valid, validate against data/published controls, and assign measured/cited energy-dependence uncertainty for scan use. |
| ISR-convoluted Breit-Wigner lineshape model | Theory input | Not a Phase 2 implementation item. | Phase 4 input only after Phase 3 supplies non-circular counts, luminosity/energy matching, efficiency, background, and covariance inputs. |
| Event-shape references and thrust theory | Published external input and theory input | Corrected Phase 1 fixed event-shape method-parity references and D19 particle-level thrust definition. Phase 2 only establishes branch availability and detector-level survey evidence. | Phase 3 may prepare unfolding/correction inputs; Phase 4 must use cited perturbative, hadronization, fit-range, and covariance inputs before quoting thrust-based `alpha_s`. |
| Published-input-derived `R_l` and `N_nu` | Published external input plus theory input | Not independently measurable from local Phase 2 files. | May be carried only as labelled derived/reference quantities with [D21] independence classification; not as local archived-data measurements. |

## D19 Thrust Branch Mapping

Corrected Phase 1 decision [D19] defines the active event-shape observable as `tau = 1 - T`, with a normalized `(1/N_had) dN_had/dtau` result and a particle-level definition that includes stable particles, photons, and neutrinos according to the cited strategy convention. Phase 2 supports the following branch-level handoff:

| Level | Candidate branches | Phase 2 status | Required Phase 3 validation |
|---|---|---|---|
| Reconstructed detector level | `t/Thrust`, plus variants including `ThrustCorr`, `ThrustCorrInverse`, `ThrustWithMissP`, `Thrust_charged`, and `Thrust_neutral` | `t/Thrust` exists in data and MC and was used in the Phase 2 survey. It is the nominal detector-level candidate from Phase 1. | Recompute thrust from reconstructed `px`, `py`, `pz`, and particle arrays on a documented slice and compare event-by-event to `t/Thrust`. Validate selection mask and finite-value handling. |
| Particle/truth level after generator selection | `tgen/Thrust`, `tgen/ThrustWithReco`, `tgen/ThrustWithRecoAndMissP`, `tgen/ThrustWithGenIneff`, `tgen/ThrustWithRecoCorr`, and related axis-coordinate branches | `tgen` has the same entry count as reconstructed MC, 771,597, and contains extra response-like thrust variants. | Determine which branch corresponds to the D19 particle-level definition. Do not assume the branch name alone establishes ISR, FSR, neutrino, or reconstruction-inefficiency semantics. |
| Particle/truth level before generator selection | `tgenBefore/Thrust`, plus `ThrustCorr`, `ThrustCorrInverse`, `ThrustWithMissP`, `Thrust_charged`, and `Thrust_neutral` | `tgenBefore` has 973,769 entries, larger than reconstructed `t` and `tgen`, and may represent a before-selection or before-efficiency population. | Compare `tgen` and `tgenBefore` populations, selection flags, and matching assumptions. Use one as nominal only after documenting how it maps to response efficiency and the D19 ISR/FSR convention; keep the other as a systematic or cross-check candidate. |

The Phase 2 addendum does not validate the branch semantics. It only records that the needed branch families exist and that Phase 3 must perform the event-by-event recomputation and truth-tree choice before using them for an unfolding or bin-by-bin correction.

## Phase 3 May Now Do

Under the corrected scope, Phase 3 may:

- Build archived-data hadronic selected yields by local energy or reviewed period grouping.
- Match local energy metadata to reviewed published luminosity and beam-energy inputs without deriving luminosity from the counts.
- Build hadronic MC efficiency and detector-response inputs at the available 91.199997 GeV MC point, while explicitly carrying the single-energy limitation.
- Prepare thrust detector-level and truth-level distributions, response matrices or bin-by-bin correction factors, closure tests, stress tests, covariance construction, and alternative correction cross-checks.
- Preserve the Phase 2 lepton-channel blocker evidence as a blocked branch and continue external recovery only if new validated inputs appear.
- Prepare provenance-labelled published-input-derived `R_l` and `N_nu` reference quantities for later phases, without describing them as local independent measurements.

Phase 3 may not:

- Claim e+e-, mu+mu-, or tau+tau- local selected yields from the current `aftercut` files.
- Train or validate four-channel classifiers using the constant `process=-1` branch or unvalidated compact `pid` values.
- Quote corrected hadronic cross sections or lineshape parameters before luminosity, beam-energy, efficiency, background, and covariance inputs are reviewed.
- Quote thrust-based `alpha_s(M_Z)` before the thrust branch validation, correction/unfolding validation, published/theory inputs, and systematics are implemented in later phases.

## Open Issues

- Published luminosity, beam-energy, and covariance inputs still require reviewed activation before absolute hadronic cross sections or lineshape parameters can be measurements.
- The local detector-level MC is single-energy. Off-peak acceptance and detector-response handling remain downstream limitations to solve or quantify.
- `tgen` versus `tgenBefore` semantics are not settled by Phase 2. Phase 3 must validate the response definition and document the nominal choice.
- The Phase 2 thrust data/MC discrepancy remains a correction and validation warning, not a reason to drop thrust. It must be handled through response correction, closure/stress tests, and measured or cited systematics.
- The independent local four-channel branch remains blocked unless new inclusive/leptonic samples, validated labels, published per-channel counts, or authoritative PID mappings are supplied.

## Code Reference

No new code was added for this addendum. Existing Phase 2 tasks remain the relevant reproducibility entry points:

- `pixi run p2-inventory`
- `pixi run p2-explore`
- `pixi run p2-plots`
- `pixi run p2-artifact`
- `pixi run p2-self-review`
- `pixi run p2`

The only additional check for this addendum was an interactive metadata read through `pixi run py -c ...` against `phase2_exploration/outputs/schema_summary.json` to list thrust-like branches in `t`, `tgen`, and `tgenBefore`. It produced no persistent analysis output.
