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
- $\alpha_s(M_Z)$: [D3] The nominal extraction uses $R_\ell$ and the N4LO QCD correction to the hadronic Z width. The implementation must use cited coefficients through $O(\alpha_s^4)$ from the Adler-function and hadronic-Z-decay literature, including Baikov, Chetyrkin, Kuehn, and Rittinger [arXiv:1001.3606](https://arxiv.org/abs/1001.3606), [arXiv:1201.5804](https://arxiv.org/abs/1201.5804), with the PDG QCD review as the cross-check source [PDG QCD 2025](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-qcd.pdf). Phase 4 must not hard-code QCD coefficients from memory.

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

[D4] The binding numerical validation targets for Phase 4 are the same-experiment ALEPH Zedometry result, the LEP/SLD EWWG final Z-pole combination, and the PDG QCD/electroweak-fit alpha_s context. OPAL and L3 remain method-context references only; they are not binding numerical targets for this analysis unless a later strategy revision explicitly extracts their values and systematic covariance.

| Requested output | ALEPH same-experiment target | LEP EWWG or PDG target | Binding use in Phase 4 |
|---|---|---|---|
| $M_Z$ | $91.1885 ± 0.0031$ GeV from the ALEPH five-parameter ZFITTER fit [ALEPH 1999](https://cds.cern.ch/record/396345/files/ep-99-104.pdf) | $91.1875 ± 0.0021$ GeV from the LEP/SLD five-parameter combination [LEP EWWG 2006](https://arxiv.org/pdf/hep-ex/0509008) | Compare any quoted lineshape fit to both values with pull and covariance treatment. |
| $\Gamma_Z$ | $2.4951 ± 0.0043$ GeV [ALEPH 1999](https://cds.cern.ch/record/396345/files/ep-99-104.pdf) | $2.4952 ± 0.0023$ GeV [LEP EWWG 2006](https://arxiv.org/pdf/hep-ex/0509008) | Binding target for total-width validation. |
| $\sigma^0_\mathrm{had}$ | $41.559 ± 0.058$ nb [ALEPH 1999](https://cds.cern.ch/record/396345/files/ep-99-104.pdf) | $41.540 ± 0.037$ nb [LEP EWWG 2006](https://arxiv.org/pdf/hep-ex/0509008) | Binding target for luminosity, radiative-correction, and pole-extrapolation checks. |
| $R_\ell$ | $20.725 ± 0.039$ [ALEPH 1999](https://cds.cern.ch/record/396345/files/ep-99-104.pdf) | $20.767 ± 0.025$ [LEP EWWG 2006](https://arxiv.org/pdf/hep-ex/0509008) | Binding target for the corrected counting-ratio extraction. |
| $N_\nu$ | $2.983 ± 0.013$ from the ALEPH invisible-width extraction [ALEPH 1999](https://cds.cern.ch/record/396345/files/ep-99-104.pdf) | $2.9840 ± 0.0082$ from the LEP/SLD lineshape combination [LEP EWWG 2006](https://arxiv.org/pdf/hep-ex/0509008) | Binding target for the derived invisible-width result. |
| $\alpha_s(M_Z)$ | $0.114 ± 0.004$ experimental and ± $0.002$ QCD uncertainty from the ALEPH $R_\ell$ extraction, with the quoted Higgs-mass dependence in the source [ALEPH 1999](https://cds.cern.ch/record/396345/files/ep-99-104.pdf) | $0.1221 ± 0.0027$ from electroweak precision fits and $0.1180 ± 0.0009$ as the PDG 2025 world average [PDG QCD 2025](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-qcd.pdf) | The ALEPH value is the method-parity target for an $R_\ell$-based extraction; the PDG values are external consistency targets, not tuning inputs. |

| Method-context reference | Numerical role | Method and systematic program to match or cross-check |
|---|---|---|
| OPAL final Zedometry [OPAL 2000](https://arxiv.org/abs/hep-ex/0012018) | Method context only in this Phase 1 artifact. | Cross-experiment method-parity source for lineshape fitting, luminosity treatment, beam energy, selection efficiency, backgrounds, lepton-pair treatment, QED/EW theory corrections, and correlated fit covariance. |
| L3 final Z cross sections and asymmetries [L3 2000](https://arxiv.org/abs/hep-ex/0002046) | Method context only in this Phase 1 artifact. | Useful independent reference for lepton-channel selection and data subdivision. L3 treats 1993-1995 data in multiple samples and studies acceptance, background, and trigger efficiency per sample [L3 2000](https://arxiv.org/abs/hep-ex/0002046). |

If the local archived data do not permit an independent reproduction of a binding target, the later artifact must label that output as a limitation or self-consistency check, not as a full measurement. Phase 4 comparisons must use the cited central values and uncertainties above, not numbers typed from memory.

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

### Source-by-Source Background and Control Plan

Phase 2 must convert this plan into measured fractions per year/period/energy bin. The table deliberately uses Phase 2 measurement targets where no source-specific number has yet been retrieved for the archived ntuples; no normalization may be fixed from a guessed fraction.

| Source | Main affected categories | Expected priority or Phase 2 target | Estimate source | Control or sideband handle | Normalization strategy | Uncertainty source |
|---|---|---|---|---|---|---|
| Two-photon production | Hadronic, e+e-, tau+tau- | Measure the residual fraction after visible-energy, missing-transverse-momentum, and acoplanarity selections. | Dedicated two-photon MC if present or generated; otherwise ALEPH/LEP background estimates from the reference papers. | Low visible energy, low transverse momentum, forward activity, and high acoplanarity sidebands. | Normalize MC to independent luminosity and generator cross section; if MC is missing, derive sideband-to-signal transfer factor from a cited reference and assign the transfer uncertainty. | Sideband statistics, generator transfer factor, and data/MC sideband closure. |
| Four-fermion final states | Hadronic and all leptonic categories | Measure or bound per category before final selection. | Four-fermion generator sample if available/generated; otherwise LEP reference estimates. | Events with extra isolated leptons, high missing momentum, or multi-prong structures inconsistent with two-body Z decay. | Normalize to generator cross section and published luminosity; validate with enriched control selections. | Generator cross section, control-sample closure, and limited MC statistics. |
| Cosmic rays | mu+mu-, tau+tau-, hadronic tails | Measure from timing/vertex/impact-parameter-like variables if available; otherwise use topology sidebands. | Data sidebands dominate; MC is not sufficient for cosmic rates. | Back-to-back muon-like candidates with poor vertex compatibility, non-collision timing if present, or abnormal missing momentum. | Use sideband extrapolation into the signal region. | Sideband extrapolation, timing/vertex variable availability, and year-by-year stability. |
| Beam-gas/beam-wall | Hadronic and tau+tau- | Measure from non-collision topology sidebands and run/period dependence. | Data sidebands plus ALEPH data-quality references if available. | Longitudinal imbalance, poor primary-vertex compatibility, forward energy, and anomalous charged multiplicity. | Normalize from sideband rates per period/run block, never from the final signal yield. | Sideband purity, run-dependence, and transfer-factor closure. |
| Bhabha t-channel and s/t interference | e+e- | Dominant electron-channel model issue. [D12] The electron channel enters the nominal $R_\ell$ average only if this correction and covariance are implemented; otherwise it is a cross-check channel. | ALEPH/LEP Bhabha and ZFITTER-style treatment; independent generator where available. | Angular distributions and fiducial-region variations that enhance or suppress t-channel contributions. | Use the published treatment or a generator-corrected s-channel extraction; do not subtract with a free normalization fit to the final $R_\ell$ target. | Generator/theory uncertainty, fiducial acceptance, angular modelling, and luminosity-correlation covariance. |
| Lepton mis-ID | All leptonic channels and hadronic tails | Measure category migration matrix elements for e, mu, and tau selections. | MC truth labels plus tag-and-probe or high-purity data control samples. | High-purity e+e-, mu+mu-, and one-prong tau-like regions; charge, PID, and back-to-back topology checks. | Apply data/MC scale factors if an independent control sample exists; otherwise use MC central values with data/MC differences as systematic variations. | Control-sample purity, scale-factor statistics, and migration-matrix covariance. |
| Tau/hadron migration | Hadronic and tau+tau- | Measure the tau-to-hadron and hadron-to-tau migration matrix elements; this is expected to be the leading migration issue. | MC truth labels, split-sample closure, and data control regions. | Low-multiplicity hadronic sidebands, visible-energy and missing-momentum regions, and tau-prong-count regions. | Use the four-channel migration matrix; validate the corrected yields with split-sample closure and period stability. | MC statistics, data/MC shape disagreement, control-sample closure, and flavour/hadronization model comparison. |

## Candidate Selection Approaches for Phase 3

[D5] Phase 3 must test at least two qualitatively different event-classification approaches on the same Phase 2 variable set and compare them with common metrics: efficiency, purity, migration matrix, corrected $R_\ell$ stability, closure pull, and per-period consistency.

### Approach A: Published-Style Cut-Based Classification

This approach uses transparent ALEPH/LEP-style event selections: charged multiplicity and visible energy for hadronic events; two-prong, high-momentum, back-to-back topologies for e+e- and mu+mu-; low-multiplicity visible decays with missing momentum for tau+tau-; and explicit vetoes for two-photon and cosmic-like topologies. Candidate variables already visible in local metadata include `nChargedHadrons`, `nParticle`, `missP`, `missPt`, `Thrust`, `Sphericity`, `Aplanarity`, `pid`, `charge`, `passesISR`, `passesMissP`, and `passesAll`.

Expected advantages are interpretability, method parity with reference analyses, and robustness when MC labels are incomplete. Costs are lower discrimination power and potentially larger migration corrections, especially for tau events.

### Approach B: MVA-Based Multiclass Event Classification

This approach trains a gradient-boosted decision tree or comparable lightweight MVA to classify hadronic, e+e-, mu+mu-, and tau+tau- candidates using event-shape, missing-momentum, multiplicity, PID, and kinematic summary variables. The MVA is only valid if Phase 2 establishes reliable training labels from generator-level MC, channel-specific MC files, or high-purity control samples independent of the final $R_\ell$ result.

[D6] The MVA is planned as a candidate approach, not as an automatic primary method. If Phase 2 finds that all local MC is hadronic-only or lacks usable channel labels, MVA training for the four-channel classification becomes infeasible without additional channel MC. In that case the executor must document the failed label search, perform the channel-MC search and particle-level generation attempts listed in the downscope evidence table, and carry the MVA downscope as a labelled limitation rather than silently dropping it.

Expected advantages are better use of correlated observables and a data-driven way to quantify selection tradeoffs. Costs are stronger dependence on data/MC modelling, MVA input validation, and possible classifier-induced correlations. Phase 3 must reject or calibrate any MVA input with poor data/MC agreement before training.

### Approach C: Hybrid Control-Region Classification

This fallback/cross-check uses high-purity cut-based categories to derive a category migration matrix and then solves for true channel yields with efficiency corrections. It is less flexible than the MVA but more robust if MC labels are partial. It is especially useful for diagnosing whether tau/hadronic migration dominates the $R_\ell$ uncertainty.

### Generator and Model Comparison Contract

[D13] The archived ALEPH MC remains the detector-level correction source unless Phase 2 discovers a more appropriate detector-simulated sample. An independent generator must be used only as a model comparison or particle-level stress test; it must not replace detector-level efficiencies unless a documented detector simulation and reconstruction path exists.

The first independent model-comparison attempt is to generate particle-level e+e- -> hadrons and leptons at the Z pole with PYTHIA 8 using the Monash tune [Skands, Carrazza, and Rojo 2014](https://arxiv.org/abs/1404.5630) and, if installation succeeds, HERWIG 7 as a cluster-hadronization comparison [Herwig 7](https://arxiv.org/abs/1512.01178). These samples test hadronization, visible-energy, multiplicity, event-shape, and tau/hadron migration modelling. They do not provide detector efficiencies by themselves.

The actionable Phase 2/3 sequence is:

1. Search local MC metadata for generator/process labels and channel-specific files.
2. If no independent detector-level MC exists, try to add and run PYTHIA 8 through `pixi`; try HERWIG 7 if available from the environment or a maintained package.
3. Compare particle-level variables that have robust reconstructed analogues after applying the same fiducial and visible-particle definitions.
4. Keep ALEPH MC as the correction source; use independent generator differences as model systematic inputs only after mapping them to correction-sensitive variables.
5. Declare independent comparison infeasible only after documenting package availability, generation commands or errors, requested event counts, and the reason no particle-level comparison can be made. A split of the same ALEPH MC is a split-sample closure test, not independent model validation.

## Technique Selection and Justification

[D7] `R_l` will be treated as a counting-ratio extraction, because the prompt explicitly asks for a counting ratio and because luminosity cancellation is the main robustness advantage. The counting estimator is appropriate only after channel efficiencies and backgrounds are determined independently enough to avoid circularity.

[D8] A lineshape fit for $M_Z$, $\Gamma_Z$, and $\sigma^0_\mathrm{had}$ will be attempted only if Phase 2 recovers multiple scan points with independent published luminosities and beam-energy assignments. The local `Energy` branch indicates that this is plausible for 1993 and 1995, but the fit is not authorized until the luminosity inputs are found. If no independent luminosity table is recovered, Phase 4 may show a self-consistency diagnostic but must not present fitted lineshape parameters as measurements.

[D9] `N_nu` will be extracted from the invisible width inferred from the fitted/corrected Z-pole observables. Direct missing-energy event counting is not the nominal path because invisible Z decays are not observed as ordinary selected final states in ALEPH Z-pole event samples, and LEP reference measurements use the width-based extraction [LEP EWWG 2006](https://arxiv.org/pdf/hep-ex/0509008).

[D10] `alpha_s(M_Z)` will be extracted from $R_\ell$ using N4LO QCD corrections to the hadronic Z width. Event-shape alpha_s extraction is a different measurement with different dominant systematics and is not the requested nominal path. If $R_\ell$ cannot be measured from the archived event categories, then no independent $\alpha_s(M_Z)$ result should be quoted from these files.

## Luminosity and Beam-Energy Recovery Contract

[D14] A machine-readable luminosity and beam-energy table is a hard prerequisite for Phase 4 absolute cross sections and lineshape fitting. The required file must contain, at minimum, the data-taking period, year, run or run-range key if available, nominal $\sqrt{s}$, beam-energy uncertainty, integrated luminosity, luminosity uncertainty, source citation, and covariance/correlation labels. Phase 4 may not quote $M_Z$, $\Gamma_Z$, or $\sigma^0_\mathrm{had}$ as measurements until this table exists.

Ordered recovery checklist for Phase 2:

1. Read the ALEPH Zedometry paper and auxiliary tables for published luminosity, $\sqrt{s}$, and cross-section binning [ALEPH 1999](https://cds.cern.ch/record/396345/files/ep-99-104.pdf).
2. Search HEPData for the ALEPH publication and record whether a machine-readable table exists. If HEPData is absent for ALEPH, log the search result rather than substituting OPAL or L3 tables.
3. Check LEP EWWG inputs for combined scan-point energies, common beam-energy uncertainties, luminosity uncertainties, and correlation models [LEP EWWG 2006](https://arxiv.org/pdf/hep-ex/0509008).
4. Match local events to recovered bins using `RunNo` first, then `Energy`, `year`, and file period. The matching rule and unmatched-event count must be written to Phase 2 outputs.
5. Carry luminosity, beam-energy, and theory components with their published covariance structure. If only block-level correlations are available, encode the block labels explicitly rather than treating all uncertainties as diagonal.
6. If only aggregate luminosity is recovered, quote aggregate rate or counting-ratio diagnostics only. Do not fit an energy-dependent lineshape from aggregate-only luminosity.
7. If a local energy bin has no independent luminosity or beam-energy assignment, exclude it from absolute cross-section fits and document the exclusion before unblinding. Excluding bins after inspecting fit pulls is not allowed.
8. If no independent table can be recovered after the checklist above, Phase 4 may only show a self-consistency diagnostic clearly labelled as such; it must not present fitted lineshape parameters as measurements.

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

## Phase 4 Formula Contract

Phase 4 must implement the width and alpha_s transformations in a reviewed, unit-tested numerical module and in an independent cross-check implementation. The contract below fixes the algebra while leaving numerical constants to cited sources.

### Width Algebra

The pole relation used by LEP is

$$
\sigma^0_\mathrm{had} =
\frac{12\pi}{M_Z^2}\,
\frac{\Gamma_{ee}\Gamma_\mathrm{had}}{\Gamma_Z^2},
$$

with the cross-section converted to natural units using a cited PDG/CODATA conversion constant. Under the lepton-universality assumption $\Gamma_{ee}=\Gamma_{\mu\mu}=\Gamma_{\tau\tau}\equiv\Gamma_{\ell\ell}$ and $R_\ell=\Gamma_\mathrm{had}/\Gamma_{\ell\ell}$, Phase 4 must compute

$$
\Gamma_{\ell\ell}
= \Gamma_Z M_Z
\sqrt{
\frac{\sigma^0_\mathrm{had,nat}}{12\pi R_\ell}
},
\qquad
\Gamma_\mathrm{had}=R_\ell\,\Gamma_{\ell\ell},
$$

and

$$
\Gamma_\mathrm{inv}
=\Gamma_Z-\Gamma_\mathrm{had}-3\Gamma_{\ell\ell},
\qquad
N_\nu =
\frac{\Gamma_\mathrm{inv}/\Gamma_{\ell\ell}}
{(\Gamma_{\nu\nu}/\Gamma_{\ell\ell})_\mathrm{SM}}.
$$

The SM ratio $(\Gamma_{\nu\nu}/\Gamma_{\ell\ell})_\mathrm{SM}=1.99125 ± 0.00083$ is taken from the LEP/SLD final combination [LEP EWWG 2006](https://arxiv.org/pdf/hep-ex/0509008). The fitted observables $(M_Z,\Gamma_Z,\sigma^0_\mathrm{had},R_\ell)$ must be propagated with their full covariance matrix. For an observable vector $x$ and derived vector $y=f(x)$, the nominal analytic propagation is

$$
V_y = J V_x J^T,
\qquad
J_{ij} = \frac{\partial f_i}{\partial x_j},
$$

with toy propagation as a cross-check for the non-linear transformations.

### $R_\ell \to \alpha_s(M_Z)$ Inversion

The alpha_s extraction must solve the cited electroweak/QCD prediction for $R_\ell$,

$$
R_\ell^\mathrm{pred}(\alpha_s)
= R_\ell^\mathrm{EW}
\times
\left[
1+\sum_{n=1}^{4} c_n
\left(\frac{\alpha_s(M_Z)}{\pi}\right)^n
+\delta_\mathrm{mass}
+\delta_\mathrm{singlet}
+\delta_\mathrm{EW-QCD}
\right],
$$

where the expression and normalization must be verified against the cited reference before use. The $O(\alpha_s^4)$ coefficients must come from the Adler-function and hadronic-Z-decay calculations [Baikov, Chetyrkin, and Kuehn 2010](https://arxiv.org/abs/1001.3606), [Baikov, Chetyrkin, Kuehn, and Rittinger 2012](https://arxiv.org/abs/1201.5804), with the PDG QCD review as the numerical cross-check [PDG QCD 2025](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-qcd.pdf). The equation above is a Phase 1 placeholder for the dependency structure; Phase 4a must replace it with the exact cited formula before any alpha_s result is quoted.

External inputs still to retrieve before Phase 4a:

- The electroweak scheme and $R_\ell^\mathrm{EW}$ normalization used for the $R_\ell$ inversion.
- Quark masses, top-mass and Higgs-mass inputs, and their covariance if they enter the electroweak/QCD prediction.
- The singlet, non-singlet, quark-mass, mixed EW-QCD, and missing-higher-order terms used by the reference implementation.
- The exact N4LO coefficients and their normalization convention.
- The numerical root-finding tolerance and a second implementation that independently reproduces at least the ALEPH and PDG alpha_s reference values above.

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
| MC efficiency model | Will implement via detector-level ALEPH MC corrections plus independent generator/model comparisons defined in [D13]. Particle-level generator differences may constrain modelling systematics but cannot replace detector-level efficiency corrections. |
| Non-signal contamination | Will implement from MC/control regions with measured uncertainties. |
| Background composition | Will implement by varying composition within measured or cited uncertainties. |
| Hadronization model | Will implement for hadronic efficiency, acceptance, and $R_\ell$ corrections using PYTHIA/HERWIG particle-level comparisons or a documented infeasibility fallback. |
| Physics parameters | Will implement using cited variations for Z-pole, heavy-flavour, tau, and QCD inputs; no arbitrary variations. |
| Flavour composition | Will implement because hadronic selection and tau/hadron migration depend on flavour composition. |
| Production fractions | Will implement if external production fractions enter efficiency or background estimates. |
| Independent closure test | Will implement with an independent detector-level MC sample if found. If only the local ALEPH MC exists, use a fixed-seed derivation/validation split and label it split-sample closure, not independent model validation. Pulls must be non-tautological. |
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
- [D12] Include the electron channel in the nominal $R_\ell$ average only if the Bhabha t-channel and s/t-interference correction and covariance are implemented; otherwise use it as a cross-check.
- [D13] Use the archived ALEPH MC as the detector-level correction source and independent PYTHIA/HERWIG-style samples only for model comparison unless a detector-simulated alternative is found.
- [D14] Require a machine-readable luminosity/beam-energy table before quoting absolute cross sections or lineshape parameters as measurements.

### Constraints

- [A1] Local metadata do not yet establish that e+e-, mu+mu-, and tau+tau- events survived `aftercut` ntuple production.
- [A2] MC is 1994-only at 91.199997 GeV and is not a full scan MC sample.
- [A3] Published luminosity and beam-energy inputs by energy/period are required before absolute cross-section and lineshape measurements can be quoted.
- [A4] RAG tools requested by the phase instructions are unavailable; web retrieval was used as the fallback.

### Limitations to Carry Forward

- [L1] If lepton channels are absent from the archived ntuples after the channel-MC and data-control searches described below, $R_\ell$, $N_\nu$, and $\alpha_s(M_Z)$ cannot be independently measured from local event counts without additional data or published channel counts.
- [L2] Single-energy MC may limit energy-dependent efficiency corrections across the scan unless Phase 2/3 can demonstrate negligible acceptance dependence or derive a validated reweighting/systematic.
- [L3] The local branch metadata show generic particle IDs and event-shape variables, but not a confirmed, validated lepton-ID schema. Phase 2 must establish the meaning and quality of `pid`.
- [L4] Web retrieval is less auditable than the requested LEP RAG corpus. The orchestrator should rerun retrieval with RAG tools if they become available.
- [L5] Independent detector-level generator comparison may be infeasible if no alternative detector-simulated sample exists; particle-level comparisons are required before accepting this limitation.

### Downscope Evidence Requirements

Downscope is allowed only after concrete attempted improvements fail for documented reasons:

| Potential downscope | Required attempts before accepting limitation | Failure criteria to document |
|---|---|---|
| Missing lepton-channel MC or labels | Search all local MC trees and filenames for process/channel labels; inspect generator truth; try high-purity data control labels; attempt channel-specific particle-level generation if detector-level samples are absent. | No usable truth/channel labels, no high-purity control sample that passes split-sample closure, and generation unavailable or not mappable to detector-level corrections. |
| Off-peak efficiency with single-energy MC | Quantify data energy coverage; test whether reconstructed selection variables change with `Energy`; compute published-luminosity preselection efficiency versus energy; attempt reweighting or acceptance parameterization. | Energy dependence remains uncorrected, published luminosity is unavailable, or reweighting fails closure/stability requirements. |
| Independent generator/model comparison | Attempt PYTHIA 8 particle-level generation and HERWIG 7 if available; compare robust particle-level analogues to archived MC truth or reconstructed variables after fiducial matching. | Maintained packages unavailable, generation fails with logged commands/errors, or no comparable particle-level definition can be constructed. |
| Data-driven lepton-ID/control samples | Build high-purity e, mu, and tau control regions; attempt tag-and-probe or sideband scale factors; validate with split-sample closure and period stability. | Control sample purity or closure is insufficient for calibration, or the required PID/timing/vertex variables are absent from the archive. |

## Phase 2 and Phase 3 Handoff

Phase 2 must answer the decision gates below before Phase 3 selection work is finalized.

| Gate | Pass threshold | Conditional action | Fail action |
|---|---|---|---|
| Lepton-channel recoverability | For every period entering nominal $R_\ell$, Phase 2 must find e+e-, mu+mu-, and tau+tau- seed candidates with finite corrected seed rates and uncertainties. Each channel-period must have a purity or contamination estimate from MC truth labels if available, otherwise from independent data sidebands or control regions, and the per-period corrected seed rate or purity must be stable with chi2/ndf <= 3, or with a pre-declared exact-binomial/toy GoF when chi2 is inappropriate. The seed definitions must be sufficient to attempt the next-row four-channel migration/control-label closure. | A channel is marginal if candidates and an objective purity/contamination estimate exist, but the stability metric gives 3 < chi2/ndf <= 5 or an equivalent borderline GoF in a statistically weak period; keep marginal channels as cross-checks unless calibration brings the metric to the pass threshold, and quantify the effect on the lepton-universality average. | A channel fails if any nominal $R_\ell$ period has no seed candidates, no objective purity/contamination estimate, no defensible stability test, chi2/ndf > 5 after attempted calibration, or no way to attempt the next-row closure gate. Trigger a strategy revision for $R_\ell$, $N_\nu$, and $\alpha_s(M_Z)$; do not quote those as independent event-count measurements from the archive. |
| Generator labels or control-sample purity | MC truth or data control labels support a four-channel migration matrix that passes split-sample closure with pull < 2 sigma, the extraction-convention closure target [conventions/extraction.md](../../conventions/extraction.md). | If only some channels pass, use cut-based or hybrid selections for the failing channels and document the limitation. | Reject MVA training for four-channel classification and use cut-based/hybrid diagnostics only. |
| MVA input data/MC agreement | Candidate inputs with chi2/ndf <= 3 are acceptable; 3 < chi2/ndf <= 5 require reweighting/calibration and a before/after check; chi2/ndf > 5 is rejected unless independent calibration brings it below the accept threshold. These thresholds follow the Phase 3 MVA-input and GoF rules in `methodology/03-phases.md` and `conventions/extraction.md`. | Keep calibrated variables only if closure and period stability remain acceptable. | Remove the variable from the MVA; if too many discriminating variables fail, downscope the MVA and use cut-based/hybrid selection. |
| Preselection efficiency energy dependence | The published-luminosity cross-check must show preselection efficiency variation no larger than the Phase 2 methodology threshold of 2% across energy points, or a correction with uncertainty must be derived. | Carry an energy-dependent acceptance correction and systematic into Phase 4. | Do not quote lineshape shape parameters from affected bins; use them only for diagnostics or after formal strategy revision. |
| Event-weight handling | Every branch that could be a weight or acceptance correction is checked for non-triviality; non-constant weights have a documented source and a weighted/unweighted impact test. | If the intended use is ambiguous but impact is small compared with statistical uncertainty, carry a systematic and flag for review. | If a non-trivial weight materially changes yields and cannot be interpreted, block Phase 3 final selection until resolved. |
| Cut-based versus MVA versus hybrid selection | Primary figure of merit is the expected total uncertainty on $R_\ell$ and derived $\alpha_s(M_Z)$ from Phase 4a pseudo-data, subject to closure pull < 2 sigma, operating-point chi2/ndf <= 3, period consistency, and electron-channel [D12] requirements. | If the best-precision option has poorer GoF than a slightly less precise option, prefer the acceptable-GoF option unless the GoF failure is quantitatively understood. | Reject any approach that fails closure, stability, or MVA-input modelling, regardless of nominal precision. |
| Luminosity/energy matching | A machine-readable table maps all bins used for absolute cross sections to independent luminosity and beam-energy entries with covariance labels. | Use only matched bins for the lineshape and keep unmatched bins for counting-ratio diagnostics. | Do not quote $M_Z$, $\Gamma_Z$, or $\sigma^0_\mathrm{had}$ as measurements. |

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

No persistent Phase 1 analysis code was written. Inventory used one-off pixi commands with `uproot`, recorded in `experiment_log.md`. `pixi.toml` was modified during Phase 1 to add the current no-op reproducibility placeholder `all = "true"` because no persistent analysis scripts exist yet. Later executors must replace this placeholder with the full chain as scripts are added.

## Open Issues

- [A3] Independent luminosity lookup is the highest-priority external input for Phase 2. Do not let later phases back-calculate it from event counts.
- [A1] Lepton-channel recoverability is unresolved and may force a formal strategy revision if the archive is hadron-preselected only.
- [A2] Single-energy MC must be handled explicitly before fitting the off-peak scan.
- [L4] RAG retrieval should be repeated by the orchestrator or a reviewer if the LEP corpus tools become available.
