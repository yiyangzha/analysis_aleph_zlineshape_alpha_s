# Phase 4c Plan: Reference-Input Hadronic Full-Data Check

## Scope

Execute only the human-approved reference-input hadronic path. Strict
independent ALEPH reproduction, v6 row-level mapping recovery, local lepton
channels, local `R_l`, local `Gamma_l`, local `N_nu`, local alpha-s, D19
thrust, and final physics results remain out of scope.

## Scripts

1. `phase4_inference/src/p4c_reference_input_observed.py`
   - Read the reviewed Phase 4b scan-group inputs and reference-input fit.
   - Promote the already-rescanned full selected counts to three scan-group
     full-data selected-yield accounting.
   - Use published ALEPH full luminosities and published Table-21/reference
     cross sections for the same ISR-template closure as Phase 4b.
   - Compare full selected yields to the 10 percent yields and split scaling.
   - Write JSON/CSV and `INFERENCE_OBSERVED.md`.

2. `phase4_inference/src/plot_p4c_reference_input_observed.py`
   - Plot full-vs-10-percent selected-yield scaling.
   - Plot the published-reference closure with local full-data candidate
     cross-check points.

3. `phase4_inference/src/check_p4c_reference_input_observed.py`
   - Enforce provenance, authorization, anti-tautology, and artifact guards.

## Artifacts

- `phase4_inference/4c_observed/outputs/results/reference_input_observed_hadronic.json`
- `phase4_inference/4c_observed/outputs/results/reference_input_observed_hadronic.csv`
- `phase4_inference/4c_observed/outputs/figures/*.pdf` and `*.png`
- `phase4_inference/4c_observed/outputs/INFERENCE_OBSERVED.md`

## Verification

Run:

```bash
pixi run p4c
pixi run lint-plots
```

## Review

After commit, Phase 4c gets 1-bot review: critical reviewer plus plot
validator per the analysis instructions.
