# Hadronic ISR Model Contract

## Executive Status

This artifact reduces the vague ISR-convoluted Breit-Wigner blocker to a
source-traced implementation/readiness contract for a future ALEPH hadronic
lineshape fit. It is not an implementation-ready final model: the current
status remains `blocked_for_final_fit` because the ZFITTER-equivalent
radiator/electroweak machinery, full covariance package, and non-circular
corrected local hadronic inputs are incomplete.

| Status | Value |
| --- | --- |
| contract_recovered | True |
| toy_sanity_only | True |
| missing_zfitter_equivalent | True |
| missing_full_covariance | True |
| blocked_for_final_fit | True |
| fit_performed | False |
| final_results_quoted | False |

Process limitation: repository instructions request subagents with
`model: "opus"`, but this spawn interface exposes no opus model override.
This limitation is also recorded in the plan, session log, and experiment log.

No local archived data, ALEPH Table 21 cross sections, or final result is fit
or tuned here. Final `M_Z`, `Gamma_Z`, `sigma0_had`, `R_l`, `N_nu`, and
`alpha_s` values are deliberately unquoted.

## Source Inventory

| Source | Role | Identifier | URL |
| --- | --- | --- | --- |
| ALEPHZedometry1999 | primary ALEPH model-contract source | CERN-EP-99-104 | https://cds.cern.ch/record/396345/files/ep-99-104.pdf |
| ALEPHRef41ComplementaryInformation | needed full covariance/source package | ALEPH Collaboration, Complementary information on the paper 'Measurement of the Z Resonance Parameters at LEP', ALEPH 99-086, PHYSIC 99-033. | http://alephwww.cern.ch/ALPUB/paper/paper 99.html |

The primary model source is ALEPH CERN-EP-99-104. The local source
transcription is `phase4_inference/src/aleph_ep_99_104_inputs.py`, with the
machine-readable rendering at `phase4_inference/4a_expected/outputs/aleph_ep_99_104_inputs.json`.
The public source was re-opened from CERN CDS for this pass and recorded in
`retrieval_log.md`.

## Equation And Model Contract

| Component | Source location | Contract |
| --- | --- | --- |
| ISR radiator convolution | CERN-EP-99-104 Eq. 11 and surrounding text, paper page 71. | Implement ALEPH Eq. 11 or a maintained ZFITTER-equivalent radiative convolution, including the source-defined s_min contract matched to detector-acceptance generation. |
| s-dependent-width Breit-Wigner | CERN-EP-99-104 Eq. 12 and surrounding text, paper pages 71-72. | Use the ALEPH improved-Born convention with s-dependent width, not a fixed-width or pure non-radiative curve unless an explicit cited conversion is supplied. |
| gamma/Z and EW terms | CERN-EP-99-104 Eq. 12 and surrounding text, paper pages 71-72. | The future implementation must include photon exchange, gamma/Z interference, and electroweak corrections through ZFITTER 6.10 or an explicitly reviewed equivalent. |
| Peak cross-section convention | CERN-EP-99-104 Eq. 13, paper page 72. | The peak cross section is written in terms of the initial and final partial widths. |
| Beam-energy spread | CERN-EP-99-104 Section 13.1.1, paper page 74. | Propagate, not ignore, the ALEPH beam-energy spread correction. |
| Full input error matrix | CERN-EP-99-104 Section 13.1, paper page 73. | statistical errors of input measurements; experimental systematic errors and correlations; statistical and systematic luminosity errors; LEP beam-energy uncertainties; small-angle Bhabha theoretical uncertainties; wide-angle Bhabha t-channel theoretical uncertainties |

The authorized future model is an ALEPH/LEP-style pseudo-observable model, not
a generic curve fit. The measured hadronic cross section must be described as
an electroweak cross section convolved with an initial-state-radiation
radiator. The underlying electroweak cross section must use the ALEPH
improved-Born, s-dependent-width Breit-Wigner convention with photon exchange
and gamma/Z interference, or a reviewed ZFITTER-equivalent implementation.

