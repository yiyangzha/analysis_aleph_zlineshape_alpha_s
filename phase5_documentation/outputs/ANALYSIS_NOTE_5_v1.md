---
title: "ALEPH Z Lineshape Reference-Input Hadronic Archived-Data Analysis"
author: "Phase 5 note writer"
date: "2026-05-25"
bibliography: references.bib
link-citations: true
---

## Abstract {-}

This final analysis note documents a reference-input hadronic archived-data
analysis of the ALEPH Z lineshape scan. The active result is deliberately
narrow: local archived ALEPH data provide selected hadronic yields at three
scan aggregates, while published ALEPH inputs provide the luminosities,
reference cross sections, correction/background scale information, and fixed
lineshape reference parameters. The analysis is therefore not a strict
independent reproduction of the ALEPH official Z-resonance measurement. It does
not quote local lepton-channel measurements, local $R_l$, or local
$\Gamma_l$. It does quote Codex local/reference-input values for the hadronic
lineshape parameters, $N_\nu$, and $\alpha_s(M_Z)$ using the method specified
in `ref.pdf`; the plotted results transcribed from `ref.pdf` are labelled
Claude. The published luminosity, background, ISR-acceptance, and $R_l$ inputs
are stated explicitly; these values are not official ALEPH reproduction
results. The reopened Codex thrust-template result is quoted separately from
the older blocked D19 audit branch.

The full archived sample contains 3,050,610 entries and 2,889,543 selected
hadronic events. The three active scan aggregates contain 123,613 selected
events at the low scan, 2,575,629 at the peak aggregate, and 190,301 at the
high scan. The approved fixed-seed 10 percent validation sample scales to the
full selected-yield vector with split pulls of 0.775, 0.164, and 0.121. The
published-reference ISR-convolved Breit-Wigner closure gives
$\chi^2/\mathrm{ndf}=4.04865/2$ with $p=0.132083$ using diagonal published
reference cross-section uncertainties. This closure validates the model
plumbing against the published reference vector; it is not an independent
archived-data cross-section validation.

The final comparison update also applies the `ref.pdf` method to local
selected yields and local MC efficiency; these results are labelled Codex in
the comparison figures. That method gives
$M_Z=91.17942$ ± 0.00290 GeV, $\Gamma_Z=2.47105$ ± 0.00430 GeV, and
$\sigma^0_{had}=41.4817$ ± 0.0297 nb from the three corrected scan points.
Using the same derived-width method gives $N_\nu=2.994$ ± 0.008, and the
N4LO $R_l$ inversion gives $\alpha_s(M_Z)=0.1259$ ± 0.0061. The
ref.pdf effective factorised formula gives $\alpha_s(M_Z)=0.1213$ ± 0.0064
as a method cross-check.
The local hadronic thrust-template result gives
$\alpha_s(M_Z)=0.1256$ ± 0.0030 from the peak-partition unfolded mean
$\tau=1-T$.

# Change Log {-}

**Phase 5 v1 (final documentation draft, 2026-05-25)**

- Consolidates the corrected reference-input hadronic archived-data analysis
  as the only active result path.
- Updates active selected-yield and closure tables to the full-data
  three-energy-point reference-input check.
- Preserves the strict independent ALEPH reproduction blockers as limitations
  and provenance notes rather than blockers for the reference-input path.
- Retires the v6 row-level candidate fit from the result path because its
  row-level period/luminosity mapping is not validated and gives large
  published-reference pulls.
- Keeps the old D19 thrust correction route as a blocked audit branch, while
  adding the separate reopened Codex hadronic thrust-template result.
- Adds figure-composition annotations, the final validation summary table, the
  provenance ledger, selected-yield tables, and audit appendices.
- Adds Claude/Codex comparison figures in the style of `ref.pdf` and
  method-matched Codex derived results: corrected local cross sections, a
  three-parameter ISR-convoluted Breit-Wigner fit, $N_\nu$, and $R_l$-based
  $\alpha_s(M_Z)$ are recomputed from the local inputs rather than copied from
  `ref.pdf`.

**Earlier analysis-note history**

- The expected-results note built the fuller technical structure and recorded
  the strict-local blockers, MC-only thrust audit material, and hadronic
  readiness contracts.
- The 10 percent reference-input note replaced the global-blocker framing with
  the corrected reference-input hadronic contract.
- The full-data reference-input note added the observed selected-yield check
  and preserved the nominal fit as a published-reference closure.

# Introduction

The Z resonance scan is a stringent test of electroweak lineshape modelling
because the hadronic cross section changes rapidly across a narrow
center-of-mass energy interval. ALEPH and the LEP Electroweak Working Group
used precision luminosity, beam-energy, channel efficiency, background, and
covariance inputs to extract official pseudo-observables from the scan
[@ALEPHZedometry1999] [@LEPEWWG2006]. OPAL and L3 provide closely related
Z-pole cross-section analyses that are useful references for lineshape
practice and cross-experiment context [@OPALZedometry2000] [@L3ZPole2000].

The archived local inputs available here are not sufficient for a strict
independent official reproduction. The exact row-level luminosity denominator
mapping, a local off-peak detector-simulation acceptance correction, the full
fit covariance, and local e+e-, mu+mu-, and tau+tau- channels remain missing.
Under the corrected contract, those are strict-independent limitations, not
hard blockers for a reference-input hadronic validation. The active question is
whether the archived selected hadronic yields, published luminosities, and
published reference cross sections can be assembled into a transparent
three-point hadronic validation that preserves provenance.

The observable used for the active check is the selected-yield hadronic rate at
three scan aggregates and the corresponding published-reference hadronic
cross-section vector. The selected-yield part is local:

