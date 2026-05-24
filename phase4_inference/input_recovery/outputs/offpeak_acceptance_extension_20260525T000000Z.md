# Off-Peak Acceptance/Detector-MC Extension

Date: 2026-05-25 session label  
Session: `offpeak_acceptance_extension_20260525T000000Z`

This is a targeted Phase 4b input-recovery extension for the
`offpeak_acceptance_or_detector_mc` blocker. It does not run Phase 4b 10
percent validation, update analysis-note or PDF files, run local fits, derive
cross sections, use Table 21 or selected-count residuals for an acceptance
correction, or quote final physics results.

Process limitation: repository instructions require subagents to use
`model: "opus"`, but this API exposes no opus option. This execution cannot
claim opus compliance.

Interface limitation: no dedicated Read tool is exposed in this interface, and
`rg` is not installed. Required context was inspected with non-mutating
full-file shell fallbacks and Pixi-managed structured checks.

## Source Basis

| Source | Use |
| --- | --- |
| `prompt.md` | Corrected hadronic-only scope, exact provenance labels, and no-final-result guards. |
| `AGENTS.md` | Pixi, anti-circularity, phase-gate, provenance, and review requirements. |
| `phase4_inference/CLAUDE.md` | Phase 4 MC coverage and human-gate constraints. |
| `COMMITMENTS.md` | Binding D8, D11, D14, D16, D21, and six hadronic-lineshape blocker commitments. |
| `phase4_inference/4a_expected/outputs/HADRONIC_OFFPEAK_ACCEPTANCE.md` | Current off-peak acceptance contract and exact missing input request. |
| `phase4_inference/4a_expected/outputs/hadronic_offpeak_acceptance.json` | Machine-readable local coverage diagnostic and activation contract. |
| `phase4_inference/input_recovery/outputs/run_period_local_metadata.md` | Local data/MC inventory and peak-only MC energy metadata. |
| `phase4_inference/input_recovery/outputs/correction_background_applicability_extension_20260524T231945Z.md` and review | Prior reviewed finding that EP-99-104 and DPHEP/FCC context do not prove local compact denominator equivalence. |
| `phase4_inference/input_recovery/outputs/generated_efficiency_semantics_extension_20260524T232113Z.md` and review | Prior reviewed finding that local generated-before candidates are near-peak only. |
| `phase4_inference/4b_partial/outputs/PHASE4B_INPUT_RECOVERY_READINESS_ROLLUP_20260524T233406Z.md` and review | Readiness ledger keeping all six hadronic-lineshape blockers non-passing. |
| Orchestrator web triage supplied in this task | Public-search triage for ALEPH off-peak MC context, treated as published external context only. |
| `/sandbox/work/data` and `/sandbox/work/mc` | Local ROOT inventory for possible overlooked schema-matched detector MC. |

All machine-readable provenance labels are restricted to
`measured_from_archived_data`, `measured_from_MC`,
`published_external_input`, and `theory_input`.

## Evidence Evaluation

| Evidence class | Finding | Applicability status |
| --- | --- | --- |
| Local detector MC files | `/sandbox/work/mc` contains the 40 `LEP1MC1994_recons_aftercut-*.root` files already covered by prior artifacts. Pixi-managed `uproot` inspection confirms representative `t`, `tgen`, and `tgenBefore` trees carry `Energy = 91.199997` GeV only. | Peak-only local detector MC; not off-peak coverage. |
| Local data files | `/sandbox/work/data` contains off-peak data-side compact archives and one `Something.root` object with histogram key `H;1`, not a schema-matched detector-MC tree. | Off-peak data inventory only; not detector MC or correction. |
| Existing 4a off-peak contract | The current contract already records data metadata spanning off-peak energies and MC metadata at the peak only, with `missing_local_offpeak_mc=true` and `missing_schema_matched_acceptance_model=true`. | Contract remains valid. |
| EP-99-104 official context | EP-99-104 documents official ALEPH off-peak MC and energy-dependent efficiency context. The orchestrator web triage also found JETSET/DYMU, HERWIG/ARIADNE alternatives, weighted peak-MC checks against fully simulated peak±2, and <0.1 percent off-peak charged-track efficiency decrease. | Published external context only; not activated for the local compact archive. |
| DPHEP/FCC material | Prior reviewed input-recovery work found this material useful for preservation/subset validation but not sufficient to map local `recons_aftercut` files to official acceptance/correction denominators. | Not blocker-resolving. |
| Public/local schema-matched package | No public or local source evidence recovered in this extension supplies schema-matched compact `recons_aftercut` off-peak detector MC, uncertainty/covariance, and selection-equivalence. | Missing. |

