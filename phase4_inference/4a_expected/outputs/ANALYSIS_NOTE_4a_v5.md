---
title: "ALEPH Z Lineshape Hadronic Preparation: Phase 4a Corrected Scope"
author: "Phase 4a note writer"
date: "2026-05-24"
bibliography: references.bib
link-citations: true
---

## Abstract {-}

This Phase 4a analysis note documents the corrected-scope expected-results stage for an archived ALEPH Z-pole analysis. The fully independent four-channel reproduction remains blocked because the local archived files are hadronic aftercut ntuples, not inclusive e+e-, mu+mu-, tau+tau-, and hadronic channel samples. After the reviewed D19 regression and the 2026-05-24 scope-reopen status extension, the thrust material is retained as audit history only, while the active Phase 4a work is hadronic-lineshape preparation with labelled published-input reference context. No observed-data result, final Z-lineshape parameter, local `R_l`, local `Gamma_l`, local `N_nu`, local `R_l`-based alpha-s, count-derived luminosity, local lepton-channel yield, Phase 4b human-gate package, Phase 4c authorization, full unblinding, D19 revival, or replacement event-shape measurement is presented.

# Change Log {-}

**Phase 4a v5 (scope-reopen status extension, 2026-05-24)**
- Adds the reviewed scope-reopen status package from `phase4_inference/4a_expected/outputs/results/phase4a_scope_reopen_status_20260524T.json` and `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED_SCOPE_REOPEN_20260524T.md`.
- Records the reviewed Phase 1 and Phase 3 scope-reopen authority as status-only: all hadronic lineshape blockers remain non-passing, and no Phase 4b human gate, Phase 4c, full unblinding, final lineshape parameter, local lepton result, local `R_l`, local `Gamma_l`, local `N_nu`, alpha-s result, D19 revival, or replacement event-shape measurement is authorized.
- Preserves v4 physics content without adding figures or new numerical results; the v5 addition is a blocker/readiness update only.

**Phase 4a v4 (hadronic preparation contracts, 2026-05-24)**
- Integrates reviewed hadronic-only preparation contracts for run-period/source recovery, covariance readiness, ISR model requirements, correction/background applicability, off-peak acceptance, exact external-source requests, and phase-transition guards.
- Preserves the corrected scope after D19: independent four-channel reproduction, local e/mu/tau channels, local `R_l`, local `Gamma_l`, local `N_nu`, and local `R_l` alpha-s remain blocked; D19 thrust is `unsupported_downscope_required`; hadronic lineshape preparation remains active but fit values are unquoted.
- Adds JSON-backed readiness, covariance-component, correction/off-peak blocker, phase-guard, and external-request tables without activating final corrected cross sections or a Phase 4b/4c path.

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

This distinction matters because the blocked and active branches use different evidence. The local archive has no validated local e+e-, mu+mu-, or tau+tau- event samples, no channel labels, and no validated compact-PID map. That blocks local `R_l`, local `Gamma_l`, local `N_nu`, and local `R_l`-based alpha-s. The hadronic lineshape preparation branch remains active because the stored hadronic archive selection provides selected hadronic counts; the prior D19 thrust response material is retained only as audit history after the reviewed `unsupported_downscope_required` status.

The thrust observable follows the standard event-shape definition of thrust and uses $\tau = 1 - T$ [@Farhi1977Thrust]. The Phase 1 corrected strategy adopted the event-shape method context from ALEPH and OPAL studies [@ALEPHQCD2004; @OPALEventShapes2005; @OPALEventShapesNNLO2011]. It also fixed a particle-level convention with stable particles at $c\tau > 10$ mm, using the cited Rivet analysis metadata as the threshold source [@RivetMCLeadJetUEInfo]. Phase 4a no longer uses this path for a downstream thrust result: D19 is downscoped, and the correction/validation material remains in the note only to document the reviewed audit history.

# Data Samples

The data sample is the archived ALEPH reconstructed aftercut sample. The selected count in the table is the stored hadronic `passesAll` selection with finite `Energy`, `Thrust`, `nParticle`, and `nChargedHadrons` checks, as serialized in `phase3_selection/outputs/hadronic_yields_corrected_scope.json`. The local energy ranges and mapping residuals are from `hadronic_lineshape_status.json`, which records the preparation-only mapping between local energy metadata and the ALEPH Table 4 scan points [@ALEPHZedometry1999].

| Data file | Entries | Selected | Unselected | Local energy [GeV] | Published-input status | Provenance |
|---|---:|---:|---:|---:|---|---|
| 1992 merged | 551474 | 522526 | 28948 | 91.269997-91.276001 | Table 4 rows mapped; active luminosity not assigned | measured_from_archived_data |
| 1993 merged | 538601 | 510056 | 28545 | 89.377998-93.043999 | Table 4 rows mapped; exact period labels incomplete | measured_from_archived_data |
| 1994 P1 | 433947 | 411001 | 22946 | 91.143997-91.233002 | peak rows mapped; P-file labels incomplete | measured_from_archived_data |
| 1994 P2 | 447844 | 424139 | 23705 | 91.169998-91.217003 | peak rows mapped; P-file labels incomplete | measured_from_archived_data |
| 1994 P3 | 483649 | 458027 | 25622 | 91.143997-91.428001 | high-energy tail not resolved by period label | measured_from_archived_data |
| 1995 merged | 595095 | 563794 | 31301 | 89.417999-92.985001 | Table 4 rows mapped; exact period labels incomplete | measured_from_archived_data |
| Total | 3050610 | 2889543 | 161067 | 89.377998-93.043999 | preparation only | measured_from_archived_data |

