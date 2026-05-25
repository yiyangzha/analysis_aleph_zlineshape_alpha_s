# Phase 4c Reference-Input Hadronic Plan

Session: `executor_4c_reference_input_20260525T`

## Scope

Execute only the human-approved Phase 4c reference-input hadronic check. The
strict independent ALEPH reproduction remains blocked. This pass will not
revive the v6 row-level mapping, D19 thrust, local lepton channels, local
`R_l`, local `Gamma_l`, local `N_nu`, local alpha-s, or final physics-result
claims.

The Phase 4c output is a full-data counterpart to the reviewed Phase 4b
reference-input package:

- full archived-data selected-yield accounting at the three scan aggregates;
- comparison of full selected-yield aggregates to the fixed-seed 10 percent
  yields and Phase 3 full-data expectations;
- a repeated published-reference ISR-convolved Breit-Wigner model-plumbing
  closure using published Table-21/reference cross sections and fixed published
  ALEPH `M_Z` and `Gamma_Z`;
- local generated-before candidate reported only as a full-data cross-check;
- explicit guards that the nominal fit is not an independent archived-data
  cross-section validation and not a final lineshape parameter measurement.

## Scripts

Add `phase4_inference/src/p4c_reference_input_observed.py`.

This script will:

1. Read the approved Phase 4b JSONs:
   `partial_hadronic_yields.json`,
   `hadronic_lineshape_scan_group_inputs.json`,
   `reference_input_hadronic_lineshape_fit.json`, and
   `hadronic_phase4b_scope_status.json`.
2. Read Phase 3 full selected-yield handoff
   `phase3_selection/outputs/hadronic_yields_corrected_scope.json`.
3. Rescan local archived data with the same hadronic selection semantics
   (`passesAll` and finite `Energy`, `Thrust`, `nParticle`,
   `nChargedHadrons`) and the same three scan-group definitions, without the
   fixed-seed partial mask.
4. Build full-data scan-group aggregate selected counts for `low_scan`,
   `peak` (including `near_peak_side`), and `high_scan`.
5. Compare full selected counts to:
   - Phase 3 full selected-yield expectations;
   - `10 *` the Phase 4b fixed-seed selected-yield aggregates, using binomial
     split pulls where applicable.
6. Recompute the local generated-before candidate cross sections using full
   selected yields and full published ALEPH luminosities. These values remain
   a cross-check only.
7. Reuse the reviewed Phase 4b leading-log ISR-convolved Breit-Wigner
   implementation and fixed published ALEPH `M_Z`/`Gamma_Z` references for:
   - a nominal published-reference closure fit;
   - a local generated-before full-data candidate cross-check fit.
8. Write:
   - `phase4_inference/4c_observed/outputs/results/full_hadronic_yields.json`;
   - `phase4_inference/4c_observed/outputs/results/reference_input_hadronic_lineshape_fit_full.json`;
   - `phase4_inference/4c_observed/outputs/results/hadronic_phase4c_scope_status.json`;
   - CSV companions where useful for review.

Add `phase4_inference/src/plot_p4c_reference_input_observed.py`.

This plotting script will read only Phase 4c JSON outputs and produce:

- `full_hadronic_yields_by_scan_group.{pdf,png}` comparing full selected
  yields, expected full yields, and 10 percent scaled yields;
- `full_vs_partial_hadronic_yield_ratio.{pdf,png}` showing full over
  10-percent-scaled selected-yield ratios with uncertainties;
- `reference_input_hadronic_lineshape_fit_full.{pdf,png}` overlaying the
  unchanged published-reference fit input, the Phase 4c local generated-before
  cross-check, and the ISR-convolved template.

Add `phase4_inference/src/check_observed_artifact.py`.

The checker will require all Phase 4c JSONs, figures, and
`INFERENCE_OBSERVED.md`; verify PDF and PNG pairs exist; enforce provenance
labels; reject final/local forbidden-result claims; require
`full_unblinding_performed=true` only within the reference-input hadronic
scope; require no count-derived luminosity; require no final `M_Z`,
`Gamma_Z`, `sigma0_had`, local `R_l`, local `N_nu`, local `Gamma_l`, or
alpha-s quote; and require the nominal closure to remain labelled as
published-reference/model-plumbing only.

Add `phase4_inference/src/write_inference_observed_reference_input.py`.

This artifact writer will render `INFERENCE_OBSERVED.md` from the Phase 4c
JSONs. It will include the standard sections: summary, method, results,
validation, open issues, and code reference. Every figure will have a
two-sentence caption and be referenced in the text.

## Figures And Captions

All figures will use `mplhep` CMS style, `ALEPH Open Data`, 10 x 10 inch
single-panel canvases, PDF and PNG outputs, no titles, no raw `ax.text`, no
numeric font sizes, and explicit uncertainties for derived ratios. The
captions will be stored in `phase4_inference/4c_observed/outputs/figure_captions.json`
and mirrored in `INFERENCE_OBSERVED.md`.

## Pixi Tasks

Add:

- `p4c-reference-input-observed`
- `p4c-reference-input-observed-plots`
- `p4c-artifact`
- `p4c-check`
- `p4c`

Append `p4c` to the `all` task after `p4b-check`. No `d19-thrust-downstream-gate`
task will be added to `all`.

## Verification

Run through Pixi only:

```bash
pixi run p4c
pixi run lint-plots
pixi run p4c-check
git diff --check
```

If a script-level smoke check is needed, use:

```bash
pixi run py -m py_compile phase4_inference/src/p4c_reference_input_observed.py \
  phase4_inference/src/plot_p4c_reference_input_observed.py \
  phase4_inference/src/write_inference_observed_reference_input.py \
  phase4_inference/src/check_observed_artifact.py
```

## Expected Residual Limitations

The strict independent ALEPH reproduction remains blocked. The nominal
Phase 4c fit remains a published-reference closure, not an archived-data
cross-section validation. The local generated-before candidate may quantify
the full-data selected-yield scale but cannot become a detector correction or
final cross-section validation. D19 thrust and all local lepton/`R_l`/`N_nu`/
alpha-s branches remain audit-only or blocked.