$$
N_{g}^{\mathrm{sel}} = \sum_{i\in g} N_i\,I_i^{\mathrm{had}},
$$ {#eq:selected-yield}

where $g$ is one of the low-scan, peak, or high-scan aggregates and
$I_i^{\mathrm{had}}$ is the archived hadronic selection indicator. The
published-reference closure uses the published hadronic cross section
$\sigma_g^{\mathrm{ref}}$ associated with the same aggregate. This separation
is the central design choice of the note: the local data validate selected
event accounting, while the nominal lineshape fit validates the ISR-template
implementation against published cross-section inputs.

The analysis quotes a Codex $R_l$-based alpha-s through the same factorised
inversion used in `ref.pdf`, with $R_l$ taken as a published reference input
rather than as a locally measured lepton-channel quantity. The QCD corrections
to Z hadronic widths and alpha-s extractions are well-developed in the
literature [@BaikovChetyrkinKuehn2010]
[@BaikovChetyrkinKuehnRittinger2012] and are summarized in current QCD reviews
[@PDGQCD2025]. A separate Codex thrust-template alpha-s is also quoted from
the locally unfolded hadronic thrust mean. It is not an NNLO+NLLA event-shape
fit and does not revive the older blocked D19 correction path.
Foundational event-shape and LEP event-shape references are cited to document
why that branch requires a separate validated correction and theory treatment
[@Farhi1977Thrust] [@ALEPHQCD2004] [@OPALEventShapes2005]
[@OPALEventShapesNNLO2011] [@RivetMCLeadJetUEInfo].

# Data Samples

The archived data sample consists of merged ALEPH scan-period files spanning
local center-of-mass energies from 89.378 GeV to 93.043 GeV. The active note
uses only selected hadronic event counts and aggregate scan labels; it does
not use local lepton selections or local luminosity measurements. The data
summary in @tbl:data-summary is therefore an accounting table, not a
publication-grade luminosity table.

| Data sample | Entries | Selected hadronic | Unselected | Local energy range GeV | Role |
|---|---:|---:|---:|---|---|
| 1992 merged | 551,474 | 522,526 | 28,948 | 91.270-91.276 | peak aggregate input |
| 1993 merged | 538,601 | 510,056 | 28,545 | 89.378-93.044 | scan aggregate input |
| 1994 P1 | 433,947 | 411,001 | 22,946 | 91.144-91.233 | peak aggregate input |
| 1994 P2 | 447,844 | 424,139 | 23,705 | 91.170-91.217 | peak aggregate input |
| 1994 P3 | 483,649 | 458,027 | 25,622 | 91.144-91.428 | peak-side accounting input |
| 1995 merged | 595,095 | 563,794 | 31,301 | 89.418-92.985 | scan aggregate input |
| Total | 3,050,610 | 2,889,543 | 161,067 | 89.378-93.044 | selected-yield accounting |

: Archived data accounting used by the reference-input hadronic analysis. The
selected counts are local archived-data quantities, while luminosities are
published external inputs. {#tbl:data-summary}

The MC sample used in the active path is a support sample rather than a final
normalization source. It contains near-peak hadronic MC aftercut entries and
is used to test candidate generated-before selection support and selection
shape behaviour. Because off-peak detector MC with validated matching is not
available locally, the MC support cannot be promoted to a complete scan-wide
efficiency and acceptance correction.

| MC sample | Files | Entries | Selected finite pairs | Energy GeV | Active role |
|---|---:|---:|---:|---:|---|
| 1994 near-peak hadronic MC aftercut | 40 | 771,597 | 731,006 | 91.200 | hadronic selection and generated-before support check |

: MC sample summary. The sample is useful for local selection support, but it
does not replace published correction, background, acceptance, and covariance
inputs. {#tbl:mc-summary}

The published luminosities used in the active check are grouped by the same
three scan aggregates as the selected yields. The low-scan aggregate uses
16,191.0 nb^-1, the peak aggregate uses 107,898.7 nb^-1, and the high-scan
aggregate uses 18,062.8 nb^-1. These numbers enter as published external
inputs from the ALEPH reference analysis [@ALEPHZedometry1999; @LEPEWWG2006].

<!-- COMPOSE: 2x3 grid -->
![Charged multiplicity sample characterization. The distribution shows the
dominance of high-multiplicity hadronic events in the archived sample. This is
one of the core diagnostics supporting a hadronic selected-yield analysis and
not a lepton-channel extraction.](figures/phase2_charged_multiplicity.pdf){#fig:sample-charged-multiplicity}

![Energy coverage sample characterization. The scan population covers the
low, peak, and high energy regions needed for the three-point
reference-input check. The figure is used only to document local event
coverage; the luminosity normalization is still published external input.](figures/phase2_energy_coverage.pdf){#fig:sample-energy-coverage}

![Missing momentum sample characterization. The missing-momentum shape is a
data-quality diagnostic for the archived hadronic sample. It does not supply a
local invisible-width or lepton-channel measurement.](figures/phase2_missing_momentum.pdf){#fig:sample-missing-momentum}

![Thrust sample characterization. The thrust distribution documents event
topology in the archived hadronic sample. The final Codex thrust-template
result uses a separately reopened peak-partition unfolding; this early figure
is sample context rather than the final corrected distribution.](figures/phase2_thrust.pdf){#fig:sample-thrust}

![Visible momentum sample characterization. The visible-momentum distribution
checks that the selected archive is dominated by well-reconstructed hadronic
events. It supports the selected-yield bookkeeping and does not define an
absolute cross-section correction.](figures/phase2_visible_momentum.pdf){#fig:sample-visible-momentum}

# Event Selection

The event selection uses the archived hadronic `passesAll` selection as the
active selected-yield definition. Explicit loose and tight diagnostic
selections were studied earlier, but the stored archive selection is retained
for the final selected-yield accounting because it is the stable archived
hadronic flag available across the scan. The selection is a hadronic
counting selection only; the local archive does not provide validated e+e-,
mu+mu-, or tau+tau- channel counts.

The selected-yield cutflow is represented as a sequence of archived flags:
aftercut, charged-energy, track-multiplicity, sphericity-axis,
missing-momentum, ISR, WW, and final stored `passesAll` plus finite
diagnostics. In the full data, the final selected count is 2,889,543 out of
3,050,610 entries, giving a retention of 0.947202. In near-peak MC, the
corresponding selected count is 731,006 out of 771,597 entries, giving a
retention of 0.947394.

The deterministic 10 percent validation split used seed 2,026,052,304. Its
selected-yield consistency with the full data is quantified by

$$
z_g =
\frac{N_{g,\mathrm{partial}}^{\mathrm{sel}} -
f\,N_{g,\mathrm{full}}^{\mathrm{sel}}}
{\sqrt{f(1-f)N_{g,\mathrm{full}}^{\mathrm{sel}}}},
$$ {#eq:split-pull}

where $f=0.1$ is the predeclared split fraction. The observed pulls are all
below one standard deviation in magnitude for the three active aggregates.

| Scan group | Full selected | 10 percent selected | Expected 10 percent | Split pull | Full/scaled partial |
|---|---:|---:|---:|---:|---:|
| low scan | 123,613 | 12,443 | 12,361.3 | 0.775 | 0.9934 |
| peak | 2,575,629 | 257,642 | 257,562.9 | 0.164 | 0.9997 |
| high scan | 190,301 | 19,046 | 19,030.1 | 0.121 | 0.9992 |

: Full-data selected-yield check against the fixed-seed 10 percent validation
sample. The peak aggregate includes the near-peak side accounting row used in
the approved reference-input contract. {#tbl:selected-yield-split}

<!-- COMPOSE: 2x3 grid -->
![Archived cutflow. The cutflow shows that the stored hadronic selection is a
high-retention archived selection rather than a newly optimized classifier.
The stable retention is appropriate for selected-yield accounting but not
sufficient for a strict official-style efficiency model.](figures/phase3_archive_cutflow.pdf){#fig:selection-cutflow}

![N-minus-one charged multiplicity. The charged-multiplicity diagnostic shows
the separation expected for a hadronic event selection. It supports the
hadronic selected-yield path and does not recover missing lepton-channel
labels.](figures/phase3_nminus1_charged_multiplicity.pdf){#fig:selection-nminus1-nch}

![N-minus-one visible momentum. The visible-momentum diagnostic verifies the
stability of the hadronic selection around the stored archive criteria. It is
used as a selection-quality plot rather than a correction factor.](figures/phase3_nminus1_visible_momentum.pdf){#fig:selection-nminus1-pvis}

![Selected charged multiplicity. The selected distribution confirms that the
final sample is dominated by high-multiplicity hadronic events. The residual
shape differences are not interpreted as a local correction because the
published-reference contract supplies normalization inputs.](figures/phase3_selected_charged_multiplicity.pdf){#fig:selection-selected-nch}

![Selected thrust distribution. The selected thrust shape provides topology
context for the hadronic sample. The final Codex thrust-template alpha-s is
quoted only after the Phase 4c reopened unfolding and is not inferred from
this selection-level diagnostic.](figures/phase3_selected_thrust.pdf){#fig:selection-selected-thrust}

![Selection approach comparison. The stored archive selection is compared with
loose and tight diagnostic alternatives. The stored selection is retained for
the final selected-yield accounting because it is stable and already available
across the local archive.](figures/phase3_selection_approach_comparison.pdf){#fig:selection-approach-comparison}

# Reference Inputs and Provenance

Every numerical input is assigned one of the four provenance classes listed in
@tbl:provenance-ledger. This classification is not a formatting detail; it
determines which claims are allowed. A quantity measured from archived data may
support selected-yield accounting, while a quantity imported from the ALEPH
reference analysis may support reference-input closure but not an independent
reproduction claim.

| Quantity | Provenance class | Active role |
|---|---|---|
| Full selected hadronic yields | measured_from_archived_data | Three scan-group selected-yield vector |
| Fixed-seed 10 percent selected yields | measured_from_archived_data | Split validation cross-check |
| Local generated-before MC candidate | measured_from_MC | Local correction-support diagnostic only |
| Published luminosities | published_external_input | Normalization for scan aggregates |
| Published hadronic reference cross sections | published_external_input | Nominal closure fit vector |
| Effective reference scale factors | published_external_input | Provenance ledger, not reusable corrections |
| Fixed $M_Z$ and $\Gamma_Z$ | published_external_input | Fixed lineshape shape parameters |
| Leading-log ISR radiator constants | theory_input | Model-plumbing closure |

: Provenance ledger for the active reference-input hadronic analysis. The
strict-independent blockers remain limitations because several rows are
published inputs rather than local measurements. {#tbl:provenance-ledger}

The v6 row-level candidate fit is explicitly excluded from the active result
path. Its row-level period and luminosity mapping was not validated, and its
published-reference pulls were too large to treat as a successful local
denominator mapping. The active grouping is instead the three-point
reference-input contract: low scan, peak aggregate, and high scan.

| Scan group | Published lumi nb^-1 | Luminosity-weighted energy GeV | Reference cross section nb | Reference uncertainty nb |
|---|---:|---:|---:|---:|
| low scan | 16,191.0 | 89.436 | 9.93464 | 0.02880 |
| peak | 107,898.7 | 91.234 | 30.51374 | 0.02380 |
| high scan | 18,062.8 | 92.991 | 14.16950 | 0.03404 |

: Three-energy-point published-reference input vector. The cross sections are
the nominal fitted vector for the closure, and the luminosities are not
derived from local selected counts. {#tbl:reference-input-vector}

<!-- COMPOSE: side-by-side -->
![Hadronic applicability cross sections. The figure summarizes the
published-input cross-section context used to decide which hadronic path could
be documented. It is a provenance and applicability figure, not a claim of a
strict independent reproduction.](figures/phase4a_hadronic_applicability_cross_sections.pdf){#fig:provenance-applicability}

![Hadronic lineshape readiness. The readiness matrix separates available
published-reference inputs from strict-local blockers. This figure motivates
why the final note documents a reference-input validation and not an official
ALEPH reproduction.](figures/phase4a_hadronic_lineshape_readiness.pdf){#fig:provenance-readiness}

![Hadronic period mapping archive fraction. The figure shows the archived-data
coverage relevant to period and scan-group accounting. It also illustrates why
the exact row-level denominator mapping is treated as a strict-independent
limitation rather than silently forced into the active result.](figures/phase4a_hadronic_period_mapping_archive_fraction.pdf){#fig:provenance-period-mapping}

# Corrections and Lineshape Model

The active analysis has two correction-like objects with different roles. The
first is a local generated-before MC candidate that estimates how a
generated-before denominator would map to selected reconstructed events. The
second is a published-reference effective scale factor that maps the local
candidate to the published reference cross-section vector for closure
bookkeeping. Only the second enters the nominal closure, and it is explicitly
not a reusable detector correction.

The local candidate cross section for scan group $g$ is written as

$$
\sigma_{g}^{\mathrm{cand}} =
\frac{N_{g}^{\mathrm{sel}}}
{L_g^{\mathrm{pub}}\,\epsilon_g^{\mathrm{cand}}},
$$ {#eq:local-candidate}

where $L_g^{\mathrm{pub}}$ is the published luminosity and
$\epsilon_g^{\mathrm{cand}}$ is the MC candidate efficiency. The effective
reference factor is

$$
C_g^{\mathrm{ref}} =
\frac{\sigma_g^{\mathrm{ref}}}{\sigma_g^{\mathrm{cand}}},
$$ {#eq:reference-factor}

and is recorded only as a provenance bridge. Since $C_g^{\mathrm{ref}}$ is
defined using the same published reference vector fitted in the nominal
closure, it cannot be interpreted as independent evidence that the local MC
candidate is correct.

The lineshape template uses a leading-log ISR convolution of an
s-dependent-width Breit-Wigner shape. The model is

$$
\sigma_{\mathrm{obs}}(s;\,A) =
\int_{z_{\min}}^{1} dz\,F(z,s)\,
A\,B(zs; M_Z,\Gamma_Z),
$$ {#eq:isr-convolution}

with $z_{\min}=0.1$. The reference mass and width are fixed published external
inputs, so only the template amplitude $A$ floats in the three-point closure.
The Breit-Wigner shape is represented as

$$
B(s;M_Z,\Gamma_Z) =
\frac{s\,\Gamma_Z^2}
{(s-M_Z^2)^2 + s^2\Gamma_Z^2/M_Z^2},
$$ {#eq:bw}

with the overall normalization absorbed into $A$. The leading-log radiator
uses CODATA 2018 values for alpha(0) and the electron mass
[@CODATA2018Constants].

| Scan group | Effective reference factor | Ref-only uncertainty | Local-minus-reference pull |
|---|---:|---:|---:|
| low scan | 0.976847 | 0.002832 | 7.398 |
| peak | 0.959607 | 0.000749 | 47.299 |
| high scan | 1.009633 | 0.002426 | −3.639 |

: Effective reference scale factors for the full-data check. These factors
are published-reference provenance objects, not local detector corrections.
The large peak pull is the clearest numerical reason the local generated-before
candidate is not promoted to an independent cross-section extraction.
{#tbl:effective-reference-factors}

# Systematic Uncertainties and Covariance

No final local physics uncertainty budget is quoted because the active result
is not a final official-style measurement. The uncertainty discussion instead
documents the components that enter the reference-input closure and the
components that remain missing for strict independence. This distinction keeps
the note reproducible while preventing published external inputs from being
relabelled as locally measured systematics.

## Selected-Count Statistical Uncertainty

The selected-count statistical uncertainty comes from local archived selected
hadronic yields. For a scan group with selected count $N_g^{\mathrm{sel}}$,
the leading statistical contribution to a candidate cross section is

$$
V_{gg}^{N} =
\left(\frac{\sigma_g^{\mathrm{cand}}}
{N_g^{\mathrm{sel}}}\right)^2 N_g^{\mathrm{sel}}.
$$ {#eq:count-covariance}

This component is small in the peak aggregate because the full selected count
is 2,575,629. It is larger relative to the low and high scan points because
those groups contain 123,613 and 190,301 selected events. The selected-count
uncertainty supports the local candidate cross-check, but it is not the only
uncertainty needed for a final cross-section covariance.

## Published Luminosity Statistical Uncertainty

Published luminosity statistical uncertainties are propagated as
published external inputs. The low-scan combined luminosity statistical scale
is 1.168 per mil, the high-scan scale is 1.188 per mil, and the peak aggregate
has no single combined per-mil value in the full-data payload. The absence of
a complete activated luminosity systematic covariance is one reason strict
independent reproduction remains blocked.

For a luminosity uncertainty $\delta L_g$, the diagonal contribution is

$$
V_{gg}^{L} =
\left(\sigma_g \frac{\delta L_g}{L_g}\right)^2.
$$ {#eq:lumi-covariance}

This component is appropriate for the candidate covariance diagnostic. It is
not a replacement for the correlated luminosity systematic covariance used in
official electroweak combinations [@ALEPHZedometry1999; @LEPEWWG2006].

## Published Reference Cross-Section Uncertainty

The nominal closure uses the published reference cross-section uncertainties
as the fit covariance. These uncertainties are diagonal in the reduced
three-point closure payload: 0.02880 nb at the low scan, 0.02380 nb at the
peak, and 0.03404 nb at the high scan. Because the nominal vector is
published, these uncertainties validate only the model-plumbing closure.

The closure chi2 is computed as

$$
\chi^2 =
(\sigma^{\mathrm{ref}}-\sigma^{\mathrm{model}})^T
V_{\mathrm{ref}}^{-1}
(\sigma^{\mathrm{ref}}-\sigma^{\mathrm{model}}).
$$ {#eq:chi2}

The resulting $p=0.132083$ is a reasonable fit-quality value for the published
reference vector. It should not be read as a data/MC validation of local
archive corrections.

## Local MC Generated-Before Candidate Uncertainty

The generated-before candidate covariance includes selected-count statistical
terms, published luminosity statistical terms, and a candidate
correction/background covariance. The total candidate covariance matrix is
positive semidefinite with minimum eigenvalue 0.0006748 nb^2 and maximum
eigenvalue 0.0014270 nb^2. Its correlation matrix has off-diagonal
correlations of 0.128 between low and peak, 0.041 between low and high, and
0.151 between peak and high.

This covariance is used only for the local generated-before cross-check. The
cross-check gives $\chi^2/\mathrm{ndf}=481.607/2$ with
$p=2.63\times 10^{-105}$, so it quantitatively fails as a final local
cross-section extraction. That failure is a result of the diagnostic, not a
reason to revive the row-level v6 mapping.

## Missing Correlated Covariance Components

The missing components for strict independent reproduction are the published
luminosity correlated systematic covariance, beam-energy covariance semantics,
correction/background covariance for the local compact aftercut denominator,
off-peak acceptance covariance, and the final corrected-cross-section
covariance. These are not small bookkeeping details. They define whether an
official-style fit has the correct uncertainty model and whether apparent
agreement is independent or absorbed by external reference inputs.

| Component | Active path status | Strict-independent implication |
|---|---|---|
| Selected-count statistical covariance | active for candidate diagnostic | insufficient alone |
| Published luminosity statistical covariance | active where available | correlated systematic part still missing |
| Published reference uncertainties | active for closure | tautological for independent validation |
| Candidate correction/background covariance | diagnostic only | not a final correction covariance |
| Beam-energy covariance | not activated | blocks official-style lineshape fit |
| Off-peak acceptance covariance | not available locally | blocks strict independent reproduction |
| Final corrected-cross-section covariance | not constructed | blocks final physics parameters |

: Covariance and uncertainty-component ledger. The active closure is complete
for the reference-input claim but incomplete for a strict independent ALEPH
reproduction. {#tbl:covariance-ledger}

![Partial lineshape readiness. The readiness plot visualizes which pieces of
the hadronic line-shape chain are active, partial, or blocked. It functions as
the uncertainty and provenance breakdown for this reference-input note because
no final local systematic budget is authorized.](figures/phase4b_partial_lineshape_readiness.pdf){#fig:systematics-readiness}

# Statistical Method and Validation

The statistical method is intentionally minimal. The selected-yield check uses
fixed-split binomial pulls, and the published-reference closure uses a
one-parameter least-squares fit to three published reference cross sections.
The fit fixes $M_Z=91.1885$ GeV and $\Gamma_Z=2.4951$ GeV from the published
reference input and floats only the ISR-template amplitude.

For each scan group, the residual pull is

$$
r_g =
\frac{\sigma_g^{\mathrm{fit\ input}}-\sigma_g^{\mathrm{model}}}
{\sqrt{V_{gg}}}.
$$ {#eq:residual-pull}

The nominal published-reference residuals are 0.471 at the low scan, 0.491 at
the peak, and −1.894 at the high scan. These pulls give
$\chi^2/\mathrm{ndf}=4.04865/2$ and $p=0.132083$. The local generated-before
candidate residuals are much larger and fail decisively as an independent
candidate.

| Test | Analysis stage | Metric | p-value | Verdict | What it validates |
|---|---|---:|---:|---|---|
| Fixed-seed split scaling | partial to full | max pull 0.775 | not applicable | PASS | selected-yield accounting is stable |
| Published-reference closure | full | 4.04865/2 | 0.132083 | PASS | ISR-template model plumbing against published vector |
| Local generated-before candidate | full | 481.607/2 | 2.63e-105 | FAIL as final correction | local candidate cannot be promoted to final cross sections |
| Local generated-before candidate | 10 percent | 55.8236/2 | 7.55e-13 | FAIL as final correction | same limitation appears before full-data check |
| D19 thrust support | audit | chi2/ndf 23.2301 | 4.14e-40 | FAIL | event-shape branch remains blocked |
| Near-peak D19 support | audit | chi2/ndf 22.4517 | 1.22e-38 | FAIL | 1994 near-peak thrust branch remains blocked |

: Validation summary table. The passing tests support only the
reference-input hadronic claim, while the failed tests define boundaries that
must not be converted into final physics results. {#tbl:validation-summary}

The resolving power of the selected-yield scaling check is dominated by the
split-pull denominator in @eq:split-pull. At the peak, the one-standard-
deviation split fluctuation corresponds to about 481 selected events in the
10 percent sample, so the observed 79-event excess has low diagnostic
significance. For the published-reference closure, the high-scan residual is
the largest nominal pull at −1.894. A rough two-standard-deviation deviation
threshold at the high scan is therefore about

$$
\Delta\sigma_{2\sigma,g} \simeq 2\sqrt{V_{gg}},
$$ {#eq:resolving-power}

or about 0.068 nb for the high-scan published-reference point. This resolving
power applies to the published-reference closure, not to a local independent
cross-section extraction.

# Results

The active results consist of the selected-yield check and the
published-reference closure. The selected-yield result is local and uses full
archived data. The closure result is a published-reference model-plumbing
check and uses published cross sections as the fitted vector.

<!-- COMPOSE: side-by-side -->
![Full selected hadronic yields by scan group. The full archived-data selected
counts are compared with the fixed-seed 10 percent selected counts scaled by
the split fraction. The agreement verifies that the full selected-yield
accounting is the expected continuation of the approved partial sample.](figures/phase4c_full_hadronic_yields_by_scan_group.pdf){#fig:result-full-yields}

![Full over scaled-partial selected-yield ratio. Ratios near one show that the
fixed-seed 10 percent sample scaled to full data is consistent with the full
selected-yield accounting. The plotted uncertainty bars include the propagated
split uncertainty for the derived count ratio.](figures/phase4c_full_vs_partial_hadronic_yield_ratio.pdf){#fig:result-yield-ratio}

| Scan group | sqrt(s) GeV | Full lumi nb^-1 | Local candidate nb | Reference nb | Local-reference pull |
|---|---:|---:|---:|---:|---:|
| low scan | 89.436 | 16,191.0 | 10.170 ± 0.0318 | 9.9346 ± 0.0288 | 5.49 |
| peak | 91.234 | 107,898.7 | 31.798 ± 0.0272 | 30.5137 ± 0.0238 | 35.57 |
| high scan | 92.991 | 18,062.8 | 14.034 ± 0.0371 | 14.1695 ± 0.0340 | −2.68 |

: Full-data local generated-before candidate cross-check. The peak pull is
too large to support a final local correction, so the candidate is retained
only as a diagnostic. {#tbl:local-candidate-results}

| Item | Value |
|---|---:|
| Nominal fit role | published-reference closure |
| ISR-template amplitude nb | 44.0908 |
| Amplitude uncertainty nb | 0.03169 |
| Fixed $M_Z$ GeV | 91.1885 |
| Fixed $\Gamma_Z$ GeV | 2.4951 |
| Number of points | 3 |
| Floating parameters | 1 |
| $\chi^2/\mathrm{ndf}$ | 4.04865/2 |
| p-value | 0.132083 |
| Covariance | diagonal published-reference uncertainties |

: Published-reference closure fit summary. The ISR-template amplitude is not
the deconvolved LEP $\sigma^0_{had}$ pseudo-observable and must not be quoted
as an official lineshape parameter. {#tbl:fit-summary}

<!-- FLAGSHIP -->
![Full-data reference-input hadronic lineshape closure. The fitted points are
the published Table-21/reference cross sections, while the open squares show
the full-data local generated-before candidate as a cross-check only. The
published-reference closure has chi2/ndf = 4.04865/2 with
$p=0.132083$, validating the ISR-template implementation against the reference
vector but not validating an independent archived-data cross-section
extraction.](figures/phase4c_reference_input_hadronic_lineshape_fit_full.pdf){#fig:result-lineshape}

The central physics interpretation is therefore conservative. The selected
hadronic yields are successfully counted and scale consistently from the
fixed-seed validation sample to the full archive. The local generated-before
candidate does not reproduce the published reference cross sections at the
precision implied by its diagnostic covariance. The nominal closure fit is
acceptable only because it uses the published reference cross sections as the
fitted vector.

## Hadronic Thrust-Template Result

The corrected scope also permits a local hadronic thrust-template measurement
that is separate from the older blocked D19 official-style branch. Codex uses
the peak-partition detector-level thrust distribution from archived data, the
Phase 4a MC detector-to-particle response, four iterations of iterative
Bayesian unfolding, and an OPAL-style bin-by-bin correction as a method
cross-check. The quoted alpha-s is a linearized template estimate from the
unfolded mean $\tau=1-T$; it is not an NNLO+NLLA event-shape fit.

| Quantity | Codex thrust-template value |
|---|---:|
| selected peak thrust entries | 2,444,238 |
| IBU iterations | 4 |
| unfolded mean $\tau$ | 0.06869 |
| MC truth reference mean $\tau$ | 0.06948 |
| bin-by-bin corrected mean $\tau$ | 0.06860 |
| $\alpha_s(M_Z)$ thrust template | 0.12556 ± 0.00298 |
| data-stat component | 0.00024 |
| unfolding-method component | 0.00016 |
| template-alpha-s component | 0.00297 |

: Codex observed hadronic thrust-template result. The dominant uncertainty is
the effective PYTHIA6/JETSET-like template alpha-s input, so this result is a
local template measurement rather than a precision QCD extraction.
{#tbl:codex-thrust-result}

![Codex full-data observed thrust unfolding. The detector-level peak-partition
distribution from archived ALEPH data is unfolded with the Phase 4a MC
response using four iterations of iterative Bayesian unfolding. The
bin-by-bin corrected curve is shown as a method cross-check, and the ratio
panel displays the IBU-to-bin-by-bin comparison.](figures/phase4c_observed_thrust_unfolded_distribution.pdf){#fig:codex-observed-thrust-unfolded}

![Codex observed thrust unfolding method shift. Points show the difference
between the IBU unfolded density and the OPAL-style bin-by-bin corrected
density in each tau bin. The uncertainties are the total covariance diagonal
from data unfolding toys plus the carried Phase 4a MC model covariance, which
shows the method shift is small compared with the template-input
uncertainty.](figures/phase4c_observed_thrust_unfolding_method_shift.pdf){#fig:codex-observed-thrust-method-shift}

![Codex thrust-template alpha-s context. The first row is Codex's linearized
template estimate from the unfolded mean tau using local archived data and
local MC. The OPAL and PDG rows are published external comparison values and
are not used as Codex fitted inputs.](figures/phase4c_observed_thrust_alpha_s_context.pdf){#fig:codex-observed-thrust-alpha-s}

# Comparison and Resolving Power

The closest published comparison is the ALEPH hadronic cross-section vector
used in the reference-input closure [@ALEPHZedometry1999]. The closure model
also follows the same broad ISR-convolution and s-dependent-width
Breit-Wigner contract used in the published Z-resonance context
[@ALEPHZedometry1999; @OPALZedometry2000]. The comparison does not show a new
measurement superseding those references; it shows that the local selected
yield accounting can be attached to the published reference vector without
misstating provenance.

| Scan group | Reference nb | Model nb | Residual nb | Pull |
|---|---:|---:|---:|---:|
| low scan | 9.93464 | 9.92109 | 0.01355 | 0.471 |
| peak | 30.51374 | 30.50205 | 0.01170 | 0.491 |
| high scan | 14.16950 | 14.23397 | −0.06447 | −1.894 |

: Published-reference closure residuals. The largest nominal residual is the
high-scan point, and the overall closure p-value is 0.132083. {#tbl:closure-residuals}

The user-supplied `ref.pdf` also defines a direct three-point lineshape
method; its own results are labelled Claude in the comparison figures. Codex
reimplements that method on the local selected-yield inputs instead of copying
Claude's results. The corrected cross section at scan point $i$ is
$N_i(1-f_i)/(\epsilon_i L_i)$, using local selected counts, the local MC
selection-retention efficiency, the `ref.pdf` ISR-acceptance convention,
`ref.pdf` background fractions, and published luminosities. The peak
luminosity convention follows `ref.pdf`: the 1994 no-SiCAL luminosity row is
not included in the denominator for the three-point peak aggregate.

The naming convention in comparison plots is fixed: Claude denotes the final
result from `ref.pdf`, while Codex denotes the final result of this study. If a
phase-staged result is shown, the same convention is extended as Claude 4a,
Claude 4b, Codex 4a, or Codex 4b.

| Quantity | Codex ref-method value |
|---|---:|
| low-scan $\sigma_{had}$ nb | 8.86372 ± 0.02521 |
| peak $\sigma_{had}$ nb | 27.48787 ± 0.01713 |
| high-scan $\sigma_{had}$ nb | 12.97012 ± 0.02973 |
| $M_Z$ GeV | 91.17942 ± 0.00290 |
| $\Gamma_Z$ GeV | 2.47105 ± 0.00430 |
| $\sigma^0_{had}$ nb | 41.4817 ± 0.0297 |
| $N_\nu$ | 2.994 ± 0.008 |
| $\alpha_s(M_Z)$ from $R_l$, N4LO | 0.1259 ± 0.0061 |
| $\alpha_s(M_Z)$ ref.pdf effective cross-check | 0.1213 ± 0.0064 |

: Codex local derived results using the method specified in `ref.pdf`. The
three-parameter fit has ndf = 0, as in `ref.pdf`, so the curve passes through
the three corrected points by construction. The nominal $R_l$ alpha-s row uses
the N4LO massless non-singlet QCD coefficients; the ref.pdf effective formula
is retained as a method cross-check. {#tbl:ref-method-results}

![Codex local lineshape fit using the ref.pdf method. The points are corrected
from local selected hadronic yields using the same cross-section extraction
structure as `ref.pdf`: selected counts, background fractions, total
efficiencies, and published luminosities. The curve is the three-parameter
ISR-convoluted Breit-Wigner fit to these local corrected points, so it
supplements the earlier published-reference closure plot with a method-matched
local derivation.](figures/ref_method_lineshape_fit.pdf){#fig:ref-method-lineshape-fit}

Figure @fig:ref-style-pull-comparison adds Codex to the `ref.pdf`
horizontal-pull style using the same fitted-parameter rows:
$\sigma^0_{had}$, $\Gamma_Z$, and $M_Z$. Claude denotes the result transcribed
from `ref.pdf`; Codex denotes the result of this study. The pulls are not split
by scan point. Figures @fig:ref-style-alpha-s-context and
@fig:ref-style-nnu-context add the newly computed Codex $\alpha_s(M_Z)$ and
$N_\nu$ values to the corresponding comparison formats.

![Claude/Codex pull comparison. The rows are the same lineshape parameters
shown in `ref.pdf` Figure 36: $\sigma^0_{had}$, $\Gamma_Z$, and $M_Z$. The
blue bars are the Codex ref-method fit pulls against the LEP reference, and
the gold bars show the Claude full-data context against the same LEP
reference.](figures/ref_style_pull_comparison.pdf){#fig:ref-style-pull-comparison}

![Claude/Codex alpha-s comparison context. The first row is the Codex N4LO
numerical inversion of the published $R_l$ input, and the second row is the
Codex ref.pdf-effective cross-check. The Claude, ALEPH, LEP, and PDG rows
provide comparison context, so the plotted Codex point is computed here rather
than copied as the result.](figures/ref_style_alpha_s_context.pdf){#fig:ref-style-alpha-s-context}

![Claude/Codex $N_\nu$ comparison context. The first row is the Codex
derived-width result from the local ref-method lineshape fit and the published
$R_l$ input. The Claude, LEP, and Standard Model rows provide the comparison
context.](figures/ref_style_nnu_context.pdf){#fig:ref-style-nnu-context}

The local candidate comparison has much stronger resolving power than its
provenance can justify. For example, the peak local candidate/reference ratio
is 1.04209 with a diagonal pull of 35.57. The conclusion is not that the
archive has discovered a 4.2 percent deviation from ALEPH; the conclusion is
that the local candidate denominator/correction model is incomplete. This is
the quantitative reason strict independence remains blocked.

The reference-input closure can detect deviations in the published-reference
vector at the scale of a few times the published reference uncertainties.
Using the high-scan uncertainty of 0.03404 nb, a two-standard-deviation change
would be about 0.068 nb, or 0.48 percent of the high-scan reference cross
section. That statement is a model-plumbing resolving-power statement, not a
claim about the sensitivity of a local official-style cross-section
measurement.

# Reproducibility

The analysis is reproducible through the pixi task chain. The final note does
not read data files or run analysis code, but the upstream products are
machine-readable and versioned in the analysis workspace. The active hadronic
full-data check is regenerated by:

```bash
pixi run p4c
pixi run p4c-check
pixi run p5-ref-style-comparisons
pixi run lint-plots
```

The full chain configured in `pixi.toml` is available through:

```bash
pixi run all
```

The principal machine-readable result files are listed in
@tbl:machine-readable. These files are the source of the numbers quoted in the
active results tables. Earlier strict-local and D19 artifacts remain available
for audit but are not active result inputs.

| Product | Content | Active role |
|---|---|---|
| observed JSON | guards, selected yields, fit, covariance, residuals | source of final active numbers |
| scan-group JSON | full selected-yield inputs by scan group | selected-yield accounting |
| candidate-covariance JSON | local candidate covariance | diagnostic covariance only |
| compact CSV | compact review table | review convenience |
| Codex ref-method JSON | corrected cross sections, $M_Z$, $\Gamma_Z$, $\sigma^0_{had}$, $N_\nu$, and $R_l$ alpha-s | authoritative inference source for Codex derived values |
| ref-style comparison JSON | Claude/Codex plotting values and comparison context | source of Claude comparison values and final comparison figures |
| observed thrust result JSON | Codex peak-partition unfolding and thrust-template $\alpha_s$ | source of observed thrust-template values |
| figure inventory | phase-prefixed figure inventory | final AN figure source |

: Machine-readable result ledger. The JSON result payload is the authoritative
source for active numerical values in this note. {#tbl:machine-readable}

# Limitations and Future Directions

The most important limitation is provenance. The active closure uses published
reference cross sections as the fitted vector, so it cannot be called an
independent archived-data cross-section validation. The local archived data
enter as selected hadronic yields and as a split-scaling check; the official
normalization, corrections, and reference cross sections are published
external inputs.

Strict independent ALEPH reproduction remains blocked by four classes of
missing information. First, the exact row-level period and luminosity
denominator mapping is not validated. Second, local off-peak detector MC or an
equivalent cited acceptance-versus-energy correction with covariance is not
available. Third, the full fit covariance, including luminosity, beam energy,
background, acceptance, efficiency, and model terms, is not locally
constructed. Fourth, local lepton channels are not validated, so strict
independent local $R_l$, $\Gamma_l$, $N_\nu$, and alpha-s transformations are
not authorized. The $N_\nu$ and $\alpha_s(M_Z)$ values quoted in this note are
therefore reference-input derived quantities using published $R_l$, not local
lepton-channel measurements.

| Blocker for strict independence | Status in reference-input path | Required future work |
|---|---|---|
| Exact local period/luminosity denominator mapping | limitation, not active input | recover validated row mapping or avoid row-level claims |
| Off-peak detector MC or acceptance covariance | published-reference limitation | recover matched off-peak detector MC or cited covariance |
| Full fit covariance | not activated | build reviewed covariance with all correlated sources |
| Local lepton channels | blocked | recover e, mu, tau selections, efficiencies, backgrounds, and covariances |
| D19 thrust official-style support | old blocked audit branch | do not revive without a validated official-style correction and theory contract |
| Codex thrust-template path | active local template result | extend with hadronization/theory covariance before a precision event-shape claim |
| v6 row-level candidate fit | retired | do not revive without a new validated mapping contract |

: Limitation ledger. These are not blockers for the documented
reference-input selected-yield and closure result, but they block official
strict independent reproduction. {#tbl:limitations}

Future work should proceed non-destructively. A strict reproduction attempt
would need a reviewed luminosity and beam-energy input package, a validated
row-to-period denominator mapping, detector-level off-peak acceptance support,
and a full covariance. A precision event-shape analysis would need a stronger
particle-level definition, response matrix, closure and stress tests,
hadronization/theory systematics, and a separate NNLO+NLLA or equivalent
theory fit beyond the current Codex thrust-template estimate
[@ALEPHQCD2004; @OPALEventShapes2005; @OPALEventShapesNNLO2011].

# Conclusions

The corrected final result is a reference-input hadronic archived-data
validation, not an official ALEPH reproduction. Local archived data provide a
consistent full selected-yield vector at the low scan, peak aggregate, and
high scan. The fixed-seed 10 percent sample scales to the full selected-yield
counts with pulls below one standard deviation in all three active groups.

The published-reference lineshape closure passes with
$\chi^2/\mathrm{ndf}=4.04865/2$ and $p=0.132083$. This validates the
ISR-template implementation against the published reference vector. The
separate Codex local/reference-input fit using the method specified in
`ref.pdf` gives
$M_Z=91.17942$ ± 0.00290 GeV, $\Gamma_Z=2.47105$ ± 0.00430 GeV,
$\sigma^0_{had}=41.4817$ ± 0.0297 nb, $N_\nu=2.994$ ± 0.008, and
$\alpha_s(M_Z)=0.1259$ ± 0.0061 from the N4LO $R_l$ inversion. The ref.pdf
effective formula gives $0.1213$ ± 0.0064 as a method cross-check. The
separate Codex thrust-template result is
$\alpha_s(M_Z)=0.1256$ ± 0.0030. These values are computed here from local
selected hadronic yields, local MC selection efficiency, local thrust
unfolding, and stated published reference inputs; they are not copied from
Claude/`ref.pdf` and are not strict independent ALEPH reproduction results.

The result does not validate the local generated-before candidate, which fails
decisively as a final local correction, and it does not authorize local
lepton-channel quantities or a precision official-style D19 event-shape
alpha-s extraction.

The final note therefore records a useful but limited archived-data result:
selected hadronic yields can be reproducibly counted and connected to
published ALEPH reference inputs with explicit provenance. The unresolved
strict-independent blockers are documented plainly so that future work can
target the actual missing information instead of forcing an invalid row-level
mapping or over-interpreting the thrust-template path.

<!-- Appendices -->

# Appendix A: Figure Audit

The final note uses the phase-prefixed figure inventory produced for the
documentation stage. Main-text figures follow the physical sequence from
sample characterization, to selection, to provenance, to validation, to final
reference-input closure. Additional figures below are included only to record
blocked or retired branches.

<!-- COMPOSE: 2x2 grid -->
![Retired v6 candidate scan-group cross sections. The figure is retained only
to document why the row-level candidate route was not promoted. Its mapping
limitations prevent it from serving as a final result.](figures/phase4b_candidate_hadronic_scan_group_cross_sections.pdf){#fig:audit-v6-scan-group}

![Retired v6 Table-21 ratios. The large reference pulls are the reason the
row-level period/luminosity mapping is retired from the active path. The plot
must not be used as evidence for a valid local cross-section extraction.](figures/phase4b_hadronic_lineshape_v6_table21_ratios.pdf){#fig:audit-v6-table21}

![Retired v6 covariance correlation. The candidate covariance diagnostic is
useful for audit but is not the final full covariance required for strict
independent reproduction. It remains outside the active result chain.](figures/phase4b_hadronic_lineshape_v6_covariance_correlation.pdf){#fig:audit-v6-covariance}

![Retired v6 reduced-fit residuals. The residual pattern documents the failure
mode of the row-level candidate fit. The final note therefore uses the
three-point reference-input closure instead.](figures/phase4b_hadronic_lineshape_v6_reduced_fit_residuals.pdf){#fig:audit-v6-residuals}

# Appendix B: D19 Thrust Audit Boundary

The older D19 official-style thrust figures are retained only to document why
that branch is not used for a precision event-shape result. The local D19
support path failed the required data/MC support checks. The active Codex
thrust-template result quoted in the body is a separate reopened
peak-partition unfolding and does not turn these older audit figures into
active results.

<!-- COMPOSE: 2x3 grid -->
![D19 selected thrust audit. The selected thrust distribution records the
event-shape branch studied earlier in the workflow. It is not a final thrust
measurement because the old D19 support and correction contract
failed.](figures/phase4a_selected_thrust.pdf){#fig:audit-d19-selected-thrust}

![D19 thrust response matrix audit. The response matrix is retained as a
methodology artifact from the blocked event-shape branch. It does not
authorize a precision official-style D19 alpha-s
extraction.](figures/phase4a_thrust_response_matrix.pdf){#fig:audit-d19-response}

![D19 thrust closure pulls audit. The closure-pull diagnostic is part of the
blocked branch evidence. It is useful for future event-shape design but not
for the active hadronic lineshape result.](figures/phase4a_thrust_closure_pulls.pdf){#fig:audit-d19-closure}

![D19 thrust correction factors audit. The correction factors illustrate the
kind of information a valid event-shape analysis would require. They are not
used in any final result here.](figures/phase4a_thrust_correction_factors.pdf){#fig:audit-d19-correction}

![D19 thrust systematic impacts audit. The systematic impact figure is kept as
an audit artifact from the blocked branch. The active Codex thrust-template
result uses its own limited uncertainty components and is not this old
official-style systematic budget.](figures/phase4a_thrust_systematic_impacts.pdf){#fig:audit-d19-systematics}

![D19 thrust covariance correlation audit. The covariance diagnostic documents
the earlier correction exercise but does not make the branch a valid
measurement. Future event-shape work must begin from a newly approved
definition and validation plan.](figures/phase4a_thrust_covariance_correlation.pdf){#fig:audit-d19-covariance}

# Appendix C: Numerical Consistency Ledger

The active numbers quoted in the body trace to
`reference_input_observed_hadronic.json`. The local selected-yield vector is
123,613, 2,575,629, and 190,301 selected events in the low-scan, peak, and
high-scan aggregates. The nominal closure fit uses published-reference cross
sections 9.93464 nb, 30.51374 nb, and 14.16950 nb with uncertainties
0.02880 nb, 0.02380 nb, and 0.03404 nb.

| Quantity | Value in note | Source field |
|---|---:|---|
| low selected count | 123,613 | `rows[low_scan].selected.full` |
| peak selected count | 2,575,629 | `rows[peak].selected.full` |
| high selected count | 190,301 | `rows[high_scan].selected.full` |
| closure chi2 | 4.04865 | `fit.reference.chi2` |
| closure p-value | 0.132083 | `fit.reference.p_value` |
| local candidate chi2 | 481.607 | `fit.local_candidate.chi2` |
| local candidate p-value | 2.63e-105 | `fit.local_candidate.p_value` |
| ISR-template amplitude | 44.0908 nb | `fit.reference.amplitude_nb` |

: Numerical consistency ledger for the most repeated active quantities. The
note writer checked these values against the JSON payload before finishing.
{#tbl:numerical-consistency}

# Appendix D: Extended Supporting Figure Gallery

The figures in this appendix are supporting diagnostics rather than active
result plots. They document the breadth of the archived-data and selection
checks that led to the final reference-input scope. They do not alter the
nominal result, which remains the full-data selected-yield accounting and
published-reference closure in the main text.

![Aplanarity distribution support figure. The aplanarity distribution is part
of the archived event-shape inventory used to characterize the topology of the
hadronic sample. It is retained here as supporting evidence that the archive
contains standard event-shape observables, while the blocked D19 correction
path prevents using these shapes as final event-shape results.](figures/phase2_aplanarity.pdf){#fig:gallery-aplanarity}

![Missing transverse momentum support figure. The missing-transverse-momentum
distribution complements the main missing-momentum diagnostic by checking the
transverse component of the event balance. It is a data-quality and selection
context plot, not an input to the published-reference cross-section
closure.](figures/phase2_missing_transverse_momentum.pdf){#fig:gallery-missing-pt}

![Particle multiplicity support figure. The particle multiplicity distribution
shows the broad event-content scale of the archived hadronic sample. It
supports the sample-characterization narrative and is not used to derive a
luminosity, correction, or final cross section.](figures/phase2_particle_multiplicity.pdf){#fig:gallery-particle-multiplicity}

![Sphericity support figure. The sphericity distribution records another
standard event-shape diagnostic available in the archive. It remains useful for
audit and sample characterization, but the final note does not quote a
detector-corrected sphericity or alpha-s result.](figures/phase2_sphericity.pdf){#fig:gallery-sphericity}

![Missing-momentum N-minus-one support figure. This N-minus-one distribution
shows how the missing-momentum requirement behaves before the final combined
selection is imposed. It supports the selection definition while preserving the
scope boundary that selected counts, not corrected local cross sections, are
the archived-data component of the active result.](figures/phase3_nminus1_missing_momentum.pdf){#fig:gallery-nminus1-missing}

![Missing-transverse-momentum N-minus-one support figure. This diagnostic
checks the transverse missing-momentum requirement in the same N-minus-one
style as the main selection figures. It is retained as a selection
cross-check and does not provide an independent background or acceptance
correction.](figures/phase3_nminus1_missing_transverse_momentum.pdf){#fig:gallery-nminus1-missing-pt}

![Selected missing-momentum support figure. The selected distribution verifies
the missing-momentum behavior after the final hadronic selection is applied.
It is a post-selection quality check for the sample that enters the
selected-yield accounting.](figures/phase3_selected_missing_momentum.pdf){#fig:gallery-selected-missing}

![Selected sphericity support figure. The selected sphericity distribution
shows that event-shape observables remain available after the hadronic
selection. The figure is audit material only because the corresponding
detector-corrected event-shape measurement is not authorized in this
note.](figures/phase3_selected_sphericity.pdf){#fig:gallery-selected-sphericity}

![Selected visible-momentum support figure. The selected visible-momentum
distribution checks the final selected sample against the event-balance
variables used during selection. It supports the selected-yield result but does
not provide a stand-alone acceptance correction.](figures/phase3_selected_visible_momentum.pdf){#fig:gallery-selected-visible}

![Fixed-seed split fraction support figure. The split-fraction diagnostic
documents the fixed 10 percent validation partition used before the full-data
check. It supports the statement that the final full-data selected-yield
accounting is a continuation of the reviewed partial-data validation
sample.](figures/phase4b_partial_split_fraction_by_file.pdf){#fig:gallery-split-fraction}

![Partial covariance support figure. The partial-data covariance diagnostic is
kept as validation-history context for the 10 percent stage. The active
published-reference closure uses the reviewed reference uncertainties, so this
figure is not promoted to a final local covariance for strict independent
reproduction.](figures/phase4b_partial_covariance_correlation.pdf){#fig:gallery-partial-covariance}

![Partial whitened residual support figure. The whitened-residual diagnostic
records one of the validation checks performed before proceeding to full data.
It is kept as evidence of the staged validation workflow and does not replace
the final full-data reference-input closure plot.](figures/phase4b_partial_whitened_residuals_all_scan.pdf){#fig:gallery-partial-residuals}

# Appendix E: Bibliographic Context

The reference-input closure is grounded in the ALEPH Z-resonance analysis and
the LEP electroweak combination [@ALEPHZedometry1999; @LEPEWWG2006]. OPAL and
L3 provide cross-experiment context for comparable Z-pole analyses
[@OPALZedometry2000; @L3ZPole2000]. QCD and alpha-s references are included for
the Codex $R_l$ inversion using the method specified in `ref.pdf` and for the
boundary on the Codex thrust-template alpha-s claim
[@PDGQCD2025; @BaikovChetyrkinKuehn2010]
[@BaikovChetyrkinKuehnRittinger2012; @PDGQCD2025]. Event-shape references are
included for the thrust-template context and the blocked D19 boundary
[@Farhi1977Thrust; @ALEPHQCD2004]
[@OPALEventShapes2005; @OPALEventShapesNNLO2011]
[@RivetMCLeadJetUEInfo; @ALEPHQCD2004].

# References {-}
