# Phase 2 Exploration: ALEPH Z Lineshape and Alpha_s

## Summary

Phase 2 inventoried the archived ALEPH files, audited event weights and quality flags, processed 3,050,610 data events and 771,597 reconstructed MC events, and produced data/MC comparisons for the candidate Phase 3 variables. The central physics conclusion is that the operational lepton-channel recoverability gate from Phase 1 fails: the `aftercut` ntuples are compatible with hadronic preselection, no data event has `nChargedHadrons <= 2`, the local MC process label is constant, and no validated channel label or lepton-ID schema is present. This is a strategy revision input before Phase 3; the archive can support hadronic-Z diagnostics, but not an independent event-count measurement of $R_\ell$, $N_\nu$, or $\alpha_s(M_Z)$ without additional channel counts, lepton samples, or validated external labels.

## Required Context and Retrieval Status

The requested LEP RAG corpus tools are not exposed in this execution environment. Phase 2 therefore uses the local ROOT schema as the authoritative source for branch availability and records public-source fallback context in `retrieval_log.md`; the fallback sources are the CERN ALEPH detector overview, the ALEPH detector performance paper, and the Phase 1 ALEPH/LEP lineshape references. The public detector sources confirm that ALEPH measured charged-particle momentum, calorimetric objects, electron/photon response, hadronic calorimetry, missing-energy information, and muon-system information, but they do not provide a mapping from this archive's compact `pid` values to an analysis-grade lepton-ID definition.

## Complete Sample Inventory

The inventory found 47 ROOT files that opened successfully, 0 ROOT files with open errors, and 1 non-ROOT file. `Something.root` has no usable `t` tree, and the non-ROOT `Version` file is recorded in the inventory rather than silently ignored.

| Sample | File | Status | `t` entries | Trees | Energy min | Energy max |
| --- | --- | --- | --- | --- | --- | --- |
| data | LEP1Data1992_recons_aftercut-MERGED.root | ok | 551,474 | 11 | 91.3 | 91.3 |
| data | LEP1Data1993_recons_aftercut-MERGED.root | ok | 538,601 | 11 | 89.4 | 93 |
| data | LEP1Data1994P1_recons_aftercut-MERGED.root | ok | 433,947 | 11 | 91.1 | 91.2 |
| data | LEP1Data1994P2_recons_aftercut-MERGED.root | ok | 447,844 | 11 | 91.2 | 91.2 |
| data | LEP1Data1994P3_recons_aftercut-MERGED.root | ok | 483,649 | 11 | 91.1 | 91.4 |
| data | LEP1Data1995_recons_aftercut-MERGED.root | ok | 595,095 | 11 | 89.4 | 93 |
| data | Something.root | ok | n/a | 0 | n/a | n/a |
| data | Version | not_root | n/a | 0 | n/a | n/a |
| mc | LEP1MC1994_recons_aftercut-001.root | ok | 19,158 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-002.root | ok | 19,470 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-003.root | ok | 19,378 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-004.root | ok | 19,193 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-005.root | ok | 19,369 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-006.root | ok | 19,206 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-007.root | ok | 19,337 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-008.root | ok | 19,335 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-009.root | ok | 19,285 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-010.root | ok | 19,171 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-011.root | ok | 19,262 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-012.root | ok | 19,304 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-013.root | ok | 19,359 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-014.root | ok | 19,370 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-015.root | ok | 19,246 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-016.root | ok | 19,340 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-017.root | ok | 19,345 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-018.root | ok | 19,437 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-019.root | ok | 19,288 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-020.root | ok | 19,236 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-021.root | ok | 19,268 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-022.root | ok | 19,295 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-023.root | ok | 19,208 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-024.root | ok | 19,289 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-025.root | ok | 19,231 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-026.root | ok | 19,290 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-027.root | ok | 19,181 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-028.root | ok | 19,198 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-029.root | ok | 19,302 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-030.root | ok | 19,338 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-031.root | ok | 19,261 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-032.root | ok | 19,290 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-033.root | ok | 19,249 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-034.root | ok | 19,281 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-035.root | ok | 19,275 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-036.root | ok | 19,190 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-037.root | ok | 19,234 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-038.root | ok | 19,512 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-039.root | ok | 19,320 | 33 | 91.2 | 91.2 |
| mc | LEP1MC1994_recons_aftercut-040.root | ok | 19,296 | 33 | 91.2 | 91.2 |

