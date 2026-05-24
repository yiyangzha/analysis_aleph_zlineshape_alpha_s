# Hadronic Lineshape Covariance Contract

## Executive Status

`partial_covariance_contract_recovered_not_fit_ready`.

This artifact is a non-final covariance contract for the hadronic-only ALEPH Z-lineshape preparation branch. It does not quote or fit final `M_Z`, `Gamma_Z`, or `sigma0_had`, does not construct a final fit covariance, and does not unblock final results.

Process limitation: repository instructions request subagents with `model: "opus"`, but this spawn interface exposes no opus override. Tooling limitation: no dedicated Read tool is exposed here, and `rg` is unavailable locally.

## Source Basis

| Source | Use |
| --- | --- |
| ALEPH EP-99-104 Tables 2, 4, 5, 6, 7, 9 and Section 13 | Published external covariance and correction candidates transcribed in `phase4_inference/src/aleph_ep_99_104_inputs.py`. |
| `hadronic_lineshape_input_table.json` | Local archived selected-count assignments and per-row non-final blocking status. |
| Run-period source/local metadata recovery artifacts | Missing period mapping, local archive semantics, and Ref. 41 status. |
| `COMMITMENTS.md` and Phase 1 strategy | Binding anti-circularity and no-final-fit guards. |

## Readiness Table

| Component | Status | Implication |
| --- | --- | --- |
| `archived_selected_count_statistical_covariance` | `active_preparation_component` | usable as selected-count preparation input only |
| `table4_luminosity_statistical_covariance` | `active_preparation_component` | usable as published-luminosity statistical preparation input only |
| `table5_7_luminosity_systematic_period_relative_covariance` | `active_preparation_component` | usable as source-level luminosity systematic preparation input only |
| `table2_beam_energy_printed_base_matrix` | `inactive_ambiguous_source_convention` | inactive until printed Table 2 convention is resolved |
| `hadronic_correction_background_covariance` | `missing_required_source` | blocks corrected cross sections and final fitting |
| `aleph_ref41_full_covariance_package` | `missing_required_source` | blocks final published-covariance parity and final fitting |
| `final_corrected_cross_section_covariance` | `missing_required_source` | not constructed; requires active corrections, backgrounds, beam-energy convention, luminosity propagation, and Ref. 41 or equivalent |
| `leptonic_channel_covariance` | `not_applicable_current_scope` | outside current hadronic-only continuation scope and blocked by local archive content |
| `table21_archive_fraction_or_scale_calibration` | `not_applicable_current_scope` | forbidden by anti-circularity guard; Table 21 agreement is not used as a correction or covariance source |

## Matrix Summaries

| Component | Status | Dimensions | Validation |
| --- | --- | --- | --- |
| archived_selected_count_statistical_covariance | active_preparation_component | 12x12 | selected_event_count_squared; PSD=True |
| table4_luminosity_statistical_covariance | active_preparation_component | 25x25 | (nb^-1)^2; PSD=True |
| table5_7_luminosity_systematic_period_relative_covariance | active_preparation_component | 7x7 | relative_(DeltaL_over_L)^2; PSD=True |
| table2_beam_energy_printed_base_matrix | inactive_ambiguous_source_convention | 7x7 | printed_base_numbers_with_unresolved_MeV^2_superscript_square_convention; PSD=not_evaluated_for_inactive_or_non_covariance_source |
| hadronic_correction_background_covariance | missing_required_source | not constructed | not_constructed_missing_required_source |
| aleph_ref41_full_covariance_package | missing_required_source | not constructed | not_constructed_missing_required_source |

## Component Inventory

### Statistical Selected Counts

The selected-count covariance is active only as a preparation component for local archived rows with selected-yield assignments. It is diagonal in selected-event-count units and is not a corrected cross-section covariance.

### Luminosity Statistical

The Table 4 luminosity statistical covariance is active only for measured luminosity rows with printed statistical errors. Rows whose luminosity status is `indicative_from_selected_hadrons` remain inactive for final fitting.

### Luminosity Systematic Correlations

ALEPH Tables 5 and 7 support a source-level period-group relative covariance. This is useful for preparation, but propagation to final local scan rows remains non-final until exact run-period boundaries, local archive denominator semantics, and indicative-row treatment are recovered.

### Beam Energy

The Table 2 printed-base matrix is preserved but inactive. The current transcription explicitly records an unresolved superscript-square convention, so no numerical beam-energy covariance is activated and no PSD forcing is performed.

### Corrections, Backgrounds, and Ref. 41

ALEPH Table 9 provides official correction and background candidates, including combined systematic correlation information, but local compact-aftercut applicability is not established. The Ref. 41 full cross-section/asymmetry covariance package remains missing and is still required for a final fit covariance.

## Remaining Blockers

- ALEPH Ref. 41 complementary covariance/source package remains unrecovered.
- Exact official run-period boundaries and local archive sampling/denominator semantics remain unrecovered.
- The ALEPH Table 2 beam-energy printed-base convention is not activated as a numerical covariance.
- EP-99-104 Table 9 correction/background candidates are not proven applicable to the local compact aftercut archive.
- Off-peak detector correction or acceptance covariance matched to the local compact archive is missing.
- An ISR-convoluted Breit-Wigner model has not been implemented against non-circular corrected cross sections.

## External Request Deltas

- Provide ALEPH Ref. 41 / ALEPH 99-086 / PHYSIC 99-033 complementary cross-section/asymmetry covariance package or an equivalent official archive copy.
- Provide official ALEPH 1990-1995 Z-scan run-period mapping, run ranges, luminosity-row membership, and treatment of indicative rows.
- Provide documentation for local selected hadronic ROOT files connecting RunNo, file names, Energy metadata, period labels, luminosity denominators, and any sampling/prescale semantics.
- Provide selection-equivalence or closure documentation establishing whether EP-99-104 Table 9 corrections apply to the local aftercut ROOT files, with uncertainty and covariance treatment.
- Resolve the Table 2 superscript-square convention for beam-energy covariance activation.

## Final-Fit Statement

This contract activates only preparation-level selected-count and luminosity source matrices. It does not unblock final corrected cross sections, final fit covariance, or final M_Z/Gamma_Z/sigma0_had results.

## Machine-Readable Output

- `phase4_inference/4a_expected/outputs/hadronic_covariance_contract.json`

## Reproduction

```bash
pixi run p4a-hadronic-covariance-contract
```
