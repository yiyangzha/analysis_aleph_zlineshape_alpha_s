# Reference-Input Phase 4b Contract

Session: `reference_input_contract_20260525Trefinput`

## Summary Verdict

The previous Phase 4b blockers are real only for the strict independent ALEPH
reproduction contract. They are not hard blockers for the corrected
reference-input hadronic archived-data analysis.

The active Phase 4b path is now a three-energy-point reference-input hadronic
validation:

- selected hadronic yields from local archived data;
- three scan-point luminosities, corrections, backgrounds, acceptance inputs,
  and covariance assumptions from published ALEPH/LEP reference material;
- local MC only where appropriate for hadronic selection and thrust validation;
- an ISR-convoluted Breit-Wigner fit to the three reference-input hadronic
  cross sections;
- all results labelled as reference-input validation, not an independent ALEPH
  official reproduction.

The v6 row-level candidate fit is retired for this active path. Its row-level
period/luminosity mapping is not validated, and the large Table 21 pulls show
that trying to force that mapping to pass is the wrong objective.

## Two Ledgers

| Ledger | Status | Consequence |
|---|---|---|
| Strict independent ALEPH reproduction | Still blocked | Missing exact local denominator mapping, off-peak detector MC, full locally constructable covariance, and local lepton channels still prevent an official-style independent reproduction. |
| Reference-input hadronic archived-data validation | Not blocked | Missing luminosity, correction, background, acceptance, and covariance inputs may be supplied from published ALEPH/LEP reference results with explicit provenance. |

## Provenance Contract

Only these provenance labels are allowed:

- `measured_from_archived_data`
- `measured_from_MC`
- `published_external_input`
- `theory_input`

Local archived selected hadronic yields must be labelled
`measured_from_archived_data`. Local MC checks and local MC-derived validation
quantities must be labelled `measured_from_MC`. Published ALEPH/LEP
luminosities, corrections, backgrounds, acceptances, cross-section inputs, and
covariance components must be labelled `published_external_input`. ISR,
Breit-Wigner, and QCD conversion ingredients must be labelled `theory_input`.

## Reclassified Blocker Ledger

| Prior v6 blocker | Strict independent reproduction | Reference-input three-point path |
|---|---|---|
| `exact_local_period_and_luminosity_denominator_mapping` | Hard blocker. Exact local row-level period and luminosity-denominator mapping remains unrecovered. | Limitation/provenance note. Do not use the row-level mapping. Use three scan-point grouping with published ALEPH luminosities as `published_external_input`. |
| `correction_background_applicability` | Hard blocker for local independent correction/background derivation. | Limitation/provenance note. Use published/reference hadronic correction and background inputs as `published_external_input`; document that they are not locally derived. |
| `full_generated_to_selected_efficiency` | Hard blocker for a fully local generated-to-selected efficiency. | Limitation/provenance note. Use local MC only for appropriate hadronic selection/thrust checks; use published/reference correction inputs for the hadronic lineshape normalization where needed. |
| `offpeak_acceptance_or_detector_mc` | Hard blocker for local scan-dependent detector correction. | Limitation/provenance note. Use published ALEPH off-peak acceptance/correction treatment as `published_external_input`; do not claim local off-peak detector MC coverage. |
| `full_fit_covariance` | Hard blocker for a locally constructed official covariance. | Limitation/provenance note. Use published ALEPH/LEP covariance or reference uncertainties/correlations as `published_external_input`; document any approximation in the 4b package. |
| `isr_convoluted_fit_implementation` | Hard blocker for exact local ZFITTER/TOPAZ0-style reproduction. | Active requirement for the reference-input validation. Implement an ISR-convoluted Breit-Wigner fit with cited theory inputs and label model pieces `theory_input`; benchmark against published/reference values without claiming exact ALEPH software reproduction. |

## Hard Guards

- No luminosity may be derived from selected event counts.
- Do not use Table 21 to tune, calibrate, force period mapping, construct a
  local covariance, or make the v6 row-level candidate fit pass.
- Published Table 21/reference results may be used only as explicitly labelled
  published external reference inputs or validation targets.
- Do not fabricate e, mu, or tau local channels.
- Do not claim local `R_l`, local `Gamma_l`, local `N_nu`, local `alpha_s`, or
  independent local lepton-channel measurements.
- Do not treat this contract alone as Phase 4c or full-unblinding
  authorization.

## Thrust Boundary

The prior D19 thrust path remains unsupported for a final local alpha-s claim.
The corrected Phase 4b may still proceed with local-data/local-MC thrust
validation where the observable, selection, and correction are explicitly
documented and reviewed. Any thrust output must remain a validation/support
result unless a reviewed downstream artifact authorizes a final thrust-based
alpha-s extraction.

## Evidence Paths

- `prompt.md`
- `COMMITMENTS.md`
- `phase4_inference/CLAUDE.md`
- `phase3_selection/outputs/hadronic_yields_corrected_scope.json`
- `phase4_inference/4a_expected/outputs/aleph_ep_99_104_inputs.json`
- `phase4_inference/4a_expected/outputs/hadronic_lineshape_input_table.json`
- `phase4_inference/4b_partial/outputs/results/phase4b_input_recovery_readiness_rollup_20260525T0125Z.json`
- `phase4_inference/input_recovery/outputs/ref41_covariance_package_recovery_20260525T.json`
- `phase4_inference/input_recovery/review/critical/ref41_covariance_package_recovery_rereview_critical_review_20260525T.md`
- `phase4_inference/input_recovery/outputs/isr_activation_build_benchmark_20260525T.json`
- `phase4_inference/input_recovery/review/critical/isr_activation_build_benchmark_critical_review_20260525T.md`
- `phase4_inference/input_recovery/outputs/period_luminosity_mapping_extension_20260525T0145Z.json`
- `phase4_inference/input_recovery/review/critical/period_luminosity_mapping_extension_critical_review_20260525T0145Z.md`
- `phase4_inference/input_recovery/outputs/edm4hep_minidst_schema_bridge_20260525T0205Z.json`
- `phase4_inference/input_recovery/review/critical/edm4hep_minidst_schema_bridge_critical_review_20260525T0205Z.md`

## Authorization

This contract authorizes preparation and review of the reference-input Phase 4b
10 percent validation package. It does not itself produce the 10 percent
result, analysis-note update, compiled PDF, human-gate package, Phase 4c result,
or final physics result.
