# Phase 4a Expected Inference: Blocked-Method Feasibility Artifact

## Summary

Phase 4a does not produce expected values for $M_Z$, $\Gamma_Z$, $\sigma^0_{had}$, $R_l$, $N_\nu$, or $\alpha_s(M_Z)$. The full requested ALEPH Z-lineshape and $R_l$-based $\alpha_s(M_Z)$ extraction remains blocked by missing inputs already established in Phase 2 and Phase 3. This artifact preserves the requested measurement goal, records which Phase 4a requirements are implementable, and formally carries the blocked status forward for the note writer and review panel.

No real-data result is computed in this Phase 4a artifact. No luminosity is derived from local event counts, no event-shape $\alpha_s$ substitute is introduced, and no correction factors, response matrices, closure tests, or likelihoods are fabricated from unavailable channel labels, lepton samples, luminosity tables, or off-peak detector simulation.

## Inputs And Provenance

This artifact is generated from prior phase artifacts and machine-readable recovery outputs:

- `phase1_strategy/outputs/STRATEGY.md`, including decisions [D1]-[D15], the Phase 4 formula contract, reference-analysis targets, and the extraction-convention enumeration.
- `phase2_exploration/outputs/EXPLORATION.md`, which establishes the lepton-channel recoverability failure in the local `aftercut` ntuples.
- `phase3_selection/outputs/SELECTION.md`, `strategy_blockers.json`, and `recovery_status.json`, which record the targeted recovery checks and current blocker state.
- `phase4_inference/4a_expected/outputs/aleph_ep_99_104_inputs.json`, a Phase 4a machine-readable transcription of ALEPH CERN-EP-99-104 Tables 2, 4, 5-7, and local-year Table 21 rows.
- `phase4_inference/4a_expected/outputs/aleph_ep_99_104_mapping.json`, which maps the transcribed Table 4 scan points to local `Energy` metadata by year and nearest centre-of-mass energy.
- `retrieval_log.md`, which records that RAG tools were unavailable, the Phase 3 public-source search did not recover machine-readable ALEPH luminosity/beam-energy inputs, and the Phase 4a fixer subsequently transcribed the relevant ALEPH PDF tables.
- `conventions/extraction.md`, because the requested analysis is an extraction/counting measurement.

Public references are used only through sources already recorded in `STRATEGY.md` and `retrieval_log.md`: ALEPH final Zedometry, the LEP/SLD Electroweak Working Group final Z-resonance combination, OPAL and L3 method-context references, PDG QCD context, and the Baikov-Chetyrkin-Kuehn/Rittinger QCD papers. This artifact intentionally does not introduce new numeric constants beyond values traceable to prior machine-readable artifacts.

## Current Phase 4a Status

| Check | Value | Evidence |
| --- | --- | --- |
| Data energy range | 89.37799835205078 to 93.04399871826172 GeV | Phase 3 recovery_status.json |
| Data unique reconstructed-energy values | 301 | Phase 3 recovery_status.json |
| MC energy range | 91.19999694824219 to 91.19999694824219 GeV | Phase 3 recovery_status.json |
| MC unique reconstructed-energy values | 1 | Phase 3 recovery_status.json |
| Local auxiliary candidates for luminosity/PID mapping | 0 | Phase 3 recovery_status.json |
| Can quote absolute lineshape observables | False | Phase 3 strategy_blockers.json |
| Can quote R_l, N_nu, or alpha_s(M_Z) | False | Phase 3 strategy_blockers.json |
| ALEPH PDF luminosity/beam-energy source recovery | published_pdf_inputs_transcribed_mapping_partial | aleph_ep_99_104_inputs.json |
| ALEPH Table 4 nearest-assigned entries | 3050610 / 3050610 | aleph_ep_99_104_mapping.json |

Recovery checks from Phase 3:

| Recovery check | Status |
| --- | --- |
| local_tree_and_branch_label_recovery | blocked |
| inclusive_or_leptonic_sample_availability | blocked |
| pid_or_lepton_id_mapping | blocked |
| independent_luminosity_and_beam_energy_table | partially_recovered_but_blocked |
| off_peak_detector_level_mc | blocked |

These diagnostics are not expected physics results. They are feasibility diagnostics showing why the nominal expected-results model cannot be constructed honestly.

