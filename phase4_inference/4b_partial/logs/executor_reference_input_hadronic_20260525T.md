# Executor Log: Reference-Input Hadronic Lineshape

Session: `reference_input_hadronic_20260525T`

## 2026-05-25 UTC

- Implemented the active Phase 4b three-energy-point reference-input path after
  the gate contract in `reference_input_contract_20260525Trefinput`.
- Reused the existing fixed-seed 10 percent split and three scan-group
  candidate inputs instead of trying to repair the retired v6 row-level fit.
- Added a leading-log ISR-convolved Breit-Wigner shape with fixed published
  ALEPH `M_Z` and `Gamma_Z`; fitted only the normalization to avoid a
  three-parameter, three-point trivial fit.
- Kept all outputs labelled as reference-input validation, not independent
  ALEPH official reproduction.
