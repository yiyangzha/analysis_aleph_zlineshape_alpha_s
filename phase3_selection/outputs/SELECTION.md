# Phase 3 Selection/Processing: Revised ALEPH Z Lineshape Scope

## Summary

Phase 3 follows the revised strategy after Phase 2: the local `aftercut` files are not treated as a four-channel event-count sample. The phase processed 3,050,610 data events and 771,597 reconstructed MC events only for targeted recovery checks and hadronic-only archival diagnostics. The original measurement can resume from the currently available inputs: **no**.

The central decision is conservative. The local files still do not provide inclusive or leptonic samples, validated q qbar/e/mu/tau labels, an authoritative PID/lepton-ID mapping, an independent luminosity and beam-energy table, or off-peak detector-level MC. Therefore Phase 3 does not quote or prepare a claimed independent archive-only measurement of $R_l$, $N_nu$, or $alpha_s(M_Z)$, and it does not quote absolute $M_Z$, $Gamma_Z$, or $sigma^0_had$ measurements.

## Revised Scope and Blockers

The Phase 1 strategy revision after Phase 2 is binding for this phase. The original objective remains the desired measurement if the missing inputs are recovered, but success is not redefined around a smaller hadronic-only result.

| Required input | Status | Needed for |
| --- | --- | --- |
| inclusive or leptonic event samples, or published per-channel counts | missing | R_l, N_nu, alpha_s(M_Z) |
| validated q qbar/e/mu/tau labels or authoritative PID/lepton-ID mapping | missing | four-channel selection and migration corrections |
| independent luminosity and beam-energy table with uncertainties/correlations | missing | absolute cross sections and lineshape parameters |
| off-peak detector-level MC or validated acceptance-versus-energy correction | missing | scan-dependent efficiency and acceptance across data energies |

If any missing input is recovered later, the strategy must be updated and re-reviewed before the full four-channel selection, correction, and inference path is activated.

## Targeted Recovery Checks

The recovery script inspected local files, ROOT tree and branch metadata, local auxiliary-file candidates, branch-value summaries for channel labels and energies, and the Phase 3 public-search audit recorded in `retrieval_log.md`. The RAG corpus tools requested in the analysis methodology remain unavailable in this executor session, so the external component is recorded as public web-search status rather than a corpus query result.

| Check | Status | Evidence |
| --- | --- | --- |
| local tree and branch label recovery | blocked | `process` is constant at -1 in reconstructed and generator trees.<br>No local branch provides validated q qbar, e+e-, mu+mu-, or tau+tau- labels.<br>Candidate branch/tree metadata found in 46 ROOT files, but these are generic names rather than validated channel labels. |
| inclusive or leptonic sample availability | blocked | Local ROOT filenames suggesting leptonic samples: 0.<br>Phase 2 strict two-charged data seed count: 0.<br>Phase 2 low-multiplicity data seed count: 15. |
| pid or lepton id mapping | blocked | No local auxiliary PID mapping file was found.<br>Reconstructed `pid` does not provide validated electron or muon seeds in data.<br>Generator-level compact `pid` values are not an analysis-grade ALEPH lepton-ID schema. |
| independent luminosity and beam energy table | blocked | Local non-ROOT luminosity/beam-energy candidates: 0.<br>The Phase 3 public-search record did not recover a machine-readable final ALEPH per-energy/period table.<br>Luminosity must not be derived from local event counts. |
| off peak detector level mc | blocked | Data energy range from local metadata: 89.37799835205078 to 93.04399871826172 GeV.<br>MC energy range from local metadata: 91.19999694824219 to 91.19999694824219 GeV.<br>MC unique reconstructed energy values: 1. |

External recovery status: the ALEPH final Zedometry paper at https://cds.cern.ch/record/396345/files/ep-99-104.pdf is available as a reference. The Phase 3 public-source audit in `retrieval_log.md` did not recover a machine-readable per-energy/period luminosity and beam-energy table matching the local files, and HEPData/CERN public searches did not recover an authoritative PID/lepton-ID mapping for the compact archive `pid` values.