## Strict Promotion Tests

| Required proof | Recovered? | Finding |
| --- | --- | --- |
| Off-peak detector-level MC in or convertible to the local compact `recons_aftercut` schema | no | Local MC inventory remains peak-only. No additional off-peak compact MC package was found. |
| Acceptance-versus-energy correction explicitly matched to the local compact aftercut schema | no | EP-99-104 official context is not a schema-matched correction package for these local files. |
| Selection-equivalence or closure between official ALEPH correction denominator and local compact aftercut flags | no | Prior reviewed correction/background work keeps denominator equivalence unproven. |
| Statistical and systematic uncertainties for the acceptance/correction | no | EP-99-104 context is not enough without local applicability and uncertainty propagation to the compact archive. |
| Covariance/correlation treatment across scan points | no | No off-peak acceptance covariance package was recovered. |
| Independence from Table 21, selected-count residuals, or final cross-section targets | yes | This extension does not use Table 21, selected counts, archive fractions, or residual agreement to infer acceptance. |

## Anti-Tautology And Authorization Guards

Table 21 was not used for acceptance, correction, tuning, luminosity,
calibration, or fit choices. Selected-count residuals and candidate
cross-section residuals were not used to infer acceptance.

| Guard | Value |
| --- | --- |
| `offpeak_acceptance_or_detector_mc.current_passes` | `false` |
| `table21_used_for_acceptance_or_correction` | `false` |
| `acceptance_inferred_from_selected_counts` | `false` |
| `acceptance_inferred_from_table21_residuals` | `false` |
| `cross_section_back_substitution_used` | `false` |
| `phase4b_execution_authorized` | `false` |
| `phase4b_10_percent_validation_authorized` | `false` |
| `ten_percent_validation_executed` | `false` |
| `analysis_note_updated` | `false` |
| `pdf_updated` | `false` |
| `human_gate_package_ready` | `false` |
| `phase4b_human_gate_authorized` | `false` |
| `phase4c_authorized` | `false` |
| `full_unblinding_authorized` | `false` |
| `full_unblinding_performed` | `false` |
| `final_results_authorized` | `false` |
| `cross_sections_authorized` | `false` |
| `cross_sections_derived` | `false` |
| `fits_authorized` | `false` |
| `local_fit_executed` | `false` |
| `local_R_l_authorized` | `false` |
| `local_N_nu_authorized` | `false` |
| `local_R_l_N_nu_authorized` | `false` |
| `alpha_s_authorized` | `false` |

## Blocker Verdict

`offpeak_acceptance_or_detector_mc.current_status = "STILL BLOCKED"`

`offpeak_acceptance_or_detector_mc.current_passes = false`

The extension did not recover the strict evidence needed to move the blocker
beyond `STILL BLOCKED`. EP-99-104 official off-peak MC context and DPHEP/FCC
preservation context remain useful published external context, but they do not
establish schema matching, uncertainty/covariance, and selection-equivalence
for the local compact `recons_aftercut` archive.

## Exact Missing Input Request

Please provide off-peak detector-level ALEPH hadronic MC samples or schema-matched acceptance-versus-energy corrections for the 1990-1995 Z-scan hadronic selection, explicitly applicable to the local compact `recons_aftercut` ROOT archive. The package must include the local schema/file mapping, generated-to-selected denominator definition, period/run mapping to ALEPH Table 4 rows, selection-equivalence or closure evidence for the local aftercut flags, correction central values by scan point or validated energy parameterization, statistical and systematic uncertainties, and the covariance/correlation treatment across scan points. If the official EP-99-104 off-peak MC or weighted peak-MC correction is intended to apply, provide the exact source or preservation package that connects those samples/corrections to the local compact aftercut archive.

## Machine-Readable Output

- `phase4_inference/input_recovery/outputs/offpeak_acceptance_extension_20260525T000000Z.json`

## Validation

Completed:

- `pixi run py -m json.tool phase4_inference/input_recovery/outputs/offpeak_acceptance_extension_20260525T000000Z.json`
- Pixi-managed custom guard check for blocker, anti-tautology, authorization, Table 21, and provenance-label requirements.
- `git diff --check`
