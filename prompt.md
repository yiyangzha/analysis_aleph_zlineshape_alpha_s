/goal Complete the following task:

Measure the Z lineshape parameters (M_Z, Gamma_Z, sigma^0_had), the
number of light neutrino species N_nu from the invisible width, and
extract alpha_s(M_Z) from the hadronic-to-leptonic width ratio R_l,
using archived ALEPH data at sqrt(s) ~ 91.2 GeV.

Classify events as hadronic, e+e-, mu+mu-, or tau+tau-. R_l is a
counting ratio (luminosity cancels). N_nu comes from the invisible
width. alpha_s comes from R_l via the N4LO QCD correction. If scan
data at multiple sqrt(s) points is available, fit the lineshape.

- Query the LEP corpus for ALEPH Z lineshape and invisible width

Data: /sandbox/work/data
MC:   /sandbox/work/mc

## Corrected continuation scope, 2026-05-23

The previous broad "blocked" conclusion is too strong. The current archived
ALEPH files are aftercut hadronic ntuples, so they cannot support an
independent e+e-, mu+mu-, tau+tau- channel measurement, independent R_l, or
independent Gamma_l. This limitation is real and must remain explicit.

This does not block the whole analysis. Continue under a hadronic-only
archived-data scope:

- Use archived data to measure hadronic selected yields at the available
  energy scan points.
- Use published ALEPH luminosities as external inputs.
- Use documented/published background fractions and MC-derived hadronic
  efficiency.
- Fit hadronic cross sections with an ISR-convoluted Breit-Wigner to extract
  M_Z, Gamma_Z, and sigma0_had where the required external inputs and
  detector corrections are documented.
- Perform thrust unfolding and thrust-based alpha_s using the available
  hadronic data and hadronic MC.
- Derive N_nu and alpha_s from R_l only as published-input-derived
  quantities, not as independent measurements from the local archived files.

Correct status statement:

Fully independent four-channel ALEPH reproduction is blocked, but hadronic
lineshape, thrust unfolding, thrust alpha_s, and published-input-derived
N_nu/R_l quantities are still feasible.

Input provenance must be explicit everywhere:

1. measured from archived data,
2. measured from MC,
3. published external input,
4. theory input.

Do not fabricate leptonic measurements. Do not stop just because leptonic
samples are unavailable; that only blocks independent leptonic/R_l/Gamma_l
measurements, not the hadronic analysis.

## Corrected hadronic-only continuation scope, 2026-05-24

The current continuation is hadronic-only. Fully independent four-channel
reproduction and local e/mu/tau, local `R_l`, local `Gamma_l`, local `N_nu`,
and local `R_l` alpha_s remain blocked by the hadronic-aftercut archive and
must not be fabricated.

D19 thrust support is `unsupported_downscope_required`. This blocks only the
current thrust alpha_s, observed thrust, D19 Phase 4b, and Phase 4c thrust
paths. It must not be revived in this continuation pass.

The hadronic lineshape branch remains active only as preparation: archived
selected hadronic yields, published ALEPH luminosities and energies, MC or
published efficiency/background/correction candidates, and an eventual
ISR-convoluted Breit-Wigner path. Final `M_Z`, `Gamma_Z`, or `sigma0_had`
must not be quoted unless all non-circular inputs, covariance, and model
requirements are implemented and reviewed. Diagnostic cross-section estimates
are allowed only when labelled non-final and when circular versus
non-circular provenance is explicit.

## Scope-reopen correction, 2026-05-24

This dated correction supersedes only the over-broad reading of the previous
2026-05-24 D19 downscope. The blocked local branch remains blocked:
independent local e/mu/tau classification, local `R_l`, local `Gamma_l`,
local `N_nu`, and local `R_l` alpha_s must not be fabricated from the
hadronic-aftercut archive.

The current D19 implementation remains `unsupported_downscope_required`.
Specifically, the nominal stored `passesAll` plus `t/Thrust` path is not
approved and cannot be revived directly. Thrust/event-shape work may reopen
only through a replacement thrust support path that is predeclared, supported
by new Phase 3 evidence, and reviewed before any Phase 4a/4b/4c use.

The hadronic lineshape branch remains active through the six v6 blockers:
exact local period and luminosity-denominator mapping,
correction/background applicability, full generated-to-selected efficiency,
off-peak acceptance or detector MC, full fit covariance, and an
ISR-convoluted fit implementation. Final `M_Z`, `Gamma_Z`, or `sigma0_had`
remain unauthorized until those criteria are satisfied and reviewed.

Published-input-derived `R_l` and `N_nu` may appear only as labelled context
or reference quantities with explicit provenance and D21
independence/tautology classification. They are not independent local
measurements.

Input provenance labels must use these exact machine-readable strings:
`measured_from_archived_data`, `measured_from_MC`,
`published_external_input`, and `theory_input`.

This correction does not authorize the Phase 4b human gate, Phase 4c, full
unblinding, final hadronic lineshape results, final thrust results, local
lepton results, local `R_l`, local `N_nu`, or any alpha-s result.
