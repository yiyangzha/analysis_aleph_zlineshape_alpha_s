# Phase 4a Expected-Results Scope-Reopen Status Extension

Date: 2026-05-24 UTC

This is a non-destructive Phase 4a expected-results/status extension after the
reviewed Phase 1 scope-reopen addendum and reviewed Phase 3 scope-reopen
handoff. It prepares the hadronic lineshape blocker-resolution path for review
and downstream note writing. It is not a Phase 4b human-gate package and does
not authorize Phase 4c, full unblinding, or any final physics result.

## Summary

The reviewed Phase 3 handoff keeps the hadronic lineshape branch active only
as a preparation and blocker-resolution path. It does not provide the exact
local period/luminosity denominator mapping or final generated-to-selected
efficiency needed for corrected scan cross sections. Phase 4-owned blockers
for correction/background applicability, off-peak acceptance, full fit
covariance, and an ISR-convoluted fit implementation also remain unresolved.

## Authorization Flags

| Flag | Value |
| --- | --- |
| `human_gate_package_ready` | `false` |
| `phase4c_authorized` | `false` |
| `final_results_authorized` | `false` |
| `full_unblinding_performed` | `false` |

## Hadronic Lineshape Blocker Status

| Blocker | Phase 3 status | Phase 4b v6 status | Phase 4a scope-reopen outcome |
| --- | --- | --- | --- |
| exact_local_period_and_luminosity_denominator_mapping | `period_lumi_mapping_blocked` | `blocked_exact_mapping_not_recovered` | blocked; no human gate or final result |
| correction_background_applicability | `correction_background_applicability_blocked` | `candidate_only_not_activated` | blocked; no human gate or final result |
| full_generated_to_selected_efficiency | `generated_to_selected_efficiency_blocked` | `near_peak_generated_before_candidate_audited_not_scan_wide_final` | blocked; no human gate or final result |
| offpeak_acceptance_or_detector_mc | `offpeak_acceptance_blocked` | `STILL BLOCKED` | blocked; no human gate or final result |
| full_fit_covariance | `fit_covariance_blocked` | `row_level_candidate_covariance_not_final_fit_covariance` | blocked; no human gate or final result |
| isr_convoluted_fit_implementation | `isr_fit_contract_blocked` | `reduced_toy_diagnostic_not_zfitter_equivalent` | blocked; no human gate or final result |

Table 21 remains validation-only. It is not used to tune, calibrate, map
luminosity, derive efficiency, choose corrections, or fit. Luminosity is not
derived from selected counts.

## D19 And D22 Status

The current D19 implementation remains `unsupported_downscope_required`.
Existing D19 failure diagnostics are blocker evidence only and are not
reported as an event-shape result.

D22 replacement event-shape work remains support-only. The support inventory
has `approved_for_phase4a=false`, no replacement event-shape measurement is
approved, and any replacement event-shape measurement requires a future fully
specified Phase 1 addendum and review before Phase 4 use.

## Blocked Local Branches

Independent local electron, muon, and tau channels remain blocked by the
hadronic-aftercut archive. Therefore local `R_l`, local `Gamma_l`, local
`N_nu`, and local `R_l` alpha-s remain blocked and are not quoted here.

## Provenance Labels

New machine-readable outputs use only the required provenance labels:
`measured_from_archived_data`, `measured_from_MC`,
`published_external_input`, and `theory_input`.

## Outputs

- `phase4_inference/4a_expected/outputs/results/phase4a_scope_reopen_status_20260524T.json`
- `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED_SCOPE_REOPEN_20260524T.md`

## Code Reference

Reproduce this status package with:

```bash
pixi run p4a-scope-reopen-status
pixi run p4a-scope-reopen-check
```
