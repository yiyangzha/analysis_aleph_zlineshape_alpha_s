# Plan: Hadronic ISR Model Contract

Date: 2026-05-24 UTC

## Process Note

The repository instructions request all analysis subagents with `model: "opus"`.
This spawn interface exposes no opus model override. I will proceed under the
inherited model and record this limitation in this plan, the session log,
`experiment_log.md`, and the final response.

## Scope

This pass will recover and codify the theory/model contract for a future
hadronic Z-lineshape fit. It will not fit archived data, ALEPH Table 21
cross-section data, or any final result. It will not quote final `M_Z`,
`Gamma_Z`, `sigma0_had`, `R_l`, `N_nu`, or `alpha_s`.

The intended status outcome is a readiness contract, not an activated final
fit component. The expected readiness labels are `contract_recovered`,
`toy_sanity_only` if a toy harness is feasible, `missing_zfitter_equivalent`,
`missing_full_covariance`, and `blocked_for_final_fit`.

## Sources

Primary source:

- ALEPH Collaboration, "Measurement of the Z Resonance Parameters at LEP",
  CERN-EP-99-104 / EPJ C 14 (2000) 1-50, DOI 10.1007/s100520000319,
  available from CERN CDS. Local transcriptions in
  `phase4_inference/src/aleph_ep_99_104_inputs.py` and
  `phase4_inference/4a_expected/outputs/aleph_ep_99_104_inputs.json` will be
  used for the official model-contract source locations.

Local context sources:

- `prompt.md`
- `AGENTS.md`
- `phase4_inference/CLAUDE.md`
- `phase4_inference/4a_expected/outputs/HADRONIC_CONTINUATION.md`
- `phase4_inference/4a_expected/outputs/HADRONIC_APPLICABILITY.md`
- `phase4_inference/input_recovery/outputs/run_period_source_recovery.md`
- `phase4_inference/input_recovery/outputs/run_period_source_recovery.json`
- `COMMITMENTS.md`
- `phase1_strategy/outputs/STRATEGY.md`

Potential external theory source:

- If I implement a toy radiator check beyond limiting cases, I will use only a
  citable equation from a public source and log the lookup in
  `retrieval_log.md`. If the required full ZFITTER/TOPAZ0-level radiator and
  electroweak correction machinery is not recoverable within this task, I will
  state that explicitly rather than hand-rolling a fake precision model.

## Implementation Plan

1. Write a small generator script,
   `phase4_inference/src/p4a_hadronic_isr_model_contract.py`, if useful, to
   serialize the contract into:
   - `phase4_inference/4a_expected/outputs/hadronic_isr_model_contract.json`
   - `phase4_inference/4a_expected/outputs/HADRONIC_ISR_MODEL_CONTRACT.md`
2. Add a named pixi task only if a script is added.
3. Build the contract from the existing ALEPH source transcription, especially
   the Section 13 items: ISR radiator convolution, improved-Born
   s-dependent-width Breit-Wigner, photon exchange and gamma/Z interference,
   ZFITTER 6.10 primary tool with TOPAZ0/MIZA cross-checks, beam-energy spread
   treatment, and full input error matrix.
4. Record required future implementation inputs: corrected hadronic
   observables, ISR convolution, ZFITTER-equivalent electroweak/radiative
   corrections, beam-energy treatment, covariance, fit observables, and
   non-circular local input requirements.
5. Avoid fitting or tuning to local data by using no archived yields, no
   published Table 21 cross-section values as fitted points, and no optimizer
   or likelihood minimization.

## Toy/Sanity Plan

I will implement only a `toy_not_fit_authorized` sanity harness if it can be
kept clearly non-final and sourced. The harness may test algebraic limiting
cases such as:

- no-radiation radiator represented as a delta approximation returns the input
  Born-like toy cross section;
- a normalized toy radiator preserves a constant toy cross section;
- the toy output is non-negative for positive toy inputs.

The toy will not use final ALEPH fit parameters and will not quote final
lineshape results. Any numeric constants entering toy checks must come from
`aleph_ep_99_104_inputs.py/json` or another logged citable source. If no
additional constants are needed, the checks will use dimensionless toy values
documented as software sanity inputs, not physics constants.

## Verification Plan

After changes I will run:

- `pixi run py -m py_compile phase4_inference/src/p4a_hadronic_isr_model_contract.py`
  if a script is added;
- JSON validation with `pixi run py -m json.tool`;
- the new pixi task if added;
- `pixi run p4a-check`;
- `pixi run p4b-check`;
- `git diff --check`.

I will commit the work with a conventional commit message.