## ALEPH Luminosity And Beam-Energy Source Recovery

The Phase 4a fixer recovered the relevant published ALEPH luminosity and beam-energy material from CERN-EP-99-104. The recovery changes the luminosity/beam-energy row from "not recovered" to "published PDF inputs transcribed; mapping/covariance incomplete." It does not make the full measurement viable by itself, and no luminosity is derived from local event counts.

| Source table | Content | Phase 4a status | Source location |
| --- | --- | --- | --- |
| Table 2 | Energy covariance content for 1993-1995 scan points | transcribed with printed square convention preserved | PDF page 17 |
| Table 4 | Luminosity-weighted centre-of-mass energies and integrated luminosities | transcribed for 1990-1995 | PDF page 19 |
| Tables 5-7 | Luminosity systematic uncertainties and correlations | transcribed | PDF pages 25-27 |
| Table 21 | Hadronic and leptonic cross sections for local 1992-1995 years | transcribed for source context; not used in a fit | PDF page 75 |
| Ref. 41 pointer | Complementary full cross-section/covariance material | pursued but not recovered: redirects or HTTP 403 | reference list page 95 |

The local mapping test uses only the local `Energy` metadata to check whether the transcribed Table 4 scan points align with the local files. It nearest-assigns each local energy value to a same-year Table 4 scan point and records residuals. It does not fit a lineshape, compare event counts to cross sections, or infer luminosity.

| Local file | Year | Local Energy range [GeV] | Nearest-assigned entries | Residual p95 [GeV] | Max residual [GeV] |
| --- | --- | --- | --- | --- | --- |
| LEP1Data1992_recons_aftercut-MERGED.root | 1992 | 91.269997 to 91.276001 | 551474 / 551474 | 0.000 | 0.000 |
| LEP1Data1993_recons_aftercut-MERGED.root | 1993 | 89.377998 to 93.043999 | 538601 / 538601 | 0.027 | 0.054 |
| LEP1Data1994P1_recons_aftercut-MERGED.root | 1994 | 91.143997 to 91.233002 | 433947 / 433947 | 0.053 | 0.053 |
| LEP1Data1994P2_recons_aftercut-MERGED.root | 1994 | 91.169998 to 91.217003 | 447844 / 447844 | 0.021 | 0.027 |
| LEP1Data1994P3_recons_aftercut-MERGED.root | 1994 | 91.143997 to 91.428001 | 483649 / 483649 | 0.053 | 0.209 |
| LEP1Data1995_recons_aftercut-MERGED.root | 1995 | 89.417999 to 92.985001 | 595095 / 595095 | 0.017 | 0.490 |

The mapping supports a partial source-recovery status: the published energies and luminosities align with the local year/energy metadata for almost all local entries, but the local files are merged and do not carry the exact paper period labels. The 1994 `peak-no-sical` and 1995 `peak-pre-scan` rows are explicitly labelled as indicative luminosities in the paper, and the paper's Ref. 41 complementary covariance material was pursued but not recovered. Therefore D8 and D14 remain blocked for result quotation until the period mapping and covariance package are completed and reviewed.

## Blocker Matrix