The complete branch-level schema is in `phase2_exploration/outputs/schema_summary.json`. The tree-level overview is:

| Tree | Files | Entries | Branches per file |
| --- | --- | --- | --- |
| BoostedWTAR8Evt | 46 | 3,822,207 | 19 |
| BoostedWTAktN2Evt | 46 | 3,822,207 | 19 |
| akR4ESchemeGenJetBeforeTree | 40 | 973,769 | 13 |
| akR4ESchemeGenJetTree | 40 | 771,597 | 13 |
| akR4ESchemeJetTree | 46 | 3,822,207 | 13 |
| akR4WTAmodpSchemeGenJetBeforeTree | 40 | 973,769 | 13 |
| akR4WTAmodpSchemeGenJetTree | 40 | 771,597 | 13 |
| akR4WTAmodpSchemeJetTree | 46 | 3,822,207 | 13 |
| akR8ESchemeGenJetBeforeTree | 40 | 973,769 | 13 |
| akR8ESchemeGenJetTree | 40 | 771,597 | 13 |
| akR8ESchemeJetTree | 46 | 3,822,207 | 13 |
| akR8WTAmodpSchemeGenJetBeforeTree | 40 | 973,769 | 13 |
| akR8WTAmodpSchemeGenJetTree | 40 | 771,597 | 13 |
| akR8WTAmodpSchemeJetTree | 46 | 3,822,207 | 13 |
| genBoostedWTAR8BeforeEvt | 40 | 973,769 | 19 |
| genBoostedWTAR8Evt | 40 | 771,597 | 19 |
| genBoostedWTAktN2BeforeEvt | 40 | 973,769 | 19 |
| genBoostedWTAktN2Evt | 40 | 771,597 | 19 |
| ktN2ESchemeGenJetBeforeTree | 40 | 973,769 | 13 |
| ktN2ESchemeGenJetTree | 40 | 771,597 | 13 |
| ktN2ESchemeJetTree | 46 | 3,822,207 | 13 |
| ktN2WTAmodpSchemeGenJetBeforeTree | 40 | 973,769 | 13 |
| ktN2WTAmodpSchemeGenJetTree | 40 | 771,597 | 13 |
| ktN2WTAmodpSchemeJetTree | 46 | 3,822,207 | 13 |
| ktN3ESchemeGenJetBeforeTree | 40 | 973,769 | 13 |
| ktN3ESchemeGenJetTree | 40 | 771,597 | 13 |
| ktN3ESchemeJetTree | 46 | 3,822,207 | 13 |
| ktN3WTAmodpSchemeGenJetBeforeTree | 40 | 973,769 | 13 |
| ktN3WTAmodpSchemeGenJetTree | 40 | 771,597 | 13 |
| ktN3WTAmodpSchemeJetTree | 46 | 3,822,207 | 13 |
| t | 46 | 3,822,207 | 151 |
| tgen | 40 | 771,597 | 199 |
| tgenBefore | 40 | 973,769 | 151 |

## Data Quality and Weight/Flag Audit

All branches whose names indicate event weights, pass flags, quality labels, process labels, particle IDs, charges, missing momentum, or event identity were audited for range, mean, finite fraction, and non-triviality. The audit intentionally excludes jet-grooming `ZCut` branches from event-quality treatment; those are algorithm parameters, not ntuple selection flags.

| Branch | Files | Non-trivial files | Min | Max | Example values |
| --- | --- | --- | --- | --- | --- |
| particleWeight | 46 | 0 | 1 | 1 | continuous or overflow |
| weight | 46 | 46 | 0.028 | 9 | continuous or overflow |
| process | 46 | 0 | -1 | -1 | -1 |
| pid | 46 | 0 | -999 | -999 | -999 |
| charge | 46 | 46 | -1 | 1 | -1, 0, 1 |
| passesNTupleAfterCut | 46 | 0 | n/a | n/a | True |
| passesNTrkMin | 46 | 41 | n/a | n/a | False, True |
| passesMissP | 46 | 46 | n/a | n/a | False, True |
| passesISR | 46 | 46 | n/a | n/a | False, True |
| passesAll | 46 | 46 | n/a | n/a | False, True |
| nChargedHadrons | 46 | 46 | 0 | 56 | 0, 10, 11, 12, 13, 14 |

