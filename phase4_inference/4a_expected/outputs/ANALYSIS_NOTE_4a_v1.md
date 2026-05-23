---
title: "ALEPH Z Lineshape and alpha_s(M_Z) Archive Analysis: Phase 4a Blocked-Method Note"
author: "Phase 4a note writer"
date: "2026-05-22"
bibliography: references.bib
link-citations: true
---

## Abstract {-}

This Phase 4a analysis note documents the expected-results stage for the ALEPH Z-lineshape and $R_\ell$-based $\alpha_s(M_Z)$ archive analysis. The original measurement is blocked: the local archive can support hadronic-Z feasibility and diagnostic studies, but it cannot yet support independent quoted values of $M_Z$, $\Gamma_Z$, $\sigma^0_{had}$, $R_\ell$, $N_\nu$, or $\alpha_s(M_Z)$. The blocker status is not a failed fit or an unfavorable expected uncertainty; it is an input-availability failure documented by the Phase 2, Phase 3, and Phase 4a machine-readable artifacts. This note therefore preserves the intended method, records every available diagnostic, names the exact missing inputs, and states why Phase 4b should not proceed as a 10% unblinding until those inputs are recovered.

# Change Log {-}

**Phase 4a v1**
- Initial AN version for the expected-results stage.
- Documents the blocked-method status using `INFERENCE_EXPECTED.md`, `blocker_matrix.json`, `commitment_status.json`, and `expected_diagnostics.json`.
- Includes the Phase 2 and Phase 3 diagnostic figures needed to understand recoverability, selection accounting, and why no local expected physics values are quoted.

**Phase 4a v1 fixer update**
- Adds ALEPH CERN-EP-99-104 Table 2, Table 4, Tables 5-7, and local-year Table 21 source recovery in machine-readable JSON.
- Updates the luminosity/beam-energy blocker from "not recovered" to partial published-PDF recovery with incomplete local period mapping and covariance.
- Preserves the blocked-method conclusion: no lineshape fit, luminosity derivation, or absolute expected result is introduced.
- Applies the Phase 3 sparse-bin display policy to Phase 2 ratio panels and moves all AN figure references to output-local `figures/...pdf` paths with carry-forward grouping annotations.

# Introduction

The requested analysis is an extraction measurement of Z-pole pseudo-observables from archived ALEPH reconstructed data: $M_Z$, $\Gamma_Z$, $\sigma^0_{had}$, $R_\ell$, $N_\nu$, and $\alpha_s(M_Z)$. The intended scientific path follows the LEP pseudo-observable convention used by the ALEPH Zedometry analysis and by the LEP electroweak combination [@ALEPHZedometry1999; @LEPEWWG2006]. The target measurement is a counting and lineshape extraction, not an event-shape substitute, and the $\alpha_s(M_Z)$ goal is tied to $R_\ell$ and cited QCD corrections [@BaikovChetyrkinKuehn2010; @BaikovChetyrkinKuehnRittinger2012; @PDGQCD2025].

Phase 4a is the expected-results checkpoint. In a fully active analysis this stage would build an Asimov or MC pseudo-data model, propagate systematic variations, produce expected central values and uncertainties, and freeze the analysis note before 10% data validation. That did not happen here because the inputs required to build the nominal model are absent. The blocking evidence is recorded in `phase4_inference/4a_expected/outputs/expected_diagnostics.json`: both `can_quote.M_Z_Gamma_Z_sigma0_had` and `can_quote.R_l_N_nu_alpha_s` are `false`, and every requested physics-result field is `null`.

The note therefore has a deliberate shape. It is complete in structure, but it is a blocked-method note rather than a result note. It shows the local data and MC inventory, the recovery and diagnostic plots, the inactive equations that define the intended method, the exact blocker matrix, the commitment traceability table, and the future work needed to reactivate the original measurement. It does not derive luminosity from local event counts, does not quote local expected or observed physics values for the requested outputs, does not present ALEPH or LEP reference values as this analysis's results, and does not invent a likelihood, closure test, correction chain, covariance matrix, or systematic budget.

# Data Samples

The local inputs consist of archived ALEPH reconstructed data files and local detector-level MC files. The event-count and seed-count numbers in this section come from `phase2_exploration/outputs/yields.json` and `phase2_exploration/outputs/sample_inventory.json`; the scan-coverage diagnostics come from `phase3_selection/outputs/recovery_status.json`. These are local archive metadata and diagnostic counts only. They are not luminosity-normalized yields and they are not cross-section measurements.

The generic analysis-note template requires an integrated-luminosity column. The Phase 4a fix recovered published ALEPH Table 4 luminosities and luminosity-weighted energies from CERN-EP-99-104, but the local files are merged at coarser period granularity and do not carry the exact paper period labels needed for a reviewed luminosity assignment. Strategy decision D1 still forbids deriving luminosity from the same local event counts and a theoretical cross section, because that would make an absolute cross-section or lineshape fit algebraically circular.

| Data period/file | Local year label | Reconstructed `t` entries | Local energy coverage [GeV] | Integrated luminosity | Provenance |
| --- | ---: | ---: | --- | --- | --- |
| `LEP1Data1992_recons_aftercut-MERGED.root` | 1992 | 551,474 | 91.269997 to 91.276001 | Table 4 lcal/sical rows recovered; file-level assignment incomplete | Phase 2 inventory; `aleph_ep_99_104_inputs.json` |
| `LEP1Data1993_recons_aftercut-MERGED.root` | 1993 | 538,601 | 89.377998 to 93.043999 | Table 4 scan rows recovered; merged-file assignment incomplete | Phase 2 inventory; `aleph_ep_99_104_inputs.json` |
| `LEP1Data1994P1_recons_aftercut-MERGED.root` | 1994 | 433,947 | 91.143997 to 91.233002 | Table 4 peak rows recovered; P-file mapping incomplete | Phase 2 inventory; `aleph_ep_99_104_inputs.json` |
| `LEP1Data1994P2_recons_aftercut-MERGED.root` | 1994 | 447,844 | 91.169998 to 91.217003 | Table 4 peak rows recovered; P-file mapping incomplete | Phase 2 inventory; `aleph_ep_99_104_inputs.json` |
| `LEP1Data1994P3_recons_aftercut-MERGED.root` | 1994 | 483,649 | 91.143997 to 91.428001 | Table 4 peak rows recovered; P-file mapping incomplete | Phase 2 inventory; `aleph_ep_99_104_inputs.json` |
| `LEP1Data1995_recons_aftercut-MERGED.root` | 1995 | 595,095 | 89.417999 to 92.985001 | Table 4 scan rows recovered; merged-file assignment incomplete | Phase 2 inventory; `aleph_ep_99_104_inputs.json` |
| Local data total | 1992-1995 | 3,050,610 | 89.378 to 93.044 | not summed or used; mapping/covariance incomplete | `yields.json`; `recovery_status.json`; `aleph_ep_99_104_mapping.json` |