## Original-Measurement Decision

**Decision: the original measurement cannot proceed from the currently available local inputs.** The local event counts cannot support an independent $R_l$, $N_nu$, or $alpha_s(M_Z)$ extraction because the lepton channels and migration labels are unavailable. The local data energy scan cannot support quoted $M_Z$, $Gamma_Z$, or $sigma^0_had$ measurements because luminosity/beam-energy inputs and off-peak detector modelling remain missing.

This is not a closure-test failure of a built method; the required method inputs are absent. Phase 4 extraction, correction factors, response matrices, and extraction closure tests are therefore blocked rather than silently omitted.

## Hadronic Diagnostic Object Definitions

The diagnostic event record is the reconstructed `t` tree event. The scalar visible-momentum proxy is the event-level sum of reconstructed particle `pmag` values. The other diagnostic variables are `nChargedHadrons`, `nParticle`, `missP`, `missPt`, `Thrust`, `Sphericity`, and `Aplanarity`.

Three hadronic diagnostic approaches were evaluated on the same data and MC samples. The final diagnostic selection is the stored archive `passesAll` flag because it preserves the ntuple production semantics. The explicit loose and tight selections are cross-checks whose thresholds are derived from quantiles of data events passing `passesAll`; they are not optimized to improve agreement with MC and are not measurement operating points.

| Selection | n charged min | visible momentum min [GeV] | missing momentum max [GeV] | missing transverse momentum max [GeV] | Threshold source |
| --- | --- | --- | --- | --- | --- |
| loose | 8 | 59.7 | 18.5 | 16.6 | quantiles of data events passing the archived `passesAll` flag |
| tight | 12 | 71.8 | 12.7 | 10.6 | quantiles of data events passing the archived `passesAll` flag |

## Approach Comparison

| Approach | Data selected | Data retention | MC selected | MC retention | Median chi2/ndf | Decision |
| --- | --- | --- | --- | --- | --- | --- |
| Archive `passesAll` | 2,889,543 | 94.72% | 731,006 | 94.74% | 10.5 | final diagnostic |
| Explicit loose | 2,855,325 | 93.60% | 724,091 | 93.84% | 7.98 | comparison only |
| Explicit tight | 2,179,204 | 71.44% | 557,772 | 72.29% | 7.82 | comparison only |

The comparison is meaningful only as a diagnostic selection study. The median chi2/ndf values summarize normalized data/MC shape differences across the diagnostic variables; they are not a goodness-of-fit for a physics measurement model.

## Cutflows

The archive cutflow is final-mask accounting, not a cumulative intersection of every available archive component flag. It ends with the exact stored `passesAll` plus finite-diagnostics mask used in the approach-comparison table, histograms, and variable-quality table. The available `passesNeuNch` flag is intentionally excluded from this final-mask cutflow because including it would define a stricter component-flag intersection rather than the stored archive sample used elsewhere.

Archive cutflow monotonicity: data **PASS**, MC **PASS**.

| Archive step | Data | MC |
| --- | --- | --- |
| All events | 3,050,610 | 771,597 |
| aftercut flag | 3,050,610 | 771,597 |
| charged-energy flag | 3,049,993 | 771,442 |
| track-multiplicity flag | 3,049,588 | 771,383 |
| sphericity-axis flag | 2,979,778 | 753,730 |
| missing-momentum flag | 2,902,788 | 734,040 |
| ISR flag | 2,889,824 | 731,029 |
| WW flag | 2,889,543 | 731,006 |
| stored passesAll + finite diagnostics | 2,889,543 | 731,006 |

Explicit loose cutflow monotonicity: data **PASS**, MC **PASS**.

