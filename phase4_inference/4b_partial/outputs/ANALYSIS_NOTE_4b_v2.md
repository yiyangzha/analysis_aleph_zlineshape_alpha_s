---
title: "ALEPH Z Lineshape and Thrust Readiness: Phase 4b 10% Validation"
author: "Phase 4b note writer"
date: "2026-05-23"
bibliography: references.bib
link-citations: true
---

## Abstract {-}

This Phase 4b analysis note documents the corrected-scope fixed-seed 10% partial-unblinding validation for an archived ALEPH Z-pole analysis. The fully independent four-channel reproduction remains blocked because the local archived files are hadronic aftercut ntuples, not inclusive e+e-, mu+mu-, tau+tau-, and hadronic channel samples. The active Phase 4b product is therefore a frozen Phase 4a expected thrust correction applied to a deterministic 10% archived-data validation split, plus split/yield diagnostics, covariance diagnostics, and the carried hadronic-lineshape readiness assessment. No full-data observed result, local `R_l`, local `N_nu`, local `R_l`-based alpha-s, count-derived luminosity, or local lepton-channel yield is presented.

The Phase 4b validation finding is not a pass. The regression update aligns the primary thrust comparison with Phase 1 D19 by using the fixed-seed `peak` partition as nominal and retaining `all_scan` as cross-check only. The primary peak corrected thrust comparison with the Phase 4a expected truth reference gives full-covariance chi2/ndf = 35.5490/9 = 3.9499, p = 4.77e-05, maximum absolute pull = 3.018, pull RMS = 1.618, and status `review_required_chi2_alarm`. Full-data Phase 4c remains blocked pending Phase 4b re-review PASS and explicit human approval after the validation alarm is resolved or formally regressed.

# Change Log {-}

**Phase 4b v2 (regression partition diagnostics, 2026-05-23)**
- Adds D19-aligned partition diagnostics for `peak`, `1994_near_peak`, `near_peak_side`, `low_scan`, `high_scan`, `off_peak_sideband`, and `all_scan`, using the same fixed-seed 10% event keys and selected-key digest as v1.
- Demotes scan-inclusive thrust to an explicit `all_scan` cross-check, adds peak/all-scan figures, partition chi2 summaries, covariance-component diagnostics, and whitened-residual decompositions.
- Records the no-tuning contract in prose and machine-readable metadata: no correction factor, covariance, systematic size, binning, or fit-range change was made after seeing the 10% data.
- Finds that `peak` and `1994_near_peak` still fail the predeclared chi2/p-value criteria, so the validation alarm is not cleared by scan aggregation alone and may require Phase 4a or Phase 3 regression after review.

**Phase 4b v1 (fixed-seed 10% validation, 2026-05-23)**
- Adds deterministic 10% partial-unblinding metadata from Phase 4b JSON: seed `2026052304`, selected-key digest, split counts, selected hadronic count, and blinding guard.
- Adds 10% corrected-thrust validation tables and figures while keeping the Phase 4a correction methodology frozen.
- Records the full-covariance corrected-thrust validation alarm as `review_required_chi2_alarm`; full-data unblinding remains blocked pending review PASS and human approval.
- Preserves corrected scope: no full-data observed result, local lepton-channel result, local `R_l`, local `N_nu`, local `R_l`-based alpha-s, or count-derived luminosity is quoted.

**Phase 4a v3 (corrected-scope review fixes, 2026-05-23)**
- Replaces the diagonal-only stress-test validation summary with reduced full-covariance chi2 values, pull RMS diagnostics, and an explicit overcoverage and resolving-power interpretation.
- Changes the NNLS alternative-method comparison to use statistical covariance independent of the correction-method outer-product uncertainty for pass/fail, while retaining the total-covariance value only as an uncertainty-budget diagnostic.
- Adds a documented published-thrust-reference recovery attempt, a complete D1-D21 commitment table, and figure-level/prose quarantine for the diagnostic plots with poor data/MC agreement.

**Phase 4a v2 (corrected scope, 2026-05-23)**
- Supersedes the stale Phase 4a v1 blocked-scope draft for corrected-scope note writing while preserving v1 as an audit artifact.
- Documents MC-only expected thrust correction and validation, hadronic lineshape readiness, and published-input `R_l` reference rows with D21 provenance labels.
- Keeps independent local e+e-, mu+mu-, tau+tau-, local `R_l`, local `N_nu`, local `R_l`-based `alpha_s(M_Z)`, observed-data results, and count-derived luminosity blocked.

**Phase 4a v1**
- Initial stale blocked-scope AN draft. It documented the earlier global-blocked interpretation before the corrected hadronic/thrust continuation scope was adopted.

# Introduction

The original analysis goal was to measure the Z lineshape parameters, the invisible-width neutrino count, and $\alpha_s(M_Z)$ from archived ALEPH data. The corrected scope separates what the local archive can support from what still requires unavailable external inputs. The provided files support hadronic selected-yield preparation, hadronic lineshape readiness work, detector-to-particle thrust correction studies, and published-input reference tables. They do not support an independent local four-channel event-count reproduction.

This distinction matters because the blocked and active branches use different evidence. The local archive has no validated local e+e-, mu+mu-, or tau+tau- event samples, no channel labels, and no validated compact-PID map. That blocks local `R_l`, local `Gamma_l`, local `N_nu`, and local `R_l`-based alpha-s. The hadronic/thrust branch is still active: the stored hadronic archive selection provides selected hadronic counts, and the 1994 local MC provides a near-peak detector-to-particle thrust response that can be tested with MC-only closure.

The thrust observable follows the standard event-shape definition of thrust and uses $\tau = 1 - T$ [@Farhi1977Thrust]. The Phase 1 corrected strategy adopted the event-shape method context from ALEPH and OPAL studies [@ALEPHQCD2004; @OPALEventShapes2005; @OPALEventShapesNNLO2011]. It also fixed a particle-level convention with stable particles at $c\tau > 10$ mm, using the cited Rivet analysis metadata as the threshold source [@RivetMCLeadJetUEInfo]. Phase 4a tests only the correction and validation chain; it does not quote a thrust-based $\alpha_s(M_Z)$ value because theory, hadronization/nonperturbative correction, fit range, and semantic validation remain incomplete.

# Data Samples

The data sample is the archived ALEPH reconstructed aftercut sample. The selected count in the table is the stored hadronic `passesAll` selection with finite `Energy`, `Thrust`, `nParticle`, and `nChargedHadrons` checks, as serialized in `phase3_selection/outputs/hadronic_yields_corrected_scope.json`. The local energy ranges and mapping residuals are from `hadronic_lineshape_status.json`, which records the preparation-only mapping between local energy metadata and the ALEPH Table 4 scan points [@ALEPHZedometry1999].

| Data file | Entries | Selected | Unselected | Local energy [GeV] | Published-input status | Provenance |
|---|---:|---:|---:|---:|---|---|
| 1992 merged | 551474 | 522526 | 28948 | 91.269997-91.276001 | Table 4 rows mapped; active luminosity not assigned | archived data |
| 1993 merged | 538601 | 510056 | 28545 | 89.377998-93.043999 | Table 4 rows mapped; exact period labels incomplete | archived data |
| 1994 P1 | 433947 | 411001 | 22946 | 91.143997-91.233002 | peak rows mapped; P-file labels incomplete | archived data |
| 1994 P2 | 447844 | 424139 | 23705 | 91.169998-91.217003 | peak rows mapped; P-file labels incomplete | archived data |
| 1994 P3 | 483649 | 458027 | 25622 | 91.143997-91.428001 | high-energy tail not resolved by period label | archived data |
| 1995 merged | 595095 | 563794 | 31301 | 89.417999-92.985001 | Table 4 rows mapped; exact period labels incomplete | archived data |
| Total | 3050610 | 2889543 | 161067 | 89.377998-93.043999 | preparation only | archived data |