: Local data sample summary. The energy extrema are metadata from the local archive inventory, not independently calibrated beam-energy inputs, and the display is rounded to 1 MeV while the source JSON retains full precision. Published ALEPH Table 4 luminosities are now transcribed, but they are not assigned as active luminosities because exact local period mapping and covariance completeness remain unresolved. {#tbl:data-summary}

The data have nontrivial scan coverage, but that coverage does not by itself make a lineshape measurement possible. The Phase 3 recovery JSON reports 301 unique reconstructed-energy metadata values in data and an overall data energy range of 89.37799835205078 to 93.04399871826172 GeV. The Phase 4a source-recovery artifact nearest-assigns every local `Energy` value to a same-year Table 4 point and records residuals, but a lineshape fit still needs exact period assignment, complete covariance material, and off-peak detector modelling.

## Published Luminosity and Beam-Energy Recovery

The Phase 4a fix transcribed the relevant ALEPH CERN-EP-99-104 source material into `aleph_ep_99_104_inputs.json`. Table 4 gives the published luminosity-weighted centre-of-mass energies and integrated luminosities, Table 2 gives the scan-point energy covariance content for 1993-1995, and Tables 5-7 give luminosity systematic and correlation information. Table 21 rows for the local 1992-1995 years were also transcribed for source-context checks only; they are not used to derive luminosity or fit a lineshape.

| Source material | PDF page | Recovered content | Phase 4a use |
| --- | ---: | --- | --- |
| Table 2 | 17 | scan-point centre-of-mass-energy covariance content | transcribed; no active covariance algebra |
| Table 4 | 19 | 1990-1995 energies, luminosities, and luminosity statistical errors | mapping test only |
| Tables 5-7 | 25-27 | luminosity systematic uncertainties and correlations | source-recovery evidence only |
| Table 21 | 75 | local-year hadronic and leptonic cross-section rows | source context only; not a consistency fit |
| Ref. 41 pointer | 95 | complementary information and full covariance pointer | pursued but not recovered |

: Published ALEPH source material recovered in Phase 4a from CERN-EP-99-104 [@ALEPHZedometry1999]. The recovery narrows the luminosity/beam-energy blocker but does not by itself activate an absolute measurement. {#tbl:aleph-source-recovery}

The local mapping test in `aleph_ep_99_104_mapping.json` compares each local file's `Energy` metadata to the same-year Table 4 scan points. It nearest-assigns each local energy value to a same-year Table 4 point and records residuals. It is intentionally a metadata-only test: no local event counts are divided by luminosity, no cross sections are computed, and no Table 21 values are used as fit targets.

| Local file | Same-year Table 4 mapping status | Nearest-assigned entries | Residual p95 [GeV] | Max residual [GeV] |
| --- | --- | ---: | ---: | ---: |
| `LEP1Data1992_recons_aftercut-MERGED.root` | lcal/sical rows match the two local energy values | 551,474 / 551,474 | 0.000003 | 0.000003 |
| `LEP1Data1993_recons_aftercut-MERGED.root` | peak-pre-scan, peak−2, peak, and peak+2 clusters match | 538,601 / 538,601 | 0.026996 | 0.054002 |
| `LEP1Data1994P1_recons_aftercut-MERGED.root` | peak and peak-no-SICAL rows overlap, but P-file period labels are incomplete | 433,947 / 433,947 | 0.053003 | 0.053003 |
| `LEP1Data1994P2_recons_aftercut-MERGED.root` | peak and peak-no-SICAL rows overlap, but P-file period labels are incomplete | 447,844 / 447,844 | 0.020997 | 0.027002 |
| `LEP1Data1994P3_recons_aftercut-MERGED.root` | mostly assigns to peak rows; high-energy tail has large residuals | 483,649 / 483,649 | 0.053003 | 0.209001 |
| `LEP1Data1995_recons_aftercut-MERGED.root` | peak-pre-scan, peak−2, peak, and peak+2 clusters mostly align | 595,095 / 595,095 | 0.016998 | 0.489997 |

: Metadata-only mapping between local `Energy` values and ALEPH Table 4 scan points. The residuals show why the recovered source material still needs exact period mapping before it can be used as an active luminosity and beam-energy input. {#tbl:aleph-energy-mapping}

The paper's complementary covariance pointer, Ref. 41, was also pursued. The printed URL and URL-encoded variants either redirect to an unavailable `aleph.web.cern.ch` host, fail TLS host-name validation, or return HTTP 403. This is recorded in `retrieval_log.md` and in the `complementary_covariance_pointer` block of `aleph_ep_99_104_inputs.json`.

| MC sample group | Files | Reconstructed `t` entries | Generator trees | Energy coverage [GeV] | Generator metadata | Intended use |
| --- | ---: | ---: | --- | --- | --- | --- |
| `LEP1MC1994_recons_aftercut-*.root` | 40 | 771,597 | `tgen`: 771,597; `tgenBefore`: 973,769 | 91.200 to 91.200 | unavailable in current artifacts | Hadronic-Z diagnostics near one local energy; not scan-dependent corrections |

: Local MC sample summary. The local detector-level MC is single-energy in the recovered metadata, while the data span off-peak scan points. No generator cross section, k-factor, or validated process label is available in the current machine-readable artifacts. {#tbl:mc-summary}

The MC `process` label is not useful for channel classification. In `yields.json`, data have `process_counts = {"-1": 3050610}` and MC have `process_counts = {"-1": 771597}`. The same file records no data electron-PID seed, no data muon-PID seed, no strict two-charged data seed, and only 15 data low-multiplicity seed events. These facts drive the lepton-channel recoverability failure described in the next section.

<!-- COMPOSE: Phase 2 variable survey; carry forward as output-local panels energy_coverage, charged_multiplicity, particle_multiplicity, aplanarity, missing_momentum, missing_transverse_momentum, sphericity, thrust, and visible_momentum. -->
<!-- FLAGSHIP: Phase 2 energy coverage is the core scan/MC recoverability diagnostic. -->
![Energy coverage of the archived ALEPH reconstructed data and local 1994 MC. The data contain off-peak scan metadata while the MC is concentrated at one near-peak reconstructed energy, so the local MC cannot support scan-dependent detector corrections by itself. This figure is a recoverability diagnostic, not a lineshape result, and it motivates the missing off-peak MC or acceptance-correction blocker in @tbl:blocker-matrix.](figures/energy_coverage.pdf){#fig:phase2-energy-coverage}

# Event Selection

The original event-selection problem was a four-channel selection problem: hadronic, electron-pair, muon-pair, and tau-pair categories would need efficiencies, migrations, backgrounds, and correlations. Phase 2 and Phase 3 found that the local `aftercut` ntuples do not provide the ingredients for that selection. The current selection content is therefore diagnostic-only: it explains what the local archive can show and why the original selection cannot be activated.

The lepton-channel recoverability gate fails in both the prose artifact and the machine-readable seed counts. Table @tbl:recoverability-seeds uses `phase2_exploration/outputs/yields.json`. The absence of strict two-charged data seeds and the absence of electron and muon PID seeds are not small inefficiencies to be corrected later; without labels, external channel counts, or an authoritative PID map, they prevent construction of a four-channel measurement.

| Seed or label diagnostic | Data count | MC count | Interpretation |
| --- | ---: | ---: | --- |
| Strict two charged | 0 | 19 | No data population for a basic e+e- or mu+mu-like topology gate |
| Low multiplicity | 15 | 13 | Too sparse and unlabelled for channel counting or purity estimation |
| Electron PID seed | 0 | 0 | No validated electron channel from local PID values |
| Muon PID seed | 0 | 0 | No validated muon channel from local PID values |
| Tau topology seed | 10,607 | 1,054 | Diagnostic-only; lacks truth labels or sideband purity |
| Hadronic seed | 2,889,543 | 731,006 | Viable for hadronic-Z archive diagnostics only |

: Lepton-channel recoverability seed counts from `phase2_exploration/outputs/yields.json`. The table is a recoverability diagnostic, not a channel-yield measurement. {#tbl:recoverability-seeds}

<!-- FLAGSHIP: Phase 2 charged multiplicity is the core lepton-channel recoverability diagnostic. -->
![Charged hadron multiplicity in the reconstructed aftercut trees. The absence of a strict two-prong data population supports the conclusion that the local files are hadronic-preselected rather than inclusive lepton-pair samples. The exploratory normalized-shape chi2/ndf is 36.09199143718283 in `variable_survey.json`, so this distribution is a diagnostic warning rather than a calibrated selection input. The lower ratio panel applies the Phase 2 display-only sparse-bin mask; omitted bins remain included in the `variable_survey.json` quantitative diagnostics.](figures/charged_multiplicity.pdf){#fig:phase2-charged-multiplicity}

![Total reconstructed particle multiplicity in the reconstructed aftercut trees. The low-multiplicity region is too sparse to support independent e+e-, mu+mu-, or tau+tau- event-count measurements from the local files. The plot helps document why the original four-channel event-count path is blocked instead of merely low precision. The lower ratio panel applies the Phase 2 display-only sparse-bin mask; omitted bins remain included in the `variable_survey.json` quantitative diagnostics.](figures/particle_multiplicity.pdf){#fig:phase2-particle-multiplicity}

After the lepton-channel gate failed, Phase 3 restricted itself to hadronic-only archival diagnostics. Three diagnostic approaches were compared on the same local data and MC: the stored archive `passesAll` flag, an explicit loose selection, and an explicit tight selection. The final diagnostic selection is the stored archive `passesAll` flag because it preserves the ntuple production semantics; the explicit selections are retained as cross-checks only and are not measurement operating points.

| Diagnostic approach | Data selected | Data retention | MC selected | MC retention | Median diagnostic chi2/ndf | Decision |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Stored `passesAll` archive selection | 2,889,543 | 0.947202 | 731,006 | 0.947394 | 10.536 | final diagnostic |
| Explicit loose hadronic diagnostic selection | 2,855,325 | 0.935985 | 724,091 | 0.938432 | 7.977 | comparison only |
| Explicit tight hadronic diagnostic selection | 2,179,204 | 0.714350 | 557,772 | 0.722880 | 7.815 | comparison only |

: Diagnostic selection approach comparison from `phase3_selection/outputs/selection_comparison.json`. Floating-point entries are rounded for table layout, and the source JSON retains full precision. The chi2/ndf values summarize normalized-shape disagreement, not a model fit. {#tbl:selection-comparison}

<!-- FLAGSHIP: Phase 3 archive cutflow is the core selection-accounting closure figure. -->
![Archive hadronic cutflow for the stored passesAll diagnostic mask. The sequence applies the component flags that remain cumulative with the stored final mask and ends at the exact final diagnostic count used elsewhere in Phase 3. The final row, 2,889,543 data events and 731,006 MC events, matches the selected counts in @tbl:selection-comparison and closes the accounting issue found during Phase 3 review.](figures/archive_cutflow.pdf){#fig:phase3-archive-cutflow}

<!-- FLAGSHIP: Phase 3 selection comparison is the core diagnostic-selection choice figure. -->
![Hadronic diagnostic approach comparison using the same event-level variables for each approach. The stored archive flag is retained as the final diagnostic selection because it reflects the ntuple production semantics, even though its median diagnostic chi2/ndf is not the smallest among the three approaches. The explicit selections remain useful for stress-testing diagnostic stability but are not promoted to measurement operating points.](figures/selection_approach_comparison.pdf){#fig:phase3-selection-comparison}

The loose diagnostic selection thresholds were derived from quantiles of data events passing the archived `passesAll` flag. These thresholds are documented in `phase3_selection/outputs/hadronic_cutflows.json` and are used only to explain the diagnostic cross-check selection. They are not optimized to recover a physics result and are not used to tune MC agreement.

| Loose diagnostic cut | Threshold | Tight diagnostic cut | Threshold | Source |
| --- | ---: | --- | ---: | --- |
| Charged multiplicity minimum | 8 | Charged multiplicity minimum | 12 | `hadronic_cutflows.json.thresholds` |
| Scalar visible momentum minimum [GeV] | 59.690422821044926 | Scalar visible momentum minimum [GeV] | 71.8389892578125 | `hadronic_cutflows.json.thresholds` |
| Missing momentum maximum [GeV] | 18.48646060943604 | Missing momentum maximum [GeV] | 12.674668693542486 | `hadronic_cutflows.json.thresholds` |
| Missing transverse momentum maximum [GeV] | 16.57017169952393 | Missing transverse momentum maximum [GeV] | 10.608801651000991 | `hadronic_cutflows.json.thresholds` |

: Diagnostic loose and tight threshold definitions from `phase3_selection/outputs/hadronic_cutflows.json`. These cuts define cross-check selections only. {#tbl:diagnostic-thresholds}

<!-- COMPOSE: Phase 3 N-1 group; carry forward as a 2x2 composed figure from nminus1_charged_multiplicity, nminus1_visible_momentum, nminus1_missing_momentum, and nminus1_missing_transverse_momentum. -->
![N-1 charged-multiplicity distribution for the explicit loose diagnostic selection. All other loose diagnostic cuts are applied, and the threshold line marks the data-quantile-derived minimum used only for the cross-check selection. The plot demonstrates that the explicit selection is a diagnostic probe of the archive, not a tuned precision event selection.](figures/nminus1_charged_multiplicity.pdf){#fig:phase3-nminus1-charged}

![N-1 scalar visible-momentum distribution for the explicit loose diagnostic selection. All other loose diagnostic cuts are applied, and the threshold line marks the data-quantile-derived minimum. The broad data/MC shape disagreement reinforces the Phase 3 decision that visible momentum is rejected as a precision input and retained only for diagnostics.](figures/nminus1_visible_momentum.pdf){#fig:phase3-nminus1-visible}

![N-1 missing-momentum distribution for the explicit loose diagnostic selection. All other loose diagnostic cuts are applied, and the threshold line marks the data-quantile-derived maximum. The figure is useful for understanding archive-selection behavior, but it cannot supply tau-pair purity or a missing-energy invisible-width result without labels or control regions.](figures/nminus1_missing_momentum.pdf){#fig:phase3-nminus1-missp}

![N-1 missing-transverse-momentum distribution for the explicit loose diagnostic selection. All other loose diagnostic cuts are applied, and the threshold line marks the data-quantile-derived maximum. The variable is comparatively useful as a diagnostic, but the current artifacts still do not provide the independent channel model required for a measurement.](figures/nminus1_missing_transverse_momentum.pdf){#fig:phase3-nminus1-misspt}

The final variable-quality decisions are shown in @tbl:variable-quality. All entries come from `phase3_selection/outputs/variable_quality.json`. The table is intentionally conservative: variables with poor data/MC diagnostic agreement are not promoted to precision inputs, and variables with marginal diagnostic agreement remain diagnostic only.

| Variable | Data entries | MC entries | chi2/ndf | Quality | Decision |
| --- | ---: | ---: | ---: | --- | --- |
| Charged hadron multiplicity | 2,889,543 | 731,006 | 25.048639327435712 | poor diagnostic modelling | reject as precision input; plot only as diagnostic |
| Particle multiplicity | 2,889,543 | 731,006 | 66.47423745085304 | poor diagnostic modelling | reject as precision input; plot only as diagnostic |
| Scalar visible momentum | 2,889,543 | 731,006 | 78.81056998122956 | poor diagnostic modelling | reject as precision input; plot only as diagnostic |
| Missing momentum | 2,889,543 | 731,006 | 6.616353620214821 | poor diagnostic modelling | reject as precision input; plot only as diagnostic |
| Missing transverse momentum | 2,889,543 | 731,006 | 4.202325007947105 | marginal diagnostic modelling | diagnostic only, not precision input |
| Thrust | 2,889,543 | 731,006 | 6.571503312047378 | poor diagnostic modelling | reject as precision input; plot only as diagnostic |
| Sphericity | 2,889,543 | 731,006 | 4.621537967742781 | marginal diagnostic modelling | diagnostic only, not precision input |
| Aplanarity | 2,889,543 | 731,006 | 14.455013005571633 | poor diagnostic modelling | reject as precision input; plot only as diagnostic |

: Final diagnostic variable-quality table from `phase3_selection/outputs/variable_quality.json`. These are normalized-shape diagnostics, not validation tests for a fitted model. {#tbl:variable-quality}

# Corrections / Unfolding

No unfolding is part of the nominal analysis strategy. The intended method is a counting and extraction measurement with efficiency, background, luminosity, beam-energy, radiative-correction, and QCD-theory ingredients. In Phase 4a these contracts are inactive because the full required input set was not recovered. This section records the intended formulas so that the unblocking requirements are explicit, but no correction factor or derived physics value is computed from them.

The intended channel-count correction starts from the selected observed count for category $c$ in energy or period bin $k$. With signal efficiency $\epsilon_{c,k}$ and background estimate $B_{c,k}$, the corrected signal count would be

$$
N^{corr}_{c,k}
= \frac{N^{obs}_{c,k} - B_{c,k}}{\epsilon_{c,k}} .
$$ {#eq:count-correction}

Equation @eq:count-correction is inactive in Phase 4a. The required category labels, lepton samples or published channel counts, background model, and efficiency estimates are absent. Filling this equation with guessed categories or using the hadronic diagnostic count as if it represented the full channel set would violate decisions D5 and D7.

For absolute cross sections, the intended relation would be

$$
\sigma_{c,k}
= \frac{N^{corr}_{c,k}}{\mathcal{L}_{k}} ,
$$ {#eq:cross-section}

where $\mathcal{L}_{k}$ is the independent integrated luminosity for the same period or energy bin. Equation @eq:cross-section is inactive because the newly transcribed luminosity table has not been converted into a reviewed local period/covariance model. This note does not set $\mathcal{L}_{k}=N/\sigma$ from the same local event counts; doing so would violate D1 and D14.

The hadronic pole cross section contract follows the LEP pseudo-observable convention cited in the strategy [@LEPEWWG2006]:

$$
\sigma^0_{had}
=
\frac{12\pi}{M_Z^2}
\frac{\Gamma_{ee}\Gamma_{had}}{\Gamma_Z^2}.
$$ {#eq:pole-cross-section}

Equation @eq:pole-cross-section is a definition-level contract, not a Phase 4a result. The local analysis has no active luminosity-normalized cross sections, no reviewed beam-energy covariance model, and no active radiative-correction model, so it cannot fit or infer the quantities in this expression.

The intended invisible-width chain is also inactive. If $\sigma^0_{had}$ and $R_\ell$ were available in the LEP convention, the strategy would form

$$
\frac{\Gamma_{inv}}{\Gamma_{\ell\ell}}
=
\sqrt{
\frac{12\pi R_\ell}{M_Z^2 \sigma^0_{had}}
}
- R_\ell - \sum_{\ell=e,\mu,\tau}1 ,
$$ {#eq:invisible-width-ratio}

followed by

$$
N_\nu
=
\frac{\Gamma_{inv}/\Gamma_{\ell\ell}}
{(\Gamma_{\nu\nu}/\Gamma_{\ell\ell})_{SM}} .
$$ {#eq:nnu-contract}

Equations @eq:invisible-width-ratio and @eq:nnu-contract are blocked because both $\sigma^0_{had}$ and $R_\ell$ are unavailable locally. The analysis also has no active covariance for propagating the nonlinear transformation, so it cannot quote a sensitivity, pull, or expected precision for $N_\nu$.

The intended $\alpha_s(M_Z)$ extraction is downstream of $R_\ell$. Its contract is that the measured $R_\ell$ would be compared to a cited electroweak and QCD prediction, with perturbative coefficients and correction terms taken from verified sources [@BaikovChetyrkinKuehn2010; @BaikovChetyrkinKuehnRittinger2012; @PDGQCD2025]:

$$
R_\ell^{pred}(\alpha_s)
=
R_\ell^{EW}
\left[
1 + \sum_{n=1}^{4} c_n
\left(\frac{\alpha_s(M_Z)}{\pi}\right)^n
+ \delta_{mass}
+ \delta_{singlet}
+ \delta_{EW-QCD}
\right].
$$ {#eq:alpha-contract}

Equation @eq:alpha-contract is intentionally schematic at Phase 4a. The strategy requires the exact coefficients, electroweak normalization, mass terms, singlet terms, mixed electroweak-QCD terms, and numerical inversion checks before any extraction can be activated. Because $R_\ell$ itself is blocked, retrieving those theory inputs is lower priority than recovering the measurement inputs, but it remains a necessary downstream item.

An active extraction would propagate uncertainties through a covariance model. The intended first-order propagation contract is

$$
V_y
=
J V_x J^T,
\qquad
J_{ij}
=
\frac{\partial y_i}{\partial x_j},
$$ {#eq:cov-propagation}

where $x$ collects corrected counts, luminosities, beam energies, backgrounds, efficiencies, and external theory inputs. Equation @eq:cov-propagation is inactive because no active input vector $x$ or covariance $V_x$ exists. A diagonal placeholder would be misleading and is therefore not produced.

The correction-chain status is summarized in @tbl:correction-status. This table is the Phase 4a correction result: not a set of numbers, but a precise explanation of which mathematical contracts remain inactive and why.

| Contract | Intended role | Phase 4a status | Blocking input |
| --- | --- | --- | --- |
| Corrected channel counts, @eq:count-correction | Counts after efficiency and background correction | inactive | channel samples/counts, labels, efficiencies, backgrounds |
| Absolute cross sections, @eq:cross-section | Luminosity-normalized scan points | inactive | independent luminosity table |
| Pole cross section, @eq:pole-cross-section | Lineshape pseudo-observable | inactive | cross sections, beam energies, radiative corrections |
| Invisible width, @eq:invisible-width-ratio and @eq:nnu-contract | $N_\nu$ extraction | inactive | $\sigma^0_{had}$ and $R_\ell$ |
| QCD inversion, @eq:alpha-contract | $\alpha_s(M_Z)$ extraction | inactive | $R_\ell$ and exact cited theory contract |
| Covariance propagation, @eq:cov-propagation | uncertainty propagation | inactive | active model inputs and covariance |

: Inactive correction and extraction contracts for Phase 4a. The note preserves the intended method without fabricating unavailable correction machinery. {#tbl:correction-status}

# Systematic Uncertainties

The Phase 4a systematic program cannot be evaluated numerically because the measurement model is not constructible. This does not mean the systematic program is optional. The required sources are carried forward from the extraction convention, the reference-analysis context, and `phase4_inference/4a_expected/outputs/commitment_status.json`. Each subsection below follows the required structure adapted to a blocked source: physical origin, evaluation method that would be used, numerical impact status, and interpretation.

No arbitrary placeholder uncertainty is assigned. In particular, there is no flat background inflation, no guessed luminosity uncertainty, no toy covariance, and no MC-statistical term for an efficiency that has not been defined. The correct Phase 4a systematic statement is that every required source is blocked or not applicable until the measurement inputs are recovered.

## Luminosity

The luminosity uncertainty controls absolute cross sections and therefore the lineshape normalization. Its physical origin is the independent normalization of collision exposure for each period or energy point. For this analysis, the luminosity must be external to the local signal counts because D1 forbids deriving it from those same counts.

The intended evaluation method is to use a machine-readable ALEPH or LEP luminosity table with per-energy or per-period values, uncertainties, and correlation labels. Phase 4a now provides a machine-readable transcription of ALEPH Table 4 and Tables 5-7, and the Table 4 rows have been mapped to local `Energy` metadata by year. Those values still do not enter @eq:cross-section because the exact local period mapping, the active covariance model, and the Ref. 41 complementary covariance material are incomplete.

The numerical impact is therefore not evaluated. The entry in `commitment_status.json.reference_systematics` now says that luminosity is partially recovered but still blocked by period mapping and covariance completeness. This source is still total-blocking for $M_Z$, $\Gamma_Z$, and $\sigma^0_{had}$ because the transcribed table has not become an active, reviewed luminosity model.

The interpretation is straightforward: luminosity recovery has moved from "find the published table" to "complete and review the period mapping and covariance package." Any future attempt to infer luminosity from local event counts would make the result circular and should be rejected before Phase 4b.

## Beam Energy

Beam energy determines the horizontal coordinate of the scan and directly affects the interpretation of the Z pole mass and width. Its physical origin is the accelerator energy calibration and the period-to-period correlation of the scan points. Local reconstructed `Energy` branch metadata show useful coverage but are not a substitute for the calibrated beam-energy table.

The intended evaluation method is to use independent beam-energy assignments and uncertainties, including correlations, for each period or energy bin. Phase 4a now transcribes ALEPH Table 2 and Table 4 energy content, but Table 2 preserves the paper's printed covariance convention and has not been converted into an active numerical covariance. These values would be used in the lineshape model and would propagate to $M_Z$ and $\Gamma_Z$ through the fit covariance only after review.

No numerical impact is assigned. `expected_diagnostics.json.local_diagnostics_from_prior_phases` records the local data energy range and the single local MC energy, but those numbers are feasibility diagnostics only. They do not quantify beam-energy uncertainty.

The interpretation is that local energy metadata are sufficient to show the analysis has scan-like data and to support the Table 4 mapping test, but insufficient to fit the scan. Completing a calibrated beam-energy and covariance model remains a mandatory precursor to any absolute lineshape result.

## Selection Efficiency and Acceptance

Selection efficiency and acceptance connect selected reconstructed categories to the underlying physics channels. Their physical origin is detector response, reconstruction, event-quality requirements, and category-specific selection criteria. For a four-channel Z-pole extraction, efficiencies would be defined for hadronic, e+e-, mu+mu-, and tau+tau- categories by period and energy.

The intended evaluation method is MC-derived and control-sample-validated efficiency estimation with binning chosen for adequate statistics. That chain requires validated channel labels or published channel counts, a detector-level correction source, and independent control samples or sidebands. The local archive supports only hadronic-Z diagnostic selections at the current stage.

The numerical impact is blocked. Phase 3 selected 2,889,543 data events and 731,006 MC events with the stored archive diagnostic selection, but these are diagnostic counts from `selection_comparison.json`, not selection efficiencies. No efficiency correction or acceptance correction is derived from them.

The interpretation is that hadronic diagnostic stability cannot be promoted into a full correction model. The analysis must recover channel labels, external counts, or inclusive/leptonic samples before this source can be evaluated.

## Lepton ID, Category Migration, and Bhabha Treatment

Lepton identification and category migration are essential for $R_\ell$, $N_\nu$, and $\alpha_s(M_Z)$. The physical origin is misclassification among hadronic, electron, muon, and tau categories, plus the special electron-channel treatment required by Bhabha scattering and s/t interference. Without these terms, the ratio extraction would not correspond to the LEP pseudo-observable definition.

The intended evaluation method is a four-channel efficiency and migration matrix with independent validation of purity or contamination. The electron channel would require a cited or implemented Bhabha t-channel and s/t-interference correction with covariance before it could enter the nominal $R_\ell$ average. The current local files have `process = -1` everywhere in the recovered label audit, no validated compact-PID mapping, no electron or muon PID seeds in data, and no inclusive/leptonic samples.

The numerical impact is not evaluated. `yields.json` records 0 data strict-two-charged seeds, 0 electron-PID seeds, and 0 muon-PID seeds. These numbers are recoverability diagnostics; they are not migration probabilities.

The interpretation is total blocking for $R_\ell$, $N_\nu$, and $\alpha_s(M_Z)$. The tau-like topology seed count is not enough because it has no objective purity estimate or truth-label support.

## Background Normalization and Composition

Background normalization and composition account for non-signal processes and instrumental contamination in each selected category. The physical sources include two-photon events, four-fermion processes, cosmic and beam backgrounds, lepton mis-ID, and electron-channel Bhabha components. The source list is defined in the Phase 1 strategy and follows the extraction-convention expectation that every background variation be tied to a measured or cited uncertainty.

The intended evaluation method is source-specific: MC or sideband estimates with transfer factors, closure checks, and measured uncertainties. This chain requires signal and control-region definitions for each physics category. Since the current analysis has no active four-channel selection, no signal-region category model, and no validated control-region purity, a background model cannot be built.

No numerical impact is assigned. The absence of a background estimate is not treated as a zero uncertainty. The Phase 4a systematic completeness table marks background normalization and composition as blocked.

The interpretation is that a future unblocked analysis must evaluate backgrounds before any expected result is produced. A fake background systematic would conceal the more serious problem that the categories themselves are missing.

## ISR, FSR, and Electroweak Radiative Corrections

Initial-state radiation, final-state radiation, photon exchange, gamma-Z interference, and electroweak corrections connect raw observed cross sections to the LEP pseudo-observable convention. Their physical origin is that the measured event rate at a reconstructed energy is not the same object as the deconvoluted pole cross section or width ratio. The reference analyses treat this as part of the lineshape and pseudo-observable machinery [@ALEPHZedometry1999; @LEPEWWG2006].

The intended evaluation method is to implement a cited LEP-style or parity-validated modern correction framework, with uncertainties and correlations propagated through the fit. This requires corrected cross sections or corrected channel ratios as inputs. Because the local analysis has neither absolute cross sections nor $R_\ell$, there is no quantity to correct.

No numerical impact is assigned. `commitment_status.json.reference_systematics` marks this source as blocked because no corrected cross sections or $R_\ell$ input exist. Any numerical value inserted here would be disconnected from a real likelihood.

The interpretation is that radiative corrections remain a mandatory downstream component. They are not the first blocker to solve, but they must be solved before a quoted pseudo-observable can be compared quantitatively to ALEPH or LEP references.

## Hadronization and QCD Model for alpha_s(M_Z)

The hadronization and QCD model source affects the planned $\alpha_s(M_Z)$ extraction through the mapping from $R_\ell$ to a QCD prediction. Its physical origin includes perturbative QCD coefficients, quark-mass terms, singlet terms, mixed electroweak-QCD effects, and missing higher-order uncertainties. The strategy requires cited coefficients and cross-checks against the QCD literature [@BaikovChetyrkinKuehn2010; @BaikovChetyrkinKuehnRittinger2012; @PDGQCD2025].

The intended evaluation method is to implement the exact $R_\ell^{pred}(\alpha_s)$ theory contract in @eq:alpha-contract and independently reproduce reference inputs before inversion. However, this source is downstream of $R_\ell$. Since $R_\ell$ cannot be measured from the current local files, the QCD inversion cannot be activated.

No numerical impact is assigned. The Phase 4a blocker matrix lists the exact $R_\ell$ to $\alpha_s(M_Z)$ theory contract as `blocked_after_R_l`, which is the correct ordering. Retrieving coefficients before recovering $R_\ell$ would not unblock the measurement.

The interpretation is that event-shape $\alpha_s(M_Z)$ is not an acceptable substitute. Decision D10 explicitly forbids replacing the requested $R_\ell$-based extraction with an event-shape result.

## MC Statistics

MC statistical uncertainty would arise from finite simulated samples used to estimate efficiencies, migrations, backgrounds, and acceptance corrections. The local reconstructed MC has 771,597 `t` entries and the hadronic diagnostic selection retains 731,006 of them according to `selection_comparison.json`. Those counts are large enough for some diagnostics, but they do not define the MC-statistical uncertainty of a measurement correction.

The intended evaluation method is binomial, multinomial, toy, or likelihood-based propagation depending on the efficiency or background object. This requires a defined correction object and category model. In the current blocked Phase 4a state, no such object exists.

No numerical impact is assigned. The MC count is documented in @tbl:mc-summary, but it is not converted into a systematic uncertainty. Doing so would imply a correction chain that has not been built.

The interpretation is that MC statistics will become relevant after labels, channel samples, luminosity, beam energy, and off-peak modelling are recovered. Until then, the dominant issue is not finite MC precision but missing model definition.

## Correlated Covariance and Fit Model

A correlated covariance and fit model are required to combine scan points, categories, efficiency corrections, backgrounds, luminosity, beam energy, radiative corrections, and external theory inputs. The physical origin is that many uncertainties are shared across periods, channels, or derived quantities. Ignoring correlations would make any comparison to reference analyses unreliable.

The intended evaluation method is a full covariance or likelihood model. For a chi2 fit, the intended goodness-of-fit statistic would be

$$
\chi^2(\theta)
=
\left(\mathbf{d}-\boldsymbol{\mu}(\theta)\right)^T
V^{-1}
\left(\mathbf{d}-\boldsymbol{\mu}(\theta)\right),
$$ {#eq:chi2-contract}

where $\mathbf{d}$ is the vector of corrected observed inputs and $\boldsymbol{\mu}(\theta)$ is the prediction at model parameters $\theta$. Equation @eq:chi2-contract is inactive in Phase 4a because neither $\mathbf{d}$ nor $V$ exists for the requested measurement.

The numerical impact is not evaluated. `expected_diagnostics.json` has an empty `closure_tests` list and an empty `systematics_propagated` list, and `INFERENCE_EXPECTED.md` states that no covariance matrix, nuisance-parameter fit, toy goodness-of-fit, closure pull, systematic impact table, or per-systematic impact figure is produced.

The interpretation is that there is no hidden fit result to review. The absence of a covariance matrix is a direct consequence of blocked upstream inputs, not a documentation omission.

The systematic completeness summary from `commitment_status.json.reference_systematics` is reproduced in @tbl:systematic-completeness.

| Source | Convention status | Reference-analysis role | Phase 4a status |
| --- | --- | --- | --- |
| Luminosity | Required | ALEPH/LEP/OPAL/L3 method context | Partially recovered: ALEPH PDF luminosity rows and luminosity systematic/correlation tables are machine-readable locally, but period mapping and full covariance completeness remain incomplete |
| Beam energy | Required | ALEPH/LEP/OPAL/L3 method context | Partially recovered: ALEPH PDF centre-of-mass energies and scan-point energy covariance content are machine-readable locally, but the full active covariance/mapping package remains incomplete |
| Selection efficiency and acceptance | Required | ALEPH/LEP/OPAL/L3 method context | Blocked for full measurement; only hadronic diagnostics exist |
| Lepton ID, category migration, and Bhabha treatment | Required | ALEPH/LEP/L3 method context | Blocked: lepton samples, labels, PID mapping, and electron-channel corrections are missing |
| Background normalization and composition | Required | ALEPH/LEP/OPAL/L3 method context | Blocked: no channel model or control-region model can be built |
| ISR, FSR, and electroweak radiative corrections | Required | LEP pseudo-observable method context | Blocked: no corrected cross sections or $R_\ell$ input exist |
| Hadronization and QCD model for $\alpha_s(M_Z)$ | Required | ALEPH/PDG/QCD references | Blocked: $R_\ell$ is unavailable, so no inversion is attempted |
| MC statistics | Required when efficiencies/backgrounds are derived | Reference analyses propagate finite simulated samples | Blocked: no efficiency or background estimate is derived |
| Correlated covariance and fit model | Required | LEP EWWG and final lineshape analyses | Blocked: no valid likelihood or chi2 model exists |

: Phase 4a systematic completeness table from `phase4_inference/4a_expected/outputs/commitment_status.json`. The blocked entries are mandatory sources whose evaluation depends on recovered inputs. {#tbl:systematic-completeness}

# Cross-Checks

The completed cross-checks in this blocked Phase 4a note are not fit validations. They are process-safety and recoverability checks: they verify that the analysis did not silently redefine the measurement, did not use circular luminosity, did not promote diagnostics to precision inputs, and did not fabricate a 10% unblinding target. Each cross-check has a concrete artifact or JSON output.

## Local Recovery Checks

Phase 3 performed targeted recovery checks for the missing ingredients. The result is a complete blocked status across the local tree/branch label search, inclusive or leptonic sample availability, PID/lepton-ID mapping, independent luminosity and beam energy, and off-peak detector-level MC. The check statuses in @tbl:recovery-checks come from `phase3_selection/outputs/recovery_status.json` and are repeated in `expected_diagnostics.json`.

| Recovery check | Status | Key evidence |
| --- | --- | --- |
| Local tree and branch label recovery | blocked | `process` is constant at -1; no validated channel labels |
| Inclusive or leptonic sample availability | blocked | 0 local leptonic-sample filenames; 0 strict two-charged data seeds; 15 low-multiplicity data seeds |
| PID or lepton-ID mapping | blocked | no local auxiliary PID mapping; no validated electron or muon data seeds |
| Independent luminosity and beam-energy table | partially recovered but blocked | ALEPH PDF tables transcribed and mapped by local Energy metadata; exact period mapping, Ref. 41 covariance, and active use contract incomplete |
| Off-peak detector-level MC | blocked | data span 89.37799835205078 to 93.04399871826172 GeV; MC has one reconstructed energy value |

: Local recovery checks from `phase3_selection/outputs/recovery_status.json`. These checks are the primary Phase 3 cross-checks for whether the original measurement can resume. {#tbl:recovery-checks}

The recovery checks are independent of the final expected-result decision in a limited but important sense: they inspect metadata, file availability, labels, and auxiliary inputs rather than fitting the requested physics outputs. They are also not tautological comparisons to a reference result. Their conclusion is that the measurement inputs are absent, so the correct downstream action is to stop before unblinding rather than to produce a weak or circular result.

## Circular-Luminosity Guard

The circular-luminosity guard is implemented by absence: no luminosity is derived, no absolute cross section is quoted, and no lineshape parameter is estimated. `commitment_status.json.strategy_decisions` marks D1 as implemented with the Phase 4a disposition: "Implemented as a hard guard: no luminosity is derived and no absolute result is quoted." The same file now marks D14 as blocked rather than fully implemented: the ALEPH PDF material is machine-readable locally, but it is not yet a reviewed period-mapped luminosity and beam-energy model.

This cross-check matters because the local data event count is large enough to tempt a back-calculation. The guard prevents the analysis from using the final signal count to infer the normalization that would then be used to fit the same signal count. Such a loop could produce an artificially self-consistent result with no independent normalization content.

## Event-Shape-Substitution Guard

Decision D10 forbids substituting an event-shape $\alpha_s(M_Z)$ result for the requested $R_\ell$-based extraction. Phase 2 and Phase 3 did produce event-shape diagnostics, but those diagnostics are not an alternative $\alpha_s(M_Z)$ measurement. The current note therefore uses thrust, sphericity, and aplanarity plots only to document archive modelling and selection behavior.

The selected diagnostic event-shape plots in Figures @fig:phase3-selected-thrust and @fig:phase3-selected-sphericity show why the event-shape route would be inappropriate even as a pragmatic fallback. In `variable_quality.json`, thrust has chi2/ndf 6.571503312047378 and sphericity has chi2/ndf 4.621537967742781 after the stored archive selection. Those values are diagnostic shape-disagreement indicators, not a validated event-shape correction chain.

<!-- COMPOSE: Phase 3 selected-variable diagnostics; carry forward as one grouped diagnostic from selected_thrust, selected_sphericity, selected_charged_multiplicity, selected_missing_momentum, and selected_visible_momentum. -->
![Thrust after the stored hadronic archive selection. The normalized-shape chi2/ndf is 6.571503312047378 in `variable_quality.json`, so the variable is rejected as a precision input and retained only as a diagnostic. This figure documents the event-shape-substitution guard: event-shape diagnostics exist, but they are not the requested $R_\ell$-based $\alpha_s(M_Z)$ extraction.](figures/selected_thrust.pdf){#fig:phase3-selected-thrust}

![Sphericity after the stored hadronic archive selection. The normalized-shape chi2/ndf is 4.621537967742781 in `variable_quality.json`, which is classified as marginal diagnostic modelling rather than precision validation. The plot supports the conservative decision to avoid using event-shape observables as a replacement measurement.](figures/selected_sphericity.pdf){#fig:phase3-selected-sphericity}

## Diagnostic Selection Stability

The diagnostic selection stability check compares the stored archive selection with explicit loose and tight selections. It is not a closure test, because no truth-level or independent data target exists for the requested four-channel extraction. It is still useful because it verifies that Phase 3 did not hide a single ad hoc cut choice.

The selected-count and median diagnostic chi2/ndf values in @tbl:selection-comparison show that the explicit selections are comparable diagnostics but not measurement operating points. The stored archive selection is kept because it represents the semantics of the local `aftercut` production. This is conservative: it favors auditability over minor diagnostic chi2 differences.

![Charged hadron multiplicity after the stored hadronic archive selection. The normalized-shape chi2/ndf is 25.048639327435712 in `variable_quality.json`, so the variable is rejected as a precision input. The figure remains useful because multiplicity is the strongest visual diagnostic of the local files' hadronic-preselected character.](figures/selected_charged_multiplicity.pdf){#fig:phase3-selected-charged}

![Missing momentum after the stored hadronic archive selection. The normalized-shape chi2/ndf is 6.616353620214821 in `variable_quality.json`, which is too poor to validate a precision input. The plot is retained because missing momentum is relevant to tau-like and two-photon diagnostic sidebands, but it does not create an invisible-width result.](figures/selected_missing_momentum.pdf){#fig:phase3-selected-missp}

![Scalar visible momentum after the stored hadronic archive selection. The normalized-shape chi2/ndf is 78.81056998122956 in `variable_quality.json`, the largest listed final diagnostic disagreement. The figure documents why visible momentum is plot-only in the blocked analysis and why no ad hoc scale correction is introduced.](figures/selected_visible_momentum.pdf){#fig:phase3-selected-visible}

# Statistical Method

No statistical inference model is active in Phase 4a. This section records what the model would need to contain and why constructing it now would be misleading. The intended model would combine selected channel counts, efficiencies, backgrounds, luminosities, beam energies, radiative corrections, and external theory inputs in a likelihood or chi2 with full covariance. The current artifacts lack the inputs needed to define the data vector, prediction vector, nuisance parameters, covariance, and validation toys.

For a counting implementation, the inactive expected-count model would be

$$
\mu_{c,k}
=
\mathcal{L}_{k}\,
\epsilon_{c,k}\,
\sigma_{c,k}(\theta)
+ B_{c,k},
$$ {#eq:expected-count}

where the same independent $\mathcal{L}_{k}$ and calibrated energy index $k$ would be shared across categories. Equation @eq:expected-count is blocked by missing luminosity, missing category efficiencies, missing category backgrounds, and missing scan-dependent acceptance modelling. It is included to define the contract, not to imply that the current local files provide $\mu_{c,k}$.

For a binned or Gaussianized lineshape implementation, the inactive primary fit statistic would be the full-covariance chi2 in @eq:chi2-contract. A diagonal-only diagnostic could be reported in a future active analysis, but it could not replace the primary covariance treatment. The current Phase 4a artifact has no goodness-of-fit toy distribution, no observed chi2, and no nuisance-parameter pulls.

The null statistical outputs are explicit in `phase4_inference/4a_expected/outputs/expected_diagnostics.json`:

| Diagnostic field | Phase 4a value | Interpretation |
| --- | --- | --- |
| `closure_tests` | empty list | no closure test exists because the extraction model is blocked |
| `systematics_propagated` | empty list | no systematic variation is propagated without an active model |
| `figures_produced` | empty list | no Phase 4a fit or systematic figures exist |
| `can_quote.M_Z_Gamma_Z_sigma0_had` | false | no absolute lineshape outputs can be quoted |
| `can_quote.R_l_N_nu_alpha_s` | false | no channel-ratio or downstream QCD outputs can be quoted |

: Null Phase 4a statistical diagnostics from `expected_diagnostics.json`. Empty lists are intentional blocked-status records, not missing documentation. {#tbl:null-stat-diagnostics}

The statistical-method conclusion is therefore a gate decision: Phase 4b should not be run as a 10% data validation of the original measurement. There is no frozen expected model to validate, and a 10% unblinding would not test the requested physics result.

# Results

The Phase 4a result is a blocked-method result. It consists of the blocker matrix, the null physics-result fields, the commitment traceability status, and the statement that the analysis must not proceed to a 10% unblinding until inputs are recovered. No local expected or observed values are quoted for $M_Z$, $\Gamma_Z$, $\sigma^0_{had}$, $R_\ell$, $N_\nu$, or $\alpha_s(M_Z)$.

The explicit null-result table from `expected_diagnostics.json.physics_results` is:

| Requested physics output | Phase 4a field value | Reason |
| --- | --- | --- |
| $M_Z$ | null | independent luminosity/beam energy and active lineshape model absent |
| $\Gamma_Z$ | null | independent luminosity/beam energy and active lineshape model absent |
| $\sigma^0_{had}$ | null | independent luminosity and radiative/pole correction chain absent |
| $R_\ell$ | null | lepton-channel samples/counts, labels, efficiencies, and migration model absent |
| $N_\nu$ | null | downstream of unavailable $\sigma^0_{had}$ and $R_\ell$ |
| $\alpha_s(M_Z)$ | null | downstream of unavailable $R_\ell$ and exact theory contract |

: Phase 4a null physics-result table from `phase4_inference/4a_expected/outputs/expected_diagnostics.json`. These are the only valid expected-result fields for the current blocked state. {#tbl:null-results}

The blocker matrix in @tbl:blocker-matrix is the central Phase 4a output. It is reproduced from `phase4_inference/4a_expected/outputs/blocker_matrix.json`. Each row names a missing input, the physics outputs it blocks, and the exact input required to unblock the original measurement.

| Required input | Status | Needed for | Exact input required to unblock |
| --- | --- | --- | --- |
| Inclusive or leptonic event samples, or published per-channel counts | missing | $R_\ell$, $N_\nu$, $\alpha_s(M_Z)$ | Inclusive or channel-specific event records, or citable per-energy/per-period counts for hadronic, e+e-, mu+mu-, and tau+tau- channels, with selection definitions, backgrounds, efficiencies, and covariance |
| Validated q qbar/e/mu/tau labels or authoritative PID/lepton-ID mapping | missing | four-channel selection and migration corrections | Authoritative ALEPH archive documentation mapping compact PID values and/or event labels to q qbar, e+e-, mu+mu-, tau+tau-, plus validation of channel purity or contamination |
| Independent luminosity and beam-energy table with uncertainties/correlations | published PDF inputs transcribed; mapping partial | absolute cross sections and lineshape parameters | Reviewed conversion of the transcribed ALEPH luminosity/energy/correlation material into exact local period bins, including full covariance material from Ref. 41 or an equivalent published source |
| Off-peak detector-level MC or validated acceptance-versus-energy correction | missing | scan-dependent efficiency and acceptance across data energies | Detector-level MC at the scan energies, or a measured/cited acceptance-versus-energy correction with uncertainty and closure evidence |
| Exact $R_\ell$ to $\alpha_s(M_Z)$ theory contract | blocked_after_R_l | $\alpha_s(M_Z)$ | Cited formula and coefficients, electroweak normalization, mass/singlet/mixed corrections, uncertainties, and independent numerical validation |

: Phase 4a blocker matrix from `blocker_matrix.json`. The final row is downstream of $R_\ell$ recovery; the other rows block construction of the measurement model itself. {#tbl:blocker-matrix}

Commitment traceability is shown in @tbl:strategy-traceability. The status values are from `commitment_status.json.strategy_decisions`. "Implemented" in this table means enforced in the blocked scope, not that a physics result was produced.

| Decision | Phase 4a status | Disposition |
| --- | --- | --- |
| D1 | implemented | no luminosity is derived and no absolute result is quoted |
| D2 | blocked | $N_\nu$ is blocked because $\sigma^0_{had}$ and $R_\ell$ are unavailable |
| D3 | blocked | $\alpha_s(M_Z)$ is blocked because $R_\ell$ and exact downstream theory inputs are unavailable |
| D4 | implemented | ALEPH and LEP references are preserved as validation targets only |
| D5 | implemented | no four-channel extraction is attempted from local aftercut files alone |
| D6 | implemented | no MVA, migration matrix, or four-channel classifier is built |
| D7 | blocked | $R_\ell$ remains blocked until channel inputs are recovered |
| D8 | blocked | ALEPH luminosity and beam-energy source material is partially recovered, but lineshape fitting remains blocked until period mapping, covariance, and off-peak modelling are complete |
| D9 | implemented | no direct missing-energy $N_\nu$ path is substituted |
| D10 | implemented | no event-shape $\alpha_s(M_Z)$ substitute is produced |
| D11 | implemented | no arbitrary systematic variations are invented |
| D12 | blocked | electron-channel Bhabha and interference treatment is blocked with the lepton extraction |
| D13 | blocked | detector-level correction role is downscoped because no correction chain can be activated |
| D14 | blocked | machine-readable source transcription exists, but no absolute expected results are quoted until the period-mapped luminosity/beam-energy model is reviewed |
| D15 | implemented | the original goal is preserved rather than redefined around hadronic diagnostics |

: Strategy decision traceability from `commitment_status.json`. The table is a review guard against silently replacing Phase 1 commitments. {#tbl:strategy-traceability}

The extraction convention status is reproduced in @tbl:extraction-status. It shows that the blocked status is systematic rather than accidental: every active extraction requirement that depends on the unavailable model inputs is blocked, while independence guards are implemented.

| Extraction commitment | Status | Phase 4a disposition |
| --- | --- | --- |
| MC pseudo-data for Phase 4a | blocked | nominal four-channel/counting or lineshape model cannot be constructed |
| Fixed random seed | not applicable | no pseudo-data generation or subsampling is performed |
| Per-subperiod granularity | blocked | year and energy metadata plus Table 4 rows exist, but local merged files do not yet support exact period assignment |
| Counting vs likelihood extraction | blocked | nominal model cannot be constructed |
| Uncertainty propagation | blocked | no result, covariance, or transformed quantity exists to propagate |
| Efficiency binning | blocked | no four-channel efficiency or acceptance model can be defined |
| Data-derived calibration or scale factors | blocked | no independent control sample or PID mapping exists for missing lepton channels |
| Calibration independence | implemented | no back-substitution or circular calibration is used |
| Tag/selection efficiency | blocked | nominal extraction model cannot be constructed |
| Efficiency correlation | blocked | nominal extraction model cannot be constructed |
| MC efficiency model | blocked | single-energy local MC cannot support scan-dependent detector corrections |
| Non-signal contamination | blocked | no signal-region category model or background-control model can be built |
| Background composition | blocked | no category background mixture exists without lepton samples and labels |
| Hadronization model | blocked | no corrected hadronic or $R_\ell$ observable exists for generator comparison |
| Physics parameters | blocked | external parameter variations are not meaningful without active extraction formula |
| Flavour composition | blocked | no hadronic/leptonic migration model exists |
| Production fractions | blocked | no external production fractions enter an active model |
| Independent closure test | blocked | closure test would be tautological or impossible without labels and independent inputs |
| Parameter sensitivity table | blocked | no model parameters enter an active extraction |
| Operating point stability | not applicable | Phase 3 operating points were diagnostic only |
| Per-subperiod consistency | blocked | no extracted result exists to compare across periods |
| 10% diagnostic sensitivity | blocked | Phase 4b cannot proceed while Phase 4a is blocked |

: Extraction convention status from `commitment_status.json.extraction_commitments`. {#tbl:extraction-status}

The Phase 4a result statement is therefore: the original full measurement remains blocked, and the correct action is input recovery followed by strategy revision and re-review. The local archive diagnostics are useful and should be preserved, but they are not a measurement result.

# Comparison to Prior Results and Theory

The prior ALEPH, LEP, OPAL, L3, PDG, and QCD sources define the validation and methodology context [@ALEPHZedometry1999; @LEPEWWG2006; @OPALZedometry2000; @L3ZPole2000; @BaikovChetyrkinKuehn2010; @BaikovChetyrkinKuehnRittinger2012; @PDGQCD2025]. In an active Phase 4a note, this section would compare expected sensitivity and later observed outputs to those references with pulls, ratios, or full-covariance chi2 values. This note cannot do that because no local physics output exists.

The absence of a comparison metric is intentional. A pull requires a local central value and uncertainty for the same observable convention. `expected_diagnostics.json.physics_results` has null values for all requested outputs, so any comparison to the reference values would either present reference values as if they were local results or fabricate local uncertainties. Both would be scientifically misleading.

The only valid comparison at Phase 4a is methodological. The reference analyses require the same classes of inputs that are missing here: independent luminosity, beam energy, channel definitions, efficiencies, backgrounds, radiative corrections, and covariance treatment. The Phase 4a systematic completeness table in @tbl:systematic-completeness records that parity. The local analysis fails before the comparison stage because it lacks the inputs needed to instantiate the common method.

# Conclusions

Phase 4a does not produce expected values for the requested Z-pole and QCD outputs. That is the correct conclusion given the current evidence. The local archive supports hadronic-Z diagnostics, metadata inventory, selection-accounting checks, and recoverability studies, but it does not support a quoted expected or observed measurement of $M_Z$, $\Gamma_Z$, $\sigma^0_{had}$, $R_\ell$, $N_\nu$, or $\alpha_s(M_Z)$.

The most important guardrails were enforced. Luminosity was not derived from event counts. The local hadronic diagnostic selection was not rebranded as the full four-channel measurement. Event-shape diagnostics were not used as a substitute $\alpha_s(M_Z)$ path. No fake likelihood, closure test, covariance matrix, correction factor, or systematic budget was introduced.

Phase 4b should not proceed as a 10% data validation of the original measurement. A 10% unblinding would require a frozen expected model and a defined comparison target. At present the expected model is absent for documented input reasons, so the next scientifically meaningful step is input recovery, not partial unblinding.

# Future Directions

The downscoping protocol in `methodology/12-downscoping.md` says that future directions are for genuinely infeasible improvements, missing external inputs, or methods that cannot be implemented in the current session. The items below satisfy that standard because they require external information or data products not present in the current repository or local archive.

Priority 1 is to recover inclusive or channel-specific event inputs. The acceptable unblocking input is either inclusive/leptonic event records or citable per-energy/per-period counts for hadronic, e+e-, mu+mu-, and tau+tau- channels, including selection definitions, backgrounds, efficiencies, and covariance. Without this, $R_\ell$, $N_\nu$, and $\alpha_s(M_Z)$ remain blocked.

Priority 2 is to recover authoritative channel labels or PID/lepton-ID mapping. The local `process` field is constant at -1, and the compact `pid` values are not validated for ALEPH lepton identification. A future analysis needs authoritative archive documentation or externally validated labels plus a purity or contamination study.

Priority 3 is to complete the independent luminosity and beam-energy recovery. The ALEPH PDF table is now machine-readable locally, so the remaining work is exact local period mapping, recovery of the Ref. 41 complementary covariance material or an equivalent published covariance source, and review of the active luminosity/energy use contract. This input is still mandatory for any absolute cross-section, $M_Z$, $\Gamma_Z$, or $\sigma^0_{had}$ statement.

Priority 4 is to recover off-peak detector-level MC or a validated acceptance-versus-energy correction. The local data span 89.37799835205078 to 93.04399871826172 GeV, while the local detector-level MC has one reconstructed energy value. Any scan-dependent correction must either use detector-level MC at the scan energies or a measured/cited energy-dependence correction with closure evidence.

Priority 5 is to finalize the exact $R_\ell$ to $\alpha_s(M_Z)$ theory contract after $R_\ell$ itself becomes measurable. The future implementation must cite the exact perturbative coefficients and correction terms, define the electroweak normalization, propagate uncertainties, and independently validate the numerical inversion against reference contexts.

Once any high-priority input is recovered, the strategy should be revised and re-reviewed before reactivating Phase 4 inference. That revision should preserve the current blocked note as an audit record and produce a new expected-results artifact rather than overwriting this one.

# Known Limitations and Open Questions

The most significant limitation is the missing four-channel measurement input. It was actively investigated in Phase 2 and Phase 3 by inspecting local schemas, process labels, seed counts, file names, and public-source recovery options. Its impact is total for $R_\ell$, $N_\nu$, and $\alpha_s(M_Z)$: all three corresponding fields are null in `expected_diagnostics.json`. The concrete fix is to recover inclusive/leptonic samples, published per-channel counts, or validated external channel labels.

The second limitation is incomplete independent luminosity and beam-energy information. Phase 4a recovered and transcribed the published ALEPH PDF tables, but exact local period mapping and full covariance recovery remain incomplete. Its impact is still total for absolute cross sections and lineshape parameters: `can_quote.M_Z_Gamma_Z_sigma0_had` is false. The concrete fix is to complete the mapping/covariance package and review it before any fit.

The third limitation is the single-energy local detector-level MC. The local MC energy range is 91.19999694824219 to 91.19999694824219 GeV, while the data energy range is 89.37799835205078 to 93.04399871826172 GeV. Its impact is that off-peak detector acceptance cannot be modelled across the scan from the current MC alone. The concrete fix is off-peak detector-level MC or a measured/cited acceptance-versus-energy correction with closure evidence.

The fourth limitation is that diagnostic data/MC differences are large for several variables. After the stored archive selection, scalar visible momentum has chi2/ndf 78.81056998122956 and charged multiplicity has chi2/ndf 25.048639327435712 in `variable_quality.json`. The impact is not a shifted final result, because no result exists; instead, it prevents those variables from being used as uncalibrated precision inputs. The concrete fix would be an independent calibration and closure program after the full measurement inputs are recovered.

The fifth limitation is citation and source retrieval. The strategy and retrieval log record that the requested LEP RAG tools were unavailable, so public-source fallback retrieval was used. The impact is auditability rather than a numerical shift: sources are cited and preserved, but a future orchestrated run should repeat retrieval with the intended corpus tools if they become available. The concrete fix is to rerun the source recovery with the LEP RAG corpus and update the bibliography only with verified records.

# Appendices

The appendices collect audit material that supports the blocked-method conclusion. They are intentionally detailed because this note must remain reproducible and reviewable even though no physics result is quoted.

## Appendix A: Machine-Readable Output Provenance

All local numbers used in the note are traceable to the artifacts listed in @tbl:provenance. When a value comes from a prose artifact rather than a JSON file, the table says so explicitly. No raw ROOT data files were read while writing this note.

| Artifact | Role in this note |
| --- | --- |
| `phase2_exploration/outputs/yields.json` | total event counts, seed counts, year counts, process-count diagnostics |
| `phase2_exploration/outputs/variable_survey.json` | Phase 2 exploratory variable quality metrics |
| `phase2_exploration/outputs/figure_captions.json` | Phase 2 figure provenance and draft captions |
| `phase2_exploration/outputs/event_summary.json` | lepton recoverability reasons and prototype runtime summary |
| `phase2_exploration/outputs/sample_inventory.json` | local file counts, tree-entry counts, schema inventory |
| `phase2_exploration/outputs/schema_summary.json` | branch and tree schema inventory |
| `phase2_exploration/outputs/weight_flag_audit.json` | weight, flag, process, PID, and quality-field audit |
| `phase3_selection/outputs/strategy_blockers.json` | top-level can-quote booleans and blocking inputs |
| `phase3_selection/outputs/recovery_status.json` | recovery checks, energy coverage, local auxiliary search status |
| `phase3_selection/outputs/selection_comparison.json` | diagnostic selection counts, retention, and median chi2/ndf |
| `phase3_selection/outputs/hadronic_cutflows.json` | diagnostic cutflows and loose/tight thresholds |
| `phase3_selection/outputs/variable_quality.json` | final diagnostic variable-quality decisions |
| `phase3_selection/outputs/figure_captions.json` | Phase 3 figure provenance and draft captions |
| `phase4_inference/4a_expected/outputs/blocker_matrix.json` | exact missing-input matrix and unblock requirements |
| `phase4_inference/4a_expected/outputs/commitment_status.json` | strategy, extraction, and systematic traceability |
| `phase4_inference/4a_expected/outputs/expected_diagnostics.json` | null physics-result fields and Phase 4a status diagnostics |
| `phase4_inference/4a_expected/outputs/aleph_ep_99_104_inputs.json` | transcribed ALEPH PDF luminosity, energy, systematic, correlation, and source-context cross-section inputs |
| `phase4_inference/4a_expected/outputs/aleph_ep_99_104_mapping.json` | metadata-only mapping from local `Energy` values to ALEPH Table 4 scan points |
| `COMMITMENTS.md` | root-level commitment tracking created at Phase 4a |
| `experiment_log.md` | chronological record of recovery attempts, decisions, and verification |
| `retrieval_log.md` | public-source retrieval fallback record |

: Machine-readable and artifact provenance for this Phase 4a note. {#tbl:provenance}

## Appendix B: Extended Diagnostic Figure Inventory

Every available Phase 2 and Phase 3 PDF figure is included in the note. Some appear in the main text because they carry the core blocked-method story. The remaining figures are included here to satisfy the figure-inventory standard and preserve the full diagnostic record.

<!-- COMPOSE: Appendix event-shape/momentum diagnostics; carry forward as a 2x3 composed figure from aplanarity, missing_momentum, missing_transverse_momentum, sphericity, thrust, and visible_momentum. -->
![Aplanarity in the reconstructed aftercut trees before the stored archive selection. The exploratory normalized-shape chi2/ndf is 14.925239766993613 in `variable_survey.json`, so this distribution is classified as poorly modelled for precision selection inputs. It is retained as a Phase 2 event-shape diagnostic and as evidence that no event-shape shortcut is being used. The lower ratio panel applies the Phase 2 display-only sparse-bin mask; omitted bins remain included in the `variable_survey.json` quantitative diagnostics.](figures/aplanarity.pdf){#fig:phase2-aplanarity}

![Missing momentum in the reconstructed aftercut trees before the stored archive selection. The exploratory normalized-shape chi2/ndf is 2.352661226268447 in `variable_survey.json`, which was acceptable for exploratory diagnostics. The variable still cannot define a tau-pair or invisible-width measurement without channel labels or sideband closure. The lower ratio panel applies the Phase 2 display-only sparse-bin mask; omitted bins remain included in the `variable_survey.json` quantitative diagnostics.](figures/missing_momentum.pdf){#fig:phase2-missing-momentum}

![Missing transverse momentum in the reconstructed aftercut trees before the stored archive selection. The exploratory normalized-shape chi2/ndf is 2.395674501526959 in `variable_survey.json`, making it one of the better-behaved diagnostic variables. The figure supports sideband exploration only and does not replace the invisible-width method. The lower ratio panel applies the Phase 2 display-only sparse-bin mask; omitted bins remain included in the `variable_survey.json` quantitative diagnostics.](figures/missing_transverse_momentum.pdf){#fig:phase2-missing-pt}

![Sphericity in the reconstructed aftercut trees before the stored archive selection. The exploratory normalized-shape chi2/ndf is 5.842890616065115 in `variable_survey.json`, so the distribution is a modelling warning. It remains useful for documenting event-shape behaviour in the local archive. The lower ratio panel applies the Phase 2 display-only sparse-bin mask; omitted bins remain included in the `variable_survey.json` quantitative diagnostics.](figures/sphericity.pdf){#fig:phase2-sphericity}

![Thrust in the reconstructed aftercut trees before the stored archive selection. The exploratory normalized-shape chi2/ndf is 7.795486827827384 in `variable_survey.json`, which is too large for direct precision use without calibration. This is one of the diagnostics supporting D10, the guard against substituting event-shape $\alpha_s(M_Z)$. The lower ratio panel applies the Phase 2 display-only sparse-bin mask; omitted bins remain included in the `variable_survey.json` quantitative diagnostics.](figures/thrust.pdf){#fig:phase2-thrust}

![Scalar visible momentum in the reconstructed aftercut trees before the stored archive selection. The exploratory normalized-shape chi2/ndf is 55.23755886530927 in `variable_survey.json`, indicating broad data/MC disagreement. The analysis therefore does not introduce an ad hoc scale factor or use this variable as a precision correction input. The lower ratio panel applies the Phase 2 display-only sparse-bin mask; omitted bins remain included in the `variable_survey.json` quantitative diagnostics.](figures/visible_momentum.pdf){#fig:phase2-visible-momentum}

## Appendix C: Limitation Index

The limitation index carries the Phase 1 decisions, constraints, and limitations into the AN. It is separate from the main Known Limitations section, which gives a physicist-facing summary. Status values here reflect the Phase 4a blocked scope.

| Label | Description | Current Phase 4a impact | Mitigation |
| --- | --- | --- | --- |
| D1 | Do not derive luminosity from same event counts and theory cross sections | enforced; no absolute result quoted | recover independent luminosity table |
| D2 | Extract $N_\nu$ through invisible-width method | blocked downstream of $\sigma^0_{had}$ and $R_\ell$ | recover lineshape and ratio inputs |
| D3 | Extract $\alpha_s(M_Z)$ through QCD corrections to $R_\ell$ | blocked downstream of $R_\ell$ | recover $R_\ell$ then exact theory contract |
| D4 | Use ALEPH and LEP as validation targets | implemented as reference context only | compare quantitatively after local result exists |
| D5 | Do not assume four channels selectable from local aftercut files | enforced; no four-channel extraction attempted | recover channels, labels, or published counts |
| D6 | Treat MVA four-channel classification as infeasible without labels | enforced; no MVA built | recover labels or validated control samples |
| D7 | Use $R_\ell$ counting ratio only if channel inputs are recovered | blocked | recover channel counts and corrections |
| D8 | Attempt lineshape fitting only after luminosity and beam energies are recovered | blocked | complete Table 4 period mapping, covariance, and off-peak modelling |
| D9 | Do not use direct missing-energy counting as nominal $N_\nu$ path | enforced | recover invisible-width inputs |
| D10 | Do not substitute event-shape $\alpha_s(M_Z)$ | enforced | recover $R_\ell$ path |
| D11 | Size variations from measured/cited uncertainties | enforced by not inventing systematics | evaluate after active model exists |
| D12 | Electron channel nominal only with Bhabha/interference correction | blocked with lepton extraction | recover electron-channel treatment and covariance |
| D13 | Archived ALEPH MC as detector correction source; generators only comparison | blocked/downscoped | recover correction chain and off-peak modelling |
| D14 | Require machine-readable luminosity and beam-energy table | partially recovered; no absolute result quoted | complete mapping and covariance review |
| D15 | Preserve original goal; do not redefine success around hadronic diagnostics | enforced | revise strategy only after inputs recovered |
| A1 | Lepton channels not recoverable from local aftercut ntuples alone | total block for $R_\ell$, $N_\nu$, $\alpha_s(M_Z)$ | recover inclusive/leptonic inputs or counts |
| A2 | MC is 1994-only and single-energy | blocks scan-dependent detector corrections | recover off-peak MC or acceptance correction |
| A3 | Published luminosity and beam-energy inputs partially recovered | still blocks absolute lineshape outputs until mapping/covariance is complete | complete independent table use contract |
| A4 | RAG tools unavailable; public retrieval used | auditability limitation | rerun retrieval with LEP corpus if available |
| L1 | $R_\ell$, $N_\nu$, and $\alpha_s(M_Z)$ not measurable from local counts alone | all corresponding fields null | recover missing channel inputs |
| L2 | Single-energy MC limits energy-dependent corrections | no scan acceptance model | off-peak MC or cited correction |
| L3 | Local PID schema not validated | no lepton-ID measurement | authoritative mapping |
| L4 | Web retrieval less auditable than requested RAG corpus | source-audit limitation | repeat with RAG corpus |
| L5 | Independent detector-level generator comparison may be infeasible | model-comparison limitation | document or recover alternative samples |

: Limitation index carried from strategy and Phase 4a commitment tracking. {#tbl:limitation-index}

## Appendix D: Reproduction Contract

This reproduction contract documents the command sequence for the currently blocked analysis state. It is not a recipe for a physics result; it regenerates the available artifacts, diagnostics, and blocked-method expected-results files. All commands are run through pixi.

| Step | Command | Expected outputs |
| --- | --- | --- |
| Environment | `pixi install` | project pixi environment |
| Phase 2 inventory | `pixi run p2-inventory` | sample inventory, schema summary, weight/flag audit |
| Phase 2 exploration | `pixi run p2-explore` | event summary, yields, variable survey, histogram arrays |
| Phase 2 plots | `pixi run p2-plots` | Phase 2 figure PDFs and PNGs |
| Phase 2 artifact | `pixi run p2-artifact` | `phase2_exploration/outputs/EXPLORATION.md` |
| Phase 3 recovery | `pixi run p3-recovery` | recovery status and strategy blockers |
| Phase 3 diagnostics | `pixi run p3-diagnostics` | hadronic cutflows, selection comparison, variable quality |
| Phase 3 plots | `pixi run p3-plots` | Phase 3 figure PDFs and PNGs |
| Phase 3 artifact | `pixi run p3-artifact` | `phase3_selection/outputs/SELECTION.md` |
| Phase 4a expected artifact | `pixi run p4a-expected` | blocker matrix, commitment status, expected diagnostics, ALEPH source-recovery JSON, mapping JSON, `INFERENCE_EXPECTED.md` |
| Phase 4a guard | `pixi run p4a-check` | verifies forbidden expected-result fields remain null |
| Full current chain | `pixi run all` | regenerates the implemented chain through blocked Phase 4a |

: Current blocked-state reproduction contract. The Phase 4b partial-data workflow is intentionally absent because the expected model is not active. {#tbl:reproduction-contract}

The execution DAG is: local data and MC files feed Phase 2 inventory and exploration; Phase 2 JSON and figures feed Phase 3 recovery and hadronic diagnostics; Phase 3 blockers feed Phase 4a expected feasibility; Phase 4a expected feasibility feeds this analysis note. There is no branch for systematic variations, closure toys, or observed partial data because those branches require the missing inputs named in @tbl:blocker-matrix.