| Required input | Status | Needed for | Evidence | Exact input required to unblock |
| --- | --- | --- | --- | --- |
| inclusive or leptonic event samples, or published per-channel counts | missing | R_l, N_nu, alpha_s(M_Z) | Phase 2 reports no strict two-charged data events and only diagnostic low-multiplicity seeds; Phase 3 reports no local leptonic sample filenames and no published per-channel counts recovered. | Inclusive or channel-specific event records, or citable per-energy/per-period counts for hadronic, e+e-, mu+mu-, and tau+tau- channels, with selection definitions, backgrounds, efficiencies, and covariance. |
| validated q qbar/e/mu/tau labels or authoritative PID/lepton-ID mapping | missing | four-channel selection and migration corrections | Phase 2 and Phase 3 report process=-1 in reconstructed and generator trees and no authoritative compact-pid mapping. | Authoritative ALEPH archive documentation mapping compact pid values and/or event labels to q qbar, e+e-, mu+mu-, tau+tau-, plus validation of channel purity or contamination. |
| independent luminosity and beam-energy table with uncertainties/correlations | published_pdf_inputs_transcribed_mapping_partial | absolute cross sections and lineshape parameters | Phase 4a fixer transcribed ALEPH CERN-EP-99-104 Tables 2, 4, 5-7, and local-year Table 21 rows into aleph_ep_99_104_inputs.json and mapped Table 4 to local Energy metadata in aleph_ep_99_104_mapping.json. The source is therefore partially recovered, but the mapping/covariance package is incomplete. | A reviewed conversion of the transcribed ALEPH luminosity/energy/correlation material into the exact local period bins, including full covariance material from the paper's complementary Ref. 41 source or an equivalent published source. |
| off-peak detector-level MC or validated acceptance-versus-energy correction | missing | scan-dependent efficiency and acceptance across data energies | Recovery JSON records data energy coverage across the scan while local detector-level MC has one reconstructed energy value. | Detector-level MC at the scan energies, or a measured/cited acceptance-versus-energy correction with uncertainty and closure evidence. |
| Exact R_l to alpha_s(M_Z) theory contract | blocked_after_R_l | alpha_s(M_Z) | STRATEGY.md lists exact N4LO coefficients, EW normalization, mass, singlet, EW-QCD, and inversion checks as Phase 4 retrieval inputs. | Cited formula and coefficients, electroweak normalization, mass/singlet/mixed corrections, uncertainties, and independent numerical validation. |

## Strategy Decision Traceability

| Decision | Commitment | Status | Phase 4a disposition | Evidence |
| --- | --- | --- | --- | --- |
| D1 | Do not derive luminosity from the same event counts and theory cross sections. | implemented | Implemented as a hard guard: no luminosity is derived and no absolute result is quoted. | STRATEGY.md [D1]; strategy_blockers.json blocks absolute measurements without independent luminosity and beam energy. |
| D2 | Extract N_nu through the invisible-width method. | blocked | Blocked because sigma0_had and R_l inputs cannot be measured from available files. | strategy_blockers.json has can_quote_M_Z_Gamma_Z_sigma0_had=false and can_quote_R_l_N_nu_alpha_s=false. |
| D3 | Extract alpha_s(M_Z) through N4LO QCD corrections to R_l. | blocked | Blocked because R_l is not recoverable and exact QCD/EW inputs remain downstream retrieval requirements. | STRATEGY.md [D3], [D10]; strategy_blockers.json blocks R_l, N_nu, alpha_s(M_Z). |
| D4 | Use ALEPH 1999 and LEP EWWG 2006 as binding validation targets. | implemented | Implemented by preserving those references as validation targets, without quoting local expected results. | STRATEGY.md reference table; retrieval_log.md Phase 1 source checks. |
| D5 | Do not proceed as if four physics channels are selectable from local aftercut files alone. | implemented | Implemented as a hard guard: four-channel extraction is not attempted. | EXPLORATION.md lepton-channel recoverability failure; SELECTION.md original-measurement decision. |
| D6 | Treat MVA-based four-channel classification as infeasible unless external labels or samples are recovered. | implemented | Implemented: no MVA, migration matrix, or four-channel classifier is built. | SELECTION.md targeted recovery checks and method-health assessment. |
| D7 | Treat R_l as the nominal counting-ratio extraction only if missing channel inputs are recovered. | blocked | Blocked because inclusive/leptonic samples or published per-channel counts remain missing. | strategy_blockers.json first blocking input; recovery_status.json inclusive_or_leptonic_sample_availability. |
| D8 | Attempt lineshape fitting only after multiple scan points and independent luminosities and beam energies are recovered. | blocked | Partially recovered: ALEPH CERN-EP-99-104 Tables 2, 4, 5-7, and local-year Table 21 rows are transcribed and mapping-tested, but the mapping/covariance package is not measurement-ready and off-peak detector modelling remains absent. | aleph_ep_99_104_inputs.json; aleph_ep_99_104_mapping.json; strategy_blockers.json fourth blocking input. |
| D9 | Do not use direct missing-energy counting as the nominal N_nu path. | implemented | Implemented: no missing-energy N_nu result or proxy is quoted. | STRATEGY.md [D9]; Phase 4a expected diagnostics contain no N_nu result. |
| D10 | Do not substitute event-shape alpha_s for the requested R_l-based extraction. | implemented | Implemented: no event-shape alpha_s calculation or result is produced. | STRATEGY.md [D10]; Phase 4a expected diagnostics contain no alpha_s result. |
| D11 | Size systematic variations from measured or cited uncertainties, not arbitrary inflations. | implemented | Implemented as a guard: no systematic variation is invented while the measurement model is blocked. | AGENTS.md and methodology/03-phases.md systematic variation sizing rule. |
| D12 | Use the electron channel in nominal R_l only if Bhabha and s/t-interference correction and covariance are implemented. | blocked | Blocked with the rest of the lepton-channel extraction. | STRATEGY.md [D12]; strategy_blockers.json missing lepton samples and labels. |
| D13 | Use archived ALEPH MC as detector-level correction source and independent generators only for model comparison. | blocked | Downscoped for Phase 4a because no detector-level correction chain or corrected observable can be activated. | SELECTION.md says correction factors are not built; strategy_blockers.json blocks off-peak detector modelling. |
| D14 | Require a machine-readable luminosity and beam-energy table before quoting absolute cross sections or lineshape parameters. | blocked | Partially satisfied by the new machine-readable PDF transcription, but still blocked for quoting absolute results because mapping, covariance completeness, channel inputs, and off-peak detector modelling are incomplete. | aleph_ep_99_104_inputs.json; aleph_ep_99_104_mapping.json; expected_diagnostics.json can_quote.M_Z_Gamma_Z_sigma0_had=false. |
| D15 | Preserve the original measurement goal if inputs are recovered; do not redefine success around hadronic-only diagnostics. | implemented | Implemented: Phase 4a labels the original measurement blocked instead of replacing it. | SELECTION.md summary and open issues; this INFERENCE_EXPECTED.md blocker matrix. |