| Explicit loose step | Data | MC |
| --- | --- | --- |
| All events | 3,050,610 | 771,597 |
| finite diagnostics | 3,050,610 | 771,597 |
| charged multiplicity | 3,021,668 | 766,415 |
| visible momentum | 2,966,274 | 752,857 |
| missing momentum | 2,869,504 | 727,611 |
| missing transverse momentum | 2,855,325 | 724,091 |

Explicit tight cutflow monotonicity: data **PASS**, MC **PASS**.

| Explicit tight step | Data | MC |
| --- | --- | --- |
| All events | 3,050,610 | 771,597 |
| finite diagnostics | 3,050,610 | 771,597 |
| charged multiplicity | 2,796,693 | 707,816 |
| visible momentum | 2,473,330 | 632,216 |
| missing momentum | 2,235,785 | 571,887 |
| missing transverse momentum | 2,179,204 | 557,772 |

## Variable-Quality Decisions

The table below uses the final diagnostic archive selection. Variables with poor normalized data/MC agreement are rejected as precision inputs and retained only as diagnostic plots. This prevents the hadronic diagnostic study from being mistaken for a validated correction chain.

| Variable | Data entries | MC entries | chi2/ndf | Quality | Decision |
| --- | --- | --- | --- | --- | --- |
| Charged hadron multiplicity | 2,889,543 | 731,006 | 25 | poor diagnostic modelling | reject as precision input; plot only as diagnostic |
| Particle multiplicity | 2,889,543 | 731,006 | 66.5 | poor diagnostic modelling | reject as precision input; plot only as diagnostic |
| Scalar visible momentum | 2,889,543 | 731,006 | 78.8 | poor diagnostic modelling | reject as precision input; plot only as diagnostic |
| Missing momentum | 2,889,543 | 731,006 | 6.62 | poor diagnostic modelling | reject as precision input; plot only as diagnostic |
| Missing transverse momentum | 2,889,543 | 731,006 | 4.2 | marginal diagnostic modelling | diagnostic only, not precision input |
| Thrust | 2,889,543 | 731,006 | 6.57 | poor diagnostic modelling | reject as precision input; plot only as diagnostic |
| Sphericity | 2,889,543 | 731,006 | 4.62 | marginal diagnostic modelling | diagnostic only, not precision input |
| Aplanarity | 2,889,543 | 731,006 | 14.5 | poor diagnostic modelling | reject as precision input; plot only as diagnostic |

## Figures

All Phase 3 data/MC ratio panels use a display-only sparse-bin policy: ratio points are omitted when either raw bin count is below 25 events or the relative ratio uncertainty exceeds 100%. The omitted bins remain included in the normalized spectra, chi2/ndf values, and machine-readable histogram outputs.

