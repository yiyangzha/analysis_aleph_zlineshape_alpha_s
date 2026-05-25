# Plan: Phase 4b Reference-Input Hadronic Lineshape

Session: `reference_input_hadronic_20260525T`

## Process Note

Repository instructions prefer delegated opus executors. The API does not expose
opus, and the earlier contract executor stalled before writing files. To move
the corrected Phase 4b path forward, this narrow implementation is written
directly after the reference-input contract commit. This is recorded as a
process limitation; physics and provenance standards are not softened.

## Inputs

- Fixed-seed 10 percent selected hadronic yields and three scan-group
  candidates from `p4b_hadronic_lineshape_gate.py`.
- Published ALEPH luminosities and correction candidates from EP-99-104
  transcriptions.
- Published ALEPH `M_Z` and `Gamma_Z` reference values from the strategy as
  fixed external inputs.
- Leading-log soft ISR radiator constants recorded with PDG/CODATA source
  labels in the output JSON.

## Outputs

- `phase4_inference/src/p4b_reference_input_lineshape.py`
- `phase4_inference/src/plot_p4b_reference_input_lineshape.py`
- `phase4_inference/4b_partial/outputs/results/reference_input_hadronic_lineshape_fit.json`
- `phase4_inference/4b_partial/outputs/results/reference_input_hadronic_lineshape_fit.csv`
- `phase4_inference/4b_partial/outputs/REFERENCE_INPUT_HADRONIC_LINESHAPE_4B.md`
- `phase4_inference/4b_partial/outputs/figures/reference_input_hadronic_lineshape_fit.{pdf,png}`

## Fit Choice

Use a one-parameter normalization fit with published `M_Z` and `Gamma_Z` fixed.
A three-point fit with free `M_Z`, `Gamma_Z`, and `sigma0_had` is algebraically
trivial, so it is not used as the validation result. The output is a
reference-input validation result, not an independent ALEPH official
reproduction.