## Extraction Convention And Strategy Commitment Status

`conventions/extraction.md` applies to the requested counting and ratio extraction. The table below compares the convention and Phase 1 "Will implement" items to the current Phase 4a status.

| Requirement | Status | Phase 4a disposition | Evidence |
| --- | --- | --- | --- |
| MC pseudo-data for Phase 4a | blocked | Blocked because the nominal four-channel/counting or lineshape model cannot be constructed from current inputs. | STRATEGY.md extraction convention enumeration; conventions/extraction.md; Phase 3 blocker outputs. |
| Fixed random seed | not_applicable | Not used in Phase 4a because no pseudo-data generation or subsampling is performed. | STRATEGY.md extraction convention enumeration; conventions/extraction.md; Phase 3 blocker outputs. |
| Per-subperiod granularity | blocked | Published ALEPH period/scan-point luminosity and energy rows are now transcribed, but local merged files do not carry enough period labels for a complete per-period extraction. | STRATEGY.md extraction convention enumeration; conventions/extraction.md; Phase 3 blocker outputs. |
| Counting vs likelihood extraction | blocked | Blocked because the nominal four-channel/counting or lineshape model cannot be constructed from current inputs. | STRATEGY.md extraction convention enumeration; conventions/extraction.md; Phase 3 blocker outputs. |
| Uncertainty propagation | blocked | No result, covariance, or transformed quantity exists to propagate. | STRATEGY.md extraction convention enumeration; conventions/extraction.md; Phase 3 blocker outputs. |
| Efficiency binning | blocked | No four-channel efficiency or acceptance model can be defined. | STRATEGY.md extraction convention enumeration; conventions/extraction.md; Phase 3 blocker outputs. |
| Data-derived calibration or scale factors | blocked | No independent control sample or PID mapping exists for the missing lepton channels. | STRATEGY.md extraction convention enumeration; conventions/extraction.md; Phase 3 blocker outputs. |
| Calibration independence | implemented | Implemented as a guard: no back-substitution or circular calibration is used. | STRATEGY.md extraction convention enumeration; conventions/extraction.md; Phase 3 blocker outputs. |
| Tag/selection efficiency | blocked | Blocked because the nominal four-channel/counting or lineshape model cannot be constructed from current inputs. | STRATEGY.md extraction convention enumeration; conventions/extraction.md; Phase 3 blocker outputs. |
| Efficiency correlation | blocked | Blocked because the nominal four-channel/counting or lineshape model cannot be constructed from current inputs. | STRATEGY.md extraction convention enumeration; conventions/extraction.md; Phase 3 blocker outputs. |
| MC efficiency model | blocked | Single-energy local MC cannot support scan-dependent detector corrections. | STRATEGY.md extraction convention enumeration; conventions/extraction.md; Phase 3 blocker outputs. |
| Non-signal contamination | blocked | No signal-region category model or background-control model can be built. | STRATEGY.md extraction convention enumeration; conventions/extraction.md; Phase 3 blocker outputs. |
| Background composition | blocked | No category background mixture exists without lepton samples and labels. | STRATEGY.md extraction convention enumeration; conventions/extraction.md; Phase 3 blocker outputs. |
| Hadronization model | blocked | No corrected hadronic or R_l observable exists for generator comparison. | STRATEGY.md extraction convention enumeration; conventions/extraction.md; Phase 3 blocker outputs. |
| Physics parameters | blocked | External parameter variations are not meaningful without an active extraction formula. | STRATEGY.md extraction convention enumeration; conventions/extraction.md; Phase 3 blocker outputs. |
| Flavour composition | blocked | No hadronic/leptonic migration model exists. | STRATEGY.md extraction convention enumeration; conventions/extraction.md; Phase 3 blocker outputs. |
| Production fractions | blocked | No external production fractions enter an active model. | STRATEGY.md extraction convention enumeration; conventions/extraction.md; Phase 3 blocker outputs. |
| Independent closure test | blocked | A closure test would be tautological or impossible without labels and independent inputs. | STRATEGY.md extraction convention enumeration; conventions/extraction.md; Phase 3 blocker outputs. |
| Parameter sensitivity table | blocked | No model parameters enter an active extraction. | STRATEGY.md extraction convention enumeration; conventions/extraction.md; Phase 3 blocker outputs. |
| Operating point stability | not_applicable | Phase 3 operating points were diagnostic only; Phase 4a has no measurement operating point. | STRATEGY.md extraction convention enumeration; conventions/extraction.md; Phase 3 blocker outputs. |
| Per-subperiod consistency | blocked | No extracted result exists to compare across periods. | STRATEGY.md extraction convention enumeration; conventions/extraction.md; Phase 3 blocker outputs. |
| 10% diagnostic sensitivity | blocked | Deferred until a valid expected model exists; Phase 4b cannot proceed while Phase 4a is blocked. | STRATEGY.md extraction convention enumeration; conventions/extraction.md; Phase 3 blocker outputs. |

