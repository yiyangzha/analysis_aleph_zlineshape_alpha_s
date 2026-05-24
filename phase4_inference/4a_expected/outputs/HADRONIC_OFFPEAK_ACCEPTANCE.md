# Hadronic Off-Peak Acceptance Coverage Contract

## Executive Status

This artifact reduces the off-peak acceptance-versus-energy blocker to a non-final coverage and applicability contract. It does not quote final corrected cross sections, final `M_Z`, `Gamma_Z`, or `sigma0_had`, and it does not activate an off-peak correction.

Process limitation: Repository instructions request subagents with model: "opus", but this spawn interface exposes no opus model override.

| Status | Value |
| --- | --- |
| `local_detector_mc_peak_only` | True |
| `published_offpeak_context_candidate` | True |
| `missing_local_offpeak_mc` | True |
| `missing_schema_matched_acceptance_model` | True |
| `blocked_for_final_cross_sections` | True |
| `preparation_component_source_traced` | True |

The preparation component that improved is source traceability: EP-99-104 explicitly documents ALEPH official-analysis off-peak MC and energy-dependent efficiency context. The blocker remains because no local or public source recovered in this pass proves that those official corrections are schema matched to the local compact aftercut archive with uncertainties and covariance.

## Local Coverage Diagnostic

The local data and MC coverage are compared only as a coverage diagnostic. Table 21 agreement, implied archive fractions, and selected-rate ratios are not used to infer an acceptance correction.

| Quantity | Value |
| --- | --- |
| Data energy metadata range GeV | 89.37799835205078 to 93.04399871826172 |
| Data rounded energy values | 301 |
| Data `t` entries | 3050610 |
| MC energy metadata range GeV | 91.19999694824219 to 91.19999694824219 |
| MC rounded energy values | 1 |
| MC `t` entries | 771597 |
| Published Table 4 rows | 27 |
| Table 4 rows with local candidate data assignment | 12 |
| Local off-peak Table 4 candidate rows | 4 |
| Coverage use | `diagnostic_only_not_a_correction` |

The decisive local fact is `local_detector_mc_peak_only`: the local detector-level MC has reconstructed energy metadata only at the peak value, while local data include off-peak scan energies. This is sufficient to keep scan-dependent detector acceptance corrections blocked unless an external schema-matched correction is supplied.

## Local Table 4 Coverage

| Table 4 row | sqrt(s) GeV | Local selected | Local data status | Local MC coverage | Fit status |
| --- | ---: | ---: | --- | --- | --- |
| 1992:lcal | 91.276 | 324135 | local_peak_or_near_peak_data_candidate_assignment | near_peak_detector_mc_candidate_only_not_period_or_schema_matched | blocked_for_final_cross_sections |
| 1992:sical | 91.27 | 198391 | local_peak_or_near_peak_data_candidate_assignment | near_peak_detector_mc_candidate_only_not_period_or_schema_matched | blocked_for_final_cross_sections |
| 1993:peak-pre-scan | 91.303 | 135619 | local_peak_or_near_peak_data_candidate_assignment | near_peak_detector_mc_candidate_only_not_period_or_schema_matched | blocked_for_final_cross_sections |
| 1993:peak-2 | 89.432 | 62981 | local_offpeak_data_candidate_assignment | missing_local_offpeak_mc | blocked_for_final_cross_sections |
| 1993:peak | 91.187 | 218880 | local_peak_or_near_peak_data_candidate_assignment | near_peak_detector_mc_candidate_only_not_period_or_schema_matched | blocked_for_final_cross_sections |
| 1993:peak+2 | 93.015 | 92576 | local_offpeak_data_candidate_assignment | missing_local_offpeak_mc | blocked_for_final_cross_sections |
| 1994:peak-no-sical | 91.219 | 360292 | local_peak_or_near_peak_data_candidate_assignment | near_peak_detector_mc_candidate_only_not_period_or_schema_matched | blocked_for_final_cross_sections |
| 1994:peak | 91.197 | 932875 | local_peak_or_near_peak_data_candidate_assignment | near_peak_detector_mc_candidate_only_not_period_or_schema_matched | blocked_for_final_cross_sections |
| 1995:peak-pre-scan | 91.293 | 209082 | local_peak_or_near_peak_data_candidate_assignment | near_peak_detector_mc_candidate_only_not_period_or_schema_matched | blocked_for_final_cross_sections |
| 1995:peak-2 | 89.44 | 60632 | local_offpeak_data_candidate_assignment | missing_local_offpeak_mc | blocked_for_final_cross_sections |
| 1995:peak | 91.282 | 196355 | local_peak_or_near_peak_data_candidate_assignment | near_peak_detector_mc_candidate_only_not_period_or_schema_matched | blocked_for_final_cross_sections |
| 1995:peak+2 | 92.968 | 97725 | local_offpeak_data_candidate_assignment | missing_local_offpeak_mc | blocked_for_final_cross_sections |