The most important audit finding is that `particleWeight` is constant while the per-particle `weight` branch is non-trivial. The `process` branch is constant at `-1` in both data and MC, so it cannot be used as a channel label. The pass flags are non-trivial and are retained as Phase 3 cut-flow inputs.

## MC Generation and Truth-Level Archaeology

The reconstructed MC has 771,597 `t` entries at a single energy value in the local files, while `tgen` has 771,597 entries and `tgenBefore` has 973,769 entries. Both truth trees expose reconstructed-like kinematic and particle arrays, but no mother/daughter, status, hard-process, or channel-label branch is present in the local schema. The `process` branch is constant in `t`, `tgen`, and `tgenBefore`; the top `pid` values are compact archive codes rather than a validated PDG-based lepton-ID mapping.

| Tree | Entries | Process labels | Most common abs(pid) values |
| --- | --- | --- | --- |
| tgen | 771,597 | {'-1': 771597} | 1, 10, 11, 12, 13, 14, 15, 16, 18, 19 |
| tgenBefore | 973,769 | {'-1': 973769} | 1, 10, 11, 12, 13, 14, 15, 16, 18, 19 |

This supports generator-level object comparisons only at the level of stable or archive-level particle arrays and event shapes. It does not support a four-channel migration matrix for q qbar, e+e-, mu+mu-, and tau+tau- without external labels.

## `aftercut` Processing and Baseline Yields

The data include years 1992, 1993, 1994, and 1995. The local MC is 1994-only, so the off-peak scan coverage in data is not mirrored by detector-level MC. The Phase 2 published-yield cross-check cannot yet compute preselection efficiency because an independent machine-readable luminosity and cross-section table has not been recovered; this remains a Phase 3/4 input and must not be back-calculated from event counts.

| Sample | Entries | Years | Process labels | Hadronic seeds | Low-mult seeds |
| --- | --- | --- | --- | --- | --- |
| data | 3,050,610 | {'1992': 551474, '1993': 538601, '1994': 1365440, '1995': 595095} | {'-1': 3050610} | 2,889,543 | 15 |
| MC | 771,597 | {'1994': 771597} | {'-1': 771597} | 731,006 | 13 |

## Lepton-Channel Recoverability Decision

Gate status: **FAIL**. Strategy revision input: **yes**.

| Seed or label | Data | MC |
| --- | --- | --- |
| strict two charged | 0 | 19 |
| low multiplicity | 15 | 13 |
| electron PID diagnostic | 0 | 0 |
| muon PID diagnostic | 0 | 0 |
| tau topology diagnostic | 10,607 | 1,054 |

The failure reasons recorded by the event exploration script are:

- No data events have nChargedHadrons <= 2, the expected strict two-prong topology for e+e- or mu+mu- candidates.
- No data events satisfy the low-multiplicity seed with at least two abs(pid)=11 particles.
- No data events satisfy the low-multiplicity seed with at least two abs(pid)=13 particles.
- The local MC exposes process and pid branches but no non-trivial channel label separating q qbar, e+e-, mu+mu-, and tau+tau-.
- The pid branch is not mapped to a validated ALEPH lepton-ID schema in the local files; PID-based e and mu seeds are therefore diagnostic only.
- Topology-only tau-like seeds exist, but they cannot satisfy the Phase 1 gate without an objective purity or contamination estimate from truth labels or sidebands.

The Phase 1 gate required finite e+e-, mu+mu-, and tau+tau- seed candidates with objective purity or contamination estimates in every nominal period. Phase 2 finds neither the strict two-prong data population nor the truth/control labels needed to estimate purity. Therefore $R_\ell$, $N_\nu$, and $\alpha_s(M_Z)$ cannot be quoted as independent event-count measurements from these local `aftercut` ntuples without strategy revision.

## Candidate Variable Survey

Each candidate variable was compared between all data and the local 1994 MC after normalizing both histograms to unit area. The chi2/ndf values are exploratory modelling diagnostics, not final goodness-of-fit tests; the MC energy coverage mismatch and extremely high statistics make small shape differences numerically significant.