: Data sample inventory and selected hadronic counts. The luminosity information is not used as an active normalization input at Phase 4a because the exact local period mapping, covariance activation, background inputs, and off-peak detector corrections are not complete. {#tbl:data-inventory}

The local MC is a 1994 detector-level sample at one reconstructed energy. It is useful for near-peak correction studies and MC-only split closure, but it cannot by itself model the full off-peak detector acceptance across the scan. The same MC provides the matched reconstructed `t` and truth `tgen` entries used for the Phase 4a thrust response.

| MC sample | Files | `t` entries | Selected finite pairs | Derivation pairs | Validation pairs | Energy [GeV] | Intended use |
|---|---:|---:|---:|---:|---:|---:|---|
| 1994 MC aftercut | 40 | 771597 | 731006 | 365634 | 365372 | 91.199997 | near-peak thrust response and closure |

: MC sample inventory for the Phase 4a thrust audit history. The split and selected-pair counts come from `thrust_expected_result.json.split_summary`; the D19 path is not an active downstream result path in v4. {#tbl:mc-inventory}

The Phase 4a input provenance table is short because this subphase is intentionally narrow. It records the origin of every active input class and keeps published-input context distinct from local measurements.

| Input | Provenance | Machine-readable source |
|---|---|---|
| hadronic selected yields | measured_from_archived_data | `phase3_selection/outputs/hadronic_yields_corrected_scope.json` |
| hadronic efficiency candidates | measured_from_MC | `phase3_selection/outputs/hadronic_efficiency_inputs_corrected_scope.json` |
| thrust response and correction | measured_from_MC | `phase4_inference/4a_expected/outputs/results/thrust_expected_result.json` |
| ALEPH luminosity and beam-energy tables | published_external_input | `phase4_inference/4a_expected/outputs/aleph_ep_99_104_inputs.json` |
| published cross-section ratio references | published_external_input | `phase4_inference/4a_expected/outputs/results/published_reference_quantities.json` |
| ALEPH Table 9 correction/background candidates | published_external_input | `phase4_inference/4a_expected/outputs/hadronic_correction_contract.json` |
| ALEPH off-peak MC/acceptance context | published_external_input | `phase4_inference/4a_expected/outputs/hadronic_offpeak_acceptance.json` |
| ISR-convoluted Breit-Wigner contract | theory_input | `phase4_inference/4a_expected/outputs/hadronic_isr_model_contract.json` |

: Input-provenance contract from `input_provenance.json`. The labels are part of the corrected-scope guard against treating published inputs as local measurements. {#tbl:input-provenance}

The new hadronic contracts do not change the provenance policy. Archived selected hadronic yields remain `measured_from_archived_data`, the local efficiency candidates remain `measured_from_MC`, ALEPH luminosities, correction candidates, and off-peak context remain `published_external_input`, and the ISR-convoluted lineshape requirement is `theory_input`. No entry in @tbl:input-provenance derives a luminosity, efficiency, correction, or background from agreement with a published final cross section.

The scan-group inventory is preparation material for later hadronic lineshape work. It is not a final binning because the local energy metadata must still be matched to a reviewed luminosity/energy/covariance package.

| Local scan group | Selected | Unselected | Total | Provenance |
|---|---:|---:|---:|---|
| high_scan | 190301 | 11234 | 201535 | measured_from_archived_data |
| low_scan | 123613 | 6917 | 130530 | measured_from_archived_data |
| near_peak_side | 131391 | 7360 | 138751 | measured_from_archived_data |
| peak | 2444238 | 135556 | 2579794 | measured_from_archived_data |

: Coarse local scan-group selected-yield inventory from `hadronic_lineshape_status.json`. These counts are not luminosity-normalized and are not cross sections. {#tbl:scan-groups}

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

![Selected thrust after the stored archive selection. The Phase 3 normalized-shape chi2/ndf is 6.572, which is a warning for direct detector-level data/MC comparison. In v4 this figure is audit history for the downscoped D19 path, not support for an observed thrust result.](figures/selected_thrust.pdf){#fig:selected-thrust}

![Selected scalar visible momentum after the stored archive selection. The Phase 3 normalized-shape chi2/ndf is 78.811, the largest selected-variable diagnostic listed in the Phase 3 quality table. The distribution is retained in the AN to show why no ad hoc visible-momentum scale factor is introduced.](figures/selected_visible_momentum.pdf){#fig:selected-visiblep}

# Corrections and Unfolding

The corrected Phase 4a thrust material is now a detector-to-particle correction audit, not an active result branch. It uses reconstructed detector-level thrust from the local `t/Thrust` branch and particle-level thrust from matched MC truth. The observable is $\tau = 1 - T$ with a normalized particle-level density. Phase 4a used MC-only pseudo-data: the derivation half of the MC defined correction factors and the statistically independent validation half tested closure. After the reviewed D19 downscope, these products document what was tested and why it is not authorized downstream.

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

![Thrust correction factors. The bin-by-bin factors use the derivation half of the MC sample and are shown with finite-MC uncertainties propagated from detector and particle counts. These correction factors are applied only to MC pseudo-data in Phase 4a, not to observed ALEPH data.](figures/thrust_correction_factors.pdf){#fig:thrust-corrections}

# Systematic Uncertainties

The Phase 4a systematic audit is intentionally limited to the MC-only expected thrust correction that is now retained as D19 audit history. It does not invent lineshape backgrounds, luminosity, beam-energy, hadronization, or perturbative theory systematics before those inputs are active. Every source in `thrust_systematics.json` receives its own subsection below, with physical origin, evaluation method, numerical impact, and interpretation; none is promoted to a final hadronic lineshape uncertainty.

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

The corrected thrust audit documents the unfolding conventions that were checked before the D19 downscope. The hadronic lineshape and published-input `R_l` context touch extraction conventions, but no final extraction is quoted at Phase 4a.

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

# Results

Phase 4a retains an MC-only expected thrust correction as audit history. It does not produce an observed ALEPH data result. The corrected density table below is therefore a validation-half pseudo-data result compared to validation truth, not a measurement of the archived data and not an active D19 continuation result.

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

The Phase 4a alpha-s status is `quoted = false`. The serialized reason is that corrected thrust validation is preparation-level and perturbative theory, fit range, and hadronization/nonperturbative corrections are not implemented in this executor pass; the later reviewed D19 downscope is an additional downstream block. That reason is binding for this AN: no thrust-based $\alpha_s(M_Z)$ value is presented.

The hadronic lineshape branch is active as a preparation branch but blocked for fitted values. The result fields for `M_Z`, `Gamma_Z`, and `sigma0_had` are null in `hadronic_lineshape_status.json.physics_results`, and `fit_quoted` is false. The readiness table records the reason.

| Required input | JSON status | Evidence |
|---|---|---|
| published luminosity | partial | ALEPH Table 4 rows are transcribed; rows marked indicative_from_selected_hadrons are not independent luminosity inputs. |
| published beam energy | partial | ALEPH Table 4 energies are transcribed; Table 2 covariance is not activated numerically. |
| archived selected hadronic yields | active | Phase 3 corrected-scope selected yields are assigned to Table 4 rows by same-year nearest energy. |
| hadronic backgrounds | partial_candidate_not_activated | ALEPH Section 8 and Table 9 provide published background candidates, but local aftercut applicability and covariance are not reviewed. |
| hadronic efficiency and acceptance | partial | local MC provides candidate aftercut-retention efficiency only; ALEPH Table 9 and Section 8.1 provide published selection-efficiency and off-peak acceptance evidence, but neither is activated as a local compact-aftercut correction. |
| off-peak detector modelling | partial_candidate_not_activated | ALEPH Section 6.2 documents full detector-simulation samples at peak and off-peak, but accessible local detector MC remains single-energy near-peak MC and no matched off-peak local correction is activated. |
| ISR-convoluted fit model | contract_recovered_not_implemented | ALEPH Section 13 gives the ISR-convoluted Breit-Wigner and fit-covariance contract; implementation remains blocked until non-circular corrected cross-section inputs exist. |
| full fit covariance | blocked | beam-energy, luminosity, background, efficiency, and statistical covariance are not activated in one reviewed fit covariance. |

: Hadronic lineshape readiness table from `hadronic_lineshape_status.json`. The table deliberately does not quote Z-pole fitted values. {#tbl:lineshape-readiness}

<!-- FLAGSHIP -->
![Hadronic lineshape readiness. Each point marks whether a required input is blocked, partial, or ready for a non-circular hadronic lineshape fit. The branch remains preparation-only because exact period mapping, background inputs, off-peak acceptance, and active covariance are not complete.](figures/hadronic_lineshape_readiness.pdf){#fig:lineshape-readiness}

The reviewed hadronic contract set sharpens the old "blocked" label into source-by-source preparation status. The branch is active only as preparation: selected-count, luminosity, source-recovery, covariance, correction, acceptance, and model contracts can be audited, but final corrected cross sections and fitted Z-pole values remain unauthorized.

| Contract area | JSON status | Active preparation content | Final-fit status |
|---|---|---|---|
| branch scope | active_preparation_fit_not_quoted | 27 Table 4 rows, 12 rows with archived-data assignments, 25 measured published-luminosity rows | no final fit |
| independent four-channel reproduction | blocked_for_current_aftercut_archive | none | blocked |
| local e/mu/tau, local `R_l`, local `Gamma_l`, local `N_nu`, local `R_l` alpha-s | blocked | none | blocked |
| D19 thrust | unsupported_downscope_required | audit history only | blocked for thrust alpha-s, observed thrust, D19 Phase 4b, and Phase 4c thrust |
| published-input-derived `R_l`/`N_nu`/alpha-s context | external/reference-derived only | source-labelled context only | not a local measurement |
| Phase 4c hadronic | not_authorized_until_phase4b_hadronic_gate | no full-data result quoted | blocked until Phase 4b hadronic gate |

: Hadronic contract readiness from `corrected_scope_branch_status.json`, `d19_thrust_status.json`, and `phase4c_hadronic_status.json`. The table is a source/readiness contract and deliberately contains no final Z-pole fit values. {#tbl:hadronic-contract-readiness-v4}

The phase-transition guard is now explicit in the contract JSON. The correction/background and off-peak contracts both state that the material is source preparation only and does not authorize Phase 4b, Phase 4c, a human-gate package, unblinding, or final results.

| Contract | source_preparation_only | phase4b_authorized | phase4c_authorized | human_gate_package_ready | unblinding_authorized | final_results_authorized |
|---|---|---|---|---|---|---|
| correction/background applicability | true | false | false | false | false | false |
| off-peak acceptance coverage | true | false | false | false | false | false |

: Phase-transition guards from `hadronic_correction_contract.json.phase_transition_guards` and `hadronic_offpeak_acceptance.json.phase_transition_guards`. These guards are binding for this v4 note: Phase 4b remains unauthorized. {#tbl:phase-transition-guards-v4}

## Phase 4a Scope-Reopen Status

The 2026-05-24 scope-reopen package is a status extension, not a new measurement. Its controlling machine-readable source is `phase4_inference/4a_expected/outputs/results/phase4a_scope_reopen_status_20260524T.json`, with the companion artifact `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED_SCOPE_REOPEN_20260524T.md`. The package incorporates the reviewed Phase 1 scope-reopen, the reviewed Phase 3 blocker handoff, the Phase 4a v4 arbiter status, and the Phase 4b v6 status downscope without converting any diagnostic quantity into a final result.

| Authorization field | Value in status JSON | Binding interpretation |
|---|---|---|
| `human_gate_package_ready` | `false` | no Phase 4b human-gate package is ready |
| `phase4b_human_gate_authorized` | `false` | no Phase 4b human gate is authorized |
| `phase4c_authorized` | `false` | no Phase 4c continuation is authorized |
| `final_results_authorized` | `false` | no final physics result is authorized |
| `full_unblinding_performed` | `false` | no full unblinding has been performed |

: Phase 4a v5 scope-reopen authorization flags from `phase4a_scope_reopen_status_20260524T.json.authorization`. These are guard fields, not fit outputs. {#tbl:scope-reopen-authorization-v5}

The hadronic lineshape branch remains active only as a blocker-resolution path. The status JSON lists six hadronic blockers, and every entry has `passes_human_gate=false`, `phase4c_authorized=false`, and `status_for_phase4a_scope_reopen="blocked"`. The blockers are the exact local period and luminosity-denominator mapping, correction/background applicability, full generated-to-selected efficiency, off-peak acceptance or detector MC, full fit covariance, and ISR-convoluted fit implementation.

| Blocker | Phase 3 status | Phase 4b v6 status | Phase 4a v5 status |
|---|---|---|---|
| exact_local_period_and_luminosity_denominator_mapping | `period_lumi_mapping_blocked` | `blocked_exact_mapping_not_recovered` | `blocked` |
| correction_background_applicability | `correction_background_applicability_blocked` | `candidate_only_not_activated` | `blocked` |
| full_generated_to_selected_efficiency | `generated_to_selected_efficiency_blocked` | `near_peak_generated_before_candidate_audited_not_scan_wide_final` | `blocked` |
| offpeak_acceptance_or_detector_mc | `offpeak_acceptance_blocked` | `STILL BLOCKED` | `blocked` |
| full_fit_covariance | `fit_covariance_blocked` | `row_level_candidate_covariance_not_final_fit_covariance` | `blocked` |
| isr_convoluted_fit_implementation | `isr_fit_contract_blocked` | `reduced_toy_diagnostic_not_zfitter_equivalent` | `blocked` |

: Scope-reopen blocker status from `phase4a_scope_reopen_status_20260524T.json.hadronic_lineshape.blockers`. The table is an authorization map; it deliberately contains no final `M_Z`, `Gamma_Z`, or `sigma0_had` values. {#tbl:scope-reopen-blockers-v5}

The D19 and D22 entries stay outside the active Phase 4a measurement path. The current D19 path has status `unsupported_downscope_required`, and its failure summary is diagnostic blocker evidence only. The D22 replacement event-shape support inventory has `approved_for_phase4a=false`, `event_shape_measurement_approved=false`, and `alpha_s_authorized=false`; any replacement event-shape measurement requires a future fully specified Phase 1 addendum and review before Phase 4 use.

The same guard applies to the blocked local branches. The status JSON marks local electron, muon, and tau channels, local `R_l`, local `Gamma_l`, local `N_nu`, and local `R_l` alpha-s as `blocked`. It also records `quotes_alpha_s=false`, `quotes_final_mz_gamma_sigma0_had=false`, `quotes_local_leptonic_results=false`, `quotes_local_r_l=false`, `quotes_local_gamma_l=false`, `quotes_local_n_nu=false`, `d19_thrust_revived=false`, and `replacement_event_shape_result_produced=false`. Table 21 remains validation-only, luminosity is not derived from counts, and no published final cross-section agreement is used as a calibration.

The covariance contract recovers preparation-level source matrices without constructing the final corrected-cross-section covariance. Active here means "available for preparation bookkeeping," not "activated in a final hadronic fit."

| Component | Status | Dimensions | Validation/status detail | Implication |
|---|---|---:|---|---|
| archived selected-count statistical covariance | active_preparation_component | 12x12 | PSD true | selected-count preparation input only |
| Table 4 luminosity statistical covariance | active_preparation_component | 25x25 | PSD true | published-luminosity statistical preparation input only |
| Tables 5-7 luminosity systematic period relative covariance | active_preparation_component | 7x7 | PSD true | source-level luminosity systematic preparation input only |
| Table 2 beam-energy printed-base matrix | inactive_ambiguous_source_convention | 7x7 | PSD not evaluated | inactive until printed convention is resolved |
| hadronic correction/background covariance | missing_required_source | not constructed | missing source | blocks corrected cross sections and final fitting |
| ALEPH Ref. 41 full covariance package | missing_required_source | not constructed | missing source | blocks published-covariance parity and final fitting |
| final corrected cross-section covariance | missing_required_source | not constructed | missing active ingredients | requires corrections, backgrounds, beam-energy convention, luminosity propagation, and Ref. 41 or equivalent |

: Hadronic covariance components from `hadronic_covariance_contract.json.readiness_table` and `hadronic_covariance_contract.json.matrix_summaries`. The contract activates no final fit covariance and quotes no final lineshape result. {#tbl:hadronic-covariance-components-v4}

The correction and off-peak contracts identify why the recovered ALEPH source material is not yet a local correction. The local compact archive is already an aftercut hadronic archive, and no recovered source proves the official generated-to-selected denominator, background-channel labels, off-peak detector closure, or covariance needed to apply the published candidates to the local selected counts.

| Item | Published/local status | Current blocker | Final cross-section status |
|---|---|---|---|
| hadronic trigger efficiency | published_candidate_only | local_denominator_not_proven | blocked_for_final_cross_sections |
| charged-track hadronic selection | published_candidate_only | local_denominator_not_proven; missing_background_channel_labels | blocked_for_final_cross_sections |
| calorimeter hadronic selection | published_candidate_only | local_denominator_not_proven; missing_background_channel_labels | blocked_for_final_cross_sections |
| combined hadronic selection systematics | published_candidate_only | local_denominator_not_proven; missing_background_channel_labels | blocked_for_final_cross_sections |
| off-peak acceptance and detector MC | source_evidence_only | local_detector_mc_peak_only; missing_local_offpeak_mc; missing_schema_matched_acceptance_model | blocked_for_final_cross_sections |
| ISR-convoluted Breit-Wigner fit contract | future_model_contract_only | missing_zfitter_equivalent; missing_full_covariance; missing non-circular corrected inputs | blocked_for_final_fit |

: Correction and off-peak blocker status from `hadronic_correction_contract.json`, `hadronic_offpeak_acceptance.json`, and `hadronic_isr_model_contract.json`. No component in this table is applied as a final local correction. {#tbl:correction-offpeak-blockers-v4}

<!-- FLAGSHIP -->
![Hadronic selected-rate applicability diagnostic. The upper panel compares raw and local-MC-candidate corrected selected rates with ALEPH Table 21 cross sections used only as external references, and the lower panel shows candidate-to-reference ratios for independent absolute-validation rows. The generated-before candidate is numerically closest, but the contract conclusion remains that no local candidate clears semantic review, so this figure is not used to calibrate a correction.](figures/hadronic_applicability_cross_sections.pdf){#fig:hadronic-applicability}

![Diagnostic implied archive fraction for local ALEPH hadronic aftercut rows. The points show `N_selected / (L_Table4 * sigma_Table21)` using Table 21 only as an external reference, with selected-count statistical uncertainties for display. The spread is a denominator/subsampling hypothesis requiring source validation, not a correction, calibration, covariance input, or fit constraint.](figures/hadronic_period_mapping_archive_fraction.pdf){#fig:hadronic-period-mapping}

The hadronic efficiency candidates are retained as preparation inputs. The entries with efficiency 0.947394 are conditional on reconstructed aftercut entries and must not be described as full generated-to-selected efficiencies. The `tgenBefore` denominator candidate gives 0.750698 but remains semantically unresolved.

| Efficiency option | Numerator | Denominator | Efficiency | Stat. unc. | Limitation |
|---|---:|---:|---:|---:|---|
| archive selection retention | 731006 | 771597 | 0.947394 | 0.000254 | conditional on reconstructed aftercut entries |
| generated-before candidate | 731006 | 973769 | 0.750698 | 0.000438 | `tgenBefore` semantics not validated |
| paired `tgen` candidate | 731006 | 771597 | 0.947394 | 0.000254 | not generated-before-selection efficiency |
| ISR-selected reconstructed candidate | 731006 | 771597 | 0.947394 | 0.000254 | flag accounting only, not a radiative model |

: Hadronic MC efficiency candidates from `phase3_selection/outputs/hadronic_efficiency_inputs_corrected_scope.json`; the archive-retention candidate is also repeated in row-level `mc_efficiency` blocks in `phase4_inference/4a_expected/outputs/hadronic_lineshape_input_table.json`. These are readiness inputs, not final cross-section corrections. {#tbl:efficiency-options}

# Comparisons

There is no local Phase 4a measurement to compare quantitatively to ALEPH or LEP Z-pole fitted values. Any pull against published `M_Z`, `Gamma_Z`, or `sigma0_had` would be fabricated because the local fitted fields are null. The only legitimate Phase 4a comparison is method and provenance: the local readiness table is checked against the input classes used in ALEPH/LEP lineshape work [@ALEPHZedometry1999; @LEPEWWG2006] and the thrust correction method is checked against event-shape practice [@ALEPHQCD2004; @OPALEventShapes2005; @OPALEventShapesNNLO2011].

Published-input-derived `R_l` rows may appear only as external reference context. They are not local archived-data measurements and they do not unlock a local `R_l`-based alpha-s extraction. The D21 classification is repeated in every row to prevent a tautological comparison from being misread as validation.

| Year | sqrt(s) [GeV] | sigma_had [nb] | Mean sigma_lep [nb] | Published row ratio | D21 classification |
|---:|---:|---:|---:|---:|---|
| 1992 | 91.276 | 30.734 | 1.492333 | 20.594595 | published_external_input |
| 1992 | 91.270 | 30.632 | 1.495667 | 20.480499 | published_external_input |
| 1993 | 91.303 | 30.645 | 1.484667 | 20.640997 | published_external_input |
| 1993 | 89.432 | 9.891 | 0.489467 | 20.207709 | published_external_input |
| 1993 | 91.187 | 30.468 | 1.477333 | 20.623646 | published_external_input |
| 1993 | 93.015 | 14.032 | 0.691467 | 20.293097 | published_external_input |
| 1994 | 91.219 | 30.454 | 1.483333 | 20.530787 | published_external_input |
| 1994 | 91.197 | 30.390 | 1.483900 | 20.479817 | published_external_input |
| 1995 | 91.293 | 30.669 | 1.491667 | 20.560223 | published_external_input |
| 1995 | 89.440 | 9.978 | 0.492467 | 20.261270 | published_external_input |
| 1995 | 91.282 | 30.530 | 1.476333 | 20.679612 | published_external_input |
| 1995 | 92.968 | 14.297 | 0.703800 | 20.314010 | published_external_input |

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

The corrected validation-half truth distribution is not a substitute for this published comparison. It is drawn from the same local MC production as the pseudo-data and tests only whether the correction factors derived on one half of the sample close on the other half. That closure is necessary, but it is not an independent physics reference. A numerical ALEPH, OPAL, Rivet, or HEPData thrust overlay would be required for any future event-shape result, but the current D19 path is downscoped and not authorized downstream.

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

The aplanarity plot is also quarantined. It is not presented as evidence that the MC validates the archived data shape; it is evidence for the opposite conclusion, namely that uncorrected detector-level event-shape comparisons are not precise enough to support a final result. The prior thrust audit therefore relied on detector-to-particle response correction, independent split closure, stress tests, and covariance diagnostics rather than on these raw detector-level overlays, but the D19 path is still not authorized downstream.

![Missing momentum in the reconstructed aftercut trees before the stored archive selection. The Phase 2 normalized-shape chi2/ndf is 2.353, making it one of the better exploratory diagnostics. It still cannot define a local invisible-width measurement without channel labels and a validated control or sideband method.](figures/missing_momentum.pdf){#fig:p2-missp}

![Missing transverse momentum in the reconstructed aftercut trees before the stored archive selection. The Phase 2 normalized-shape chi2/ndf is 2.396. The variable is useful for diagnostic studies but is not an independent route to `N_nu`.](figures/missing_transverse_momentum.pdf){#fig:p2-misspt}

![Sphericity in the reconstructed aftercut trees before the stored archive selection. The Phase 2 normalized-shape chi2/ndf is 5.843. This supports the decision to treat event-shape data/MC differences as correction inputs rather than as uncalibrated selection variables.](figures/sphericity.pdf){#fig:p2-sphericity}

![Thrust in the reconstructed aftercut trees before the stored archive selection. The Phase 2 normalized-shape chi2/ndf is 7.795, which is too large for direct detector-level interpretation. The figure remains in the audit trail because it explains why direct detector-level D19 interpretation was not accepted.](figures/thrust.pdf){#fig:p2-thrust}

![Scalar visible momentum in the reconstructed aftercut trees before the stored archive selection. The Phase 2 normalized-shape chi2/ndf is 55.238, indicating a broad data/MC shape difference. The analysis does not introduce an ad hoc scale factor to hide this diagnostic.](figures/visible_momentum.pdf){#fig:p2-visiblep}

# Limitations and Open Issues

The hadronic lineshape branch lacks the inputs needed to quote fitted Z-pole values. Exact local period mapping, active luminosity and beam-energy covariance, hadronic background inputs, off-peak detector acceptance, an ISR-convoluted fit model, and a full fit covariance are still missing or partial. The impact is total for Phase 4a fitted lineshape parameters: the relevant JSON fields are null and `fit_quoted` is false. The concrete next action is to build a reviewed, non-circular cross-section input package before any fit.

The independent four-channel branch remains blocked. The impact is total for local `R_l`, local `N_nu`, and local `R_l`-based alpha-s. The concrete next action is to recover inclusive/leptonic samples, published per-channel counts with efficiencies and backgrounds, or validated channel labels/PID mappings. Until then, published-input-derived rows are reference context only.

The D19 thrust branch is no longer an active continuation path. Its MC-only closure and stress-test products remain audit history, but the reviewed Phase 3 regression sets D19 to `unsupported_downscope_required`; this blocks thrust alpha-s, observed thrust, D19-based Phase 4b approval, and Phase 4c thrust. This v4 note does not revive D19.

The truth-tree semantic issue needs special care. The measured density impact is zero for the matched comparison in the current bins, but the analysis still needs documented branch definitions or an external particle-level implementation. A zero shift is not a license to drop the source; it is evidence that the current binned comparison is insensitive to the ambiguity.

The reviewed hadronic contracts turn the remaining needs into exact external-source requests. These requests are quoted as input-recovery requirements, not as optional polish items, because without them the local selected counts cannot become non-circular corrected hadronic cross sections.

| Request area | Exact requested source or package | Contract source |
|---|---|---|
| full covariance | Provide ALEPH Ref. 41 / ALEPH 99-086 / PHYSIC 99-033 complementary cross-section/asymmetry covariance package or an equivalent official archive copy. | `hadronic_covariance_contract.json.external_request_deltas` |
| period mapping | Provide official ALEPH 1990-1995 Z-scan run-period mapping, run ranges, luminosity-row membership, and treatment of indicative rows. | `hadronic_covariance_contract.json.external_request_deltas` |
| local archive semantics | Provide documentation for local selected hadronic ROOT files connecting `RunNo`, file names, Energy metadata, period labels, luminosity denominators, and any sampling/prescale semantics. | `hadronic_covariance_contract.json.external_request_deltas` |
| correction applicability | Provide selection-equivalence or closure documentation establishing whether EP-99-104 Table 9 corrections apply to the local aftercut ROOT files, with uncertainty and covariance treatment. | `hadronic_covariance_contract.json.external_request_deltas` |
| combined correction/background package | Please provide the official ALEPH 1990-1995 Z-scan run-period mapping and local archive metadata needed to connect `RunNo`, file names, and energy metadata in the archived selected hadronic ROOT files to ALEPH Table 4 period labels and luminosity denominators; if EP-99-104 Table 9 hadronic efficiency/background corrections are intended to apply, provide the selection-equivalence or closure documentation establishing that denominator match, including source-specific background applicability and the uncertainty/correlation model for the local compact archive. | `hadronic_correction_contract.json.external_source_request` |
| beam-energy covariance | Resolve the Table 2 superscript-square convention for beam-energy covariance activation. | `hadronic_covariance_contract.json.external_request_deltas` |
| ISR/EW model | Provide a maintained ZFITTER/TOPAZ0-equivalent implementation or an officially reviewed ALEPH/LEP radiator and EW-correction module with source equations and validation targets. | `hadronic_isr_model_contract.json.remaining_blockers` |
| off-peak acceptance | Provide off-peak detector-level ALEPH hadronic MC samples or schema-matched acceptance-versus-energy corrections for the 1990-1995 Z-scan hadronic selection, explicitly applicable to the local compact `recons_aftercut` ROOT archive. | `hadronic_offpeak_acceptance.json.external_source_request` |

: Exact external-source requests from the reviewed hadronic contracts. Each row is a blocker for final corrected hadronic cross sections or a final ISR-convoluted lineshape fit. {#tbl:external-source-requests-v4}

Phase 4b preconditions are therefore narrow. D19 thrust has no authorized Phase 4b path. A 10% validation of the hadronic lineshape branch requires the non-circular luminosity, energy, background, efficiency, off-peak acceptance, model, and covariance package summarized in @tbl:external-source-requests-v4. The v5 scope-reopen package records `human_gate_package_ready=false` and `phase4b_human_gate_authorized=false`, so this note does not advance to Phase 4b.

# Reproducibility and Code

The corrected-scope Phase 4a artifacts are reproducible through pixi tasks. The note writer did not read ROOT files and did not write analysis code. The machine-readable results are in `phase4_inference/4a_expected/outputs/results/`, and those JSON files are the source of truth for Phase 4a numbers.

| Step | Command | Expected output |
|---|---|---|
| Phase 3 corrected scope | `pixi run p3-corrected-scope` | hadronic selected-yield, efficiency, thrust-preparation JSON |
| Phase 3 corrected artifact | `pixi run p3-corrected-artifact` | `SELECTION_CORRECTED_SCOPE.md` |
| Phase 4a thrust/results | `pixi run p4a-thrust` | thrust expected, validation, and systematic JSON |
| Phase 4a status/results | `pixi run p4a-status` | lineshape readiness, provenance, published-reference JSON |
| Phase 4a hadronic continuation | `pixi run p4a-hadronic-continuation` | hadronic input table and branch-status sidecars |
| Phase 4a hadronic covariance contract | `pixi run p4a-hadronic-covariance-contract` | covariance contract markdown and JSON |
| Phase 4a hadronic correction contract | `pixi run py phase4_inference/src/p4a_hadronic_correction_contract.py` | correction/background applicability contract |
| Phase 4a hadronic off-peak contract | `pixi run py phase4_inference/src/p4a_hadronic_offpeak_acceptance.py` | off-peak acceptance coverage contract |
| Phase 4a plots | `pixi run p4a-plots` | Phase 4a PDF/PNG figures and captions |
| Phase 4a artifact | `pixi run p4a-artifact` | `INFERENCE_EXPECTED.md` |
| Corrected Phase 4a chain | `pixi run p4a` | full corrected-scope Phase 4a executor chain |
| Current full chain | `pixi run all` | implemented chain through corrected-scope Phase 4a |

: Reproduction contract at Phase 4a corrected-scope depth. The note itself is prepared for the typesetter, which will handle markdown-to-PDF compilation. {#tbl:reproduction}

| Result JSON | Contents |
|---|---|
| `commitment_status_phase4a.json` | key corrected commitment status labels |
| `hadronic_lineshape_status.json` | readiness requirements, mapping status, yields, efficiency options |
| `corrected_scope_branch_status.json` | current hadronic, D19, four-channel, and Phase 4c authorization status |
| `d19_thrust_status.json` | D19 downscope status and blocked downstream paths |
| `hadronic_covariance_contract.json` | preparation-level covariance components and missing final-fit covariance sources |
| `hadronic_correction_contract.json` | correction/background applicability and phase-transition guards |
| `hadronic_offpeak_acceptance.json` | off-peak acceptance coverage and blocker status |
| `hadronic_isr_model_contract.json` | ISR-convoluted fit model contract and missing implementation sources |
| `phase4a_scope_reopen_status_20260524T.json` | reviewed scope-reopen authorization flags, blocker statuses, D19/D22 guards, and blocked local branches |
| `input_provenance.json` | active input provenance labels |
| `published_reference_quantities.json` | external `R_l` rows and blocked local branch evidence |
| `thrust_expected_result.json` | corrected expected density, correction factors, response, covariance |
| `thrust_systematics.json` | systematic and validation impact sources |
| `thrust_validation.json` | split closure, NNLS, stress tests, covariance diagnostics |

: Machine-readable Phase 4a result inventory. These files are the source of truth for the corrected-scope AN numbers. {#tbl:json-inventory}

# Conclusions and Next Stage

Phase 4a v5 establishes a status-only corrected-scope readiness state. The independent four-channel reproduction remains blocked, and D19 thrust is downscoped as `unsupported_downscope_required`. The hadronic lineshape branch is not abandoned; it remains active as preparation and blocker resolution, but all six scope-reopen blockers remain non-passing.

No observed-data result is quoted. The next stage should not proceed until the relevant Phase 4b preconditions are satisfied for the branch being validated. For the current continuation, that means building a reviewed non-circular hadronic cross-section input package and passing a hadronic Phase 4b gate; the current status JSON keeps the Phase 4b human gate, Phase 4c hadronic continuation, full unblinding, final lineshape parameters, local lepton branches, local `R_l`, local `Gamma_l`, local `N_nu`, alpha-s, D19 revival, and replacement event-shape measurements unauthorized.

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

The corrected commitment tracker separates the blocked local four-channel branch, the downscoped D19 thrust branch, the D22 support-only replacement event-shape inventory, and the active hadronic preparation branch. Phase 4a v5 keeps all D1-D22 strategy decisions visible because a subset is not enough for review to verify that no binding decision was silently replaced. The table below is a compact rendering of `commitment_status_phase4a.json`, with v5 statuses updated by the reviewed D19, hadronic-continuation, Phase 3 scope-reopen handoff, and Phase 4a scope-reopen status sidecars.

| D | Class | Status label | Evidence |
|---|---|---|---|
| D1 | resolved | no count-derived luminosity | `input_provenance.json` |
| D2 | blocked | local N_nu blocked | `published_reference_quantities.json` |
| D3 | downscoped | R_l alpha-s blocked; D19 thrust alpha-s downscoped | `d19_thrust_status.json` |
| D4 | resolved | references loaded | `references.bib` |
| D5 | resolved | no four-channel claim | `published_reference_quantities.json` |
| D6 | n/a | MVA infeasible without labels | `blocked_lepton_evidence_corrected_scope.json` |
| D7 | blocked | local R_l blocked | `published_reference_quantities.json` |
| D8 | blocked | lineshape prep only | `hadronic_lineshape_status.json` |
| D9 | resolved | no missing-energy N_nu | `published_reference_quantities.json` |
| D10 | downscoped | thrust alpha-s downscoped by D19 unsupported status | `d19_thrust_status.json` |
| D11 | resolved | no arbitrary variations | `thrust_systematics.json` |
| D12 | n/a | electron R_l not used | `blocked_lepton_evidence_corrected_scope.json` |
| D13 | downscoped | MC response audit retained; final D19 use blocked | `d19_thrust_status.json` |
| D14 | blocked | fit covariance inactive | `aleph_ep_99_104_inputs.json` |
| D15 | downscoped | corrected scope active for hadronic preparation; D19 branch superseded | `corrected_scope_branch_status.json` |
| D16 | resolved | provenance written | `input_provenance.json` |
| D17 | downscoped | thrust unfolding audit retained; D19 downstream use blocked | `d19_thrust_status.json` |
| D18 | resolved | external R_l/N_nu only | `published_reference_quantities.json` |
| D19 | downscoped | unsupported_downscope_required | `d19_thrust_status.json` |
| D20 | downscoped | method-parity audit retained only; D19 final path blocked | `d19_thrust_status.json` |
| D21 | resolved | anti-tautology labels present | `published_reference_quantities.json` |
| D22 | blocked | support-only; replacement event-shape measurement requires future Phase 1 addendum and review | `phase4a_scope_reopen_status_20260524T.json` |

: Complete Phase 4a commitment-status table from `commitment_status_phase4a.json` and the reviewed v5 branch-status sidecars. `downscoped` means the path is not authorized for downstream observed results in the current local archive. {#tbl:commitments}

Several entries deserve explicit interpretation. D13, D19, and D20 are now downscoped for downstream use because the reviewed D19 regression blocks observed thrust and thrust alpha-s paths; the earlier MC response and method-parity products remain audit history only. D14 remains blocked for lineshape fitted values because the ALEPH luminosity and beam-energy inputs are machine-readable but not yet converted into a reviewed active fit covariance. D22 remains support-only because the replacement event-shape support inventory is not an approved measurement. The active continuation is hadronic preparation, not a revival of D19 or a replacement event-shape result.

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