The rows above are candidate assignments from local year/energy metadata to published ALEPH Table 4 rows. They remain candidate assignments because official run-period boundaries, luminosity denominator semantics, and local archive sampling semantics are not locally recovered.

## Local Off-Peak Rows

| Table 4 row | sqrt(s) GeV | Local selected | MC blocker |
| --- | ---: | ---: | --- |
| 1993:peak-2 | 89.432 | 62981 | `missing_local_offpeak_mc` |
| 1993:peak+2 | 93.015 | 92576 | `missing_local_offpeak_mc` |
| 1995:peak-2 | 89.44 | 60632 | `missing_local_offpeak_mc` |
| 1995:peak+2 | 92.968 | 97725 | `missing_local_offpeak_mc` |

These off-peak data rows are useful for inventory and future validation. They do not become corrected cross-section inputs because the corresponding detector-level MC or validated acceptance-vs-energy correction is missing.

## EP-99-104 Off-Peak Context

| Claim | Source status | Local status |
| --- | --- | --- |
| ALEPH generated and fully simulated large hadronic MC samples, including peak and off-peak samples. | `published_offpeak_context_candidate` from EP-99-104 Section 6.2 | Not local compact-archive MC. |
| The official study used peak fully simulated MC weighted with off-peak kinematic-level MC and checked with fully simulated peak+2 and peak-2 samples. | `published_offpeak_context_candidate` from EP-99-104 Section 8.1/Fig. 5 context | Not activated because local schema equivalence is unproven. |
| The off-peak charged-track selection efficiency decrease is documented as <0.1%. | `published_offpeak_context_candidate` | Not applied to local aftercut yields. |

Source detail: This is evidence that ALEPH used off-peak MC/acceptance treatment in the official analysis. It is not an activated correction for the local compact aftercut archive because matching off-peak detector MC or selection-equivalence closure is not available locally.

## Activation Contract

An off-peak acceptance correction can become active only if all of the following are supplied:

- Off-peak detector-level MC is available in or convertible to the local compact aftercut ROOT schema, or an acceptance-versus-energy model is explicitly schema matched.
- The source proves selection-equivalence or closure between the official ALEPH correction denominator and the local compact aftercut denominator.
- The correction includes uncertainties and covariance/correlation semantics across scan points.
- The correction is independent of Table 21 agreement, implied archive fractions, or final cross-section targets.

The correction remains blocked if only the following are available:

- Peak-only local detector-level MC.
- Local off-peak data without matched off-peak detector-level MC.
- EP-99-104 official-analysis context without local compact-archive equivalence.
- Table 21 agreement, implied archive fractions, or selected-rate ratio diagnostics.

Current decision: `blocked_for_final_cross_sections`.

## Phase Transition Guards

| Guard | Value |
| --- | --- |
| `source_preparation_only` | true |
| `phase4b_authorized` | false |
| `phase4c_authorized` | false |
| `human_gate_package_ready` | false |
| `unblinding_authorized` | false |
| `final_results_authorized` | false |

This contract is source preparation only; it authorizes no Phase 4b, no Phase 4c, no human-gate/unblinding package, and no final results. Guard summary: source_preparation_only = true; phase4b_authorized = false; phase4c_authorized = false; human_gate_package_ready = false; unblinding_authorized = false; final_results_authorized = false.

## Exact External Source Request

Please provide off-peak detector-level ALEPH hadronic MC samples or schema-matched acceptance-versus-energy corrections for the 1990-1995 Z-scan hadronic selection, explicitly applicable to the local compact `recons_aftercut` ROOT archive. The package must include the local schema/file mapping, generated-to-selected denominator definition, period/run mapping to ALEPH Table 4 rows, selection-equivalence or closure evidence for the local aftercut flags, correction central values by scan point or validated energy parameterization, statistical and systematic uncertainties, and the covariance/correlation treatment across scan points. If the official EP-99-104 off-peak MC or weighted peak-MC correction is intended to apply, provide the exact source or preservation package that connects those samples/corrections to the local compact aftercut archive.

## Machine-Readable Output

- `phase4_inference/4a_expected/outputs/hadronic_offpeak_acceptance.json`

## Reproduction

```bash
pixi run py phase4_inference/src/p4a_hadronic_offpeak_acceptance.py
pixi run py -m json.tool phase4_inference/4a_expected/outputs/hadronic_offpeak_acceptance.json
```
