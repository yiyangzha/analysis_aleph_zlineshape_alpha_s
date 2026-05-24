# Phase 4b Scope-Reopen Readiness

Date: 2026-05-24 UTC

This artifact translates the passed Phase 4a v5 scope-reopen status and the
Phase 4b v6 status/downscope package into acceptance criteria for a future
Phase 4b human-gate package. It is a readiness contract only. It does not run
10 percent data validation, does not create a human-gate package, does not
authorize Phase 4c or full unblinding, and does not quote any final or
full-data result.

## Authorization Status

| Flag | Value |
| --- | --- |
| `phase4b_execution_authorized` | `false` |
| `human_gate_package_ready` | `false` |
| `phase4c_authorized` | `false` |
| `final_results_authorized` | `false` |
| `full_unblinding_performed` | `false` |

Phase 4b execution remains blocked. A future Phase 4b package may only proceed
after all six blocker pass flags below are true in reviewed machine-readable
evidence, the package updates the analysis note and compiled PDF, the full
4-bot+bib Phase 4b review passes, and the human explicitly approves the gate.

## Current Scope Boundary

Authorized in this pass:

- Readiness planning.
- Acceptance-criteria aggregation.
- Guard checking.

Not authorized in this pass:

- Phase 4b execution or 10 percent data validation.
- Human-gate package preparation.
- Phase 4c or full unblinding.
- Final local hadronic lineshape parameters, local leptonic results, local
  `R_l`, local `Gamma_l`, local `N_nu`, or alpha-s.
- D19 revival, replacement event-shape measurement approval, or any final or
  full-data result.

## Provenance Contract

All future machine-readable inputs must use exactly one of these labels:

- `measured_from_archived_data`
- `measured_from_MC`
- `published_external_input`
- `theory_input`

Inputs with prose-only labels such as "archived data", "MC", "published
input", or "theory" are not acceptable for future readiness promotion.

## Table 21 Guard

Table 21 is validation-only. It cannot tune, calibrate, map luminosity, derive
efficiency, choose corrections, construct covariance, or enter the fit.
Agreement or disagreement with Table 21 may be used only as diagnostic
evidence after independent inputs are fixed.

Luminosity must not be derived from selected counts. Efficiency must not be
derived from selected counts or from Table 21 agreement.

## D19 And D22 Guard

D19 remains `unsupported_downscope_required`. Existing D19 failure diagnostics
are blocker evidence only and cannot be revived as an observed thrust result,
event-shape result, Phase 4b gate input, Phase 4c input, or alpha-s input.

D22 remains support-only with `approved_for_phase4a=false`. The current D22
inventory does not approve a replacement thrust, moment, restricted,
calibrated, or different event-shape measurement. Any replacement event-shape
measurement still requires a future fully specified Phase 1 addendum and
review before any Phase 4 use.

## Blocker Acceptance Criteria

| Blocker | Current status | Required evidence to unblock | Accepted provenance | Forbidden shortcuts | Passes now |
| --- | --- | --- | --- | --- | --- |
| `exact_local_period_and_luminosity_denominator_mapping` | `blocked_exact_mapping_not_recovered` | Reviewed official local run/subperiod to ALEPH Table 4 luminosity-denominator mapping; per-row accounting of included, excluded, ambiguous, and unmapped events; machine-readable artifact with `luminosity_derived_from_counts=false` and `table21_used_for_mapping_or_correction=false`; source trail for published luminosities and beam energies. | `measured_from_archived_data`, `published_external_input` | No count-derived luminosity; no Table 21 or archive-fraction mapping; no nearest-energy diagnostic assignment as final mapping; no final use of indicative luminosity rows. | `false` |
| `correction_background_applicability` | `candidate_only_not_activated` | Reviewed source-specific hadronic correction and background components applicable to the compact local archive; measured or cited uncertainty for every activated component; non-circular validation that corrections are not chosen from observed Table 21 residuals; machine-readable active/inactive correction ledger. | `measured_from_archived_data`, `measured_from_MC`, `published_external_input` | No Table 21 tuning or calibration; no candidate correction activation without applicability evidence; no arbitrary broad background variation in place of measured or cited uncertainties. | `false` |
| `full_generated_to_selected_efficiency` | `near_peak_generated_before_candidate_audited_not_scan_wide_final` | Reviewed generated-before denominator semantics; scan-wide efficiency or accepted acceptance-versus-energy correction with uncertainty and covariance; evidence that the efficiency applies to every accepted data period/energy row or a reviewed scope restriction; machine-readable artifact with `candidate_supports_scan_wide_final_efficiency=true`. | `measured_from_MC`, `published_external_input` | No efficiency from archived selected counts; no efficiency from Table 21; no single-energy near-peak MC efficiency as scan-wide final efficiency without energy-dependence evidence; no unreviewed `tgenBefore` semantics. | `false` |
| `offpeak_acceptance_or_detector_mc` | `STILL BLOCKED` | Recovered off-peak detector MC matching local archive conditions or cited acceptance-versus-energy correction; uncertainty and covariance across scan rows; coverage check for low, peak, and high scan regions; machine-readable active acceptance terms. | `measured_from_MC`, `published_external_input` | No peak-only MC extrapolation without uncertainty/covariance; no off-peak acceptance inferred from Table 21 residuals; no scan fit that ignores energy-dependent detector acceptance. | `false` |
| `full_fit_covariance` | `row_level_candidate_covariance_not_final_fit_covariance` | Full covariance matrix for accepted cross-section rows, including statistical, luminosity, beam-energy, efficiency, background, correction, acceptance, and model components; PSD and condition-number validation; per-component and total covariance outputs; proof of row/model consistency with the future fit. | `measured_from_archived_data`, `measured_from_MC`, `published_external_input`, `theory_input` | No candidate covariance as final covariance; no omitted active correlations; no diagonal-only goodness-of-fit when full covariance exists; no final fit quote from incomplete covariance. | `false` |
| `isr_convoluted_fit_implementation` | `reduced_toy_diagnostic_not_zfitter_equivalent` | Implemented ISR-convoluted Breit-Wigner or reviewed equivalent fit model with cited formulae/theory inputs; reference reproduction against ALEPH/LEP or cited benchmark before local 10 percent data use; fit-triviality, boundary, degeneracy, and goodness-of-fit checks with full covariance; machine-readable fit contract separating diagnostics from approval-path quantities. | `published_external_input`, `theory_input` | No reduced toy diagnostic as an ISR-convoluted measurement; no final parameters from Lorentzian or plumbing fits; no tuning to Table 21 or 10 percent residuals; no fit without reference reproduction and triviality checks. | `false` |

## Future Phase 4b Package Minimum Bar

A future Phase 4b human-gate package must include:

- Machine-readable evidence that all six blockers pass.
- A 10 percent fixed-seed data validation only after the blockers pass.
- A current analysis note markdown, TeX, and compiled PDF.
- Number consistency between the note and `results/*.json`.
- Full 4-bot+bib review with zero unresolved Category A or B findings.
- Human gate presentation of the compiled PDF and unblinding checklist.

If any blocker remains false, the package must remain a status/downscope
artifact and must not ask for human-gate approval.

## Next Action

`pause_for_external_inputs_or_targeted_blocker_resolution`

The current reviewed evidence keeps every blocker false. The next useful
work is targeted blocker resolution or external input recovery, not Phase 4b
execution.

## Machine-Readable Output

- `phase4_inference/4b_partial/outputs/results/phase4b_scope_reopen_readiness_20260524T.json`

## Code Reference

Check this readiness package with:

```bash
pixi run p4b-scope-reopen-readiness-check
```
