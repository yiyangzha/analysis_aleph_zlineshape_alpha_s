# Phase 1 Strategy: ALEPH Z Lineshape, Invisible Width, and `alpha_s(M_Z)`

## Summary

This strategy targets the Z-pole observables requested in `prompt.md`: $M_Z$, $\Gamma_Z$, $\sigma^0_\mathrm{had}$, $R_\ell$, $N_\nu$, and $\alpha_s(M_Z)$ using archived ALEPH reconstructed data in `/sandbox/work/data` and MC in `/sandbox/work/mc`. After the corrected continuation scope recorded on 2026-05-23, the active archive-supported program has two measurement branches: an extraction/fit branch for hadronic scan yields and hadronic lineshape parameters, and an unfolding/event-shape branch for thrust and thrust-based $\alpha_s(M_Z)$. Published-input-derived $R_\ell$ and $N_\nu$ quantities are in scope as clearly labelled derived/reference quantities, not as independent local four-channel measurements.

The most important Phase 1 constraint is that an absolute cross-section and lineshape fit require independent luminosities by energy point and period. [D1] The analysis will not derive luminosity from the same event counts and a theoretical cross section; doing so would make the fit algebraically circular. Phase 2 has now found that the local data metadata contain recoverable center-of-mass-energy information, including off-peak scan ranges in 1993 and 1995, and Phase 4a source recovery transcribed published ALEPH luminosity/beam-energy material for later review. The local detector-level MC is still single-energy 1994 MC, and the archived `aftercut` ntuples still do not contain recoverable e+e-, mu+mu-, or tau+tau- channels for the independent local event-count extraction.

## Revision after Phase 2

This change log entry revises the Phase 1 strategy using the Phase 2 artifact, `phase2_exploration/outputs/EXPLORATION.md`, plus the Phase 2 self-review and plot-validation pass. Phase 2 processed all local reconstructed data and MC files and found that the operational lepton-channel recoverability gate fails for the provided local `aftercut` ntuples: no data events have `nChargedHadrons <= 2`, strict electron and muon seeds are absent, low-multiplicity seeds are effectively absent, the `process` branch is constant at `-1`, no validated channel labels separate q qbar, e+e-, mu+mu-, and tau+tau-, and the compact `pid` values are not mapped to an analysis-grade ALEPH lepton-ID schema.

Consequently, the original requested archive-only event-count measurement of local $R_\ell$, local $\Gamma_{\ell\ell}$, $N_\nu$, and $R_\ell$-based $\alpha_s(M_Z)$ cannot be quoted from the provided local event files alone. That blocker is specific to independent local e+e-, mu+mu-, tau+tau-, $R_\ell$, and $\Gamma_{\ell\ell}$ reconstruction; it does not block all hadronic analysis.

The corrected continuation scope is hadronic-first, not hadronic-only-as-diagnostic. The local files can support archived-data hadronic selected yields, event-shape measurements including thrust, off-peak data inventory and scan grouping, and MC-derived hadronic detector corrections near the peak. With published ALEPH luminosities, beam energies, documented/published background fractions, MC-derived hadronic efficiency, and an ISR-convoluted Breit-Wigner model, the hadronic lineshape branch is an active feasible goal. With reconstructed thrust, MC truth/reco response, particle-level definitions, perturbative event-shape theory, and nonperturbative/hadronization corrections, thrust unfolding and thrust-based $\alpha_s(M_Z)$ are active feasible goals. Published-input-derived $R_\ell$ and $N_\nu$ quantities are allowed only when every input is labelled as published external input or theory input; they are not local independent measurements. [D15] The corrected success definition is: fully independent four-channel ALEPH reproduction is blocked unless new inputs are supplied, but hadronic lineshape, thrust unfolding, thrust alpha_s, and published-input-derived $N_\nu$/$R_\ell$ quantities are valid continuation goals.

Resuming the fully independent four-channel measurement still requires additional inputs: inclusive or leptonic event samples, or published per-channel counts by energy and period; validated channel labels or an authoritative ALEPH lepton-ID/`pid` mapping; and detector-correction/covariance inputs for the lepton channels. These are recovery inputs for the blocked branch, not prerequisites for all hadronic work.

The requested LEP RAG tools are not exposed in this executor session. Web retrieval was used as the Phase 1 fallback and logged in `retrieval_log.md`. All numerical reference values below are tied to cited sources.

## Physics Motivation