: Data sample inventory and selected hadronic counts. The luminosity information is not used as an active normalization input at Phase 4a because the exact local period mapping, covariance activation, background inputs, and off-peak detector corrections are not complete. {#tbl:data-inventory}

The local MC is a 1994 detector-level sample at one reconstructed energy. It is useful for near-peak correction studies and MC-only split closure, but it cannot by itself model the full off-peak detector acceptance across the scan. The same MC provides the matched reconstructed `t` and truth `tgen` entries used for the Phase 4a thrust response.

| MC sample | Files | `t` entries | Selected finite pairs | Derivation pairs | Validation pairs | Energy [GeV] | Intended use |
|---|---:|---:|---:|---:|---:|---:|---|
| LEP1MC1994 aftercut | 40 | 771597 | 731006 | 365634 | 365372 | 91.199997 | near-peak thrust response and closure |

: MC sample inventory for the corrected Phase 4a thrust branch. The split and selected-pair counts come from `thrust_expected_result.json.split_summary`. {#tbl:mc-inventory}

The Phase 4a input provenance table is short because this subphase is intentionally narrow. It records the origin of every active input class and keeps published-input context distinct from local measurements.

| Input | Provenance | Machine-readable source |
|---|---|---|
| hadronic selected yields | archived data | `phase3_selection/outputs/hadronic_yields_corrected_scope.json` |
| hadronic efficiency candidates | MC | `phase3_selection/outputs/hadronic_efficiency_inputs_corrected_scope.json` |
| thrust response and correction | MC | `phase4_inference/4a_expected/outputs/results/thrust_expected_result.json` |
| ALEPH luminosity and beam-energy tables | published input | `phase4_inference/4a_expected/outputs/aleph_ep_99_104_inputs.json` |
| published cross-section ratio references | published ref | `phase4_inference/4a_expected/outputs/results/published_reference_quantities.json` |

: Input-provenance contract from `input_provenance.json`. The labels are part of the corrected-scope guard against treating published inputs as local measurements. {#tbl:input-provenance}

The scan-group inventory is preparation material for later hadronic lineshape work. It is not a final binning because the local energy metadata must still be matched to a reviewed luminosity/energy/covariance package.

| Local scan group | Selected | Unselected | Total | Provenance |
|---|---:|---:|---:|---|
| high_scan | 190301 | 11234 | 201535 | archived data |
| low_scan | 123613 | 6917 | 130530 | archived data |
| near_peak_side | 131391 | 7360 | 138751 | archived data |
| peak | 2444238 | 135556 | 2579794 | archived data |

: Coarse local scan-group selected-yield inventory from `hadronic_lineshape_status.json`. These counts are not luminosity-normalized and are not cross sections. {#tbl:scan-groups}

Phase 4b uses a deterministic partial-unblinding split rather than a mutable random sample. The split is fixed by seed `2026052304`, partial fraction 0.1, and hash method `blake2b_digest64_seed_file_entry_run_event`. The selected-key digest is `835d24b1caca6aa95fc5ad0ad5caa19c`, which is the reproducibility fingerprint for the retained 10% sample in `partial_split_manifest.json`. This split is a validation input only; it is not a luminosity estimator and it is not used to retune correction factors or systematic sizes.

| Phase 4b split quantity | Value | JSON source |
|---|---:|---|
| partial-unblinding seed | 2026052304 | `partial_split_manifest.json` |
| target fraction | 0.1 | `partial_split_manifest.json` |
| entries scanned | 3050610 | `partial_split_manifest.json.totals` |
| partial entries retained | 305413 | `partial_split_manifest.json.totals` |
| retained entry fraction | 0.100115 | `partial_split_manifest.json.totals` |
| selected hadronic count | 289131 | `partial_hadronic_yields.json.totals` |
| selected events inside tau bins | 289131 | `partial_thrust_data_result.json` |
| selected split pull | 0.346 | `partial_split_manifest.json.totals` |

: Fixed-seed Phase 4b partial-unblinding summary. The selected-key digest is `835d24b1caca6aa95fc5ad0ad5caa19c`; the full hash method is `blake2b_digest64_seed_file_entry_run_event`. {#tbl:partial-split-summary}

The file-level split fractions are all close to the predeclared 10% target. The largest selected-yield split pull has magnitude 1.573, so the split mechanics do not explain the corrected-thrust validation alarm discussed later. These rows are file-accounting diagnostics only and must not be converted into luminosities or cross sections.

| File | Entries | Partial entries | Partial fraction | Partial selected | Entry pull | Selected pull |
|---|---:|---:|---:|---:|---:|---:|
| LEP1Data1992 | 551474 | 54981 | 0.099698 | 52080 | -0.747 | -0.796 |
| LEP1Data1993 | 538601 | 54216 | 0.100661 | 51335 | 1.616 | 1.537 |
| LEP1Data1994P1 | 433947 | 43643 | 0.100572 | 41331 | 1.256 | 1.201 |
| LEP1Data1994P2 | 447844 | 44575 | 0.099532 | 42193 | -1.043 | -1.131 |
| LEP1Data1994P3 | 483649 | 48716 | 0.100726 | 46122 | 1.683 | 1.573 |
| LEP1Data1995 | 595095 | 59282 | 0.099618 | 56070 | -0.983 | -1.374 |

: File-level Phase 4b split diagnostics from `partial_split_manifest.json`. The pulls are binomial split checks, not physics residuals. {#tbl:partial-file-split}

<!-- COMPOSE: split-and-yield-validation -->
![Partial split fraction by file. The points show the deterministic fixed-seed 10% data fraction in each archived data file, with binomial uncertainties around the target fraction. Agreement with the target verifies the split mechanics and is not a physics result.](figures/partial_split_fraction_by_file.pdf){#fig:partial-split-fraction}

The scan-group diagnostic compares the 10% selected hadronic yield against the Phase 3 full-data selected-yield handoff scaled by the fixed fraction. This is an internal coverage check for the partial sample across the local scan groups. The near-peak-side row has the largest magnitude selected pull, -1.647, which is still a split diagnostic rather than a lineshape residual.

| Local scan group | Partial total | Partial selected | Expected selected | Selected pull |
|---|---:|---:|---:|---:|
| high_scan | 20143 | 19046 | 19030.1 | 0.121 |
| low_scan | 13139 | 12443 | 12361.3 | 0.775 |
| near_peak_side | 13724 | 12960 | 13139.1 | -1.647 |
| peak | 258407 | 244682 | 244423.8 | 0.551 |

: Phase 4b scan-group split diagnostics from `partial_hadronic_yields.json`. These counts validate the fixed split and do not define local cross sections. {#tbl:partial-scan-groups}

![Partial hadronic yields by scan group. The 10% selected yields are compared with the Phase 3 full-data selected-yield handoff scaled by the predeclared split fraction. These points validate the partial-unblinding split and do not form absolute cross sections or luminosities.](figures/partial_hadronic_yields_by_scan_group.pdf){#fig:partial-hadronic-yields}

The blinding guard is serialized separately so that the note, executor artifact, and reviewers share the same scope boundary. `full_unblinding_performed` is false, `phase4c_approval_required` is true, and the forbidden-output list explicitly includes the full-data corrected thrust distribution, local lepton-channel yields, local `R_l`, local `N_nu`, local `R_l`-based alpha-s, and count-derived luminosity. This guard is binding for the rest of the note.

| Blinding guard field | Value |
|---|---|
| fixed-seed 10% only | true |
| full unblinding performed | false |
| Phase 4c approval required | true |
| partial seed | 2026052304 |
| partial fraction | 0.1 |
| forbidden outputs absent | Phase 4c observed result; full-data corrected thrust distribution; local lepton-channel yields; local `R_l`; local `N_nu`; local `R_l`-based alpha-s; count-derived luminosity |

: Phase 4b blinding guard from `blinding_guard.json`. {#tbl:partial-blinding-guard}

The Phase 4b input provenance keeps the 10% archived data, Phase 4a MC correction, Phase 3 selected-yield handoff, and published reference context separated. The 10% data are used for validation diagnostics only; the Phase 3 selected-yield handoff is used only as a split-fraction expectation and not as luminosity. Published `R_l` and `N_nu` context remains external reference material and is not relabelled as a local measurement.

| Phase 4b input | Provenance | Role |
|---|---|---|
| 10% archived ALEPH hadronic data | measured_from_fixed_seed_archived_data | Phase 4b validation diagnostics only |
| Phase 4a thrust correction factors and covariance | measured_from_MC | detector correction and expected comparison reference |
| Phase 3 corrected-scope hadronic yields | measured_from_archived_data | split-fraction expectation only, not luminosity |
| published `R_l` and `N_nu` context | published_external_reference | context only; not a local measurement |

: Phase 4b input provenance from `partial_input_provenance.json`. {#tbl:partial-input-provenance}

<!-- FLAGSHIP -->
![Energy coverage of the archived ALEPH reconstructed data and local 1994 MC. The data contain off-peak scan metadata while the MC is concentrated at one near-peak reconstructed energy. This mismatch is why the local MC can support near-peak thrust response tests but not a scan-dependent lineshape detector correction on its own.](figures/energy_coverage.pdf){#fig:energy-coverage}

# Event Selection

The active local selection is the stored hadronic archive `passesAll` selection with finite event-level checks. This is not a newly optimized selection and is not tuned on the final observable. It preserves the semantics of the local aftercut ntuples, which is the conservative choice for an archival readiness analysis.

The lepton-channel gate remains blocked. The local files contain no data events passing a strict two-charged topology seed, no electron-PID seed, and no muon-PID seed. The MC `process` label is constant and cannot provide four-channel training labels. These facts block local independent e+e-, mu+mu-, tau+tau-, local `R_l`, local `N_nu`, and local `R_l`-based alpha-s.

| Seed or label diagnostic | Data count | MC count | Phase 4a interpretation |
|---|---:|---:|---|
| strict two charged | 0 | 19 | blocks basic local e+e-/mu+mu-like seed |
| low multiplicity | 15 | 13 | too sparse and unlabelled for channel counting |
| electron PID seed | 0 | 0 | no validated local electron channel |
| muon PID seed | 0 | 0 | no validated local muon channel |
| tau topology seed | 10607 | 1054 | diagnostic only without purity estimate |
| hadronic seed | 2889543 | 731006 | active hadronic selected-yield preparation |

: Blocked local lepton-channel evidence from `published_reference_quantities.json.blocked_local_branch_evidence`. The counts are evidence for scope, not final channel yields. {#tbl:blocked-lepton-evidence}

<!-- FLAGSHIP -->
![Charged hadron multiplicity in the reconstructed aftercut trees. The absence of a strict two-prong data population is the most direct local evidence that these files are hadronic-preselected rather than inclusive lepton-pair samples. The exploratory normalized-shape chi2/ndf is 36.092 in the Phase 2 machine-readable survey, so the plot also warns against treating multiplicity as a precision input without a correction program.](figures/charged_multiplicity.pdf){#fig:p2-charged-multiplicity}

![Total reconstructed particle multiplicity in the reconstructed aftercut trees. The low-multiplicity region is too sparse to support local e+e-, mu+mu-, or tau+tau- counting. The plot is included as lepton-blocker evidence and as a check that the local ntuples have the topology expected from a hadronic aftercut sample.](figures/particle_multiplicity.pdf){#fig:p2-particle-multiplicity}

These multiplicity figures are deliberately quarantined from the validation chain. The charged-multiplicity comparison has a large normalized-shape chi2/ndf and is used only to show that the local files have hadronic-aftercut topology and do not contain the strict two-prong population needed for local lepton-channel counting. The particle-multiplicity ratio panel uses a central display range so sparse low-multiplicity outliers do not compress the bins that can actually be visually assessed; the underlying all-bin chi2 values remain in the Phase 2 JSON and are not hidden by the plotting choice.

The archive cutflow closes the selected-count accounting. The final row matches the selected counts used in the Phase 3 corrected-scope JSON and in the Phase 4a readiness summaries.

| Archive step | Data count | MC count |
|---|---:|---:|
| All events | 3050610 | 771597 |
| aftercut flag | 3050610 | 771597 |
| charged-energy flag | 3049993 | 771442 |
| track-multiplicity flag | 3049588 | 771383 |
| sphericity-axis flag | 2979778 | 753730 |
| missing-momentum flag | 2902788 | 734040 |
| ISR flag | 2889824 | 731029 |
| WW flag | 2889543 | 731006 |
| stored passesAll + finite diagnostics | 2889543 | 731006 |

: Archive selection cutflow from `phase3_selection/outputs/hadronic_cutflows.json`. The final row is the local hadronic selected-yield definition used downstream. {#tbl:archive-cutflow}

<!-- FLAGSHIP -->
![Archive hadronic cutflow for the stored passesAll diagnostic mask. The sequence applies the component flags that remain cumulative with the stored final mask and ends at the exact final diagnostic count used in Phase 3 and Phase 4a. The closure of this accounting is a prerequisite for using the selected hadronic yield as a later lineshape input.](figures/archive_cutflow.pdf){#fig:archive-cutflow}

Phase 3 also compared the stored archive selection to explicit loose and tight diagnostic selections. The stored archive flag is retained because it reflects the ntuple production semantics, not because it minimizes a data/MC shape metric.

| Diagnostic approach | Data selected | Data retention | MC selected | MC retention | Median chi2/ndf | Decision |
|---|---:|---:|---:|---:|---:|---|
| Stored passesAll archive selection | 2889543 | 0.947202 | 731006 | 0.947394 | 10.536 | final diagnostic |
| Explicit loose hadronic diagnostic selection | 2855325 | 0.935985 | 724091 | 0.938432 | 7.977 | comparison only |
| Explicit tight hadronic diagnostic selection | 2179204 | 0.714350 | 557772 | 0.722880 | 7.815 | comparison only |

: Diagnostic selection comparison from `selection_comparison.json`. The chi2/ndf values summarize normalized-shape disagreement across diagnostics and are not a physics-model goodness-of-fit. {#tbl:selection-comparison}

![Hadronic diagnostic approach comparison using the same event-level variables for each approach. The stored archive flag is kept as the final diagnostic selection because it preserves the archive production semantics. The explicit selections remain useful cross-checks but are not promoted to measurement operating points.](figures/selection_approach_comparison.pdf){#fig:selection-comparison}

<!-- COMPOSE: 2x2 grid -->
![N-1 charged-multiplicity diagnostic for the explicit loose selection. All other loose diagnostic cuts are applied, and the threshold is taken from data events passing the archive flag. The figure documents a discarded comparison selection rather than defining the Phase 4a nominal selection.](figures/nminus1_charged_multiplicity.pdf){#fig:nminus1-charged}

![N-1 missing-momentum diagnostic for the explicit loose selection. The threshold line motivates the comparison-only selection and is not used to tune a final measurement. The ratio panel is a display diagnostic for data/MC shape differences under the cross-check selection.](figures/nminus1_missing_momentum.pdf){#fig:nminus1-missp}

![N-1 missing-transverse-momentum diagnostic for the explicit loose selection. This plot tests how a standard missing-momentum requirement behaves after the other loose cuts. The selected threshold remains a diagnostic cross-check input, not a Phase 4a correction or systematic variation.](figures/nminus1_missing_transverse_momentum.pdf){#fig:nminus1-misspt}

![N-1 visible-momentum diagnostic for the explicit loose selection. The broad data/MC differences motivate keeping visible momentum as a diagnostic rather than a precision input. The figure is retained because every discarded selection approach needs visual evidence in the AN.](figures/nminus1_visible_momentum.pdf){#fig:nminus1-visiblep}

<!-- COMPOSE: 3x2 grid -->
![Selected charged-hadron multiplicity after the stored archive selection. The Phase 3 normalized-shape chi2/ndf is 25.049, so the variable is rejected as an uncalibrated precision input. It remains useful as an event-topology diagnostic and lepton-blocker cross-check.](figures/selected_charged_multiplicity.pdf){#fig:selected-charged}

![Selected missing momentum after the stored archive selection. The Phase 3 normalized-shape chi2/ndf is 6.616, which is too large for precision use without calibration. The distribution is therefore used as a diagnostic input only.](figures/selected_missing_momentum.pdf){#fig:selected-missp}

![Selected sphericity after the stored archive selection. The Phase 3 normalized-shape chi2/ndf is 4.622 and the variable is labelled diagnostic only. This supports the decision to avoid building a data-tuned multivariate selection from mismodelled event-shape inputs.](figures/selected_sphericity.pdf){#fig:selected-sphericity}

![Selected thrust after the stored archive selection. The Phase 3 normalized-shape chi2/ndf is 6.572, which is a warning for direct detector-level data/MC comparison. The corrected thrust branch addresses this by using MC response correction and MC-only closure before any observed-data result.](figures/selected_thrust.pdf){#fig:selected-thrust}

![Selected scalar visible momentum after the stored archive selection. The Phase 3 normalized-shape chi2/ndf is 78.811, the largest selected-variable diagnostic listed in the Phase 3 quality table. The distribution is retained in the AN to show why no ad hoc visible-momentum scale factor is introduced.](figures/selected_visible_momentum.pdf){#fig:selected-visiblep}

# Corrections and Unfolding

The corrected Phase 4a thrust branch is a detector-to-particle correction readiness study. It uses reconstructed detector-level thrust from the local `t/Thrust` branch and particle-level thrust from matched MC truth. The observable is $\tau = 1 - T$ with a normalized particle-level density. Phase 4a uses MC-only pseudo-data: the derivation half of the MC defines correction factors and the statistically independent validation half tests closure.

The thrust definition is

$$
T =
\max_{\hat{n}}
\frac{\sum_i |\vec{p}_i \cdot \hat{n}|}{\sum_i |\vec{p}_i|},
\qquad
\tau = 1 - T .
$$ {#eq:thrust-definition}

The primary correction is an OPAL-style bin-by-bin correction for the normalized $\tau$ distribution [@OPALEventShapes2005; @OPALEventShapesNNLO2011]. For particle-level bin $i$ and detector-level bin $i$, the correction factor is

$$
C_i =
\frac{N^{\text{truth, deriv}}_i}
     {N^{\text{reco, deriv}}_i}.
$$ {#eq:correction-factor}

The corrected validation-half pseudo-data counts are

$$
\widehat{N}^{\text{truth}}_i =
C_i\,N^{\text{reco, val}}_i .
$$ {#eq:corrected-counts}

The normalized density is computed after correction:

$$
y_i =
\frac{\widehat{N}^{\text{truth}}_i}
     {\Delta\tau_i \sum_j \widehat{N}^{\text{truth}}_j}.
$$ {#eq:normalized-density}

This ordering is important. Normalizing before the correction would introduce a constraint and bin correlations before the correction factors are applied. Phase 4a normalizes after correction, then propagates the covariance of the normalized density. Because the normalized density integrates to unity, the full covariance is singular by construction and chi2 calculations use a reduced covariance with the final bin removed.

For bootstrap-like replicas $r$ of the corrected density vector $\mathbf{y}^{(r)}$, the statistical covariance is

$$
C^{\text{stat}}_{ij} =
\frac{1}{N_{\text{rep}} - 1}
\sum_{r=1}^{N_{\text{rep}}}
\left(y^{(r)}_i - \bar{y}_i\right)
\left(y^{(r)}_j - \bar{y}_j\right).
$$ {#eq:stat-covariance}

The total covariance used for the Phase 4a corrected distribution adds the propagated statistical covariance and the included systematic components:

$$
C^{\text{tot}} =
C^{\text{stat}} +
\Delta^{\text{method}}\left(\Delta^{\text{method}}\right)^T +
\Delta^{\text{truth}}\left(\Delta^{\text{truth}}\right)^T .
$$ {#eq:total-covariance}

The response-matrix cross-check solves a non-negative least-squares problem using the response matrix $R_{ki} = P(\text{reco bin } k \mid \text{truth bin } i)$:

$$
\widehat{\mathbf{n}}_{\text{NNLS}} =
\arg\min_{\mathbf{x} \ge 0}
\left\|R\mathbf{x} - \mathbf{n}_{\text{reco}}\right\|_2^2 .
$$ {#eq:nnls}

The response diagonal fraction is 0.588961, so the matrix is not diagonal enough to ignore migrations. It is still usable for a method cross-check because every truth column is normalized and the NNLS residual norm is zero in the serialized validation result. The broad migration structure is why the AN keeps the response matrix, covariance matrix, and cross-check figures in the main methodology.

<!-- FLAGSHIP -->
![Thrust response matrix. The matrix is derived from the MC-only Phase 4a split using reconstructed detector-level thrust and matched `tgen` particle-level thrust, with each particle-level column normalized to unit probability. The diagonal fraction is 0.588961, so bin migration is visibly important and the response-matrix cross-check remains mandatory before any data result.](figures/thrust_response_matrix.pdf){#fig:thrust-response}

![Thrust correction factors. The bin-by-bin factors use the derivation half of the MC sample and are shown with finite-MC uncertainties propagated from detector and particle counts. They were derived and validated before partial unblinding; Phase 4b applies them unchanged to the fixed-seed 10% validation split.](figures/thrust_correction_factors.pdf){#fig:thrust-corrections}

Phase 4b does not change the correction definition, correction factors, response matrix, or systematic covariance after seeing the 10% data split. The frozen Phase 4a correction factors are applied to the fixed-seed detector-level selected data counts from `partial_thrust_data_result.json`:

$$
\widehat{N}^{\text{truth, 10\%}}_i =
C_i^{\text{Phase 4a}}\,
N^{\text{reco, 10\%}}_i .
$$ {#eq:partial-corrected-counts}

The Phase 4b corrected density is then normalized with @eq:normalized-density and compared with the Phase 4a expected truth density using the carried diagnostic covariance. This is a partial-unblinding validation of data readiness, not a final observed particle-level thrust result. The 10% data are not used to resize any systematic, modify binning, change the fit range, or quote $\alpha_s(M_Z)$.

# Systematic Uncertainties

The Phase 4a systematic program is intentionally limited to the MC-only expected thrust correction. It does not invent line-shape backgrounds, luminosity, beam-energy, hadronization, or perturbative theory systematics before those inputs are active. Every source in `thrust_systematics.json` receives its own subsection below, with physical origin, evaluation method, numerical impact, and interpretation.

The summary budget is expressed as density impact, not alpha-s impact, because $\alpha_s(M_Z)$ is not quoted in Phase 4a. The correction-method component is included in the total covariance as an outer product. The stress non-closure row is kept as validation-only and is not added to the total covariance.

| Source | Status | Variation source | Max abs density impact | Interpretation |
|---|---|---|---:|---|
| MC statistical uncertainty | propagated | event-category bootstrap equivalent | 0.056579 | finite MC correction uncertainty |
| Correction method | propagated as outer product | bin-by-bin minus NNLS density | 0.138547 | method dependence included in total covariance |
| Truth-tree semantics | candidate blocker; final alpha-s not quoted | matched `tgenBefore` minus `tgen` density | 0.000000 | zero measured impact but semantic blocker |
| Stress non-closure | validation only; not in total covariance | graded deformation closure residuals | 0.043369 | resolving-power diagnostic only |

: Phase 4a thrust systematic and validation-impact summary from `thrust_systematics.json`. The values are density impacts in the normalized $\tau$ spectrum. {#tbl:systematics-summary}

<!-- FLAGSHIP -->
![Thrust systematic impact summary. The curves show measured per-bin impacts from MC statistics, correction-method comparison, truth-tree semantics, and stress non-closure diagnostics. The truth-tree semantic impact is zero in this matched-MC comparison, but the semantic source remains a blocker for final alpha-s because the branch definitions are not documented.](figures/thrust_systematic_impacts.pdf){#fig:systematic-impacts}

## MC Statistical Uncertainty

The physical origin of this source is finite MC statistics in the derivation and validation samples. The same local MC sample supplies detector-level and truth-level binned counts, so finite bin occupancies propagate into the correction factors and into the normalized corrected density. This is an ordinary counting/statistical uncertainty, not a model envelope.

The evaluation method in `thrust_systematics.json` is an event-category bootstrap equivalent to event-level resampling for this binned correction chain. The propagated impact is a per-bin density uncertainty. The largest absolute density impact is 0.056579, occurring in the high-rate low-$\tau$ region where the density itself is largest.

The interpretation is that MC statistics are subdominant to the correction-method difference in this Phase 4a setup. Increasing the detector-simulated MC size or merging bins in sparse regions would reduce this component. It remains included in the total covariance because it is a genuine uncertainty in the correction chain.

## Correction Method

The physical origin of this source is dependence on the detector-correction method. A bin-by-bin correction assumes the MC response adequately maps each reconstructed bin to the corresponding particle-level bin, while an NNLS response inversion uses the full migration matrix. The difference between the two methods tests whether the chosen correction is sensitive to off-diagonal migration.

The evaluation method is the measured difference between the corrected bin-by-bin density and the NNLS response-matrix density. The per-bin shift vector is serialized in both `thrust_systematics.json` and `thrust_validation.json`. The largest absolute density impact is 0.138547.

This source is propagated as an outer-product component in the total covariance. It is the largest Phase 4a density-impact source. Its dominance is physically plausible because the response diagonal fraction is 0.588961; a nontrivial response migration leaves visible method dependence even when both methods pass the MC-only cross-check.

## Truth-Tree Semantics

The physical origin of this source is the unresolved semantic mapping between the local truth trees and the Phase 1 D19 particle-level definition. The strategy requires stable particles, neutrino and photon inclusion, an ISR/FSR convention, and a stable-particle lifetime threshold. The local branches `tgen` and `tgenBefore` can be matched, but their exact archive-level definitions are not documented at the level needed for a final alpha-s extraction.

The evaluation method compares the matched `tgenBefore` and `tgen` truth densities in the validation half. The matched validation-pair fraction is 1.0, the number of matched validation pairs is 365372, and the maximum absolute density shift is 0.000000. Numerically, this MC comparison has zero measured density impact.

The interpretation is deliberately conservative. A zero measured density shift in this comparison does not prove that either branch implements the D19 particle-level semantics. It only shows that, for matched selected validation pairs and the current bins, the two serialized truth-density choices agree. The source remains a semantic blocker for final thrust-based $\alpha_s(M_Z)$ until the branch definitions are documented or a validated external particle-level implementation is used.

## Stress Non-Closure

The physical origin of this source is possible prior-shape dependence. Bin-by-bin correction factors are derived from the nominal MC shape; if the true data shape differs substantially, the correction can leave residual non-closure. A graded stress test measures the resolving power of the correction without pretending that a deformation envelope is a final systematic model.

The stress-test weight formula serialized in `thrust_validation.json` is

$$
w(\tau) =
1 +
a\,
\frac{\tau - \langle\tau\rangle}
     {\max |\tau - \langle\tau\rangle|},
$$ {#eq:stress-weight}

where $a$ is the stress amplitude. Phase 4a tested amplitudes 0.05, 0.10, 0.20, and 0.50. The largest absolute residual density impact over these tests is 0.043369.

This source is validation-only in Phase 4a and is not added to the total covariance. That choice is appropriate because the graded deformation is not a measured or published uncertainty on the true data shape. It is instead a closure stress test showing the range of shape deformations for which the nominal correction still passes.

## Completeness Versus Conventions

The corrected thrust branch activates the unfolding conventions. The hadronic lineshape and published-input `R_l` context touch extraction conventions, but no final extraction is quoted at Phase 4a.

| Requirement/source | Conventions | Reference practice | Phase 4a status |
|---|---|---|---|
| particle-level definition | required by unfolding | ALEPH/OPAL event-shape references define corrected hadron-level targets | defined by D19, semantic validation still open |
| correction method | required by unfolding | OPAL uses bin-by-bin correction with response checks | bin-by-bin primary implemented |
| independent closure | required | split or independent MC validation needed | even/odd split closure implemented |
| stress tests | required | shape dependence tested in reference-style studies | four graded tests implemented |
| covariance matrix | required | normalized event-shape covariance used in OPAL fits | covariance serialized and PSD-checked |
| alternative method | required | response/matrix cross-check expected | NNLS cross-check implemented |
| hadronization/nonperturbative model | required before alpha-s | OPAL uses generator alternatives | not implemented; alpha-s unquoted |
| perturbative theory and fit range | required before alpha-s | OPAL 2011 uses NNLO/NNLO+NLLA fit policy | not implemented; alpha-s unquoted |
| local `R_l` extraction | extraction convention if recovered | ALEPH/LEP use channel-corrected ratios | blocked locally |
| count-derived luminosity | forbidden by anti-tautology guard | ALEPH uses independent luminosity system | not used |

: Convention and reference-completeness table. Missing final alpha-s and lineshape sources are recorded as limitations rather than replaced with arbitrary variations. {#tbl:conventions}

# Statistical Method and Validation

The primary validation statistic is a full-covariance chi2 on the reduced normalized-density vector. The final bin is dropped because the normalized-density covariance has a unit-area constraint. Diagonal chi2 is reported only as a diagnostic.

$$
\chi^2 =
\left(\mathbf{d}_{\text{red}} - \mathbf{m}_{\text{red}}\right)^T
\left(C^{\text{red}}\right)^{-1}
\left(\mathbf{d}_{\text{red}} - \mathbf{m}_{\text{red}}\right).
$$ {#eq:chi2}

The split closure compares the corrected validation-half pseudo-data with the validation-half truth distribution. It is the key MC-only Phase 4a validation because the derivation and validation halves are statistically independent. The validation passes with full-covariance chi2 7.183 for 9 degrees of freedom, chi2/ndf 0.798, and p-value 0.618. The diagonal diagnostic gives chi2 5.840 for 9 degrees of freedom and p-value 0.756.

![Split-sample thrust closure pulls. Pulls compare the corrected validation-half pseudo-data with validation truth using the normalized-density statistical covariance. The pull range is from −1.589 to 1.243, so no bin exceeds the usual two-sigma diagnostic threshold.](figures/thrust_closure_pulls.pdf){#fig:closure-pulls}

The NNLS alternative method is a response-matrix cross-check. The pass/fail comparison now uses the reduced statistical covariance, which is independent of the correction-method outer product constructed from the same NNLS-minus-bin-by-bin shift. With this non-circular covariance the cross-check gives chi2 14.440 for 9 degrees of freedom, chi2/ndf 1.604, and p-value 0.108. This is a materially stronger validation statement than the total-covariance comparison: the NNLS method is not algebraically guaranteed to pass, yet it remains compatible with the bin-by-bin result at Phase 4a precision.

The previous total-covariance number is retained only as an uncertainty-budget diagnostic. Using the total covariance gives chi2 0.935 for 9 degrees of freedom and p-value 0.999573, but that covariance contains the correction-method outer product by construction. It is therefore useful for showing that the method-difference component has been included in the budget, not for deciding whether the alternative method independently validates the primary correction.

The covariance diagnostics are also acceptable at Phase 4a readiness depth. The full statistical normalized-density covariance has rank 9 because of the normalization constraint, with a smallest eigenvalue compatible with zero at −6.01e-20 and positive-eigenvalue condition number 1173.103. The reduced total covariance used for chi2 is positive semidefinite with rank 9 and positive-eigenvalue condition number 14373.055.

![Thrust total covariance correlation. The matrix visualizes the normalized-density covariance after adding the measured correction-method and truth-semantics components. The normalization constraint produces strong correlations, which is why validation uses the reduced full covariance rather than a diagonal-only approximation.](figures/thrust_covariance_correlation.pdf){#fig:covariance-correlation}

The stress tests apply the weight in @eq:stress-weight to the validation truth shape and then run the nominal correction. All four tested amplitudes pass using the reduced full-covariance chi2. The tests characterize method resolving power; they are not an observed-data comparison.

| Stress amplitude | Full-cov chi2 | NDF | Chi2/ndf | p-value | Pull RMS | Max abs pull | Verdict |
|---:|---:|---:|---:|---:|---:|---:|---|
| 0.05 | 3.279 | 9 | 0.364 | 0.952 | 0.594 | 1.161 | pass |
| 0.10 | 3.339 | 9 | 0.371 | 0.949 | 0.596 | 1.143 | pass |
| 0.20 | 3.465 | 9 | 0.385 | 0.943 | 0.602 | 1.109 | pass |
| 0.50 | 3.847 | 9 | 0.427 | 0.921 | 0.615 | 1.030 | pass |

: Graded stress-test validation from `thrust_validation.json`. The p-values use the reduced full covariance; diagonal chi2 values are serialized as diagnostic-only quantities. {#tbl:stress-tests}

The pull RMS values are all below 0.7, so the stress tests are overcovered. The serialized coverage diagnostics identify the correction-factor uncertainty as the largest reduced covariance trace component for all four amplitudes. This is physically plausible for the current bin-by-bin correction: the stress tests deform the validation truth smoothly while reusing correction factors derived from the independent half, and the finite-MC uncertainty on those factors is large enough to cover most of the deformation residuals. The practical consequence is a resolving-power limitation: Phase 4a can demonstrate that large smooth tilts do not break the correction chain, but it cannot claim sensitivity to few-percent smooth shape differences once the full validation covariance is included.

| Stress amplitude | Diagonal chi2 | Diagonal p-value | Dominant variance component | Interpretation |
|---:|---:|---:|---|---|
| 0.05 | 3.172 | 0.957 | correction factor uncertainty | diagnostic-only overcoverage check |
| 0.10 | 3.200 | 0.956 | correction factor uncertainty | diagnostic-only overcoverage check |
| 0.20 | 3.259 | 0.953 | correction factor uncertainty | diagnostic-only overcoverage check |
| 0.50 | 3.406 | 0.946 | correction factor uncertainty | diagnostic-only overcoverage check |

: Stress-test diagnostic decomposition. These diagonal p-values are not used for pass/fail; they remain in the note to make the overcoverage source auditable. {#tbl:stress-diag}

![Thrust stress-test diagnostics. The points summarize the 5%, 10%, 20%, and 50% truth-shape deformations applied to the validation half before correction. The tests show that the nominal correction recovers the deformed validation truth within the Phase 4a diagnostic criteria.](figures/thrust_stress_tests.pdf){#fig:stress-tests}

## Phase 4b 10% Data Validation

Phase 4b adds a fixed-seed 10% partial-data validation without changing the Phase 4a expected model. The regression update does not change the split: seed `2026052304`, fraction 0.1, hash method `blake2b_digest64_seed_file_entry_run_event`, and selected-key digest `835d24b1caca6aa95fc5ad0ad5caa19c` are unchanged. The change is in the diagnostic scope: the primary validation is now the D19-aligned `peak` partition, while `all_scan` is retained as cross-check only until scan-dependent response closure exists.

| Partition | Role | Selected | Tau in bins | Primary | Cross-check only |
|---|---|---:|---:|---|---|
| peak | primary | 244682 | 244682 | true | false |
| 1994 near peak | response matched | 129040 | 129040 | false | false |
| near peak side | off peak | 12960 | 12960 | false | false |
| low scan | off peak | 12443 | 12443 | false | false |
| high scan | off peak | 19046 | 19046 | false | false |
| off peak sideband | off peak combined | 44449 | 44449 | false | false |
| all scan | cross-check only | 289131 | 289131 | false | true |

: Fixed-seed Phase 4b thrust partitions from `partial_thrust_partition_diagnostics.json`. All rows use the same already-unblinded 10% event keys; no new random split and no full-data access are introduced. {#tbl:partial-thrust-partitions}

| No-tuning contract item | Value |
|---|---|
| binning or fit range changed after 10% data | false |
| correction factors retuned after 10% data | false |
| covariance resized after 10% data | false |
| systematic sizes changed after 10% data | false |

: Phase 4b no-tuning contract from `partial_thrust_partition_diagnostics.json`. The partition diagnostics localize the alarm; they do not authorize data-driven retuning. {#tbl:partial-no-tuning}

The selected detector-level peak thrust distribution is first compared with the Phase 4a validation-half reconstructed MC density. This detector-level comparison is not used as the sole pass/fail test because it is a diagnostic for visible shape differences before the correction, but it is now matched to the same peak scope as the nominal corrected comparison.

![Primary peak detector-level thrust data and MC comparison. The upper panel compares the fixed-seed 10% peak-partition data tau distribution with the Phase 4a validation-half reconstructed MC shape, and the lower panel shows the data-to-MC ratio. The MC is single-energy near-peak simulation, so this is the D19-aligned detector diagnostic.](figures/partial_detector_thrust_data_mc_ratio.pdf){#fig:partial-detector-thrust-ratio}

The primary Phase 4b validation statistic compares the corrected peak 10% data density with the Phase 4a expected truth density using the full diagnostic covariance and the same reduced-vector chi2 convention as @eq:chi2. The result is still a validation alarm: full-covariance chi2/ndf = 35.5490/9 = 3.9499, p = 4.77e-05, maximum absolute pull = 3.018, pull RMS = 1.618, and status `review_required_chi2_alarm` in `partial_validation_comparisons.json`. This is not a passed validation and must be reviewed before any full-data unblinding.

The secondary peak comparison to the Phase 4a corrected expected density is also poor: full-covariance chi2/ndf = 44.5601/9 = 4.9511 with p = 1.11e-06. Both comparisons use full covariance; diagonal-only comparisons are not promoted to pass/fail status. The threshold note in the JSON states that threshold crossings are validation findings, not reasons to tune the correction.

| Phase 4b comparison | Chi2 | NDF | Chi2/NDF | p-value | Status |
|---|---:|---:|---:|---:|---|
| peak corrected 10% data vs Phase 4a truth | 35.5490 | 9 | 3.9499 | 4.77e-05 | `review_required_chi2_alarm` |
| peak corrected 10% data vs Phase 4a corrected expected | 44.5601 | 9 | 4.9511 | 1.11e-06 | computed |
| all_scan corrected 10% data vs Phase 4a truth | 34.8006 | 9 | 3.8667 | 6.46e-05 | `review_required_chi2_alarm` |
| Phase 4a split-closure reference | 7.1827 | 9 | 0.7981 | 0.618 | computed |

: Phase 4b corrected-thrust validation comparisons from `partial_validation_comparisons.json`. The first row is the primary 10% validation finding after D19 scope alignment, while the all-scan row is cross-check only. {#tbl:partial-validation-comparisons}

| Partition | Chi2 | NDF | Chi2/NDF | p-value | Pull RMS | abs pull > 2 | abs pull > 3 | Status |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| peak | 35.549 | 9 | 3.9499 | 4.766e-05 | 1.618 | 2 | 1 | chi2 alarm |
| 1994 near peak | 38.1435 | 9 | 4.2382 | 1.643e-05 | 1.675 | 3 | 0 | chi2 alarm |
| near peak side | 14.3295 | 9 | 1.5922 | 0.1111 | 1.219 | 1 | 0 | pass |
| low scan | 4.96133 | 9 | 0.55126 | 0.8377 | 0.749 | 0 | 0 | pass |
| high scan | 24.2078 | 9 | 2.6898 | 0.003985 | 1.526 | 4 | 0 | p-value alarm |
| off peak sideband | 15.6796 | 9 | 1.7422 | 0.07388 | 1.188 | 1 | 0 | pass |
| all scan | 34.8006 | 9 | 3.8667 | 6.461e-05 | 1.574 | 2 | 0 | chi2 alarm |

: Partitioned Phase 4b thrust validation diagnostics from `partial_validation_comparisons.json`. The peak and 1994 near-peak failures show that the regression is not cleared by demoting the scan-inclusive aggregate alone. {#tbl:partial-partition-validation}

![Partitioned thrust chi2 summary. The markers show full-covariance chi2/ndf for the fixed-seed 10% peak, 1994 near-peak, off-peak, and all-scan partitions. The primary peak and all-scan cross-check are distinguished so the D19 scope is visible at review.](figures/partial_partition_chi2_summary.pdf){#fig:partial-partition-chi2}

The covariance used for the primary comparison is the sum of the 10% peak data statistical covariance after applying the frozen correction factors and the Phase 4a expected-model covariance. The normalized-density covariance is singular by construction, so the reduced chi2 drops the final tau bin. The reduced total covariance is positive semidefinite with rank 9 and positive-eigenvalue condition number 8005.387.

| Covariance matrix | Rank | Min eig. | Max eig. | Condition number | PSD |
|---|---:|---:|---:|---:|---|
| data stat | 9 | 3.148e-20 | 0.002804 | 883.427 | true |
| Phase 4a model | 9 | -9.978e-20 | 0.036599 | 10344.300 | true |
| total | 9 | 7.598e-21 | 0.038820 | 5762.883 | true |
| total reduced | 9 | 4.849e-06 | 0.038820 | 8005.387 | true |

: Phase 4b covariance diagnostics from `partial_covariance_diagnostics.json`. Small negative eigenvalues in the singular normalized covariances are numerical zero within the serialized PSD tolerance. {#tbl:partial-covariance-diagnostics}

![Primary peak partial thrust covariance correlation. The matrix shows the total diagnostic correlation used for the peak corrected-thrust comparison after adding data statistics and Phase 4a expected-model covariance. The unit-area normalization constraint is handled by dropping the final bin for chi2 calculations.](figures/partial_covariance_correlation.pdf){#fig:partial-covariance-correlation}

The covariance-component diagnostics below are diagnostics only. They decompose the primary peak residual with data-stat-only, Phase 4a-model-only, and total covariance choices; they do not redefine the pass/fail statistic. Both individual covariance components under-cover the peak residual on their own, and the total covariance remains outside the predeclared Phase 4b validation criterion.

| Component | Chi2 | NDF | Chi2/NDF | p-value | Trace fraction |
|---|---:|---:|---:|---:|---:|
| data_stat_only | 84.3691 | 9 | 9.3743 | 2.18e-14 | 0.1455 |
| phase4a_model_only | 78.5289 | 9 | 8.7254 | 3.17e-13 | 0.8545 |
| total | 35.5490 | 9 | 3.9499 | 4.77e-05 | 1.0000 |

: Covariance-component diagnostics for the primary peak Phase 4b comparison. These rows are localization diagnostics and do not replace the frozen total-covariance validation statistic. {#tbl:partial-covariance-components}

| Mode | Eigenvalue | Whitened residual | Chi2 contribution |
|---|---:|---:|---:|
| 3 | 0.0007044 | -3.245 | 10.53 |
| 4 | 0.001543 | -2.768 | 7.662 |
| 2 | 0.0003372 | 2.333 | 5.444 |
| 7 | 0.003903 | 2.287 | 5.229 |
| 1 | 0.0001082 | -1.632 | 2.664 |

: Dominant reduced-covariance eigenmode residuals for the primary peak Phase 4b comparison. The leading mode exceeds three whitened standard deviations, reinforcing that the corrected peak discrepancy is not only an all-scan aggregation effect. {#tbl:partial-eigenmodes}

![Primary peak whitened residuals. The bars show the reduced-covariance eigenmode residuals for the peak corrected-thrust comparison with the Phase 4a expected truth reference. This decomposes the failing chi2 without changing correction factors, binning, or covariance sizes.](figures/partial_whitened_residuals_peak.pdf){#fig:partial-whitened-peak}

![All-scan whitened residuals. The bars show the reduced-covariance eigenmode residuals for the scan-inclusive cross-check against the Phase 4a expected truth reference. This is diagnostic only and remains separate from the D19-aligned primary validation.](figures/partial_whitened_residuals_all_scan.pdf){#fig:partial-whitened-all-scan}

# Results

Phase 4a produced an MC-only expected thrust correction and readiness result. Phase 4b adds a fixed-seed 10% data diagnostic, but it still does not produce a full observed ALEPH data result. The first table below is the frozen Phase 4a validation-half pseudo-data result compared to validation truth; the second table is the Phase 4b 10% corrected-thrust validation diagnostic.

| Tau bin | Center | Correction | Corr. unc. | Corrected density | Total unc. | Validation truth density |
|---|---:|---:|---:|---:|---:|---:|
| 0.00-0.02 | 0.010 | 0.592465 | 0.003413 | 6.572774 | 0.093945 | 6.586027 |
| 0.02-0.04 | 0.030 | 1.087234 | 0.004661 | 15.655378 | 0.149655 | 15.652814 |
| 0.04-0.06 | 0.050 | 1.117791 | 0.006506 | 8.496440 | 0.068096 | 8.491072 |
| 0.06-0.08 | 0.070 | 1.127109 | 0.008403 | 5.199109 | 0.045020 | 5.188548 |
| 0.08-0.10 | 0.090 | 1.129826 | 0.010200 | 3.515150 | 0.048217 | 3.537217 |
| 0.10-0.12 | 0.110 | 1.129170 | 0.012032 | 2.513273 | 0.053284 | 2.557120 |
| 0.12-0.16 | 0.140 | 1.145574 | 0.010718 | 1.664550 | 0.015304 | 1.649620 |
| 0.16-0.20 | 0.180 | 1.146211 | 0.013828 | 1.016888 | 0.013525 | 1.001377 |
| 0.20-0.30 | 0.250 | 1.158760 | 0.013259 | 0.461995 | 0.004571 | 0.460490 |
| 0.30-0.50 | 0.400 | 1.278517 | 0.037210 | 0.037503 | 0.001018 | 0.038276 |

: MC-only expected thrust correction table from `thrust_expected_result.json`. The total uncertainty is the square root of the diagonal of `total_covariance_density`. {#tbl:thrust-results}

<!-- FLAGSHIP -->
![Corrected expected thrust distribution. The corrected validation-half MC pseudo-data are compared with the statistically independent validation truth distribution using the total preparation covariance. Agreement in this figure is a closure diagnostic, not an observed ALEPH data result.](figures/thrust_expected_distribution.pdf){#fig:expected-thrust}

The primary 10% corrected-thrust diagnostic uses the same $\tau$ binning and frozen correction factors, but the v2 table is explicitly the D19-aligned `peak` partition. The corrected density column is from `partial_thrust_data_result.json`, and the difference and pulls are from `partial_validation_comparisons.json` against the Phase 4a expected truth reference. The largest pull occurs in the 0.16-0.20 bin and exceeds three standard deviations; the review finding remains based on the full-covariance chi2, not on any single bin alone.

| Tau bin | Center | Reco count | Corrected 10% density | Data - expected truth | Pull | Detector data/MC |
|---|---:|---:|---:|---:|---:|---:|
| 0.00-0.02 | 0.010 | 54016 | 6.53964 | -0.04639 | -0.474 | 0.99518 |
| 0.02-0.04 | 0.030 | 71621 | 15.9123 | 0.25945 | 1.649 | 1.0166 |
| 0.04-0.06 | 0.050 | 37687 | 8.60837 | 0.11729 | 1.484 | 1.0134 |
| 0.06-0.08 | 0.070 | 22560 | 5.19605 | 0.00751 | 0.135 | 0.99964 |
| 0.08-0.10 | 0.090 | 15346 | 3.54303 | 0.00582 | 0.105 | 1.0082 |
| 0.10-0.12 | 0.110 | 10723 | 2.47425 | -0.08287 | -1.425 | 0.9847 |
| 0.12-0.16 | 0.140 | 13826 | 1.61830 | -0.03132 | -1.546 | 0.97243 |
| 0.16-0.20 | 0.180 | 8112 | 0.950016 | -0.05136 | -3.018 | 0.93445 |
| 0.20-0.30 | 0.250 | 9378 | 0.444122 | -0.01637 | -2.559 | 0.96153 |
| 0.30-0.50 | 0.400 | 1413 | 0.036916 | -0.00136 | -0.963 | 0.98459 |

: Corrected Phase 4b peak 10% thrust diagnostic from `partial_thrust_data_result.json` and `partial_validation_comparisons.json`. This is a validation table, not a final observed result table. {#tbl:partial-thrust-results}

<!-- COMPOSE: partial-corrected-thrust-validation -->
![Primary peak corrected 10% thrust diagnostic. The corrected peak-partition normalized tau distribution is compared with the Phase 4a expected particle-level truth reference using the carried diagnostic covariance. This is a data-readiness check, not a final observed thrust result.](figures/partial_corrected_thrust_vs_expected.pdf){#fig:partial-corrected-thrust}

![Primary peak corrected 10% thrust pulls. Pulls compare the corrected peak-partition density with the Phase 4a expected truth reference using the total diagnostic covariance. Threshold lines mark the predeclared 3 sigma diagnostic warning level without implying any retuning of the correction.](figures/partial_corrected_thrust_pulls.pdf){#fig:partial-corrected-pulls}

The all-scan figures are retained to preserve the original v1 aggregate comparison as a labelled cross-check. They are not the nominal validation under D19 because scan-dependent response closure is not implemented.

![All-scan detector-level thrust cross-check. The upper panel compares the fixed-seed 10% scan-inclusive data tau distribution with the Phase 4a validation-half reconstructed MC shape, and the lower panel shows the data-to-MC ratio. This figure is labelled cross-check only because D19 does not permit scan-inclusive nominal thrust use without scan-dependent response closure.](figures/partial_all_scan_detector_thrust_data_mc_ratio.pdf){#fig:partial-all-scan-detector}

![All-scan corrected 10% thrust cross-check. The corrected scan-inclusive normalized tau distribution is compared with the Phase 4a expected particle-level truth reference using the same frozen correction and covariance inputs. It is diagnostic only and is not promoted to the nominal Phase 4b validation.](figures/partial_all_scan_corrected_thrust_vs_expected.pdf){#fig:partial-all-scan-corrected}

![All-scan corrected 10% thrust pulls. Pulls compare the corrected scan-inclusive density with the Phase 4a expected truth reference using the total diagnostic covariance. Threshold lines mark the same predeclared warning level used for the primary peak partition.](figures/partial_all_scan_corrected_thrust_pulls.pdf){#fig:partial-all-scan-pulls}

The Phase 4b validation status is therefore still `review_required_chi2_alarm`. The result cannot be presented as a successful 10% validation until review resolves the high full-covariance chi2. Since the peak and 1994 near-peak partitions fail, the acceptable next actions are review, diagnosis, or regression to Phase 4a response/covariance or Phase 3 input modelling if the review assigns the origin upstream. Tuning the correction or the systematic covariance after seeing this 10% comparison would violate the frozen-validation contract.

The Phase 4a alpha-s status is `quoted = false`. The serialized reason is that corrected thrust validation is preparation-level and perturbative theory, fit range, and hadronization/nonperturbative corrections are not implemented in this executor pass. That reason is binding for this AN: no thrust-based $\alpha_s(M_Z)$ value is presented.

The hadronic lineshape branch is active as a preparation branch but blocked for fitted values. The result fields for `M_Z`, `Gamma_Z`, and `sigma0_had` are null in `hadronic_lineshape_status.json.physics_results`, and `fit_quoted` is false. The readiness table records the reason.

| Required input | Status | Evidence |
|---|---|---|
| published luminosity | partial | ALEPH Table 4 transcribed; exact local period assignment still preparation-only |
| published beam energy | partial | ALEPH Tables 2 and 4 transcribed; covariance convention unresolved |
| luminosity covariance | partial | ALEPH Tables 5-7 transcribed; active covariance not yet built |
| exact local period mapping | blocked | local files are merged and lack paper period labels |
| hadronic backgrounds | blocked | no source-specific published/control uncertainties activated |
| hadronic efficiency and acceptance | partial | near-peak local MC conditional efficiency exists; off-peak acceptance absent |
| off-peak detector modelling | blocked | conditional on events already present in reconstructed aftercut ntuples; not a full generated-to-selected efficiency |
| ISR-convoluted fit model | blocked | not implemented until non-circular corrected cross-section inputs exist |
| full fit covariance | blocked | Ref. 41 or equivalent covariance package not recovered and activated |

: Hadronic lineshape readiness table from `hadronic_lineshape_status.json`. The table deliberately does not quote Z-pole fitted values. {#tbl:lineshape-readiness}

<!-- FLAGSHIP -->
![Hadronic lineshape readiness. Each point marks whether a required input is blocked, partial, or ready for a non-circular hadronic lineshape fit. The branch remains preparation-only because exact period mapping, background inputs, off-peak acceptance, and active covariance are not complete.](figures/hadronic_lineshape_readiness.pdf){#fig:lineshape-readiness}

Phase 4b does not resolve the hadronic lineshape blockers. The partial data split validates sample mechanics and scan-group coverage, but exact period mapping, source-specific backgrounds, off-peak acceptance, ISR modelling, and active covariance remain insufficient for a non-circular lineshape fit. The Phase 4b readiness figure is included to document that the 10% unblinding did not silently promote a preparation branch to a measurement branch.

![Hadronic lineshape readiness at Phase 4b. The statuses carry forward the Phase 4a readiness assessment after adding 10% split diagnostics. Exact period mapping, backgrounds, off-peak acceptance, ISR modelling, and active covariance remain insufficient for a non-circular lineshape fit.](figures/partial_lineshape_readiness.pdf){#fig:partial-lineshape-readiness}

The hadronic efficiency candidates are retained as preparation inputs. The entries with efficiency 0.947394 are conditional on reconstructed aftercut entries and must not be described as full generated-to-selected efficiencies. The `tgenBefore` denominator candidate gives 0.750698 but remains semantically unresolved.

| Efficiency option | Numerator | Denominator | Efficiency | Stat. unc. | Limitation |
|---|---:|---:|---:|---:|---|
| archive selection retention | 731006 | 771597 | 0.947394 | 0.000254 | conditional on reconstructed aftercut entries |
| generated-before candidate | 731006 | 973769 | 0.750698 | 0.000438 | `tgenBefore` semantics not validated |
| paired `tgen` candidate | 731006 | 771597 | 0.947394 | 0.000254 | not generated-before-selection efficiency |
| ISR-selected reconstructed candidate | 731006 | 771597 | 0.947394 | 0.000254 | flag accounting only, not a radiative model |

: Hadronic MC efficiency candidates from `hadronic_lineshape_status.json.phase3_efficiency_options`. These are readiness inputs, not final cross-section corrections. {#tbl:efficiency-options}

# Comparisons

There is no local Phase 4a measurement to compare quantitatively to ALEPH or LEP Z-pole fitted values. Any pull against published `M_Z`, `Gamma_Z`, or `sigma0_had` would be fabricated because the local fitted fields are null. The only legitimate Phase 4a comparison is method and provenance: the local readiness table is checked against the input classes used in ALEPH/LEP lineshape work [@ALEPHZedometry1999; @LEPEWWG2006] and the thrust correction method is checked against event-shape practice [@ALEPHQCD2004; @OPALEventShapes2005; @OPALEventShapesNNLO2011].

Published-input-derived `R_l` rows may appear only as external reference context. They are not local archived-data measurements and they do not unlock a local `R_l`-based alpha-s extraction. The D21 classification is repeated in every row to prevent a tautological comparison from being misread as validation.

| Year | sqrt(s) [GeV] | sigma_had [nb] | Mean sigma_lep [nb] | Published row ratio | D21 classification |
|---:|---:|---:|---:|---:|---|
| 1992 | 91.276 | 30.734 | 1.492333 | 20.594595 | external published ref |
| 1992 | 91.270 | 30.632 | 1.495667 | 20.480499 | external published ref |
| 1993 | 91.303 | 30.645 | 1.484667 | 20.640997 | external published ref |
| 1993 | 89.432 | 9.891 | 0.489467 | 20.207709 | external published ref |
| 1993 | 91.187 | 30.468 | 1.477333 | 20.623646 | external published ref |
| 1993 | 93.015 | 14.032 | 0.691467 | 20.293097 | external published ref |
| 1994 | 91.219 | 30.454 | 1.483333 | 20.530787 | external published ref |
| 1994 | 91.197 | 30.390 | 1.483900 | 20.479817 | external published ref |
| 1995 | 91.293 | 30.669 | 1.491667 | 20.560223 | external published ref |
| 1995 | 89.440 | 9.978 | 0.492467 | 20.261270 | external published ref |
| 1995 | 91.282 | 30.530 | 1.476333 | 20.679612 | external published ref |
| 1995 | 92.968 | 14.297 | 0.703800 | 20.314010 | external published ref |

: Published-input reference rows from `published_reference_quantities.json`. The uncertainty status in the JSON is `not propagated here because full published covariance is not activated`. {#tbl:published-rl}

`published_reference_quantities.json` keeps `N_nu` at `not_computed_in_phase4a`, with local independent measurement set to false. It also keeps `R_l_based_alpha_s` blocked because local `R_l` is blocked and published `R_l` references may not be relabelled as local alpha-s measurements.

## Published Thrust Reference Recovery

The Phase 1 corrected strategy made a published thrust comparison a binding target for a final event-shape result. Phase 4a attempted to recover a numerical binned published thrust reference for the expected corrected distribution, but this environment did not yield a usable machine-readable table with uncertainties and covariance. The recovery attempt is serialized in `published_thrust_reference_recovery.json`; it is part of the audit trail, not an excuse to treat same-MC truth as an independent comparison.

| Source searched | Retrieval path or search term | Outcome |
|---|---|---|
| Rivet LEP plots index | `https://ippp.dur.ac.uk/~dreichelt/lep/`, ALEPH 2004 event-shape entry | Verified that the ALEPH 2004 event-shape data record exists and that the 91.2 GeV data were reprocessed and corrected to include neutrinos. |
| HEPData legacy record | `https://hepdata.cedar.ac.uk/view/irn5765862` from the Rivet index | Fetch failed in this environment with a certificate hostname mismatch for `hepdata.cedar.ac.uk`. |
| HEPData public search | search terms `ALEPH thrust 91.2 GeV`, `ALEPH_2004_S5765862 thrust`, `1-T event shapes` | Relevant snippets and metadata were found, but no table was recovered through the available tool path. |
| Public web/arXiv search | search terms `HEPData ALEPH thrust distribution 91.2 GeV 1-T` and `Rivet ALEPH 2004 thrust 91.2 GeV HEPData` | Recovered references and metadata, not a usable binned table with uncertainties. |

: Published thrust-reference recovery attempts for Phase 4a. The failure mode is retrieval of metadata without a machine-readable binned table suitable for a chi2 overlay. {#tbl:thrust-reference-recovery}

The corrected validation-half truth distribution is not a substitute for this published comparison. It is drawn from the same local MC production as the pseudo-data and tests only whether the correction factors derived on one half of the sample close on the other half. That closure is necessary, but it is not an independent physics reference. A numerical ALEPH, OPAL, Rivet, or HEPData thrust overlay remains a carry-forward requirement before a final thrust-based alpha-s result or observed-data thrust result can pass review.

# Cross-Checks

The most important cross-check is the anti-tautology guard. The analysis does not derive luminosity from local event counts and then fit cross sections that depend on that derived luminosity. That guard can be written as

$$
\mathcal{L}_{k}^{\text{fit input}}
\ne
\frac{N^{\text{local}}_{k}}
     {\epsilon_k\,\sigma^{\text{target}}_{k}},
$$ {#eq:anti-tautology}

where $k$ labels a scan point or period. In Phase 4a the published ALEPH luminosity and beam-energy material is preparation-only, so the equation is a guard rather than an active calculation.

The second cross-check is the blocked local lepton branch. The local `process` count is `{"-1": 3050610}` in data and `{"-1": 771597}` in MC, and no local branch provides validated q qbar, e+e-, mu+mu-, or tau+tau- labels. This prevents the analysis from training a four-channel classifier or constructing local lepton-channel migration corrections.

The third cross-check is the truth-tree semantic comparison described in the systematics section. The measured density impact of `tgenBefore` minus `tgen` is zero in the matched validation comparison, with match fraction 1.0 and 365372 matched validation pairs. That is a positive internal check of the current binned comparison, but it does not resolve the missing archive documentation for ISR, FSR, neutrino inclusion, and stable-particle semantics.

<!-- COMPOSE: 3x3 grid -->
![Aplanarity in the reconstructed aftercut trees before the stored archive selection. The Phase 2 normalized-shape chi2/ndf is 14.925, so this distribution is a modelling warning rather than a precision input. It is retained as an event-shape diagnostic and as evidence that Phase 4a does not shortcut the correction program.](figures/aplanarity.pdf){#fig:p2-aplanarity}

The aplanarity plot is also quarantined. It is not presented as evidence that the MC validates the archived data shape; it is evidence for the opposite conclusion, namely that uncorrected detector-level event-shape comparisons are not precise enough to support a final result. The corrected thrust branch therefore relies on detector-to-particle response correction, independent split closure, stress tests, and covariance diagnostics rather than on these raw detector-level overlays.

![Missing momentum in the reconstructed aftercut trees before the stored archive selection. The Phase 2 normalized-shape chi2/ndf is 2.353, making it one of the better exploratory diagnostics. It still cannot define a local invisible-width measurement without channel labels and a validated control or sideband method.](figures/missing_momentum.pdf){#fig:p2-missp}

![Missing transverse momentum in the reconstructed aftercut trees before the stored archive selection. The Phase 2 normalized-shape chi2/ndf is 2.396. The variable is useful for diagnostic studies but is not an independent route to `N_nu`.](figures/missing_transverse_momentum.pdf){#fig:p2-misspt}

![Sphericity in the reconstructed aftercut trees before the stored archive selection. The Phase 2 normalized-shape chi2/ndf is 5.843. This supports the decision to treat event-shape data/MC differences as correction inputs rather than as uncalibrated selection variables.](figures/sphericity.pdf){#fig:p2-sphericity}

![Thrust in the reconstructed aftercut trees before the stored archive selection. The Phase 2 normalized-shape chi2/ndf is 7.795, which is too large for direct detector-level interpretation. The Phase 4a thrust branch therefore uses an explicit MC response and validation chain.](figures/thrust.pdf){#fig:p2-thrust}

![Scalar visible momentum in the reconstructed aftercut trees before the stored archive selection. The Phase 2 normalized-shape chi2/ndf is 55.238, indicating a broad data/MC shape difference. The analysis does not introduce an ad hoc scale factor to hide this diagnostic.](figures/visible_momentum.pdf){#fig:p2-visiblep}

# Limitations and Open Issues

The hadronic lineshape branch lacks the inputs needed to quote fitted Z-pole values. Exact local period mapping, active luminosity and beam-energy covariance, hadronic background inputs, off-peak detector acceptance, an ISR-convoluted fit model, and a full fit covariance are still missing or partial. The impact is total for Phase 4a fitted lineshape parameters: the relevant JSON fields are null and `fit_quoted` is false. The concrete next action is to build a reviewed, non-circular cross-section input package before any fit.

The independent four-channel branch remains blocked. The impact is total for local `R_l`, local `N_nu`, and local `R_l`-based alpha-s. The concrete next action is to recover inclusive/leptonic samples, published per-channel counts with efficiencies and backgrounds, or validated channel labels/PID mappings. Until then, published-input-derived rows are reference context only.

The thrust branch has passed MC-only closure and stress tests, but it is not yet a final alpha-s measurement. The missing pieces are perturbative theory, fit range, hadronization/nonperturbative corrections, independent generator/model comparison or published correction uncertainty, and particle-level semantic validation of the local truth branches. The impact is explicit in `alpha_s_status`: `quoted` is false.

The truth-tree semantic issue needs special care. The measured density impact is zero for the matched comparison in the current bins, but the analysis still needs documented branch definitions or an external particle-level implementation. A zero shift is not a license to drop the source; it is evidence that the current binned comparison is insensitive to the ambiguity.

Phase 4b has now exercised the narrow allowed partial-unblinding path for the thrust branch, using the frozen expected thrust model and without using data to tune the correction. The regression update removes the scan-inclusive aggregate as the nominal validation, but the peak partition still gives full-covariance chi2/ndf = 35.5490/9 = 3.9499 with p = 4.77e-05 and status `review_required_chi2_alarm`. A 10% validation of the lineshape branch remains preparation-only because the non-circular luminosity/energy/background/efficiency/covariance package is still incomplete.

# Reproducibility and Code

The corrected-scope Phase 4a and Phase 4b artifacts are reproducible through pixi tasks. The note writer did not read ROOT files and did not write analysis code. The machine-readable Phase 4b results are in `phase4_inference/4b_partial/outputs/results/`, and those JSON files are the source of truth for every 10% validation number quoted in this note.

| Step | Command | Expected output |
|---|---|---|
| Phase 3 corrected scope | `pixi run p3-corrected-scope` | hadronic selected-yield, efficiency, thrust-preparation JSON |
| Phase 3 corrected artifact | `pixi run p3-corrected-artifact` | `SELECTION_CORRECTED_SCOPE.md` |
| Phase 4a thrust/results | `pixi run p4a-thrust` | thrust expected, validation, and systematic JSON |
| Phase 4a status/results | `pixi run p4a-status` | lineshape readiness, provenance, published-reference JSON |
| Phase 4a plots | `pixi run p4a-plots` | Phase 4a PDF/PNG figures and captions |
| Phase 4a artifact | `pixi run p4a-artifact` | `INFERENCE_EXPECTED.md` |
| Corrected Phase 4a chain | `pixi run p4a` | full corrected-scope Phase 4a executor chain |
| Phase 4b partial split | `pixi run p4b-partial` | fixed-seed 10% partial-data JSON and arrays |
| Phase 4b plots | `pixi run p4b-plots` | Phase 4b PDF/PNG figures and captions |
| Phase 4b artifact | `pixi run p4b-artifact` | `INFERENCE_PARTIAL.md` |
| Phase 4b checks | `pixi run p4b-check` | blinding and forbidden-output checks |
| Phase 4b chain | `pixi run p4b` | full 10% validation executor chain |
| Current full chain | `pixi run all` | implemented chain through corrected-scope Phase 4b |

: Reproduction contract at Phase 4b corrected-scope depth. The note itself is prepared for the typesetter, which will handle markdown-to-PDF compilation. {#tbl:reproduction}

| Result JSON | Contents |
|---|---|
| `commitment_status_phase4a.json` | key corrected commitment status labels |
| `hadronic_lineshape_status.json` | readiness requirements, mapping status, yields, efficiency options |
| `input_provenance.json` | active input provenance labels |
| `published_reference_quantities.json` | external `R_l` rows and blocked local branch evidence |
| `thrust_expected_result.json` | corrected expected density, correction factors, response, covariance |
| `thrust_systematics.json` | systematic and validation impact sources |
| `thrust_validation.json` | split closure, NNLS, stress tests, covariance diagnostics |

: Machine-readable Phase 4a result inventory. These files are the source of truth for the corrected-scope AN numbers. {#tbl:json-inventory}

| Phase 4b result JSON | Contents |
|---|---|
| `partial_split_manifest.json` | deterministic split configuration, file counts, selected-key digest |
| `partial_hadronic_yields.json` | 10% selected yields by file, year, and local scan group |
| `partial_thrust_data_result.json` | corrected 10% thrust diagnostic, correction factors, and covariance arrays |
| `partial_validation_comparisons.json` | full-covariance chi2 comparisons, pulls, thresholds, and validation status |
| `partial_covariance_diagnostics.json` | covariance matrices, correlations, eigenvalues, ranks, and PSD checks |
| `partial_thrust_partition_diagnostics.json` | D19-relevant partition diagnostics, no-tuning metadata, and covariance/eigenmode decompositions |
| `partial_input_provenance.json` | provenance labels for Phase 4b inputs |
| `partial_commitment_status.json` | corrected-scope commitment carry-forward for Phase 4b |
| `blinding_guard.json` | fixed-seed partial-unblinding guard and forbidden-output checklist |

: Machine-readable Phase 4b result inventory. These files are the source of truth for the 10% validation numbers. {#tbl:partial-json-inventory}

# Human Gate and Unblinding Checklist

Phase 4b is the human-gate stage, but the gate cannot proceed mechanically from this note alone. The primary peak corrected 10% thrust comparison has status `review_required_chi2_alarm`, with full-covariance chi2/ndf = 35.5490/9 = 3.9499, p = 4.77e-05, maximum absolute pull = 3.018, and one bin with |pull| > 3. Therefore Phase 4c full-data unblinding is blocked unless the Phase 4b review panel and the human gate explicitly clear, resolve, or regress this validation finding.

| Gate item | Status in Phase 4b v2 | Required before Phase 4c |
|---|---|---|
| fixed-seed 10% split documented | complete | reviewers verify seed `2026052304` and digest `835d24b1caca6aa95fc5ad0ad5caa19c` |
| full unblinding performed | false | must remain false until human approval |
| forbidden outputs absent | true | reviewers verify no full-data result, local `R_l`, local `N_nu`, local lepton-channel result, `R_l`-based alpha-s, or count-derived luminosity |
| correction frozen after 10% data | complete | reviewers verify no data-tuned correction or systematic resizing |
| D19 partition scope | complete | reviewers verify `peak` is primary and `all_scan` is cross-check only |
| corrected peak 10% thrust validation | alarm | review must resolve `review_required_chi2_alarm` or assign regression origin |
| Phase 4b review PASS | pending | required before presentation for human approval |
| explicit human approval | pending | required before Phase 4c full-data work |

: Human-gate checklist for Phase 4b. The gate cannot clear while the validation alarm is unresolved. {#tbl:human-gate-checklist}

The human gate should review the compiled Phase 4b PDF, not only this markdown source. If the review outcome is `ITERATE`, the updates must stay within Phase 4b scope and be re-reviewed. If the outcome is `REGRESS(N)`, the investigator protocol must trace the alarm to its origin phase and rebuild downstream artifacts non-destructively.

# Conclusions and Next Stage

Phase 4a established a valid corrected-scope readiness state. Phase 4b adds a fixed-seed 10% data validation and, after D19-aligned partitioning, still finds a corrected-thrust validation alarm rather than a clean pass. The independent four-channel reproduction remains blocked, and the hadronic lineshape branch is still waiting on exact period mapping, background inputs, off-peak acceptance, an ISR-convoluted model, and active covariance.

No full-data observed result is quoted. The next stage must not proceed until the Phase 4b review panel and human gate resolve the peak 10% corrected-thrust alarm or assign a regression origin. For thrust, the carried forward needs also include particle-level semantic validation and theory/nonperturbative inputs before any alpha-s result; for the hadronic lineshape, the required next step remains a non-circular corrected cross-section input package.

# Appendices

## Appendix A: Per-Bin Correction Details

The per-bin results in @tbl:thrust-results are sufficient to reconstruct the corrected expected density and the main diagonal uncertainties. The full covariance and response matrices are machine-readable in `thrust_expected_result.json`. Downstream fits should use the full reduced covariance rather than the diagonal uncertainties.

| Diagnostic | Value | Source |
|---|---:|---|
| bootstrap replicas | 500 | `thrust_expected_result.json` |
| selected finite pairs | 731006 | `thrust_expected_result.json.split_summary` |
| derivation pairs | 365634 | `thrust_expected_result.json.split_summary` |
| validation pairs | 365372 | `thrust_expected_result.json.split_summary` |
| response diagonal fraction | 0.588961 | `thrust_expected_result.json` |
| `tgenBefore` match fraction | 1.000000 | `thrust_expected_result.json.split_summary` |
| random seed | 4202304 | `thrust_expected_result.json` |

: Per-bin correction diagnostic metadata. These values define the MC split and reproducibility state of the expected thrust correction. {#tbl:thrust-metadata}

## Appendix B: Commitment and Limitation Index

The corrected commitment tracker separates the blocked local four-channel branch from the active hadronic/thrust branch. Phase 4a v3 expands the local tracker to all D1-D21 strategy decisions, because a subset is not enough for review to verify that no binding decision was silently replaced. The table below is a compact rendering of `commitment_status_phase4a.json`; the JSON carries the full evidence path and one-line summary for each row.

| D | Class | Status label | Evidence |
|---|---|---|---|
| D1 | resolved | no count-derived luminosity | `input_provenance.json` |
| D2 | blocked | local N_nu blocked | `published_reference_quantities.json` |
| D3 | carry_forward | R_l alpha-s blocked; thrust ready | `thrust_expected_result.json` |
| D4 | resolved | references loaded | `references.bib` |
| D5 | resolved | no four-channel claim | `published_reference_quantities.json` |
| D6 | n/a | MVA infeasible without labels | `blocked_lepton_evidence_corrected_scope.json` |
| D7 | blocked | local R_l blocked | `published_reference_quantities.json` |
| D8 | blocked | lineshape prep only | `hadronic_lineshape_status.json` |
| D9 | resolved | no missing-energy N_nu | `published_reference_quantities.json` |
| D10 | carry_forward | thrust ready; alpha-s unquoted | `thrust_expected_result.json` |
| D11 | resolved | no arbitrary variations | `thrust_systematics.json` |
| D12 | n/a | electron R_l not used | `blocked_lepton_evidence_corrected_scope.json` |
| D13 | carry_forward | MC response used; model comp. carried | `thrust_expected_result.json` |
| D14 | blocked | fit covariance inactive | `aleph_ep_99_104_inputs.json` |
| D15 | resolved | corrected scope active | `INFERENCE_EXPECTED.md` |
| D16 | resolved | provenance written | `input_provenance.json` |
| D17 | resolved | thrust unfolding gates active | `thrust_validation.json` |
| D18 | resolved | external R_l/N_nu only | `published_reference_quantities.json` |
| D19 | carry_forward | thrust definition used | `thrust_expected_result.json` |
| D20 | resolved | non-circular NNLS check | `thrust_validation.json` |
| D21 | resolved | anti-tautology labels present | `published_reference_quantities.json` |

: Complete Phase 4a commitment-status table from `commitment_status_phase4a.json`. `carry_forward` means the Phase 4a readiness work satisfies the current expected-results depth but leaves a required input or validation item for a later observed result. {#tbl:commitments}

Several entries deserve explicit interpretation. D13 and D19 are carried forward because the local MC response is usable for Phase 4a closure, but it does not replace independent generator/model comparison or external documentation of the particle-level branch semantics. D14 remains blocked for lineshape fitted values because the ALEPH luminosity and beam-energy inputs are machine-readable but not yet converted into a reviewed active fit covariance. D20 is resolved at Phase 4a depth only after the v3 fix: the alternative NNLS method now passes with a covariance that does not include the method-shift outer product being tested.

Phase 4b carries forward the corrected-scope guard with a narrower commitment table. The table below renders `partial_commitment_status.json`; it records that no count-derived luminosity, four-channel claim, local `R_l`, local `N_nu`, or local alpha-s result is formed. The validation status row is included because it is the binding Phase 4b handoff condition.

| Commitment | Phase 4b status |
|---|---|
| D1 | Resolved guard remains active: no count-derived luminosity or absolute cross section is formed. |
| D5 | Resolved guard remains active: no local four-channel classification is attempted. |
| D7 | Blocked guard remains active: no local `R_l` is formed from archived aftercut files. |
| D8 | Hadronic lineshape remains readiness-only; Phase 4b adds split diagnostics but no fit. |
| D10 | Thrust branch receives 10% data-readiness diagnostics; thrust alpha-s remains unquoted. |
| D11 | No systematic is resized after seeing 10% data; Phase 4a covariance is carried forward. |
| D15 | Corrected hadronic/thrust scope preserved without four-channel claims. |
| D17 | Unfolding/correction conventions carried into 10% data diagnostic with covariance and pulls. |
| D18 | Published `R_l` and `N_nu` remain external reference context only. |
| D19 | Primary Phase 4b thrust validation is peak-only under the binding D19 scope; 1994_near_peak and off-peak partitions are serialized as diagnostics, and all_scan is cross-check only until scan-dependent response closure exists. |
| D21 | Published-input anti-tautology rule preserved. |
| phase4b_validation_status | `review_required_chi2_alarm` |

: Phase 4b commitment carry-forward from `partial_commitment_status.json`. {#tbl:partial-commitments}

## Appendix C: Extended Diagnostic Figure Inventory

The output-local figure directory contains all figures needed by this AN. PDF files are used for the note; PNG files are quick-look renderings and are not referenced.

![Missing momentum after the stored archive selection. The Phase 3 selected-shape chi2/ndf is 6.616, which is a diagnostic warning for data/MC modeling. The figure is kept in the appendix because the variable enters the selection and blocker story even though it is not a precision input.](figures/selected_missing_momentum.pdf){#fig:app-selected-missp}

![Selected charged multiplicity after the stored archive selection. This is the post-selection partner to the Phase 2 charged-multiplicity blocker figure. It confirms that the stored hadronic selection remains a high-multiplicity sample after final archive flags.](figures/selected_charged_multiplicity.pdf){#fig:app-selected-charged}

![Selected thrust after the stored archive selection. This detector-level comparison is not the corrected result; it is the diagnostic that motivates a response correction. The corrected MC-only validation result is shown separately in @fig:expected-thrust.](figures/selected_thrust.pdf){#fig:app-selected-thrust}

![Selected visible momentum after the stored archive selection. The large normalized-shape disagreement remains after the stored archive selection. The figure supports the decision not to use visible momentum as an uncalibrated precision correction.](figures/selected_visible_momentum.pdf){#fig:app-selected-visiblep}

![Selected sphericity after the stored archive selection. The variable is labelled diagnostic-only in the Phase 3 quality table. It is included here to preserve the complete selected-variable validation set.](figures/selected_sphericity.pdf){#fig:app-selected-sphericity}

## Appendix D: Open Issue Registry

| Issue | Current impact | Concrete next action |
|---|---|---|
| exact local period mapping | blocks lineshape fit | map merged files to published period labels and covariance |
| hadronic backgrounds | blocks corrected cross sections | recover published/control background fractions and uncertainties |
| off-peak detector modelling | blocks scan-dependent correction | obtain off-peak MC or cited acceptance-versus-energy uncertainty |
| full fit covariance | blocks lineshape fit | recover Ref. 41 equivalent or build reviewed covariance package |
| local lepton channels | blocks local `R_l`, `N_nu`, `R_l` alpha-s | recover inclusive/leptonic samples or validated channel counts |
| thrust semantics | blocks final thrust alpha-s | document `tgen`/`tgenBefore` particle-level definitions |
| event-shape theory | blocks final thrust alpha-s | implement cited perturbative prediction, fit range, and hadronization correction |

: Open issue registry for the corrected-scope Phase 4a handoff. These are not optional polish items; they define what must be solved before a final measurement can be quoted. {#tbl:open-issues}