## Systematic Completeness Relative To Conventions And References

The requested Phase 4a systematic program cannot be propagated because the measurement model is not constructible. The completeness table therefore marks each source as blocked rather than omitted.

| Source | Conventions | Reference analyses | This analysis |
| --- | --- | --- | --- |
| Luminosity | Required | ALEPH/LEP/OPAL/L3 method context | Partially recovered: ALEPH PDF luminosity rows and luminosity systematic/correlation tables are machine-readable locally, but period mapping and full covariance completeness remain incomplete. |
| Beam energy | Required | ALEPH/LEP/OPAL/L3 method context | Partially recovered: ALEPH PDF centre-of-mass energies and scan-point energy covariance content are machine-readable locally, but the full active covariance/mapping package remains incomplete. |
| Selection efficiency and acceptance | Required | ALEPH/LEP/OPAL/L3 method context | Blocked for the full measurement; only hadronic diagnostics exist. |
| Lepton ID, category migration, and Bhabha treatment | Required | ALEPH/LEP/L3 method context | Blocked: lepton samples, labels, PID mapping, and electron-channel corrections are missing. |
| Background normalization and composition | Required | ALEPH/LEP/OPAL/L3 method context | Blocked: no channel model or control-region model can be built. |
| ISR, FSR, and electroweak radiative corrections | Required | LEP pseudo-observable method context | Blocked: no corrected cross sections or R_l input exist. |
| Hadronization and QCD model for alpha_s | Required | ALEPH/PDG/QCD references | Blocked: R_l is unavailable, so no alpha_s inversion is attempted. |
| MC statistics | Required when efficiencies/backgrounds are derived | Reference analyses propagate finite simulated samples | Blocked: no efficiency or background estimate is derived. |
| Correlated covariance and fit model | Required | LEP EWWG and final lineshape analyses | Blocked: no valid likelihood or chi2 model exists. |

