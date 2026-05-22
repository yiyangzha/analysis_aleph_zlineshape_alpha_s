# Phase 1 Strategy: ALEPH Z Lineshape, Invisible Width, and `alpha_s(M_Z)`

## Summary

This strategy targets a measurement of the Z-pole observables requested in `prompt.md`: $M_Z$, $\Gamma_Z$, $\sigma^0_\mathrm{had}$, $R_\ell$, $N_\nu$, and $\alpha_s(M_Z)$ using archived ALEPH reconstructed data in `/sandbox/work/data` and MC in `/sandbox/work/mc`. The nominal path is an extraction/counting measurement, not an unfolding measurement: event categories are counted after efficiency and background correction, and fitted to standard Z-pole parameter definitions used by the LEP Electroweak Working Group (LEP EWWG) [LEP EWWG 2006](https://arxiv.org/pdf/hep-ex/0509008).

The most important Phase 1 constraint is that an absolute cross-section and lineshape fit require independent luminosities by energy point and period. [D1] The analysis will not derive luminosity from the same event counts and a theoretical cross section; doing so would make the fit algebraically circular. The local data metadata contain recoverable center-of-mass-energy information, including off-peak scan ranges in 1993 and 1995, but the local MC is single-energy 1994 MC. Phase 2 must therefore recover the published ALEPH luminosity/energy binning and verify whether e+e-, mu+mu-, and tau+tau- candidates survived the archived `aftercut` production before the full requested measurement can proceed.

The requested LEP RAG tools are not exposed in this executor session. Web retrieval was used as the Phase 1 fallback and logged in `retrieval_log.md`. All numerical reference values below are tied to cited sources.

## Physics Motivation

The Z lineshape is a precision electroweak standard candle. The pole mass $M_Z$, total width $\Gamma_Z$, and hadronic pole cross section $\sigma^0_\mathrm{had}$ constrain the electroweak neutral-current propagator and partial widths. The ratio $R_\ell = \Gamma_\mathrm{had}/\Gamma_{\ell\ell}$ connects the hadronic width to the leptonic width and is sensitive to QCD radiative corrections. The invisible width $\Gamma_\mathrm{inv}$ gives the number of light active neutrino species, $N_\nu$, when normalized by the Standard Model ratio $\Gamma_{\nu\nu}/\Gamma_{\ell\ell}$. The final LEP/SLD combination quotes $N_\nu = 2.9840 ± 0.0082$ using the Z lineshape and invisible-width method [LEP EWWG 2006](https://arxiv.org/pdf/hep-ex/0509008).

The ALEPH final Z-resonance analysis used all ALEPH Z calibration data recorded from 1990 through 1995, corresponding to 4.5 million hadronic decays and an integrated luminosity of 160 pb$^{-1}$, and its five-parameter ZFITTER fit measured $M_Z = 91.1885 ± 0.0031$ GeV, $\Gamma_Z = 2.4951 ± 0.0043$ GeV, $\sigma^0_\mathrm{had} = 41.559 ± 0.058$ nb, and $R_\ell = 20.725 ± 0.039$ [ALEPH 1999](https://cds.cern.ch/record/396345/files/ep-99-104.pdf). These values are the primary ALEPH validation target for this analysis; the LEP EWWG combined values are the global validation target.

## Observable Definitions

The analysis uses the LEP pseudo-observable convention for Z-pole fits [LEP EWWG 2006](https://arxiv.org/pdf/hep-ex/0509008).

- $M_Z$: the mass parameter of the Z propagator in the LEP fit convention. Phase 4 must keep the fit convention consistent with the reference analysis and must not mix fixed-width and $s$-dependent-width definitions without an explicit conversion from the cited reference.
- $\Gamma_Z$: the total Z width in the same convention as $M_Z$.
- $\sigma^0_\mathrm{had}$: the deconvoluted hadronic pole cross section after the standard LEP treatment of photon exchange, gamma-Z interference, QED radiation, and the pole extrapolation. It is related to the partial widths by the standard pole expression $\sigma^0_\mathrm{had} = 12\pi\,\Gamma_{ee}\Gamma_\mathrm{had}/(M_Z^2\Gamma_Z^2)$, with unit conversion handled explicitly in Phase 4. This expression is the LEP pseudo-observable definition, not a raw event-count ratio [LEP EWWG 2006](https://arxiv.org/pdf/hep-ex/0509008).
- $R_\ell$: the ratio $\Gamma_\mathrm{had}/\Gamma_{\ell\ell}$ for $\ell=e,\mu,\tau$. The counting estimator starts from the identity `observed selected count = efficiency × signal count + background count`, giving $N^\mathrm{corr}_{c,k}=(N^\mathrm{obs}_{c,k}-N^\mathrm{bkg}_{c,k})/\epsilon_{c,k}$ for category $c$ and energy bin $k$. At matched energy/luminosity periods, the raw counting ratio $N^\mathrm{corr}_\mathrm{had}/N^\mathrm{corr}_{\ell\ell}$ cancels luminosity; Phase 4 then maps the corrected ratios into the LEP pseudo-observable $R_\ell$ using the cited radiative-correction framework.
- $\Gamma_\mathrm{inv}$ and $N_\nu$: [D2] The nominal path is the LEP invisible-width extraction, not a direct missing-energy event search. The strategy is to derive $\Gamma_\mathrm{inv}/\Gamma_{\ell\ell}$ from $\sigma^0_\mathrm{had}$ and $R_\ell$, then compute $N_\nu=(\Gamma_\mathrm{inv}/\Gamma_{\ell\ell})/(\Gamma_{\nu\nu}/\Gamma_{\ell\ell})_\mathrm{SM}$. LEP EWWG quotes $(\Gamma_{\nu\nu}/\Gamma_{\ell\ell})_\mathrm{SM}=1.99125 ± 0.00083$ for this conversion [LEP EWWG 2006](https://arxiv.org/pdf/hep-ex/0509008).
- $\alpha_s(M_Z)$: [D3] The nominal extraction uses $R_\ell$ and the N4LO QCD correction to the hadronic Z width. The implementation must use cited coefficients through $O(\alpha_s^4)$ from the Adler-function and hadronic-Z-decay literature, including Baikov, Chetyrkin, Kuehn, and Rittinger [arXiv:1001.3606](https://arxiv.org/abs/1001.3606), [arXiv:1201.5804](https://arxiv.org/abs/1201.5804), with the PDG QCD review as the cross-check source [PDG QCD review](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-qcd.pdf). Phase 4 must not hard-code QCD coefficients from memory.

## Data and MC Inventory

The inventory below was obtained with `pixi run python -c ...` and `uproot` metadata checks only. No Phase 1 selection or physics analysis code was written.

| Sample | Files | Usable `t` entries | Energy coverage from local metadata | Notes |
|---|---:|---:|---|---|
| Data | 6 usable ROOT files plus `Something.root` without `t` | 3,050,610 | 89.377998 to 93.043999 GeV in the usable data | Data years 1992, 1993, 1994, and 1995 are present. |
| MC | 40 ROOT files | 771,597 | 91.199997 GeV only | All MC files are 1994, include `tgen` and `tgenBefore`, and contain 33 top-level keys. |

| Data file | `t` entries | Energy range from `Energy` branch | Distinct `Energy` values | Year metadata |
|---|---:|---:|---:|---|
| `LEP1Data1992_recons_aftercut-MERGED.root` | 551,474 | 91.269997-91.276001 GeV | 2 | 1992 |
| `LEP1Data1993_recons_aftercut-MERGED.root` | 538,601 | 89.377998-93.043999 GeV | 213 | 1993 |
| `LEP1Data1994P1_recons_aftercut-MERGED.root` | 433,947 | 91.143997-91.233002 GeV | 51 | 1994 |
| `LEP1Data1994P2_recons_aftercut-MERGED.root` | 447,844 | 91.169998-91.217003 GeV | 48 | 1994 |
| `LEP1Data1994P3_recons_aftercut-MERGED.root` | 483,649 | 91.143997-91.428001 GeV | 68 | 1994 |
| `LEP1Data1995_recons_aftercut-MERGED.root` | 595,095 | 89.417999-92.985001 GeV | 124 | 1995 |
| `Something.root` | 0 usable `t` entries | Not applicable | Not applicable | Contains key `H;1` only. |

Representative reconstructed branches include `RunNo`, `EventNo`, `year`, `Energy`, `nParticle`, per-particle four-momentum components, `charge`, `pid`, `weight`, standard hadronic preselection flags (`passesNTrkMin`, `passesSTheta`, `passesMissP`, `passesISR`, `passesAll`), missing-momentum variables, charged multiplicity, thrust, sphericity, aplanarity, and jet trees. [A1] The branch content is compatible with event classification studies, but metadata alone does not prove that low-multiplicity leptonic Z events survived the `aftercut` ntuple production.

[A2] The MC has generator-level trees but only at 91.199997 GeV. It can support detector/selection efficiency, closure, and MVA training studies near the peak if channel labels are recoverable, but it cannot by itself model energy-dependent acceptance across the off-peak lineshape scan. Phase 4 must either demonstrate that the acceptance is energy-independent within a measured uncertainty, obtain/generate appropriate off-peak MC, or carry a cited acceptance-versus-energy systematic.

## Reference Analyses and Validation Targets

| Reference | Published numerical targets | Method and systematic program to match or cross-check |
|---|---|---|
| ALEPH final Z resonance parameters [ALEPH 1999](https://cds.cern.ch/record/396345/files/ep-99-104.pdf) | Five-parameter ZFITTER fit: $M_Z = 91.1885 ± 0.0031$ GeV, $\Gamma_Z = 2.4951 ± 0.0043$ GeV, $\sigma^0_\mathrm{had} = 41.559 ± 0.058$ nb, $R_\ell = 20.725 ± 0.039$ | Primary method-parity target because it is the same experiment. It used hadronic and leptonic cross-section measurements, luminosity calibration, lepton-pair selection, Bhabha treatment, QED/radiative corrections, beam-energy uncertainties, detector acceptance, event-selection efficiency, background estimates, and covariance-aware Z-parameter fits. [D4] This analysis must reproduce the same correction categories or explicitly document why the archived ntuples cannot support one. |
| LEP/SLD EWWG final Z-pole combination [LEP EWWG 2006](https://arxiv.org/pdf/hep-ex/0509008) | Combined validation target includes $N_\nu = 2.9840 ± 0.0082$ and the SM conversion $(\Gamma_{\nu\nu}/\Gamma_{\ell\ell})_\mathrm{SM}=1.99125 ± 0.00083$ | Global method target. It combines cross sections and asymmetries with common beam-energy, luminosity, t-channel Bhabha, QED/EW theory, and inter-experiment correlated uncertainties. The LEP luminosity theory uncertainty contribution is quoted as 0.061% for relevant cross-section inputs [LEP EWWG 2006](https://arxiv.org/pdf/hep-ex/0509008). |
| OPAL final Zedometry [OPAL 2000](https://arxiv.org/abs/hep-ex/0012018) | OPAL reports final Z resonance parameters from the full OPAL LEP1 data set. | Cross-experiment method-parity target for lineshape fitting. The systematic program parallels ALEPH: luminosity, beam energy, selection efficiency, backgrounds, lepton-pair treatment, QED/EW theory corrections, and correlated fit covariance. |
| L3 final Z cross sections and asymmetries [L3 2000](https://arxiv.org/abs/hep-ex/0002046) | L3 reports Z-resonance cross sections, leptonic forward-backward asymmetries, and electroweak parameters using its final 1990-1995 data. | Useful independent reference for lepton-channel selection and data subdivision. L3 explicitly treats 1993-1995 data in multiple samples and studies acceptance, background, and trigger efficiency per sample [L3 2000](https://arxiv.org/abs/hep-ex/0002046). |

The ALEPH and LEP EWWG numbers are binding Phase 4 comparison targets. If the local archived data do not permit an independent reproduction of a given target, the later artifact must label that result as a limitation or self-consistency check, not a new measurement.

## Background Classification

### Hadronic Z Category

- Irreducible or model components: $e^+e^- \to Z/\gamma^* \to q\bar q$ with ISR/FSR, gamma exchange, and gamma-Z interference. These are not simply subtracted; they are part of the radiative-correction and pole-extrapolation model used by LEP [LEP EWWG 2006](https://arxiv.org/pdf/hep-ex/0509008).
- Reducible: misclassified tau pairs with hadronic tau decays, two-photon hadronic production, radiative lepton pairs with extra activity, and four-fermion final states. Expected importance is smaller than the hadronic signal after standard ALEPH-style hadronic selections but must be measured or bounded from MC/control regions.
- Instrumental: beam-gas and beam-wall interactions, cosmic rays, detector noise, trigger inefficiency, tracking inefficiency, calorimeter acceptance, and event-quality filters. These are expected to be small after preselection but are important because rate measurements are precision-limited.

### e+e- Category

- Irreducible or fit-model component: s-channel $Z/\gamma^* \to e^+e^-$ and final-state radiation.
- Reducible: t-channel Bhabha scattering and s/t interference. This is large enough that the e channel requires the published LEP treatment rather than a naive lepton-pair count [LEP EWWG 2006](https://arxiv.org/pdf/hep-ex/0509008). Other reducible sources are mu/tau misclassification and two-photon events.
- Instrumental: electron identification efficiency, calorimeter energy scale, acceptance near detector cracks, charge reconstruction, and luminosity-calibration correlations.

### mu+mu- Category

- Irreducible or model component: $Z/\gamma^* \to \mu^+\mu^-$ with ISR/FSR and pole extrapolation.
- Reducible: tau-pair decays to muons, cosmic-ray muons, Bhabha/electron misidentification, two-photon lepton production, and radiative return topologies.
- Instrumental: muon identification, tracking efficiency, momentum scale/resolution, cosmic rejection, and fiducial acceptance.

### tau+tau- Category

- Irreducible or model component: $Z/\gamma^* \to \tau^+\tau^-$ with tau decays and ISR/FSR.
- Reducible: low-multiplicity hadronic events, e+e-/mu+mu- pairs with hard radiation or detector losses, and two-photon events. Tau classification will likely be the most migration-sensitive lepton category because visible decay modes overlap with hadronic and light-lepton features.
- Instrumental: tau visible-energy scale, missing momentum, charged multiplicity, neutral reconstruction, and acceptance.

## Candidate Selection Approaches for Phase 3

[D5] Phase 3 must test at least two qualitatively different event-classification approaches on the same Phase 2 variable set and compare them with common metrics: efficiency, purity, migration matrix, corrected $R_\ell$ stability, closure pull, and per-period consistency.

### Approach A: Published-Style Cut-Based Classification

This approach uses transparent ALEPH/LEP-style event selections: charged multiplicity and visible energy for hadronic events; two-prong, high-momentum, back-to-back topologies for e+e- and mu+mu-; low-multiplicity visible decays with missing momentum for tau+tau-; and explicit vetoes for two-photon and cosmic-like topologies. Candidate variables already visible in local metadata include `nChargedHadrons`, `nParticle`, `missP`, `missPt`, `Thrust`, `Sphericity`, `Aplanarity`, `pid`, `charge`, `passesISR`, `passesMissP`, and `passesAll`.

Expected advantages are interpretability, method parity with reference analyses, and robustness when MC labels are incomplete. Costs are lower discrimination power and potentially larger migration corrections, especially for tau events.

### Approach B: MVA-Based Multiclass Event Classification

This approach trains a gradient-boosted decision tree or comparable lightweight MVA to classify hadronic, e+e-, mu+mu-, and tau+tau- candidates using event-shape, missing-momentum, multiplicity, PID, and kinematic summary variables. The MVA is only valid if Phase 2 establishes reliable training labels from generator-level MC, channel-specific MC files, or high-purity control samples independent of the final $R_\ell$ result.

[D6] The MVA is planned as a candidate approach, not as an automatic primary method. If Phase 2 finds that all local MC is hadronic-only or lacks usable channel labels, MVA training for the four-channel classification becomes infeasible without additional channel MC. In that case the executor must document the failed label search, attempt to obtain or generate channel-specific samples if feasible within the environment, and carry the MVA downscope as a labelled limitation rather than silently dropping it.

Expected advantages are better use of correlated observables and a data-driven way to quantify selection tradeoffs. Costs are stronger dependence on data/MC modelling, MVA input validation, and possible classifier-induced correlations. Phase 3 must reject or calibrate any MVA input with poor data/MC agreement before training.

### Approach C: Hybrid Control-Region Classification

This fallback/cross-check uses high-purity cut-based categories to derive a category migration matrix and then solves for true channel yields with efficiency corrections. It is less flexible than the MVA but more robust if MC labels are partial. It is especially useful for diagnosing whether tau/hadronic migration dominates the $R_\ell$ uncertainty.

## Technique Selection and Justification

[D7] `R_l` will be treated as a counting-ratio extraction, because the prompt explicitly asks for a counting ratio and because luminosity cancellation is the main robustness advantage. The counting estimator is appropriate only after channel efficiencies and backgrounds are determined independently enough to avoid circularity.

[D8] A lineshape fit for $M_Z$, $\Gamma_Z$, and $\sigma^0_\mathrm{had}$ will be attempted only if Phase 2 recovers multiple scan points with independent published luminosities and beam-energy assignments. The local `Energy` branch indicates that this is plausible for 1993 and 1995, but the fit is not authorized until the luminosity inputs are found. If no independent luminosity table is recovered, Phase 4 may show a self-consistency diagnostic but must not present fitted lineshape parameters as measurements.

[D9] `N_nu` will be extracted from the invisible width inferred from the fitted/corrected Z-pole observables. Direct missing-energy event counting is not the nominal path because invisible Z decays are not observed as ordinary selected final states in ALEPH Z-pole event samples, and LEP reference measurements use the width-based extraction [LEP EWWG 2006](https://arxiv.org/pdf/hep-ex/0509008).

[D10] `alpha_s(M_Z)` will be extracted from $R_\ell$ using N4LO QCD corrections to the hadronic Z width. Event-shape alpha_s extraction is a different measurement with different dominant systematics and is not the requested nominal path. If $R_\ell$ cannot be measured from the archived event categories, then no independent $\alpha_s(M_Z)$ result should be quoted from these files.

## Correction and Fit Inputs Required

Phase 2 and Phase 3 must provide:

- Per-period and per-energy-bin event counts for each event category.
- Channel efficiency matrix and migration matrix from MC and control samples.
- Background estimates for each category and energy bin.
- Trigger, reconstruction, and preselection efficiency estimates.
- Published or independently measured luminosity per energy point for absolute cross sections.
- Published beam-energy assignment and uncertainty per energy point.
- Radiative-correction model choice, with cited version and parameters.
- Covariance model for statistical, efficiency, luminosity, beam-energy, background, and theory uncertainties.

[A3] The local MC being single-energy means energy-dependent acceptance cannot be assumed away. Phase 2 must quantify how much of the data scan range is off the MC point and Phase 4 must assign or reduce an acceptance-versus-energy uncertainty using a cited or measured method.

## Extraction Convention Enumeration

`conventions/extraction.md` applies because the primary measurements are counting/ratio/width extractions. `conventions/unfolding.md` is not applicable to the nominal strategy because no detector-level distribution is unfolded to a particle-level spectrum. If later phases introduce unfolded differential distributions, the unfolding convention must be activated by regression or strategy update.

| Extraction convention source/check | Status for this analysis |
|---|---|
| MC pseudo-data for Phase 4a | Will implement. Expected results must use MC pseudo-data or Asimov counts, not real data. |
| Fixed random seed | Will implement for pseudo-data, MC splits, and 10% data selection. |
| Per-subperiod granularity | Will implement by year, file period, and recovered energy scan bin. |
| Counting vs likelihood extraction | Will implement. Counting is nominal for $R_\ell$; likelihood/chi2 fit is nominal for lineshape if luminosities exist. |
| Uncertainty propagation | Will implement toy-based propagation for non-linear width and alpha_s transformations, cross-checked against analytical derivatives where simple. |
| Efficiency binning | Will implement. Binning must have adequate MC/control statistics and be justified in Phase 3. |
| Data-derived calibration/scale factors | Will implement where independent control samples exist. If infeasible, assign the measured data/MC difference as a systematic and document why calibration failed. |
| Calibration independence | Will implement. No calibration may assume the final target equals the reference value. |
| Tag/selection efficiency | Will implement for every category and energy/period bin. |
| Efficiency correlation | Will implement as category migration/correlation evaluation. Hemisphere-specific double-tag correlations are not the nominal topology, but event-category correlations and MVA-induced correlations are relevant. |
| MC efficiency model | Will implement via generator/model comparison if alternative MC can be obtained or generated; otherwise carry a limitation and literature-based uncertainty. |
| Non-signal contamination | Will implement from MC/control regions with measured uncertainties. |
| Background composition | Will implement by varying composition within measured or cited uncertainties. |
| Hadronization model | Will implement for hadronic efficiency, acceptance, and $R_\ell$ corrections using alternative generator information where available. |
| Physics parameters | Will implement using cited variations for Z-pole, heavy-flavour, tau, and QCD inputs; no arbitrary variations. |
| Flavour composition | Will implement because hadronic selection and tau/hadron migration depend on flavour composition. |
| Production fractions | Will implement if external production fractions enter efficiency or background estimates. |
| Independent closure test | Will implement with an MC split if no fully independent MC sample exists. Pulls must be non-tautological. |
| Parameter sensitivity table | Will implement in Phase 4a for all MC-derived and external inputs. |
| Operating point stability | Will implement for selection thresholds and MVA score working points with fit quality or equivalent GoF. |
| Per-subperiod consistency | Will implement by year/period/energy bin. |
| 10% diagnostic sensitivity | Will implement using intermediate tag rates, category fractions, and self-calibrated comparisons, not just final results. |

## Systematic Uncertainty Plan

Every systematic variation must be motivated by a measured uncertainty or cited reference. [D11] The analysis will not use arbitrary "conservative" variations such as a flat background inflation unless that inflation is the measured uncertainty.

| Systematic group | Planned evaluation |
|---|---|
| Luminosity | Required for absolute cross sections and lineshape. Use published ALEPH/LEP luminosity values and uncertainties. If not found, do not quote absolute lineshape measurements. |
| Beam energy | Use published beam-energy assignments and uncertainty/correlation model. This directly affects $M_Z$ and $\Gamma_Z$. |
| Selection efficiency | Derive from MC and validate with data control samples. Vary within bin-by-bin measured uncertainties and propagate to all observables. |
| Category migration | Build a four-channel efficiency/migration matrix. Vary matrix elements with covariance from MC/control samples. |
| Background normalization and shape | Estimate two-photon, four-fermion, cosmic/beam backgrounds, mis-ID, and Bhabha t-channel contributions with source-specific uncertainties from MC or references. |
| ISR/FSR and radiative corrections | Use cited LEP/ZFITTER-style correction framework or a modern equivalent with documented parity to LEP references. Propagate theory uncertainties from the reference. |
| Lepton identification | Evaluate e, mu, and tau selection efficiency and misidentification separately; include detector acceptance and scale/resolution effects. |
| Hadronic modelling | Compare available generators or generated alternatives; include hadronization and flavour-composition effects. |
| MC statistics | Propagate finite MC counts in efficiency/migration/background estimates using toys or Barlow-Beeston-style terms where binned likelihoods are used. |
| QCD correction for `alpha_s` | Propagate $R_\ell$ uncertainty, electroweak input uncertainty, quark-mass/singlet terms, missing higher-order estimate from cited QCD references, and numerical inversion uncertainty. |
| Preselection/archival processing | Quantify `aftercut` efficiency by comparing observed counts to published luminosity × cross section where possible. If the archive removed lepton events, this becomes a scope limitation. |

## Binding Decisions, Constraints, and Limitations

### Decisions

- [D1] Never derive luminosity from the same event counts and a theoretical cross section for any quoted measurement.
- [D2] Extract $N_\nu$ through the invisible-width method.
- [D3] Extract $\alpha_s(M_Z)$ through N4LO QCD corrections to $R_\ell$.
- [D4] Use ALEPH 1999 and LEP EWWG 2006 as binding validation targets and method-parity references.
- [D5] Phase 3 must compare at least cut-based and MVA-based classification if labels are available.
- [D6] If MVA labels are unavailable, document the concrete failed label/source search and downscope explicitly.
- [D7] Treat $R_\ell$ as the nominal counting-ratio extraction.
- [D8] Attempt lineshape fitting only after multiple scan points and independent luminosities are recovered.
- [D9] Do not use direct missing-energy counting as the nominal $N_\nu$ path.
- [D10] Do not substitute event-shape $\alpha_s$ for the requested $R_\ell$-based extraction.
- [D11] Size systematic variations from measured/cited uncertainties, not arbitrary inflations.

### Constraints

- [A1] Local metadata do not yet establish that e+e-, mu+mu-, and tau+tau- events survived `aftercut` ntuple production.
- [A2] MC is 1994-only at 91.199997 GeV and is not a full scan MC sample.
- [A3] Published luminosity and beam-energy inputs by energy/period are required before absolute cross-section and lineshape measurements can be quoted.
- [A4] RAG tools requested by the phase instructions are unavailable; web retrieval was used as the fallback.

### Limitations to Carry Forward

- [L1] If lepton channels are absent from the archived ntuples, $R_\ell$, $N_\nu$, and $\alpha_s(M_Z)$ cannot be independently measured from local event counts without additional data or published channel counts.
- [L2] Single-energy MC may limit energy-dependent efficiency corrections across the scan.
- [L3] The local branch metadata show generic particle IDs and event-shape variables, but not a confirmed, validated lepton-ID schema. Phase 2 must establish the meaning and quality of `pid`.
- [L4] Web retrieval is less auditable than the requested LEP RAG corpus. The orchestrator should rerun retrieval with RAG tools if they become available.

## Phase 2 and Phase 3 Handoff

Phase 2 must answer these gates before Phase 3 selection work is finalized:

1. Are e+e-, mu+mu-, and tau+tau- candidates present after ntuple production?
2. What does `pid` mean in reconstructed and generator-level trees, and can it support channel labels?
3. Can events be grouped into published ALEPH energy/luminosity bins using `Energy`, `RunNo`, `year`, and file period?
4. Are independent published luminosities available for the archived periods and energy points?
5. What is the preselection efficiency implied by published luminosity × published cross section versus local event counts?
6. Is the local MC only hadronic, or does generator truth contain all four target final states?
7. Which MVA inputs pass data/MC agreement quality gates?
8. Are event weights such as `weight`, `particleWeight`, and `artificAcceptEffCorrection` non-trivial, and what is their intended use?

## Flagship Figures Planned for Later Phases

1. Data energy-scan inventory: event counts versus `Energy` by year/period with published scan-point grouping overlaid.
2. Four-channel preselection data/MC comparisons for the key variables: charged multiplicity, visible momentum/energy proxy, missing momentum, thrust, sphericity, and lepton/PID summaries.
3. Cut-based versus MVA classification performance: efficiency, purity, migration matrix, and ROC or one-vs-rest curves.
4. Corrected hadronic and leptonic cross sections versus $\sqrt{s}$ with the lineshape fit and ALEPH/LEP reference overlays.
5. Systematic impact breakdown for $M_Z$, $\Gamma_Z$, $\sigma^0_\mathrm{had}$, $R_\ell$, $N_\nu$, and $\alpha_s(M_Z)$.
6. Final comparison panel: this analysis's $R_\ell$, $N_\nu$, and $\alpha_s(M_Z)$ against ALEPH, LEP EWWG, and PDG/reference values with pulls.

## Methodology Diagrams Planned for the Analysis Note

- Event-category flow diagram: raw archived events to hadronic/e/mu/tau categories, with efficiency/migration corrections.
- Lineshape fit input diagram: energy bins, luminosity inputs, corrected cross sections, and fit outputs.
- Width-extraction chain: $\sigma^0_\mathrm{had}$ and $R_\ell$ to $\Gamma_\mathrm{inv}$, $N_\nu$, and $\alpha_s(M_Z)$.

## Code and Pixi References

No persistent Phase 1 analysis code was written. Inventory used one-off pixi commands with `uproot`, recorded in `experiment_log.md`. `pixi.toml` was not modified and no `all` task update was needed for Phase 1.

## Open Issues

- [A3] Independent luminosity lookup is the highest-priority external input for Phase 2. Do not let later phases back-calculate it from event counts.
- [A1] Lepton-channel recoverability is unresolved and may force a formal strategy revision if the archive is hadron-preselected only.
- [A2] Single-energy MC must be handled explicitly before fitting the off-peak scan.
- [L4] RAG retrieval should be repeated by the orchestrator or a reviewer if the LEP corpus tools become available.