The Z lineshape is a precision electroweak standard candle. The pole mass $M_Z$, total width $\Gamma_Z$, and hadronic pole cross section $\sigma^0_\mathrm{had}$ constrain the electroweak neutral-current propagator and partial widths. The ratio $R_\ell = \Gamma_\mathrm{had}/\Gamma_{\ell\ell}$ connects the hadronic width to the leptonic width and is sensitive to QCD radiative corrections. The invisible width $\Gamma_\mathrm{inv}$ gives the number of light active neutrino species, $N_\nu$, when normalized by the Standard Model ratio $\Gamma_{\nu\nu}/\Gamma_{\ell\ell}$. The final LEP/SLD combination quotes $N_\nu = 2.9840 ± 0.0082$ using the Z lineshape and invisible-width method [LEP EWWG 2006](https://arxiv.org/pdf/hep-ex/0509008).

The ALEPH final Z-resonance analysis used all ALEPH Z calibration data recorded from 1990 through 1995, corresponding to 4.5 million hadronic decays and an integrated luminosity of 160 pb$^{-1}$, and its five-parameter ZFITTER fit measured $M_Z = 91.1885 ± 0.0031$ GeV, $\Gamma_Z = 2.4951 ± 0.0043$ GeV, $\sigma^0_\mathrm{had} = 41.559 ± 0.058$ nb, and $R_\ell = 20.725 ± 0.039$ [ALEPH 1999](https://cds.cern.ch/record/396345/files/ep-99-104.pdf). These values are the primary ALEPH validation target for this analysis; the LEP EWWG combined values are the global validation target.

## Observable Definitions

The analysis uses the LEP pseudo-observable convention for Z-pole fits [LEP EWWG 2006](https://arxiv.org/pdf/hep-ex/0509008).

- $M_Z$: the mass parameter of the Z propagator in the LEP fit convention. Phase 4 must keep the fit convention consistent with the reference analysis and must not mix fixed-width and $s$-dependent-width definitions without an explicit conversion from the cited reference.
- $\Gamma_Z$: the total Z width in the same convention as $M_Z$.
- $\sigma^0_\mathrm{had}$: the deconvoluted hadronic pole cross section after the standard LEP treatment of photon exchange, gamma-Z interference, QED radiation, and the pole extrapolation. It is related to the partial widths by the standard pole expression $\sigma^0_\mathrm{had} = 12\pi\,\Gamma_{ee}\Gamma_\mathrm{had}/(M_Z^2\Gamma_Z^2)$, with unit conversion handled explicitly in Phase 4. This expression is the LEP pseudo-observable definition, not a raw event-count ratio [LEP EWWG 2006](https://arxiv.org/pdf/hep-ex/0509008).
- $R_\ell$: the ratio $\Gamma_\mathrm{had}/\Gamma_{\ell\ell}$ for $\ell=e,\mu,\tau$. The independent local counting estimator starts from the identity `observed selected count = efficiency × signal count + background count`, giving $N^\mathrm{corr}_{c,k}=(N^\mathrm{obs}_{c,k}-N^\mathrm{bkg}_{c,k})/\epsilon_{c,k}$ for category $c$ and energy bin $k$. At matched energy/luminosity periods, the raw counting ratio $N^\mathrm{corr}_\mathrm{had}/N^\mathrm{corr}_{\ell\ell}$ cancels luminosity; Phase 4 then maps the corrected ratios into the LEP pseudo-observable $R_\ell$ using the cited radiative-correction framework. [D7] This local counting path remains blocked for the current `aftercut` archive unless the missing lepton-channel inputs are recovered. A published-input-derived $R_\ell$ may be tabulated only as an external-input-derived reference quantity with cited provenance.
- $\Gamma_\mathrm{inv}$ and $N_\nu$: [D2] The nominal physics definition remains the LEP invisible-width extraction, not a direct missing-energy event search. For an independent measurement, the strategy is to derive $\Gamma_\mathrm{inv}/\Gamma_{\ell\ell}$ from $\sigma^0_\mathrm{had}$ and $R_\ell$, then compute $N_\nu=(\Gamma_\mathrm{inv}/\Gamma_{\ell\ell})/(\Gamma_{\nu\nu}/\Gamma_{\ell\ell})_\mathrm{SM}$. LEP EWWG quotes $(\Gamma_{\nu\nu}/\Gamma_{\ell\ell})_\mathrm{SM}=1.99125 ± 0.00083$ for this conversion [LEP EWWG 2006](https://arxiv.org/pdf/hep-ex/0509008). With the current local files, $N_\nu$ is in scope only as a published-input-derived quantity until local or citable per-channel $R_\ell$ inputs are supplied.
- $\alpha_s(M_Z)$: [D3] The $R_\ell$-based extraction uses N4LO QCD corrections to the hadronic Z width and remains conditional on a valid $R_\ell$ input. The implementation must use cited coefficients through $O(\alpha_s^4)$ from the Adler-function and hadronic-Z-decay literature, including Baikov, Chetyrkin, Kuehn, and Rittinger [arXiv:1001.3606](https://arxiv.org/abs/1001.3606), [arXiv:1201.5804](https://arxiv.org/abs/1201.5804), with the PDG QCD review as the cross-check source [PDG QCD 2025](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-qcd.pdf). [D10] Thrust-based $\alpha_s(M_Z)$ is a distinct event-shape measurement now in scope; it must be extracted from an unfolded or detector-corrected thrust distribution with its own perturbative, nonperturbative, hadronization, detector-response, and covariance systematics, and must not be described as a substitute for the blocked local $R_\ell$ path.

### Binding Particle-Level Thrust Definition

[D19] The active event-shape observable is $\tau = 1 - T$, where $T$ is the maximum over unit axes of the scalar momentum projection sum divided by the scalar momentum sum. The result is a normalized differential distribution, $(1/N_\mathrm{had})\,dN_\mathrm{had}/d\tau$, not an absolute cross section. The nominal alpha_s fit uses peak data only, restricted to the local 1994/near-peak detector response unless Phase 3 recovers a validated scan-dependent response. Scan-inclusive thrust may be reported only as a separately labelled cross-check after energy-dependent response closure passes.

The particle-level final state is all stable particles from hadronic $Z/\gamma^* \to q\bar q$ events after hadronization and decays, including charged and neutral particles and including photons from final-state radiation and hadron decays. "Stable" means proper lifetime $c\tau > 10$ mm, matching the Rivet analyses reference stable-particle setting that particles with $c\tau > 10$ mm should be set stable [Rivet MC_LEADJETUE info source](https://gitlab.com/hepcedar/rivet/-/raw/release-4-1-x/analyses/pluginMC/MC_LEADJETUE.info); this threshold must be revised only if the event-shape reference implementation used for comparison requires a different threshold. The particle-level observable includes neutrinos, matching the ALEPH 2004 event-shape Rivet/HEPData note that the published distributions are corrected to include neutrinos [ALEPH 2004 Rivet summary](https://ippp.dur.ac.uk/~dreichelt/lep/). A visible-particle, neutrino-excluded thrust distribution may be used only as a detector-level or reconstruction cross-check and is not the nominal physics result.

The particle-level phase space is full solid angle for selected hadronic events, with no detector acceptance restriction in the quoted particle-level result. Detector acceptance, the archived `aftercut` selection, and reconstruction inefficiency enter the response/efficiency correction. ISR is treated by selecting/weighting the detector-level event sample with the archived `passesISR`/effective-energy requirements and by defining the particle-level thrust on the final hadronic system after the same ISR phase-space requirement; residual ISR is corrected or assigned a measured/cited uncertainty as in the event-shape references. FSR photons are included in the particle list, so photon radiation from the final state is part of the measured final state rather than a background subtraction.

The reconstructed archive branch mapping is: the detector-level nominal candidate is the existing `Thrust` branch in the `t` tree, transformed to `1 - Thrust` after the same hadronic selected-event mask used for the rate branch. Phase 3 must verify this branch by recomputing thrust from reconstructed per-particle four-vectors on a documented slice and comparing event-by-event to the branch. The MC response maps detector-level `1 - Thrust` from `t` to particle-level `1 - Thrust` from `tgen` or `tgenBefore` after applying the particle inclusion and ISR convention above. If `tgen` and `tgenBefore` differ in ISR/FSR content, Phase 3 must choose the one matching this definition and record the other as a systematic or cross-check.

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

Representative reconstructed branches include `RunNo`, `EventNo`, `year`, `Energy`, `nParticle`, per-particle four-momentum components, `charge`, `pid`, `weight`, standard hadronic preselection flags (`passesNTrkMin`, `passesSTheta`, `passesMissP`, `passesISR`, `passesAll`), missing-momentum variables, charged multiplicity, thrust, sphericity, aplanarity, and jet trees. [A1] Phase 2 established that the branch content is compatible with hadronic-Z event classification and diagnostics, but not with the original four-channel archive-only event-count measurement: strict two-prong data events are absent and no validated lepton-channel labels or lepton-ID mapping were recovered.

[A2] The MC has generator-level trees but only at 91.199997 GeV, while the data include off-peak scan points. It can support detector/selection-efficiency and closure diagnostics near the peak for hadronic-Z studies, but it cannot by itself model energy-dependent acceptance across the off-peak lineshape scan or provide four-channel training labels. Phase 4 may only quote scan-dependent measurements after obtaining/generating appropriate off-peak MC or deriving a defensible acceptance-versus-energy correction with a measured or cited uncertainty.

## Reference Analyses and Validation Targets

[D4] The binding numerical validation targets for Phase 4 are the same-experiment ALEPH Zedometry result, the LEP/SLD EWWG final Z-pole combination, and the PDG QCD/electroweak-fit alpha_s context. OPAL and L3 remain method-context references only; they are not binding numerical targets for this analysis unless a later strategy revision explicitly extracts their values and systematic covariance.

| Requested output | ALEPH same-experiment target | LEP EWWG or PDG target | Binding use in Phase 4 |
|---|---|---|---|
| $M_Z$ | $91.1885 ± 0.0031$ GeV from the ALEPH five-parameter ZFITTER fit [ALEPH 1999](https://cds.cern.ch/record/396345/files/ep-99-104.pdf) | $91.1875 ± 0.0021$ GeV from the LEP/SLD five-parameter combination [LEP EWWG 2006](https://arxiv.org/pdf/hep-ex/0509008) | Compare any quoted lineshape fit to both values with pull and covariance treatment. |
| $\Gamma_Z$ | $2.4951 ± 0.0043$ GeV [ALEPH 1999](https://cds.cern.ch/record/396345/files/ep-99-104.pdf) | $2.4952 ± 0.0023$ GeV [LEP EWWG 2006](https://arxiv.org/pdf/hep-ex/0509008) | Binding target for total-width validation. |
| $\sigma^0_\mathrm{had}$ | $41.559 ± 0.058$ nb [ALEPH 1999](https://cds.cern.ch/record/396345/files/ep-99-104.pdf) | $41.540 ± 0.037$ nb [LEP EWWG 2006](https://arxiv.org/pdf/hep-ex/0509008) | Binding target for luminosity, radiative-correction, and pole-extrapolation checks. |
| $R_\ell$ | $20.725 ± 0.039$ [ALEPH 1999](https://cds.cern.ch/record/396345/files/ep-99-104.pdf) | $20.767 ± 0.025$ [LEP EWWG 2006](https://arxiv.org/pdf/hep-ex/0509008) | Conditional target for a recovered independent local counting-ratio extraction. With current files it is an external-input or mixed-provenance reference reproduction only, not independent validation. |
| $N_\nu$ | $2.983 ± 0.013$ from the ALEPH invisible-width extraction [ALEPH 1999](https://cds.cern.ch/record/396345/files/ep-99-104.pdf) | $2.9840 ± 0.0082$ from the LEP/SLD lineshape combination [LEP EWWG 2006](https://arxiv.org/pdf/hep-ex/0509008) | Conditional target for a recovered independent width extraction. With current files it may be shown only as an external-input or mixed-provenance invisible-width reproduction with input provenance and correlations listed. |
| $\alpha_s(M_Z)$ | $0.114 ± 0.004$ experimental and ± $0.002$ QCD uncertainty from the ALEPH $R_\ell$ extraction, with the quoted Higgs-mass dependence in the source [ALEPH 1999](https://cds.cern.ch/record/396345/files/ep-99-104.pdf) | $0.1221 ± 0.0027$ from electroweak precision fits and $0.1180 ± 0.0009$ as the PDG 2025 world average [PDG QCD 2025](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-qcd.pdf) | The ALEPH value is the method-parity target for an $R_\ell$-based extraction; the PDG values are external consistency targets, not tuning inputs. |

| Method-context reference | Numerical role | Method and systematic program to match or cross-check |
|---|---|---|
| OPAL final Zedometry [OPAL 2000](https://arxiv.org/abs/hep-ex/0012018) | Method context only in this Phase 1 artifact. | Cross-experiment method-parity source for lineshape fitting, luminosity treatment, beam energy, selection efficiency, backgrounds, lepton-pair treatment, QED/EW theory corrections, and correlated fit covariance. |
| L3 final Z cross sections and asymmetries [L3 2000](https://arxiv.org/abs/hep-ex/0002046) | Method context only in this Phase 1 artifact. | Useful independent reference for lepton-channel selection and data subdivision. L3 treats 1993-1995 data in multiple samples and studies acceptance, background, and trigger efficiency per sample [L3 2000](https://arxiv.org/abs/hep-ex/0002046). |

The corrected thrust branch requires hadronic event-shape references before choosing the correction and alpha_s fit method. The table below records Phase 1-depth extraction from public sources verified in this fixer pass: ALEPH 2004 from the CERN/ETH PDF metadata and Rivet/HEPData implementation summary, OPAL 2005 from the arXiv source, and OPAL 2011 from the arXiv source.

| Event-shape reference | Observable definition and phase space | Correction or unfolding method and response construction | Validation, covariance, and dominant systematics | Perturbative/hadronization treatment, fit range, and numerical target |
|---|---|---|---|---|
| ALEPH high-energy QCD event-shape study, "Studies of QCD at e+e- centre-of-mass energies between 91 and 209 GeV", Eur. Phys. J. C 35 (2004) 457-486, DOI 10.1140/epjc/s2004-01891-4, CERN-EP/2003-084 [CERN PDF](https://cds.cern.ch/record/690637/files/ep-2003-084.pdf) | Measured jet rates, event-shape variables, and inclusive charged-particle spectra in hadronic e+e- events from 91 to 209 GeV. The Rivet/HEPData implementation states that the data are corrected to stable particles including neutrinos and that the 91.2 and 133 GeV data were reprocessed [ALEPH 2004 Rivet summary](https://ippp.dur.ac.uk/~dreichelt/lep/). | Corrected distributions are particle-level event-shape distributions. Public Rivet/HEPData metadata verify stable-particle, neutrino-including corrected data but do not expose the full detector-response construction in the searchable text available here; Phase 3 must therefore match the published corrected-particle definition and treat the exact ALEPH detector-correction algorithm as a source-extraction item, not as a guessed implementation detail. | Dominant method parity items are detector correction to particle level, residual ISR/background correction, hadronization/model dependence, and energy evolution. The local strategy must reproduce the ALEPH stable-particle target and must not redefine thrust as visible-only. | Numerical distribution targets are the published binned ALEPH thrust/1-thrust spectra in HEPData/Rivet. For alpha_s context, OPAL 2011 cites an NNLO+NLLA fit to ALEPH event-shape data with $\alpha_s(M_Z)=0.1224 ± 0.0039$ [arXiv:1101.1470](https://arxiv.org/abs/1101.1470); this is a theory-fit comparison target, not an ALEPH Collaboration detector-correction prescription. |
| OPAL event-shape distributions and moments, "Measurement of event shape distributions and moments in e+e- to hadrons at 91-209 GeV and a determination of alpha_s", Eur. Phys. J. C 40 (2005) 287-316, DOI 10.1140/epjc/s2005-02120-6 [arXiv:hep-ex/0503051](https://arxiv.org/abs/hep-ex/0503051) | Uses hadronic e+e- events from 91 to 209 GeV and fits/displays $\tau=1-T$, heavy-jet mass, broadenings, C-parameter, $y_{23}$, and related moments. OPAL defines thrust by maximizing the scalar momentum projection over particles at detector, hadron, or parton level as appropriate. | Primary data correction is bin-by-bin: detector-level MC is reconstructed like data; hadron-level MC uses true final-state momenta with short-lived particles decayed; each bin gets $\alpha_i=(\mathrm{hadron\ level})/(\mathrm{detector\ level})$ and corrected content $\widetilde N_i=\alpha_i(N_i-b_i)$. Moments use detector-correction factors from hadron/detector MC moment ratios. | OPAL requires MC to describe detector-level shapes for bin-by-bin correction validity. It computes a statistical covariance for normalized corrected distributions, studies data/MC differences, and varies selection/correction procedures. Experimental systematics include detector acceptance/resolution, alternative detector correction with HERWIG instead of PYTHIA/JETSET, estimated residual ISR/background effects, and MC correction-factor statistics. Hadronization uncertainty for alpha_s uses HERWIG and ARIADNE alternatives. | Distribution fits use NLO+NLLA with hadronization corrections from PYTHIA by default and HERWIG/ARIADNE for systematics; fit ranges are chosen where detector and hadronization corrections are reasonably small and alpha_s is stable under small range variations. Combined distributions give $\alpha_s(M_Z)=0.1191 ± 0.0005$ stat ± $0.0010$ expt ± $0.0011$ hadr ± $0.0044$ theo; moments give $0.1223 ± 0.0005$ stat ± $0.0014$ expt ± $0.0016$ hadr $^{+0.0054}_{-0.0036}$ theo [arXiv:hep-ex/0503051](https://arxiv.org/abs/hep-ex/0503051). |
| OPAL resummed NNLO event-shape alpha_s, "Determination of alpha_s using OPAL hadronic event shapes at sqrt(s)=91-209 GeV and resummed NNLO calculations", Eur. Phys. J. C 71 (2011) 1733, DOI 10.1140/epjc/s10052-011-1733-z [arXiv:1101.1470](https://arxiv.org/abs/1101.1470) | Reuses the OPAL event-shape distributions for $\tau=1-T$, heavy-jet mass, broadenings, C-parameter, and $y_{23}$ at 91-209 GeV. | Reuses the same data, MC samples, event selection, detector corrections, and mostly the same fit ranges as OPAL 2005. Detector corrections are simple bin-by-bin hadron/detector ratios; detector correction factors are typically 0.9-1.5 inside fit ranges, with larger corrections outside them. | Uses the statistical covariance matrix for fits; studies an approximate total covariance including experimental systematic correlations via minimum overlap but does not use that approximate covariance for the nominal combination. Experimental systematics are selection/correction variations, detector-correction model, and MC statistics; hadronization uses PYTHIA default with HERWIG/ARIADNE alternatives; theory systematics include renormalization-scale variation and matching/resummation choices. | Fits NNLO and NNLO+NLLA predictions with hadronization corrections. Combined NNLO result is $\alpha_s(M_Z)=0.1201 ± 0.0008$ stat ± $0.0013$ exp ± $0.0010$ had ± $0.0024$ theo; combined NNLO+NLLA result is $0.1189 ± 0.0008$ stat ± $0.0016$ exp ± $0.0010$ had ± $0.0036$ theo [arXiv:1101.1470](https://arxiv.org/abs/1101.1470). |

[D20] Local method-parity decision for thrust: the primary correction method is OPAL-style bin-by-bin correction for the normalized $\tau=1-T$ distribution, because the local archive has a single detector-level MC sample and the OPAL papers explicitly use bin-by-bin corrections with published covariance formulae for the same observable family. The mandatory alternative cross-check is iterative Bayesian unfolding or matrix-based unfolding using the same detector-to-particle response, with a fixed iteration/binning choice selected by MC closure and stress-test performance before data comparison. If the iterative/matrix method is numerically unstable because the local response is too sparse or ill-conditioned, Phase 3 must document the failure with condition number, closure pull, and bin occupancy, and the alternative cross-check becomes a coarser-bin or moment-level correction.

Deviation from published practice is allowed only in two places. First, ALEPH 2004 corrected to stable particles including neutrinos, whereas the local archive's reconstructed branch is visible detector-level; this strategy keeps the ALEPH particle-level target and corrects detector-level visible reconstruction to it rather than redefining the observable. Second, OPAL 2011's NNLO+NLLA theory fit may be too heavy for the first local implementation; the nominal Phase 4a thrust alpha_s path must at minimum compare the corrected distribution to published ALEPH/OPAL binned data and quote alpha_s only when a cited perturbative prediction with hadronization correction and fit range is implemented. A simpler mean-thrust or NLO-only alpha_s extraction is permitted only as a labelled diagnostic, not as the primary thrust alpha_s result.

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

This source-by-source plan remains the systematic program for the desired four-channel measurement if the missing inclusive/leptonic inputs are recovered. With the current local files alone, Phase 3 must not turn these entries into nominal e, mu, or tau background estimates; it may only use them for hadronic-Z diagnostics or for a targeted recovery plan. No normalization may be fixed from a guessed fraction.

| Source | Main affected categories | Expected priority or recovery target | Estimate source | Control or sideband handle | Normalization strategy | Uncertainty source |
|---|---|---|---|---|---|---|
| Two-photon production | Hadronic, e+e-, tau+tau- | Measure the residual fraction after visible-energy, missing-transverse-momentum, and acoplanarity selections. | Dedicated two-photon MC if present or generated; otherwise ALEPH/LEP background estimates from the reference papers. | Low visible energy, low transverse momentum, forward activity, and high acoplanarity sidebands. | Normalize MC to independent luminosity and generator cross section; if MC is missing, derive sideband-to-signal transfer factor from a cited reference and assign the transfer uncertainty. | Sideband statistics, generator transfer factor, and data/MC sideband closure. |
| Four-fermion final states | Hadronic and all leptonic categories | Measure or bound per category before final selection. | Four-fermion generator sample if available/generated; otherwise LEP reference estimates. | Events with extra isolated leptons, high missing momentum, or multi-prong structures inconsistent with two-body Z decay. | Normalize to generator cross section and published luminosity; validate with enriched control selections. | Generator cross section, control-sample closure, and limited MC statistics. |
| Cosmic rays | mu+mu-, tau+tau-, hadronic tails | Measure from timing/vertex/impact-parameter-like variables if available; otherwise use topology sidebands. | Data sidebands dominate; MC is not sufficient for cosmic rates. | Back-to-back muon-like candidates with poor vertex compatibility, non-collision timing if present, or abnormal missing momentum. | Use sideband extrapolation into the signal region. | Sideband extrapolation, timing/vertex variable availability, and year-by-year stability. |
| Beam-gas/beam-wall | Hadronic and tau+tau- | Measure from non-collision topology sidebands and run/period dependence. | Data sidebands plus ALEPH data-quality references if available. | Longitudinal imbalance, poor primary-vertex compatibility, forward energy, and anomalous charged multiplicity. | Normalize from sideband rates per period/run block, never from the final signal yield. | Sideband purity, run-dependence, and transfer-factor closure. |
| Bhabha t-channel and s/t interference | e+e- | Dominant electron-channel model issue. [D12] The electron channel enters the nominal $R_\ell$ average only if this correction and covariance are implemented; otherwise it is a cross-check channel. | ALEPH/LEP Bhabha and ZFITTER-style treatment; independent generator where available. | Angular distributions and fiducial-region variations that enhance or suppress t-channel contributions. | Use the published treatment or a generator-corrected s-channel extraction; do not subtract with a free normalization fit to the final $R_\ell$ target. | Generator/theory uncertainty, fiducial acceptance, angular modelling, and luminosity-correlation covariance. |
| Lepton mis-ID | All leptonic channels and hadronic tails | Measure category migration matrix elements for e, mu, and tau selections. | MC truth labels plus tag-and-probe or high-purity data control samples. | High-purity e+e-, mu+mu-, and one-prong tau-like regions; charge, PID, and back-to-back topology checks. | Apply data/MC scale factors if an independent control sample exists; otherwise use MC central values with data/MC differences as systematic variations. | Control-sample purity, scale-factor statistics, and migration-matrix covariance. |
| Tau/hadron migration | Hadronic and tau+tau- | Measure the tau-to-hadron and hadron-to-tau migration matrix elements; this is expected to be the leading migration issue. | MC truth labels, split-sample closure, and data control regions. | Low-multiplicity hadronic sidebands, visible-energy and missing-momentum regions, and tau-prong-count regions. | Use the four-channel migration matrix; validate the corrected yields with split-sample closure and period stability. | MC statistics, data/MC shape disagreement, control-sample closure, and flavour/hadronization model comparison. |

Active hadronic-background priorities are narrower than the blocked four-channel table. The nominal hadronic lineshape branch must first address the following sources before any fit is called a measurement:

| Priority | Hadronic background or correction | Nominal treatment | Required quantitative gate |
|---:|---|---|---|
| 1 | Archived hadronic preselection and acceptance | Detector MC efficiency, with any energy dependence constrained by recovered off-peak MC, cited ALEPH detector corrections, or independently calibrated controls. | Efficiency closure pull < 2 in split MC; no unmodelled energy trend large enough to shift $M_Z$, $\Gamma_Z$, or $\sigma^0_\mathrm{had}$ by more than the assigned uncertainty. |
| 2 | Two-photon and non-collision contamination | Published ALEPH/documented fractions or sideband/control estimate with transfer uncertainty. | Sideband or reference normalization uncertainty propagated; fit stability under the source variation reported. |
| 3 | Tau-pair and radiative lepton-pair leakage into hadronic selection | MC/reference contamination estimate with uncertainty, not a guessed flat subtraction. | Background-subtracted hadronic yield changes are small compared with total uncertainty or explicitly carried as a nuisance. |
| 4 | ISR/radiative-return acceptance | Cited LEP/ZFITTER-style radiative correction and archived `passesISR` consistency check. | Corrected cross-section residuals and fit GoF remain acceptable under the radiative-correction uncertainty. |

## Candidate Selection Approaches for Phase 3

[D5] If the missing inclusive/leptonic inputs are recovered, Phase 3 must test at least two qualitatively different four-channel event-classification approaches on the same variable set and compare them with common metrics: efficiency, purity, migration matrix, corrected $R_\ell$ stability, closure pull, and per-period consistency. After Phase 2, this four-channel comparison is not authorized for the provided local files alone. The corrected Phase 3 role is to implement the active hadronic/thrust path while preserving blocked-branch evidence: build hadronic selected yields by reviewed energy/period mapping, prepare MC-derived hadronic efficiency and acceptance corrections, construct thrust response/closure inputs, and continue targeted recovery only for the blocked independent local e/mu/tau path.

### Active Phase 3 Comparison Plan

Phase 3 must compare active hadronic/thrust options before selecting the nominal chain. The comparison must be completed on MC or MC-plus-external inputs before looking at full data results; it is not a tuning loop on the final observables.

| Active choice | Options to compare | Required metrics | Nominal pre-decision |
|---|---|---|---|
| Hadronic scan grouping | Option 1: group by published ALEPH scan energy/period table after nearest local `Energy` assignment. Option 2: group by local `Energy` clusters within year/file and map clusters to published points only after the grouping is fixed. | Local-to-published energy residuals; per-bin luminosity coverage; corrected cross-section covariance condition number; fit GoF; stability shifts in $M_Z$, $\Gamma_Z$, and $\sigma^0_\mathrm{had}$ under regrouping. | Use published ALEPH scan-point grouping if the local mapping residuals and period coverage are reviewed; otherwise quote only local inventory or a self-consistency check. |
| Hadronic efficiency and acceptance | Option 1: detector MC efficiency from the local 91.199997 GeV MC with an explicit single-energy limitation. Option 2: cited ALEPH detector correction or independently calibrated data/MC scale factor by period/energy. Option 3, if feasible: off-peak detector MC or validated reweighting. | Split-sample closure pull; data/MC input quality for variables entering efficiency; stress-test p-value > 0.05 for energy/shape reweighting; effect on $M_Z$, $\Gamma_Z$, and $\sigma^0_\mathrm{had}$; no calibration derived by assuming the final cross section. | MC efficiency is the default central correction only near the peak; scan-inclusive results require Option 2 or 3 or a measured/cited acceptance-versus-energy uncertainty. |
| Thrust correction or unfolding | Option 1: OPAL-style bin-by-bin correction of normalized $\tau=1-T$. Option 2: iterative Bayesian or matrix unfolding with the same response. Option 3: moment-level correction as a fallback cross-check if binned unfolding is ill-conditioned. | MC closure pull in each bin or moment; graded stress-test p-value; response/covariance condition number; covariance positive-semidefinite check; data/MC input quality for thrust ingredients; stability of thrust $\alpha_s(M_Z)$ under method/binning/fit-range changes. | Bin-by-bin correction is primary if closure and stress tests pass and correction factors are not pathological; the alternative method must be reported as a cross-check or a documented infeasibility. |

### Approach A: Published-Style Cut-Based Classification

This approach uses transparent ALEPH/LEP-style event selections: charged multiplicity and visible energy for hadronic events; two-prong, high-momentum, back-to-back topologies for e+e- and mu+mu-; low-multiplicity visible decays with missing momentum for tau+tau-; and explicit vetoes for two-photon and cosmic-like topologies. Candidate variables already visible in local metadata include `nChargedHadrons`, `nParticle`, `missP`, `missPt`, `Thrust`, `Sphericity`, `Aplanarity`, `pid`, `charge`, `passesISR`, `passesMissP`, and `passesAll`. Phase 2 shows that the local `aftercut` data do not contain the strict two-prong population needed for the e and mu parts of this approach, so it is conditional on additional inclusive/leptonic samples, published channel counts, or validated labels.

Expected advantages are interpretability, method parity with reference analyses, and robustness when MC labels are incomplete. Costs are lower discrimination power and potentially larger migration corrections, especially for tau events.

### Approach B: MVA-Based Multiclass Event Classification

This approach trains a gradient-boosted decision tree or comparable lightweight MVA to classify hadronic, e+e-, mu+mu-, and tau+tau- candidates using event-shape, missing-momentum, multiplicity, PID, and kinematic summary variables. The MVA is only valid if reliable training labels are recovered from generator-level MC, channel-specific MC files, published channel counts with a defensible mapping, or high-purity control samples independent of the final $R_\ell$ result. Phase 2 found that the local files do not currently provide those labels.

[D6] The MVA remains a candidate approach only for a recovered four-channel measurement, not an automatic primary method. Because Phase 2 found that the local MC lacks usable channel labels and the local data lack recoverable strict lepton seeds, MVA training for the four-channel classification is infeasible from the provided local files alone. Phase 3 may only revisit this after documenting a successful external-input recovery; otherwise it must carry the MVA downscope as a labelled limitation rather than silently dropping it.

Expected advantages are better use of correlated observables and a data-driven way to quantify selection tradeoffs. Costs are stronger dependence on data/MC modelling, MVA input validation, and possible classifier-induced correlations. If four-channel MVA training is reactivated after input recovery, Phase 3 must reject or calibrate any MVA input with poor data/MC agreement before training.

### Approach C: Hybrid Control-Region Classification

This fallback/cross-check uses high-purity cut-based categories to derive a category migration matrix and then solves for true channel yields with efficiency corrections. It is less flexible than the MVA but more robust if MC labels are partial. After Phase 2, this is also conditional on recovering objective lepton-channel purity or contamination estimates; topology-only tau-like seeds in the local files are not enough to support an $R_\ell$ measurement.

### Generator and Model Comparison Contract

[D13] The archived ALEPH MC remains the detector-level correction source near the peak; Phase 2 did not discover a more appropriate detector-simulated sample. An independent generator must be used only as a model comparison or particle-level stress test; it must not replace detector-level efficiencies unless a documented detector simulation and reconstruction path exists.

The first independent model-comparison attempt is to generate particle-level e+e- -> hadrons and leptons at the Z pole with PYTHIA 8 using the Monash tune [Skands, Carrazza, and Rojo 2014](https://arxiv.org/abs/1404.5630) and, if installation succeeds, HERWIG 7 as a cluster-hadronization comparison [Herwig 7](https://arxiv.org/abs/1512.01178). These samples test hadronization, visible-energy, multiplicity, event-shape, and tau/hadron migration modelling. They do not provide detector efficiencies by themselves.

If the full-measurement inputs are recovered, the actionable generator/model-comparison sequence is:

1. Search recovered MC metadata for generator/process labels and channel-specific files.
2. If no independent detector-level MC exists, try to add and run PYTHIA 8 through `pixi`; try HERWIG 7 if available from the environment or a maintained package.
3. Compare particle-level variables that have robust reconstructed analogues after applying the same fiducial and visible-particle definitions.
4. Keep ALEPH MC as the correction source; use independent generator differences as model systematic inputs only after mapping them to correction-sensitive variables.
5. Declare independent comparison infeasible only after documenting package availability, generation commands or errors, requested event counts, and the reason no particle-level comparison can be made. A split of the same ALEPH MC is a split-sample closure test, not independent model validation.

## Technique Selection and Justification

[D7] `R_l` remains the desired local counting-ratio extraction if the missing channel inputs are recovered, because the prompt explicitly asks for a counting ratio and because luminosity cancellation is the main robustness advantage. The counting estimator is appropriate only after channel efficiencies, purities, and backgrounds are determined independently enough to avoid circularity. Until then, $R_\ell$ can enter only as a published external input for labelled derived/reference quantities.

[D8] A hadronic lineshape fit for $M_Z$, $\Gamma_Z$, and $\sigma^0_\mathrm{had}$ will be attempted only if independent published luminosity and beam-energy inputs, hadronic background fractions, hadronic efficiency/acceptance corrections, and covariance assumptions are recovered and reviewed. Phase 2 confirmed multiple local scan points in 1993 and 1995, and Phase 4a source recovery transcribed published ALEPH luminosity/beam-energy material for later activation. If independent luminosity/covariance or efficiency inputs remain incomplete, Phase 4 may show a self-consistency diagnostic but must not present fitted lineshape parameters as measurements.

The nominal hadronic lineshape path is corrected cross-section points followed by a pseudo-observable fit. For each reviewed energy/period bin, Phase 3/4 computes
$\sigma^\mathrm{corr}_{\mathrm{had},k}=(N^\mathrm{obs}_{\mathrm{had},k}-N^\mathrm{bkg}_{\mathrm{had},k})/(L_k\,\epsilon_{\mathrm{had},k})$
using published luminosity $L_k$, MC/cited/control-derived efficiency $\epsilon_{\mathrm{had},k}$, and source-specific backgrounds. Phase 4 then fits the corrected cross-section vector and covariance to an ISR-convoluted Breit-Wigner or LEP-parity pseudo-observable model for $M_Z$, $\Gamma_Z$, and $\sigma^0_\mathrm{had}$. A direct fit to corrected counts with luminosity, efficiency, and background nuisance terms is the required cross-check when covariance or nuisance correlations are non-trivial; it is not the default because the corrected-point representation is easier to compare to ALEPH and LEP EWWG tables.

[D9] `N_nu` will be extracted from the invisible width inferred from the fitted/corrected Z-pole observables. Direct missing-energy event counting is not the nominal path because invisible Z decays are not observed as ordinary selected final states in ALEPH Z-pole event samples, and LEP reference measurements use the width-based extraction [LEP EWWG 2006](https://arxiv.org/pdf/hep-ex/0509008).

[D10] The strategy now has two explicitly separate $\alpha_s(M_Z)$ paths. The $R_\ell$-based path remains blocked for local event counts unless independent lepton-channel inputs or citable per-channel counts are recovered. The thrust-based event-shape path is active and may quote an $\alpha_s(M_Z)$ result only after thrust unfolding/correction, covariance construction, theory-input retrieval, nonperturbative correction treatment, and reference-method parity are reviewed. The thrust result must be labelled as thrust-based $\alpha_s(M_Z)$, not as a replacement for a local $R_\ell$ extraction.

[D17] The thrust branch is an unfolding/correction measurement because a reconstructed detector-level thrust distribution must be corrected to a particle-level definition before comparison to perturbative event-shape theory. Phase 3 must define the reconstructed and particle-level thrust objects, response matrix, efficiency treatment, closure and stress tests, and covariance plan before Phase 4 extracts thrust-based $\alpha_s(M_Z)$.

## Luminosity and Beam-Energy Recovery Contract

[D14] A reviewed machine-readable luminosity and beam-energy package is a hard prerequisite for Phase 4 absolute cross sections and hadronic lineshape fitting. Phase 4a source recovery transcribed ALEPH CERN-EP-99-104 luminosity, beam-energy, and correlation tables, but that transcription still requires exact local period mapping, covariance review, and integration with hadronic efficiency/background corrections before result quotation. The required package must contain, at minimum, the data-taking period, year, run or run-range key if available, nominal $\sqrt{s}$, beam-energy uncertainty, integrated luminosity, luminosity uncertainty, source citation, and covariance/correlation labels. Phase 4 may not quote $M_Z$, $\Gamma_Z$, or $\sigma^0_\mathrm{had}$ as measurements until this package exists and is reviewed.

Ordered recovery checklist for the Phase 3 targeted recovery path:

1. Read the ALEPH Zedometry paper and auxiliary tables for published luminosity, $\sqrt{s}$, and cross-section binning [ALEPH 1999](https://cds.cern.ch/record/396345/files/ep-99-104.pdf).
2. Search HEPData for the ALEPH publication and record whether a machine-readable table exists. If HEPData is absent for ALEPH, log the search result rather than substituting OPAL or L3 tables.
3. Check LEP EWWG inputs for combined scan-point energies, common beam-energy uncertainties, luminosity uncertainties, and correlation models [LEP EWWG 2006](https://arxiv.org/pdf/hep-ex/0509008).
4. Match local events to recovered bins using `RunNo` first, then `Energy`, `year`, and file period. The matching rule and unmatched-event count must be written to the recovery artifact.
5. Carry luminosity, beam-energy, and theory components with their published covariance structure. If only block-level correlations are available, encode the block labels explicitly rather than treating all uncertainties as diagonal.
6. If only aggregate luminosity is recovered, quote aggregate rate or counting-ratio diagnostics only. Do not fit an energy-dependent lineshape from aggregate-only luminosity.
7. If a local energy bin has no independent luminosity or beam-energy assignment, exclude it from absolute cross-section fits and document the exclusion before unblinding. Excluding bins after inspecting fit pulls is not allowed.
8. If no independent table can be recovered after the checklist above, Phase 4 may only show a self-consistency diagnostic clearly labelled as such; it must not present fitted lineshape parameters as measurements.

## Correction and Fit Inputs Required

The corrected strategy separates active hadronic/thrust inputs from blocked four-channel inputs. Before the active hadronic lineshape branch can quote a measurement, Phase 3/4 must provide:

- Hadronic selected yields by reviewed energy/period mapping from archived data.
- Published ALEPH luminosity and beam-energy inputs with uncertainties, correlations, and local-period mapping.
- Documented or published hadronic background fractions, or MC/control-region estimates with measured uncertainties.
- MC-derived hadronic selection efficiency and preselection/acceptance correction, including the treatment of single-energy MC.
- An ISR-convoluted Breit-Wigner or equivalent LEP-parity hadronic lineshape model with cited radiative-correction assumptions.
- A covariance model for statistical, hadronic-efficiency, luminosity, beam-energy, background, and theory uncertainties.

Before the active thrust branch can quote unfolded thrust or thrust-based $\alpha_s(M_Z)$, Phase 3/4 must provide:

- Reconstructed thrust distributions from archived data with a fixed event and particle-object definition.
- MC-derived response matrix, efficiency, and closure/stress-test samples or split samples.
- The binding particle-level thrust definition in [D19], including particle inclusion, lifetime threshold, and ISR/FSR treatment.
- Perturbative event-shape theory inputs, fit range, renormalization-scale treatment, and matching/resummation convention from cited sources.
- Nonperturbative/hadronization correction or model-comparison inputs with measured/cited uncertainties.
- Statistical, detector-response, model, theory, and hadronization covariance components in machine-readable form.

Before the blocked independent four-channel path can resume, the recovery step and any later Phase 3 selection must additionally provide:

- Per-period and per-energy-bin event counts for hadronic, e+e-, mu+mu-, and tau+tau- categories.
- Inclusive/leptonic event samples, or published per-channel counts by energy and period.
- Validated channel labels or an authoritative ALEPH lepton-ID/`pid` mapping.
- Four-channel efficiency and migration matrices from MC and control samples.
- Lepton-channel background estimates for each category and energy bin.
- Trigger, reconstruction, and preselection efficiency estimates for all four categories.

[D16] Every planned input must carry one of four provenance labels: measured from archived data, measured from MC, published external input, or theory input. Mixed-source quantities must decompose into their component provenance labels before use.

| Planned input | Provenance category | Active branch and use |
|---|---|---|
| Hadronic scan yields | Measured from archived data | Hadronic lineshape numerator by reviewed energy/period mapping. |
| Published luminosities and beam energies | Published external input | Hadronic cross sections and lineshape fit. Must not be derived from local counts. |
| Documented/published background fractions | Published external input, or measured from MC/control regions if a validated method exists | Hadronic lineshape background subtraction; no arbitrary background inflation. |
| MC-derived hadronic efficiency | Measured from MC | Hadronic rate correction, with single-energy MC limitation propagated. |
| ISR-convoluted Breit-Wigner theory model | Theory input, with published external inputs for conventions and radiative corrections | Hadronic lineshape fit model. |
| Reconstructed thrust | Measured from archived data | Detector-level event-shape distribution. |
| Thrust response matrix and efficiency | Measured from MC | Unfolding/correction and closure/stress tests. |
| Perturbative event-shape theory | Theory input | Thrust-based $\alpha_s(M_Z)$ extraction. |
| Nonperturbative correction and hadronization model | Measured from MC and/or theory/published external input, depending on implementation | Thrust alpha_s correction and model systematic. |
| Published $R_\ell$ and $N_\nu$ inputs | Published external input, plus theory input for Standard Model width ratios | Published-input-derived reference quantities only, classified under [D21]. |
| Local e+e-, mu+mu-, tau+tau- counts | Blocked; would be measured from archived data if recovered | Required only for independent local four-channel $R_\ell$, $\Gamma_{\ell\ell}$, $N_\nu$, and $R_\ell$-based alpha_s. |

[A3] The local MC being single-energy means energy-dependent acceptance cannot be assumed away. Phase 2 quantified that the data include off-peak scan ranges while the local detector-level MC is at one near-peak energy; Phase 4 must assign or reduce an acceptance-versus-energy uncertainty using a cited or measured method before quoting scan-dependent measurements.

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

### Thrust to $\alpha_s(M_Z)$ Contract

The thrust branch must not reuse the $R_\ell$ formula above. The particle-level observable is fixed in [D19]. Phase 4a must unfold or otherwise detector-correct the reconstructed $\tau=1-T$ distribution, construct the covariance, and compare to a cited event-shape prediction. The alpha_s fit must state the perturbative order, matching/resummation convention if used, fit range, renormalization-scale treatment, nonperturbative correction or hadronization model, and covariance treatment. Published ALEPH/OPAL event-shape references above are method-parity requirements and numerical targets.

Nominal fit policy: use normalized $\tau=1-T$ bins inside a predeclared fit range where detector corrections, hadronization corrections, and closure pulls are acceptable. OPAL 2011 notes detector corrections are typically 0.9-1.5 inside fit ranges and become larger outside; this analysis must define an analogous local correction-factor gate before data fitting. Any alpha_s result from a simpler mean-thrust or moment-only path must be labelled as a diagnostic unless it passes the same method-parity and theory-citation checks as the binned distribution fit.

### Published-Input Anti-Tautology Rule

[D21] Every $R_\ell$, $N_\nu$, width, or alpha_s comparison using published or mixed-provenance inputs must list the exact inputs used and classify the comparison before interpreting it:

| Classification | Definition | Allowed interpretation |
|---|---|---|
| Independent | The compared result uses local archived-data counts or distributions, MC corrections, and external calibrations that do not assume the reference value being tested. | May be presented as validation with pull/chi2. |
| Partially correlated or mixed-provenance | The result combines at least one local input with published external inputs, or uses a different publication/source for the comparison than for the derived quantity but with shared LEP/ALEPH ingredients. | May be presented as a consistency or reproduction check with correlation caveats, not as fully independent validation. |
| Tautological/formula reproduction | The same publication or same numerical pseudo-observables are used both to derive the quantity and to compare it. | May only demonstrate algebra/code reproduction. It must not be counted as validation, a physics measurement, or evidence for agreement. |

For the current local archive, $R_\ell$ and $N_\nu$ rows remain conditional or mixed-provenance until local lepton-channel counts or citable independent per-channel inputs are recovered. Same-source ALEPH 1999 $R_\ell \to N_\nu$ or $R_\ell \to \alpha_s$ transformations are allowed only as labelled formula reproductions with propagated published uncertainties.

## Convention Enumeration

`conventions/extraction.md` applies to the hadronic cross-section/lineshape branch and to any published-input-derived $R_\ell$/$N_\nu$ quantities. `conventions/unfolding.md` applies to thrust because the corrected scope includes a detector-level to particle-level event-shape measurement. The blocked independent four-channel $R_\ell$ branch remains an extraction measurement if its inputs are recovered.

| Extraction convention source/check | Status for this analysis |
|---|---|
| MC pseudo-data for Phase 4a | Will implement for active expected models. Hadronic lineshape pseudo-data must not use real-data counts in Phase 4a; published-input-derived quantities use cited external values and are labelled as such. |
| Fixed random seed | Will implement for pseudo-data, MC splits, unfolding closure/stress tests, and 10% data selection. |
| Per-subperiod granularity | Will implement by year, file period, and recovered energy scan bin where the local-to-published mapping supports it. |
| Counting vs likelihood extraction | Will implement. Likelihood/chi2 fit is nominal for hadronic lineshape; counting ratio is conditional for local $R_\ell$ only if lepton inputs are recovered. |
| Uncertainty propagation | Will implement toy-based propagation for non-linear width, lineshape, published-input-derived, and alpha_s transformations, cross-checked against analytical derivatives where simple. |
| Efficiency binning | Will implement for hadronic efficiency and any recovered four-channel efficiency. Binning must have adequate MC/control statistics and be justified in Phase 3. |
| Data-derived calibration/scale factors | Will implement where independent control samples or published calibration constraints exist. If infeasible, use measured/cited uncertainty coverage and document why calibration failed. |
| Calibration independence | Will implement. No calibration may assume the final target equals the reference value. |
| Tag/selection efficiency | Will implement for the hadronic selection and for every recovered category/energy bin in the four-channel branch. |
| Efficiency correlation | Will implement for hadronic selection/period correlations and, if recovered, category migration/correlation evaluation. |
| MC efficiency model | Will implement via detector-level ALEPH MC corrections plus independent model comparisons defined in [D13]. Particle-level generator differences may constrain modelling systematics but cannot replace detector-level efficiency corrections. |
| Non-signal contamination | Will implement from MC/control regions or published ALEPH estimates with measured/cited uncertainties. |
| Background composition | Will implement by varying composition within measured or cited uncertainties. |
| Hadronization model | Will implement for hadronic efficiency and thrust alpha_s using generator/model comparisons or published correction uncertainties; no arbitrary envelope is allowed. |
| Physics parameters | Will implement using cited variations for Z-pole, heavy-flavour, tau, and QCD/event-shape inputs; no arbitrary variations. |
| Flavour composition | Will implement where hadronic selection efficiency, background, or event-shape response depends on flavour composition. |
| Production fractions | Will implement if external production fractions enter efficiency or background estimates. |
| Independent closure test | Will implement with an independent detector-level MC sample if found. If only the local ALEPH MC exists, use a fixed-seed derivation/validation split and label it split-sample closure, not independent model validation. Pulls must be non-tautological. |
| Parameter sensitivity table | Will implement in Phase 4a for all MC-derived, published external, and theory inputs. |
| Operating point stability | Will implement for selection thresholds, scan grouping, unfolding binning/iteration or correction method, and fit quality or equivalent GoF. |
| Per-subperiod consistency | Will implement by year/period/energy bin where mapping supports it. |
| 10% diagnostic sensitivity | Will implement using intermediate hadronic rates, response/closure diagnostics, and self-calibrated comparisons, not just final results. |

| Unfolding convention source/check | Status for thrust |
|---|---|
| Precise particle-level definition | Implemented in Phase 1 by [D19]: normalized $\tau=1-T$, stable particles with $c\tau > 10$ mm as cited from the Rivet analyses reference [Rivet MC_LEADJETUE info source](https://gitlab.com/hepcedar/rivet/-/raw/release-4-1-x/analyses/pluginMC/MC_LEADJETUE.info), full particle-level phase space, neutrinos and photons included, ISR phase-space matched to the selected hadronic sample, FSR included, and reconstructed archive mapping through the `Thrust` branch plus MC `tgen`/`tgenBefore` response. |
| Correction procedure that passes validation | Will implement. Primary method is OPAL-style bin-by-bin correction if closure/stress gates pass; iterative or matrix unfolding is the required alternative cross-check. |
| Covariance matrix | Will implement statistical, detector, model, theory, hadronization, and total covariance in machine-readable form; positive semi-definite validation is required. |
| Alternative method cross-check | Will implement at least one independent correction or fit cross-check, or document a reviewed infeasibility with attempted implementation evidence. |
| Literature requirement | Implemented at Phase 1 depth using ALEPH 2004, OPAL 2005, and OPAL 2011; [D20] records the local method-parity decision and allowed deviations. |
| Closure test | Will implement. Split-sample closure is required if only one local MC sample is available. |
| Stress test | Will implement graded reweighting stress tests; variation sizes must be motivated by measured/cited shape differences or used only as resolving-power probes clearly labelled as such. |
| Prior/model dependence | Will implement from generator/model comparisons or published correction uncertainties. |
| Covariance validation | Will implement eigenvalue, condition-number, correlation-matrix, and full-covariance chi2 checks. |
| Data/MC input validation | Will implement for thrust and all variables entering event selection, response, or correction. Existing Phase 2/3 thrust data/MC discrepancies are a warning to calibrate or assign measured/cited systematics, not a reason to abandon thrust. |

## Systematic Uncertainty Plan

Every systematic variation must be motivated by a measured uncertainty or cited reference. [D11] The analysis will not use arbitrary "conservative" variations such as a flat background inflation unless that inflation is the measured uncertainty.

| Systematic group | Hadronic lineshape plan | Thrust unfolding / thrust alpha_s plan |
|---|---|---|
| Luminosity | Use published ALEPH/LEP luminosity values, uncertainties, and correlations. If the reviewed package is incomplete, do not quote absolute lineshape measurements. | Not a normalization input to normalized thrust shapes unless an absolute distribution is used; otherwise not applicable because thrust alpha_s uses normalized event-shape distributions. |
| Beam energy | Use published beam-energy assignments and uncertainty/correlation model; propagate to $M_Z$, $\Gamma_Z$, and cross-section points. | Use the event energy definition and uncertainty if thrust theory/corrections depend on $\sqrt{s}$; otherwise document not applicable for a fixed Z-pole thrust extraction. |
| Hadronic selection efficiency and acceptance | Derive from MC, validate against data/published controls where possible, and vary only within bin-by-bin measured/cited uncertainties. | Propagate selection efficiency into detector-level thrust spectrum and response efficiency; evaluate using MC split samples and any data control constraints. |
| Off-peak acceptance with single-energy MC | Required before scan-dependent measurements. Use off-peak detector MC if recovered, or a measured/cited acceptance-versus-energy correction/systematic. | Not applicable to a peak-only thrust result if the fit is restricted to peak data; if scan data are used, propagate energy-dependent response uncertainty. |
| Background normalization and shape | Estimate hadronic backgrounds with source-specific uncertainties from MC/control regions or published ALEPH references. | Subtract or correct residual backgrounds in thrust bins with measured/cited normalization and shape uncertainties. |
| ISR/FSR and radiative corrections | Use cited LEP/ZFITTER-style or equivalent correction framework and propagate the published theory uncertainty. | Define ISR/FSR treatment in the particle-level thrust observable and perturbative theory comparison; vary only using cited prescriptions. |
| Detector response and unfolding method | Not applicable except through hadronic efficiency/acceptance corrections. | Propagate response matrix statistics, closure bias, stress-test residuals, binning/method choice, and covariance construction. |
| Hadronization / nonperturbative model | Compare available generators or published corrections where they affect hadronic efficiency and acceptance. | Core systematic for thrust alpha_s. Use generator comparisons or published nonperturbative correction uncertainties with correlations, not arbitrary envelopes. |
| Perturbative theory | Radiative correction uncertainty for lineshape model. | Renormalization scale, matching/resummation, fit range, quark-mass, and missing-higher-order uncertainties from cited event-shape theory references. |
| MC statistics | Propagate finite MC counts in efficiency/background estimates using toys or likelihood nuisance terms where binned models are used. | Propagate response, efficiency, closure, and covariance statistical uncertainties from MC split samples or bootstrap/toy methods. |
| Lepton identification and four-channel migration | Blocked input for independent local $R_\ell$ branch; no guessed uncertainty is allowed. | Not applicable to thrust because the active thrust branch uses hadronic selected events, not lepton-channel classification. |
| Published-input-derived $R_\ell$ and $N_\nu$ | Propagate published central values, uncertainties, and correlations only from cited sources; list input provenance and [D21] independence class for every comparison. | Not applicable to thrust alpha_s except as external comparison context. |
| Preselection/archival processing | Nominal correction must come from detector MC, cited ALEPH detector corrections, or independently calibrated controls. Comparing observed hadronic counts to published luminosity × published cross section is only a diagnostic for the implied `aftercut` efficiency, or an explicitly external-input-calibrated reproduction; it must not set the central correction for a quoted measurement because that would assume the target cross section. | Treat the archived hadronic preselection as part of the detector-level selection and propagate through response/efficiency. |

## Binding Decisions, Constraints, and Limitations

### Decisions

- [D1] Never derive luminosity from the same event counts and a theoretical cross section for any quoted measurement.
- [D2] Extract independently measured $N_\nu$ through the invisible-width method when valid $R_\ell$ and $\sigma^0_\mathrm{had}$ inputs exist; with current local files, allow only published-input-derived $N_\nu$ labelled by provenance.
- [D3] Extract $R_\ell$-based $\alpha_s(M_Z)$ through N4LO QCD corrections to $R_\ell$ only if a valid $R_\ell$ input exists; extract thrust-based $\alpha_s(M_Z)$ through a separate event-shape theory and unfolding/correction path.
- [D4] Use ALEPH 1999 and LEP EWWG 2006 as binding validation targets and method-parity references.
- [D5] Phase 3 must not proceed as if four physics channels are selectable from the local `aftercut` files alone; it must implement the active hadronic/thrust path and keep the four-channel path blocked unless missing inputs are recovered.
- [D6] Treat MVA-based four-channel classification as infeasible from the provided local files unless external labels or leptonic samples are recovered and validated.
- [D7] Treat local $R_\ell$ as the nominal counting-ratio extraction only if the missing channel inputs are recovered; published $R_\ell$ may enter only as an external-input-derived reference quantity.
- [D8] Attempt hadronic lineshape fitting only after multiple scan points, independent published luminosities and beam energies, hadronic background inputs, hadronic efficiency/acceptance corrections, and covariance assumptions are recovered and reviewed.
- [D9] Do not use direct missing-energy counting as the nominal $N_\nu$ path.
- [D10] Formally revised: the local $R_\ell$-based alpha_s path remains blocked, but thrust-based $\alpha_s(M_Z)$ using hadronic data and MC is explicitly in scope as a distinct event-shape measurement.
- [D11] Size systematic variations from measured/cited uncertainties, not arbitrary inflations.
- [D12] Include the electron channel in the nominal $R_\ell$ average only if the Bhabha t-channel and s/t-interference correction and covariance are implemented; otherwise use it as a cross-check.
- [D13] Use the archived ALEPH MC as the detector-level correction source for hadronic efficiency and thrust response; use independent PYTHIA/HERWIG-style samples or published corrections for model/hadronization comparisons unless a detector-simulated alternative is found.
- [D14] Require a reviewed machine-readable luminosity/beam-energy/covariance package before quoting absolute cross sections or lineshape parameters as measurements.
- [D15] Formally revised: preserve the blocked independent four-channel objective if inputs are recovered, but define the active success scope as hadronic lineshape, thrust unfolding, thrust alpha_s, and published-input-derived $N_\nu$/$R_\ell$ quantities.
- [D16] Every planned input must carry provenance: measured from archived data, measured from MC, published external input, or theory input.
- [D17] Activate unfolding conventions for thrust and require particle-level definition, response, closure/stress tests, covariance, and reference-method parity before thrust alpha_s is quoted.
- [D18] Published-input-derived $R_\ell$ and $N_\nu$ are permitted only as labelled derived/reference quantities; they must not be described as independent local archived-data measurements.
- [D19] Use the binding particle-level thrust definition in the Observable Definitions section for the active thrust branch; changes require a formal strategy revision.
- [D20] Use OPAL-style bin-by-bin correction as the primary thrust correction if validation passes, with iterative/matrix unfolding or moment-level correction as the mandatory alternative cross-check.
- [D21] Classify every published-input-derived or mixed-provenance $R_\ell$/$N_\nu$ comparison as independent, partially correlated, or tautological/formula reproduction before interpreting it.

### Constraints

- [A1] Phase 2 established that e+e-, mu+mu-, and tau+tau- channels are not recoverable from the provided local `aftercut` ntuples alone: strict two-prong data events are absent, electron/muon seeds are absent, and no validated channel labels or lepton-ID mapping were recovered.
- [A2] MC is 1994-only at 91.199997 GeV and is not a full scan MC sample, while data include off-peak scan points.
- [A3] Published luminosity and beam-energy inputs by energy/period are required before absolute cross-section and lineshape measurements can be quoted; Phase 4a transcribed ALEPH PDF inputs, but local period mapping and covariance activation still require review.
- [A4] RAG tools requested by the phase instructions are unavailable; web retrieval was used as the fallback.
- [A5] Existing Phase 2/3 thrust data/MC comparisons show non-negligible modelling differences; thrust can proceed only with explicit detector-response correction, closure/stress tests, and measured/cited systematics.

### Limitations to Carry Forward

- [L1] Local independent $R_\ell$, local $\Gamma_{\ell\ell}$, local $N_\nu$, and local $R_\ell$-based $\alpha_s(M_Z)$ cannot be independently measured from the provided local event counts alone unless additional data, published per-channel counts, or validated external labels are obtained.
- [L2] Single-energy MC may limit energy-dependent efficiency corrections across the scan unless the recovery path can demonstrate negligible acceptance dependence or derive a validated reweighting/systematic.
- [L3] The local branch metadata show generic particle IDs and event-shape variables, but not a confirmed, validated lepton-ID schema. Phase 2 did not establish the meaning and quality of `pid`; an authoritative mapping is a required external input.
- [L4] Web retrieval is less auditable than the requested LEP RAG corpus. The orchestrator should rerun retrieval with RAG tools if they become available.
- [L5] Independent detector-level generator comparison may be infeasible if no alternative detector-simulated sample exists; particle-level comparisons are required before accepting this limitation.
- [L6] Thrust alpha_s is a distinct event-shape result with different theory and hadronization systematics from the $R_\ell$ result; it cannot validate or replace the blocked local $R_\ell$ extraction.

### Downscope Evidence Requirements

Downscope is allowed only after concrete attempted improvements fail for documented reasons:

| Potential downscope | Required attempts before accepting limitation | Failure criteria to document |
|---|---|---|
| Missing lepton-channel MC or labels | Phase 2 already searched the local files and found no usable `process` labels, no strict two-prong data population, and no validated `pid` mapping. Phase 3 may continue only as an external recovery step: locate inclusive/leptonic ntuples, published channel counts by energy/period, validated channel labels, or an authoritative lepton-ID schema. | No additional inclusive/leptonic inputs or published channel counts are recovered; no usable truth/channel labels or high-purity control sample passes split-sample closure; particle-level generation is unavailable or not mappable to detector-level corrections. |
| Off-peak efficiency with single-energy MC | Quantify data energy coverage; test whether reconstructed selection variables change with `Energy`; compute published-luminosity preselection efficiency versus energy; attempt reweighting or acceptance parameterization. | Energy dependence remains uncorrected, published luminosity is unavailable, or reweighting fails closure/stability requirements. |
| Independent generator/model comparison | Attempt PYTHIA 8 particle-level generation and HERWIG 7 if available; compare robust particle-level analogues to archived MC truth or reconstructed variables after fiducial matching. | Maintained packages unavailable, generation fails with logged commands/errors, or no comparable particle-level definition can be constructed. |
| Data-driven lepton-ID/control samples | Build high-purity e, mu, and tau control regions only if additional inclusive/leptonic inputs or a validated `pid` mapping are recovered; attempt tag-and-probe or sideband scale factors; validate with split-sample closure and period stability. | Control sample purity or closure is insufficient for calibration, or the required PID/timing/vertex variables are absent from the archive. |

## Phase 2 and Phase 3 Handoff

Phase 2 has answered the original lepton-channel decision gates for the local `aftercut` files. The corrected Phase 3 task is not four-channel selection unless external recovery succeeds first; it is the active hadronic lineshape and thrust-processing preparation, with blocked-branch evidence preserved.

| Gate | Current status | Phase 3 action |
|---|---|---|
| Lepton-channel recoverability | **Failed for local files.** No data events have `nChargedHadrons <= 2`; strict electron and muon seeds are absent; low-multiplicity seeds are effectively absent; topology-only tau-like seeds have no objective purity estimate. | Do not quote local $R_\ell$, local $\Gamma_{\ell\ell}$, local $N_\nu$, or local $R_\ell$-based $\alpha_s(M_Z)$ from local event counts alone. Continue recovery only as a blocked-branch task. |
| Generator labels or control-sample purity | **Failed for local files.** `process` is constant at `-1`; no q qbar/e/mu/tau channel labels or validated control-label scheme were recovered. | Reject four-channel MVA training and four-channel migration correction unless validated labels or control samples are obtained. |
| `pid` and lepton-ID schema | **Failed for local files.** The compact `pid` values are not mapped to an analysis-grade ALEPH lepton-ID schema. | Treat PID-based e/mu statements as diagnostic only until an authoritative mapping is recovered and validated. |
| Hadronic scan yields | **Viable in principle.** Local hadronic selected counts and energy metadata exist, but exact period mapping and correction inputs require review. | Build hadronic selected yields by available energy/period mapping and label them measured from archived data. |
| Luminosity/energy matching | **Partially recovered but not yet active.** Phase 4a transcribed published ALEPH PDF inputs, but exact local period mapping and covariance activation remain incomplete. | Integrate the published inputs non-circularly only after review; do not derive luminosity from local event counts. |
| Off-peak detector modelling | **Blocked for unqualified scan measurements.** Local detector-level MC is single-energy 1994 MC while data include off-peak scan points. | Obtain off-peak detector MC or derive a measured/cited acceptance-versus-energy correction/systematic before quoting scan-dependent measurements. |
| Thrust response and unfolding | **In scope, not yet implemented.** Reconstructed thrust exists in data/MC and MC truth trees exist, but Phase 2/3 data/MC differences require explicit correction and validation. | Define particle-level thrust, build response/efficiency, run closure/stress tests, and activate unfolding convention checks. |
| Published-input-derived $R_\ell$/$N_\nu$ | **In scope as derived/reference quantities.** These are not independent local measurements and are conditionally local only if lepton-channel counts or citable independent per-channel inputs are recovered. | Use only cited published external inputs and theory inputs, list all inputs, propagate uncertainty/correlation, and label each comparison as independent, partially correlated/mixed-provenance, or tautological/formula reproduction under [D21]. |

Concrete inputs required to resume the independent four-channel measurement are: inclusive/leptonic event samples or published per-channel counts by energy and period; validated q qbar/e/mu/tau labels or an authoritative ALEPH lepton-ID/`pid` mapping; lepton-channel efficiencies/backgrounds/covariances; and detector-correction inputs for those channels. If Phase 3 recovers these inputs, the four-channel selection comparison and the local $R_\ell \to N_\nu \to \alpha_s(M_Z)$ extraction plan above become active again and should receive the required strategy re-review before proceeding.

## Flagship Figures Planned for Later Phases

The active flagship figures now cover the corrected hadronic/thrust scope while keeping the blocked four-channel figures conditional.

1. Data energy-scan inventory: hadronic selected event counts versus `Energy` by year/period with published scan-point grouping overlaid once the independent table is reviewed; otherwise label as local event inventory only.
2. Corrected hadronic cross sections versus $\sqrt{s}$ with the ISR-convoluted Breit-Wigner lineshape fit and ALEPH/LEP reference overlays, only after non-circular luminosity, efficiency, background, and covariance inputs are active.
3. Hadronic-Z preselection and data/MC comparisons for charged multiplicity, visible momentum/energy proxy, missing momentum, thrust, sphericity, and aplanarity, interpreted as correction/validation inputs rather than final results.
4. Thrust detector-level, particle-level, and unfolded distributions with data/MC or theory overlays and full covariance diagnostics.
5. Thrust response matrix and response/covariance validation figures, including closure and stress-test summaries.
6. Systematic impact breakdowns separated into hadronic lineshape and thrust alpha_s groups, with every variation tied to measured/cited uncertainty.
7. Conditional on recovered labels: cut-based versus MVA four-channel classification performance, efficiency, purity, migration matrix, and ROC or one-vs-rest curves.
8. Conditional on recovered local $R_\ell$: final comparison panel for local $R_\ell$, local $N_\nu$, and local $R_\ell$-based $\alpha_s(M_Z)$ against ALEPH, LEP EWWG, and PDG/reference values with pulls.

## Methodology Diagrams Planned for the Analysis Note

- Provenance diagram: archived data, MC, published external inputs, and theory inputs feeding the active hadronic lineshape, thrust, and published-input-derived branches.
- Hadronic lineshape fit input diagram: hadronic selected yields, luminosity, beam energy, efficiency/background corrections, covariance, corrected cross sections, and fit outputs.
- Thrust unfolding chain diagram: reconstructed thrust, MC response/efficiency, closure/stress tests, unfolded particle-level thrust, theory comparison, and thrust-based $\alpha_s(M_Z)$.
- Blocked independent four-channel flow diagram: raw inclusive archived events to hadronic/e/mu/tau categories, with efficiency/migration corrections, shown only as conditional on missing inputs being recovered.
- Conditional width-extraction chain: $\sigma^0_\mathrm{had}$ and $R_\ell$ to $\Gamma_\mathrm{inv}$, $N_\nu$, and $R_\ell$-based $\alpha_s(M_Z)$, with published-input-derived and independent-local variants visibly separated.

## Code and Pixi References

No persistent Phase 1 analysis code was written. Inventory used one-off pixi commands with `uproot`, recorded in `experiment_log.md`. `pixi.toml` was modified during Phase 1 to add the current no-op reproducibility placeholder `all = "true"` because no persistent analysis scripts exist yet. Later executors must replace this placeholder with the full chain as scripts are added.

## Open Issues

- [A1] Lepton-channel recoverability has failed for the provided local `aftercut` files. Phase 3 must not proceed as though e+e-, mu+mu-, and tau+tau- categories can be selected from those files alone.
- [A3] Independent luminosity and beam-energy/covariance activation remains a highest-priority input for hadronic lineshape. Do not let later phases back-calculate luminosity from event counts.
- [A2] Single-energy MC must be handled explicitly before fitting the off-peak scan.
- [A5] Thrust data/MC discrepancies must be addressed by response correction, closure/stress tests, and measured/cited systematics before thrust alpha_s is quoted.
- Required recovery inputs for the blocked independent four-channel branch are inclusive/leptonic ntuples or published per-channel counts, validated channel labels or lepton-ID mapping, and lepton-channel efficiencies/backgrounds/covariances.
- [L4] RAG retrieval should be repeated by the orchestrator or a reviewer if the LEP corpus tools become available.