No systematic variation is assigned a placeholder or arbitrary uncertainty. That is a deliberate implementation of the systematic variation sizing rule: a fake systematic budget would be less honest than a blocked status.

## Expected-Results Diagnostics

The only scientifically meaningful Phase 4a diagnostics are the blocker-status and recovery-status diagnostics above. The expected-results JSON file records all requested physics outputs as `null`:

- `M_Z`: `null`
- `Gamma_Z`: `null`
- `sigma0_had`: `null`
- `R_l`: `null`
- `N_nu`: `null`
- `alpha_s_M_Z`: `null`

No covariance matrix, nuisance-parameter fit, toy GoF, closure pull, systematic impact table, or per-systematic impact figure is produced. Each of those objects would require an active measurement model and would be misleading with the current inputs.

## Formal Downscoping And Blocked-Method Record

The full-strength approach is the Phase 1 strategy: recover or use inclusive/four-channel samples, independent luminosities and beam energies, detector-level off-peak modelling or a validated acceptance correction, then construct a counting/lineshape model with cited radiative and QCD inputs. Phase 2 and Phase 3 attempted the local recovery and public-source audit steps available in this environment. They found no usable local lepton samples, no validated q qbar/e/mu/tau labels, no authoritative compact-PID mapping, no local luminosity or beam-energy auxiliary files, and no off-peak detector-level MC in the local sample. Phase 4a then strengthened the luminosity/beam-energy source recovery by transcribing the published ALEPH PDF tables and running the mapping test above.

The impact remains total for the requested Phase 4a physics result: the original measurement cannot produce expected central values, systematic uncertainties, closure tests, or a covariance matrix without violating [D1], [D5], [D7], [D8], [D10], or [D14]. The luminosity/beam-energy blocker is now narrower and better evidenced: published PDF inputs exist locally, but exact period mapping, complete covariance material, channel inputs, and off-peak detector modelling are still absent. The best achievable Phase 4a output is therefore this blocked-method artifact plus machine-readable blocker, commitment, source-recovery, and mapping status files.

This downscope must be carried into the analysis note explicitly. The note should state that the local archive supports hadronic-Z diagnostics but does not yet support the requested full Z-lineshape, invisible-width, or $R_l$-based $\alpha_s(M_Z)$ measurement. It should also list the exact missing inputs from the blocker matrix and avoid presenting prior ALEPH/LEP reference values as results of this local analysis.

## Machine-Readable Outputs

- `phase4_inference/4a_expected/outputs/blocker_matrix.json`: exact blocker matrix and inputs required to resume the original measurement.
- `phase4_inference/4a_expected/outputs/commitment_status.json`: status of strategy decisions, extraction commitments, and reference-analysis systematic categories.
- `phase4_inference/4a_expected/outputs/expected_diagnostics.json`: explicit null physics-result fields and non-result feasibility diagnostics.
- `phase4_inference/4a_expected/outputs/aleph_ep_99_104_inputs.json`: transcribed ALEPH PDF luminosity, beam-energy, luminosity-systematic, correlation, and context cross-section inputs.
- `phase4_inference/4a_expected/outputs/aleph_ep_99_104_mapping.json`: documented local Energy-metadata mapping test against Table 4.
- `COMMITMENTS.md`: root-level tracking file created because it was missing at Phase 4a start.

## Code Reference

- `pixi run p4a-expected` regenerates this artifact and the support JSON files.
- `pixi run p4a-check` verifies that forbidden local expected-result fields remain null and that the artifact does not contain common result-claim phrases.
- `pixi run p4a` runs the Phase 4a generation and check chain.

## Open Issues

- Recover inclusive/leptonic event samples or published per-channel counts by energy and period.
- Recover validated q qbar/e/mu/tau labels or an authoritative ALEPH compact-PID/lepton-ID mapping.
- Complete, review, and activate the transcribed ALEPH luminosity and beam-energy material: exact local period mapping, full covariance from Ref. 41 or equivalent published material, and a documented use contract.
- Recover off-peak detector-level MC or a cited and validated acceptance-versus-energy correction.
- Recover and validate the exact $R_l \to \alpha_s(M_Z)$ theory inputs only after $R_l$ itself becomes measurable.

Until these inputs are recovered and the strategy is revised and re-reviewed, Phase 4b should not proceed as a 10% unblinding of the original measurement.
