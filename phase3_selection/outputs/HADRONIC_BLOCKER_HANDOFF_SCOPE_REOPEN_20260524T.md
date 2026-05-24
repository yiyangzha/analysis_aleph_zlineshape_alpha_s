# Phase 3 Scope-Reopen Hadronic Blocker Handoff

This artifact is additive and non-destructive. It does not overwrite prior Phase 3 selection artifacts and does not authorize the Phase 4b human gate, Phase 4c, full unblinding, final lineshape parameters, event-shape measurements, or alpha-s.

Luminosity is not derived from selected counts. Table 21 is not used for period mapping, correction, calibration, or tuning. Local selected yields are inventory only until official run-boundary-to-luminosity-denominator mapping is recovered.

## Blocker Summary

| Blocker | Status | Owner | Phase 3 contribution |
| --- | --- | --- | --- |
| exact_local_period_and_luminosity_denominator_mapping | period_lumi_mapping_blocked | Phase 3 plus external source recovery | Full archived selected-yield inventory and diagnostic same-year nearest published-row assignment; final denominator use remains excluded without official run-boundary mapping. |
| correction_background_applicability | correction_background_applicability_blocked | Phase 4 input recovery | Phase 3 provides selected-yield provenance and no-Table-21-calibration guard only. |
| full_generated_to_selected_efficiency | generated_to_selected_efficiency_blocked | Phase 3 plus external semantic review | Local MC generated-before candidate denominator inventory and semantics audit. |
| offpeak_acceptance_or_detector_mc | offpeak_acceptance_blocked | Phase 4 input recovery | Phase 3 confirms local MC reconstructed energy coverage is peak-only. |
| full_fit_covariance | fit_covariance_blocked | Phase 4 expected inference | Phase 3 provides count and candidate-efficiency inputs only, not a final covariance. |
| isr_convoluted_fit_implementation | isr_fit_contract_blocked | Phase 4 expected inference | No Phase 3 implementation ownership; Phase 3 only preserves non-final handoff status. |

## Period And Luminosity Mapping

Status: `period_lumi_mapping_blocked`.

| Quantity | Value |
| --- | --- |
| local selected count | 2,889,543 |
| excluded from final denominator use | 2,889,543 |
| diagnostic candidate rows | 12 |
| official run-boundary mapping recovered | False |

Every local selected event is excluded from final denominator use in this Phase 3 handoff because official run-boundary mapping is not recovered. The nearest-energy assignment is retained only as diagnostic inventory for downstream source recovery.

## Generated-To-Selected Efficiency

Status: `generated_to_selected_efficiency_blocked`.

| Quantity | Value |
| --- | --- |
| candidate | generated_before_to_reconstructed_selected_efficiency_candidate |
| efficiency | 0.750698 |
| numerator | 731,006 |
| denominator | 973,769 |
| scan-wide final support | False |

The generated-before candidate is measured from local MC and remains blocked for final scan-wide use until denominator semantics and scan-wide applicability are reviewed.

## Machine-Readable Outputs

- `phase3_selection/outputs/hadronic_blocker_handoff_scope_reopen.json`
- `phase3_selection/outputs/hadronic_period_luminosity_map.json`
- `phase3_selection/outputs/hadronic_generated_to_selected_efficiency.json`
