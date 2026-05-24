# Phase 4b Input-Recovery Readiness Extension

Date: 2026-05-24 UTC

This artifact incorporates the reviewed Ref. 41 recovery status and the
reviewed ZFITTER-equivalent source-recovery status into downstream Phase 4b
readiness. It is a readiness/status aggregation only. It does not execute
Phase 4b 10 percent validation, does not update the analysis note or compiled
PDF, does not prepare or present a human-gate package, does not authorize
Phase 4c or full unblinding, and does not quote any final or full-data result.

## Process Limitations

- Repository instructions require subagents to be spawned with
  `model: "opus"`, but this session's API does not expose an opus model
  option. This execution cannot claim opus compliance.
- No dedicated Read tool is exposed in this interface, and `rg` is unavailable.
  Required context was inspected with non-mutating full-file shell fallbacks.
- No scripts or figures were created for this readiness/status aggregation.

## Authorization Status

| Flag | Value |
| --- | --- |
| `phase4b_execution_authorized` | `false` |
| `ten_percent_validation_executed` | `false` |
| `analysis_note_updated` | `false` |
| `pdf_updated` | `false` |
| `human_gate_package_ready` | `false` |
| `phase4b_human_gate_authorized` | `false` |
| `phase4c_authorized` | `false` |
| `full_unblinding_performed` | `false` |
| `final_results_authorized` | `false` |
| `event_shape_measurement_path_open` | `false` |
| `alpha_s_authorized` | `false` |

The downstream status remains blocked for Phase 4b execution. No human gate is
authorized by this extension.

## Reviewed Evidence Incorporated

This extension cites the reviewed readiness and input-recovery evidence:

- `phase4_inference/4b_partial/outputs/PHASE4B_SCOPE_REOPEN_READINESS_20260524T.md`
- `phase4_inference/4b_partial/outputs/results/phase4b_scope_reopen_readiness_20260524T.json`
- `phase4_inference/4b_partial/outputs/PHASE4B_D22_READINESS_EXTENSION_20260524T.md`
- `phase4_inference/4b_partial/outputs/results/phase4b_d22_readiness_extension_20260524T.json`
- `phase4_inference/input_recovery/outputs/ref41_period_covariance_recovery_20260524T.md`
- `phase4_inference/input_recovery/outputs/ref41_period_covariance_recovery_20260524T.json`
- `phase4_inference/input_recovery/review/critical/ref41_period_covariance_recovery_critical_review_20260524T.md`
- `phase4_inference/input_recovery/outputs/zfitter_equivalent_source_recovery_20260524T.md`
- `phase4_inference/input_recovery/outputs/zfitter_equivalent_source_recovery_20260524T.json`
- `phase4_inference/input_recovery/review/critical/zfitter_equivalent_source_recovery_critical_review_20260524T.md`

## D22 Event-Shape Status

The reviewed D22 support scan found no replacement event-shape candidate
passing the support gates. The event-shape path remains closed downstream.
D19 remains `unsupported_downscope_required`, and no D22 replacement
event-shape measurement is open for Phase 4b, Phase 4c, final event-shape
results, or alpha-s.

## Ref. 41 Recovery Status

The Ref. 41 / ALEPH 99-086 / PHYSIC 99-033 recovery pass strengthened
bibliographic source-existence evidence, but it did not recover the actual
complementary covariance/run-period package or an equivalent official package.
The exact period/luminosity mapping and full covariance blockers therefore
remain non-passing. Bibliographic evidence is recorded as source-existence
evidence only and is not blocker-resolving.

Ref. 41 package recovery booleans remain false:

| Recovery flag | Value |
| --- | --- |
| `actual_ref41_complementary_covariance_package_recovered` | `false` |
| `equivalent_official_covariance_run_period_package_recovered` | `false` |
| `official_exact_run_period_mapping_recovered` | `false` |
| `official_luminosity_denominator_mapping_recovered` | `false` |
| `local_archive_runno_namespace_or_conversion_recovered` | `false` |

## ZFITTER-Equivalent Source-Recovery Status

The ZFITTER/TOPAZ0/DIZET source-recovery pass found official or recoverable
source candidates. It did not acquire, build, benchmark, review, or activate
any implementation. The `isr_convoluted_fit_implementation` status is updated
to `source_candidates_found_not_activated`, but the blocker remains
non-passing.

Activation remains blocked until code is acquired under reviewed access and
licence terms, built through pixi-managed tooling, benchmarked against cited
ALEPH/LEP/ZFITTER/TOPAZ0/DIZET references, checked for ALEPH ZFITTER 6.10
compatibility, reviewed, and connected to full-covariance non-circular inputs.

## Hadronic Lineshape Blocker Ledger

All six hadronic lineshape blockers remain non-passing.

| Blocker | Current status | Current passes |
| --- | --- | --- |
| `exact_local_period_and_luminosity_denominator_mapping` | `blocked_exact_mapping_not_recovered` | `false` |
| `correction_background_applicability` | `candidate_only_not_activated` | `false` |
| `full_generated_to_selected_efficiency` | `near_peak_generated_before_candidate_audited_not_scan_wide_final` | `false` |
| `offpeak_acceptance_or_detector_mc` | `STILL BLOCKED` | `false` |
| `full_fit_covariance` | `row_level_candidate_covariance_not_final_fit_covariance` | `false` |
| `isr_convoluted_fit_implementation` | `source_candidates_found_not_activated` | `false` |

The controlling future Phase 4b minimum bar is unchanged: all six blockers
must pass in reviewed machine-readable evidence before any 10 percent data
validation package, analysis-note/PDF update, Phase 4b review, or human-gate
presentation can proceed.

## Next Action

`pause_for_external_inputs_or_targeted_blocker_resolution`

The next useful work remains targeted blocker resolution or external input
recovery. This extension does not authorize Phase 4b execution, 10 percent
data validation, analysis-note/PDF updates, human-gate presentation, Phase 4c,
full unblinding, final hadronic lineshape results, event-shape results, local
lepton results, local `R_l`, local `Gamma_l`, local `N_nu`, or alpha-s.

## Machine-Readable Output

- `phase4_inference/4b_partial/outputs/results/phase4b_input_recovery_readiness_extension_20260524T221920Z.json`