| Variable | Data entries | MC entries | chi2/ndf | Quality |
| --- | --- | --- | --- | --- |
| Aplanarity | 3,050,610 | 771,597 | 14.93 | poor |
| Center-of-mass energy | 3,050,610 | 771,597 | 172,424 | poor |
| Missing momentum | 3,050,447 | 771,589 | 2.353 | acceptable |
| Missing transverse momentum | 3,050,504 | 771,589 | 2.396 | acceptable |
| Charged hadron multiplicity | 3,050,610 | 771,597 | 36.09 | poor |
| Particle multiplicity | 3,050,610 | 771,597 | 90.99 | poor |
| Sphericity | 3,050,610 | 771,597 | 5.843 | poor |
| Thrust | 3,050,610 | 771,597 | 7.795 | poor |
| Scalar visible momentum | 3,050,396 | 771,592 | 55.24 | poor |

The missing-momentum variables are the only surveyed inputs that pass the exploratory `chi2/ndf <= 3` threshold. Multiplicity, visible momentum, and event-shape variables are useful diagnostics, but Phase 3 must either reject them as MVA inputs, calibrate them with independent closure, or document a cut-based use where the data/MC mismatch is not used as a tuned correction.

## Figures

![Aplanarity in the reconstructed `aftercut` trees, normalized to unit area. The comparison is useful as an event-shape diagnostic, but the exploratory chi2 classifies it as poorly modelled and quarantined from precision validation use. The ratio panel applies a display-only mask that omits sparse bins with fewer than 25 data or MC events, or with relative ratio uncertainty above 100%; all bins used for the Phase 2 normalized chi2/ndf diagnostics remain included in `variable_survey.json`.](figures/aplanarity.pdf){#fig:phase2-aplanarity}

![Energy coverage of the archived ALEPH reconstructed data and 1994 MC, shown as raw event counts. The plot shows that the data contain off-peak scan points while the local MC is concentrated at one near-peak energy, so Phase 3 and Phase 4 cannot assume full scan MC coverage.](figures/energy_coverage.pdf){#fig:phase2-energy}

![Missing momentum in the reconstructed `aftercut` trees, normalized to unit area. This variable has acceptable normalized data/MC agreement in the exploratory chi2 test, but it cannot by itself provide tau-pair purity without a channel label or sideband closure. The ratio panel applies a display-only mask that omits sparse bins with fewer than 25 data or MC events, or with relative ratio uncertainty above 100%; all bins used for the Phase 2 normalized chi2/ndf diagnostics remain included in `variable_survey.json`.](figures/missing_momentum.pdf){#fig:phase2-miss-p}

![Missing transverse momentum in the reconstructed `aftercut` trees, normalized to unit area. The modelling quality is acceptable for exploratory use, making it a plausible Phase 3 diagnostic variable for two-photon and tau-like sidebands. The ratio panel applies a display-only mask that omits sparse bins with fewer than 25 data or MC events, or with relative ratio uncertainty above 100%; all bins used for the Phase 2 normalized chi2/ndf diagnostics remain included in `variable_survey.json`.](figures/missing_transverse_momentum.pdf){#fig:phase2-miss-pt}

![Charged hadron multiplicity in the `aftercut` reconstructed `t` trees, normalized to unit area. The absence of strict two-prong data events and the poor normalized data/MC chi2 quarantine this figure as blocker evidence rather than validation of MC modelling. The ratio panel applies a display-only mask that omits sparse bins with fewer than 25 data or MC events, or with relative ratio uncertainty above 100%; all bins used for the Phase 2 normalized chi2/ndf diagnostics remain included in `variable_survey.json`.](figures/charged_multiplicity.pdf){#fig:phase2-n-charged}

![Total reconstructed particle multiplicity in the `aftercut` reconstructed `t` trees, normalized to unit area. The multiplicity scale is characteristic of hadronic Z decays, and the low-multiplicity region is too sparse to support independent e+e-, mu+mu-, or tau+tau- event-count measurements. The ratio panel uses the central display range so sparse low-multiplicity outliers do not hide the evaluable bulk region. The ratio panel applies a display-only mask that omits sparse bins with fewer than 25 data or MC events, or with relative ratio uncertainty above 100%; all bins used for the Phase 2 normalized chi2/ndf diagnostics remain included in `variable_survey.json`.](figures/particle_multiplicity.pdf){#fig:phase2-n-particle}

![Sphericity in the reconstructed `aftercut` trees, normalized to unit area. The data/MC discrepancy is a modelling warning for event-shape based selections and must be revisited if this variable enters a Phase 3 classifier. The ratio panel applies a display-only mask that omits sparse bins with fewer than 25 data or MC events, or with relative ratio uncertainty above 100%; all bins used for the Phase 2 normalized chi2/ndf diagnostics remain included in `variable_survey.json`.](figures/sphericity.pdf){#fig:phase2-sphericity}

![Thrust in the reconstructed `aftercut` trees, normalized to unit area. The observed shape difference is too large for direct MVA input use without calibration or rejection under the Phase 3 data/MC agreement gate. The ratio panel applies a display-only mask that omits sparse bins with fewer than 25 data or MC events, or with relative ratio uncertainty above 100%; all bins used for the Phase 2 normalized chi2/ndf diagnostics remain included in `variable_survey.json`.](figures/thrust.pdf){#fig:phase2-thrust}

![Scalar visible momentum from the sum of reconstructed particle momentum magnitudes, normalized to unit area. The broad data/MC difference is a Phase 3 input-variable warning and should not be corrected by an ad hoc scale factor without an independent calibration. The ratio panel applies a display-only mask that omits sparse bins with fewer than 25 data or MC events, or with relative ratio uncertainty above 100%; all bins used for the Phase 2 normalized chi2/ndf diagnostics remain included in `variable_survey.json`.](figures/visible_momentum.pdf){#fig:phase2-visible-p}

## Strategy Revision Inputs

- Phase 1 assumed e+e-, mu+mu-, and tau+tau- recoverability was unresolved but possible. Phase 2 found no strict two-prong data events, no validated lepton-ID schema, and no non-trivial MC channel labels. Implication: revise the strategy before Phase 3; do not proceed with an independent archive-only $R_\ell$, $N_\nu$, or $\alpha_s(M_Z)$ event-count measurement.
- Phase 1 required independent luminosity/beam-energy inputs before absolute lineshape measurements. Phase 2 did not recover a machine-readable published luminosity table. Implication: absolute $M_Z$, $\Gamma_Z$, and $\sigma^0_\mathrm{had}$ fits remain blocked as measurements.
- Phase 1 identified single-energy MC as a limitation. Phase 2 confirms the local detector-level MC is 1994-only and single-energy while data include off-peak scan points. Implication: off-peak data can be used for diagnostics only until an acceptance-versus-energy correction or uncertainty is formally established.

## Code Reference

- `pixi run p2-inventory` writes `sample_inventory.json`, `schema_summary.json`, and `weight_flag_audit.json`.
- `pixi run p2-explore` writes `event_summary.json`, `yields.json`, `variable_survey.json`, and `histograms.npz`.
- `pixi run p2-plots` writes PDF and PNG figures plus `figure_captions.json`.
- `pixi run p2-artifact` regenerates this artifact.
- `pixi run p2-self-review` writes the Phase 2 self-review and runs the PDF build stub test.
- `pixi run p2` runs the complete Phase 2 chain.

## PDF Build Stub Test

Status: **PASS**. Command: `pixi run build-pdf`.

The required stub build passed with return code 0 in 5.9 seconds. The command emitted the known non-fatal pandoc-crossref glob warning before completing.

Temporary stub and generated Phase 5 files removed after the test: **yes**.

## Open Issues

- A strategy revision is required before Phase 3 selection because the nominal lepton-channel measurement path fails the Phase 1 recoverability gate.
- The `pid` branch needs an authoritative archive-specific mapping before any lepton-ID statement can be made from it.
- The published luminosity and beam-energy table remains unrecovered in machine-readable form.
- If the analysis proceeds as a hadronic-only diagnostic, Phase 3 must define a revised objective that does not imply the full requested Z-lineshape and $\alpha_s$ measurement has been achieved.

Prototype runtime estimate: the 1000-event slices implied 67.89 seconds serial for the selected event branches; production used ProcessPoolExecutor with forkserver, four workers.