The source transcription identifies ZFITTER 6.10 as the primary ALEPH tool,
with TOPAZ0 4.4 and MIZA as cross-check tools. This task does not recover a
maintained local ZFITTER-equivalent module, so `missing_zfitter_equivalent`
remains true.

## Authorized Future Implementation

| Component | Requirement |
| --- | --- |
| fit_observables | Use reviewed non-circular corrected hadronic cross-section points or a direct count-level likelihood with published luminosities, efficiencies, backgrounds, beam energies, and nuisance/covariance terms. |
| isr_radiator_convolution | Convolve the electroweak cross section with the initial-state radiator over the source-defined fermion invariant-mass range; no no-ISR shortcut is authorized for final fits. |
| s_dependent_width_breit_wigner | Use the ALEPH/LEP improved-Born s-dependent-width convention. |
| gamma_z_interference_or_zfitter_equivalent | Include photon exchange, gamma/Z interference, and electroweak corrections with ZFITTER 6.10 or a reviewed maintained equivalent. |
| beam_energy_treatment | Propagate beam-energy uncertainties and apply the beam-energy spread treatment from the ALEPH contract. |
| covariance | Use the full input error matrix including statistical, experimental systematic, luminosity, beam-energy, and Bhabha-theory components. |
| local_correction_applicability | Resolve local compact-aftercut denominator semantics before activating ALEPH Table 9 efficiencies/backgrounds or any local MC generated-to-selected efficiency. |

Any future implementation must prove that its corrected observables are
non-circular. Published luminosities and beam energies may enter as external
inputs; they must not be derived from the same local selected counts being fit.
Published ALEPH selection corrections remain candidates only until the local
compact aftercut denominator semantics and correction applicability are
reviewed.

## Toy Sanity Output

The serialized payload includes a `toy_not_fit_authorized` harness. It uses
the ALEPH Table 4 energy grid only as a sourced grid on which to run
dimensionless limiting-case software checks. It does not use archived selected
yields, published Table 21 cross sections, final lineshape parameters, or a
physics-valued cross-section normalization.

| Toy check | Passed | Diagnostic |
| --- | --- | --- |
| delta_radiator_returns_input | True | 0.0 |
| normalized_radiator_preserves_constant | True | 0.0 |
| nonnegative_output_for_positive_input | True | not applicable |

The toy checks demonstrate only that a delta-like no-radiation limiting case
returns the input constant function, that a normalized toy radiator preserves a
constant dimensionless input, and that positive toy inputs remain
non-negative. These checks are useful as a software guard for a future
convolution implementation, but they are not ALEPH final-model validation and
are not authorized for parameter extraction.

## Remaining Blockers

| Status | Exact request |
| --- | --- |
| missing_zfitter_equivalent | Provide a maintained ZFITTER/TOPAZ0-equivalent implementation or an officially reviewed ALEPH/LEP radiator and EW-correction module with source equations and validation targets. |
| missing_full_covariance | Provide ALEPH Ref. 41, ALEPH 99-086 / PHYSIC 99-033, or an equivalent official covariance package for cross sections, luminosity, beam energy, and correction correlations. |
| blocked_for_final_fit | Provide reviewed non-circular corrected hadronic inputs: period mapping, luminosity denominators, generated-to-selected efficiency or validated correction applicability, backgrounds, off-peak acceptance, and covariance. |

The exact source/tool request is: provide a maintained ZFITTER/TOPAZ0-equivalent
or officially reviewed LEP radiator and electroweak correction module, plus
ALEPH Ref. 41 or an equivalent full covariance package, and the local
period/correction metadata needed to form non-circular corrected hadronic
inputs from the compact aftercut archive.

## Machine-Readable Output

- `phase4_inference/4a_expected/outputs/hadronic_isr_model_contract.json`

## Reproduction

```bash
pixi run p4a-hadronic-isr-model
pixi run p4a-check
```