![Archive hadronic cutflow for the stored `passesAll` diagnostic mask. The sequence applies the component flags that remain cumulative with the stored final mask, then applies the exact `passesAll` plus finite-diagnostics mask used in the approach comparison and histograms. The available `passesNeuNch` component flag is not included in this final-mask cutflow because it defines a stricter component-flag intersection rather than the stored archive sample.](figures/archive_cutflow.pdf){#fig:phase3-archive-cutflow}

![N-1 distribution for the explicit loose diagnostic charged hadron multiplicity cut. All other explicit loose cuts are applied, and the plotted red line shows the minimum threshold derived from data events passing the archive flag. The plot motivates the cross-check selection only; it is not used to tune a precision measurement or assign a correction. The ratio panel omits sparse bins with fewer than 25 data or MC events, or with relative ratio uncertainty above 100%; those bins remain included in the normalized spectra.](figures/nminus1_charged_multiplicity.pdf){#fig:phase3-nminus1-charged-multiplicity}

![N-1 distribution for the explicit loose diagnostic missing momentum [GeV] cut. All other explicit loose cuts are applied, and the plotted red line shows the maximum threshold derived from data events passing the archive flag. The plot motivates the cross-check selection only; it is not used to tune a precision measurement or assign a correction. The ratio panel omits sparse bins with fewer than 25 data or MC events, or with relative ratio uncertainty above 100%; those bins remain included in the normalized spectra.](figures/nminus1_missing_momentum.pdf){#fig:phase3-nminus1-missing-momentum}

![N-1 distribution for the explicit loose diagnostic missing transverse momentum [GeV] cut. All other explicit loose cuts are applied, and the plotted red line shows the maximum threshold derived from data events passing the archive flag. The plot motivates the cross-check selection only; it is not used to tune a precision measurement or assign a correction. The ratio panel omits sparse bins with fewer than 25 data or MC events, or with relative ratio uncertainty above 100%; those bins remain included in the normalized spectra.](figures/nminus1_missing_transverse_momentum.pdf){#fig:phase3-nminus1-missing-transverse-momentum}

![N-1 distribution for the explicit loose diagnostic scalar visible momentum [GeV] cut. All other explicit loose cuts are applied, and the plotted red line shows the minimum threshold derived from data events passing the archive flag. The plot motivates the cross-check selection only; it is not used to tune a precision measurement or assign a correction. The ratio panel omits sparse bins with fewer than 25 data or MC events, or with relative ratio uncertainty above 100%; those bins remain included in the normalized spectra.](figures/nminus1_visible_momentum.pdf){#fig:phase3-nminus1-visible-momentum}

![Charged hadron multiplicity after the stored hadronic archive selection, normalized to unit area. The comparison is an archival data/MC diagnostic, not a correction or validation of the full Z-lineshape measurement. The normalized-shape chi2/ndf is 25.05, so the Phase 3 variable-quality decision is: reject as precision input; plot only as diagnostic. The ratio panel omits sparse bins with fewer than 25 data or MC events, or with relative ratio uncertainty above 100%; those bins remain included in the normalized spectra.](figures/selected_charged_multiplicity.pdf){#fig:phase3-selected-charged-multiplicity}

![Missing momentum after the stored hadronic archive selection, normalized to unit area. The comparison is an archival data/MC diagnostic, not a correction or validation of the full Z-lineshape measurement. The normalized-shape chi2/ndf is 6.62, so the Phase 3 variable-quality decision is: reject as precision input; plot only as diagnostic. The ratio panel omits sparse bins with fewer than 25 data or MC events, or with relative ratio uncertainty above 100%; those bins remain included in the normalized spectra.](figures/selected_missing_momentum.pdf){#fig:phase3-selected-missing-momentum}

![Sphericity after the stored hadronic archive selection, normalized to unit area. The comparison is an archival data/MC diagnostic, not a correction or validation of the full Z-lineshape measurement. The normalized-shape chi2/ndf is 4.62, so the Phase 3 variable-quality decision is: diagnostic only, not precision input. The ratio panel omits sparse bins with fewer than 25 data or MC events, or with relative ratio uncertainty above 100%; those bins remain included in the normalized spectra.](figures/selected_sphericity.pdf){#fig:phase3-selected-sphericity}

![Thrust after the stored hadronic archive selection, normalized to unit area. The comparison is an archival data/MC diagnostic, not a correction or validation of the full Z-lineshape measurement. The normalized-shape chi2/ndf is 6.57, so the Phase 3 variable-quality decision is: reject as precision input; plot only as diagnostic. The ratio panel omits sparse bins with fewer than 25 data or MC events, or with relative ratio uncertainty above 100%; those bins remain included in the normalized spectra.](figures/selected_thrust.pdf){#fig:phase3-selected-thrust}

![Scalar visible momentum after the stored hadronic archive selection, normalized to unit area. The comparison is an archival data/MC diagnostic, not a correction or validation of the full Z-lineshape measurement. The normalized-shape chi2/ndf is 78.81, so the Phase 3 variable-quality decision is: reject as precision input; plot only as diagnostic. The ratio panel omits sparse bins with fewer than 25 data or MC events, or with relative ratio uncertainty above 100%; those bins remain included in the normalized spectra.](figures/selected_visible_momentum.pdf){#fig:phase3-selected-visible-momentum}

![Hadronic diagnostic approach comparison using the same event-level variables for each approach. The vertical axis is the median normalized-shape chi2/ndf across the diagnostic variables, and the horizontal axis is the retained fraction of data events. The stored archive flag is kept as the final diagnostic selection because it reflects the ntuple production semantics, while the explicit selections are retained as feasibility cross-checks.](figures/selection_approach_comparison.pdf){#fig:phase3-selection-approach-comparison}

## Method Health Assessment

- Full four-channel extraction closure: **not applicable and blocked**. Required channel labels, lepton samples, and migration inputs are absent.
- Response matrix or correction factors: **not built**. Building them for the requested measurement would be unsupported by the available inputs.
- Hadronic diagnostic closure: **not claimed**. Data/MC shape plots and loose/tight comparisons are archival diagnostics only.
- Tautology check: **PASS for scope**. No luminosity, cross section, or lineshape parameter is derived from the same event counts being tested.
- Cutflow monotonicity: **PASS** for all reported archive and explicit diagnostic cutflows.
- Extraction convention requirements: blocked items are explicitly listed below instead of omitted.

| Convention requirement | Phase 3 status | Reason |
| --- | --- | --- |
| MC pseudo-data for Phase 4a | Blocked for full measurement | No four-channel efficiencies, labels, or luminosity inputs are available yet. |
| Fixed random seed | Not used in Phase 3 | No random subsampling or pseudo-data generation is performed. |
| Per-subperiod granularity | Partially prepared | Year and energy metadata are retained, but no per-period luminosity table is recovered. |
| Counting vs likelihood extraction | Blocked | No extraction is performed because the required channel counts and luminosity inputs are missing. |
| Efficiency binning and calibration | Blocked | Hadronic-only diagnostics do not define measurement efficiencies or scale factors. |
| Independent closure test | Not applicable to diagnostic scope | A closure test for the requested extraction would be tautological or impossible without labels and independent inputs. |
| Operating point stability | Diagnostic only | Loose and tight explicit selections test stability qualitatively, not as a measurement operating point. |
| Per-subperiod consistency | Diagnostic only | Data years are retained in JSON outputs; no extracted result exists to compare by subperiod. |

## Machine-Readable Outputs

- `phase3_selection/outputs/recovery_status.json`: local recovery checks, external-search status, candidate branches, and energy coverage summaries.
- `phase3_selection/outputs/strategy_blockers.json`: blocker status for the original measurement.
- `phase3_selection/outputs/hadronic_cutflows.json`: thresholds, selections, totals, and monotonic cutflow inputs.
- `phase3_selection/outputs/selection_comparison.json`: common figure-of-merit comparison for the diagnostic approaches.
- `phase3_selection/outputs/variable_quality.json`: final diagnostic variable-quality table.
- `phase3_selection/outputs/hadronic_histograms.npz`: histogram arrays used by the plotting script.
- `phase3_selection/outputs/figure_captions.json`: figure paths and draft captions.

## Code Reference

- `pixi run p3-recovery` writes recovery and blocker JSON outputs.
- `pixi run p3-diagnostics` writes hadronic diagnostic cutflows, comparison tables, variable quality, and histogram arrays.
- `pixi run p3-plots` writes Phase 3 figures and `figure_captions.json`.
- `pixi run p3-artifact` regenerates this artifact.
- `pixi run p3` runs the complete Phase 3 chain.
- `pixi run all` runs the reproducibility chain through Phase 3.

## Open Issues

- Recover inclusive/leptonic event samples or published per-channel counts by energy and period.
- Recover validated q qbar/e/mu/tau labels or an authoritative ALEPH archive PID/lepton-ID mapping.
- Recover an independent machine-readable luminosity and beam-energy table with uncertainties and correlations.
- Recover off-peak detector-level MC or a cited, validated acceptance-versus-energy correction before using the off-peak scan for measurements.
- If any of these inputs are recovered, revise and re-review the strategy before resuming the original full measurement.
