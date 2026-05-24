# Full-Fit Covariance Source-Recovery Extension

Artifact label: `full_covariance_extension_20260525T000000Z`  
Execution timestamp: 2026-05-24T23:50:20Z  
Scope: targeted Phase 4b input-recovery audit for `full_fit_covariance`

## Executive Status

`row_level_candidate_covariance_not_final_fit_covariance`

This extension found no new local, public, or source evidence that promotes
`full_fit_covariance` beyond
`row_level_candidate_covariance_not_final_fit_covariance`. Existing local
matrices and EP-99-104 transcriptions remain useful preparation inputs, but
they do not prove a final full covariance for accepted corrected cross-section
rows.

No Phase 4b 10 percent validation was run. No analysis-note markdown, TeX, or
PDF was created or modified. No local fit was run, no cross sections were
derived, no local `R_l` or `N_nu` was computed, no alpha-s result was quoted,
and no final physics result was produced.

## Process Limitations

- Repository instructions require analysis subagents to use `model: "opus"`,
  but this API exposes no opus option. This execution cannot claim opus
  compliance.
- This interface exposes no dedicated Read tool, and `rg` is unavailable.
  Required context was read with non-mutating full-file shell fallbacks.
- The required `offpeak_acceptance_extension_20260525T*.md` file appeared
  during this execution and was read before validation. This artifact uses
  `phase4_inference/input_recovery/outputs/offpeak_acceptance_extension_20260525T000000Z.md`
  plus the prior off-peak contract.

## Source Basis

| Evidence | Status used here |
| --- | --- |
| `phase4_inference/4a_expected/outputs/HADRONIC_COVARIANCE_CONTRACT.md` and matching JSON | Preparation selected-count, luminosity-statistical, luminosity-systematic, and inactive beam-energy candidate matrices only; no final covariance. |
| Ref. 41/ALEPH 99-086 recovery output and critical review | Bibliographic/source-existence evidence only; actual complementary covariance package not recovered. |
| Orchestrator web triage for `ALEPH 99-086 PHYSIC 99-033 covariance`, `ALEPH 99-086 pdf`, `PHYSIC 99-033 covariance`, and `Measurement of the Z Resonance Parameters ALEPH 99-086` | Found EP-99-104 and LAPP activity-report bibliographic existence evidence, not the actual covariance package. Treated as supporting negative/source-existence evidence only. |
| Period/luminosity mapping extension and critical review | Exact local period and luminosity-denominator mapping remains blocked. |
| Correction/background applicability extension and critical review | EP-99-104 Table 9 remains candidate-only for local compact aftercut files. |
| `phase4_inference/input_recovery/outputs/offpeak_acceptance_extension_20260525T000000Z.md` and prior off-peak acceptance contract | Local detector MC is peak-only; no schema-matched off-peak detector MC or acceptance correction was recovered; blocker remains `STILL BLOCKED`. |
| Phase 4b input-recovery readiness rollup and critical review | All six hadronic lineshape blockers remain non-passing; `full_fit_covariance` remains non-passing. |

## Ref. 41 / ALEPH 99-086 Recoverability

The actual ALEPH Ref. 41 package remains unrecovered. The earlier recovery
extension and critical review establish that ALEPH 99-086 / PHYSIC 99-033 is
bibliographically real and linked to the final ALEPH Z-resonance paper, but
they do not recover the package contents. The orchestrator's additional web
triage is consistent with that status: EP-99-104 and the LAPP activity report
confirm source existence, while searches did not surface the actual covariance
package or an equivalent official covariance.

This evidence cannot be used to construct or validate a final covariance. It
does not provide final cross-section/asymmetry systematic errors, final
correlation matrices, exact row mapping, correction/background applicability,
or local archive denominator semantics.

Updated Ref. 41 status:

`actual_ref41_package_recovered = false`

`equivalent_official_full_covariance_recovered = false`

## EP-99-104 Component Audit

| EP-99-104 evidence | What is source-proven | Why it does not pass final covariance |
| --- | --- | --- |
| Table 2 beam-energy covariance | A printed matrix for 1993-1995 centre-of-mass energy errors, with special rows for 1993 pre-scan, 1994 peak-no-sical, and 1995 pre-scan. | The transcription preserves an unresolved superscript-square convention. It is inactive as a numerical covariance and not propagated into accepted local corrected cross-section rows. |
| Table 4 data sample | Official luminosity-weighted energies, luminosities, statistical luminosity errors for measured rows, and indicative luminosity flags for selected rows. | Local compact files are still only nearest-energy candidates; official run boundaries, local denominator semantics, and treatment of indicative rows are not recovered. |
| Table 5 luminosity systematics | Source-level luminosity systematic uncertainties by detector/year group. | These are preparation inputs only until exact local row mapping and denominator applicability are proven. |
| Table 7 luminosity correlations | Nonzero luminosity systematic correlation coefficients between run-period groups. | Combined with Table 5, this supports a source-level preparation covariance, not the final local corrected-cross-section covariance. |
| Table 9 hadronic corrections/backgrounds | Official ALEPH hadronic selection efficiencies, background candidates, systematic uncertainties, and selected correlation statements. | The local compact archive is already an aftercut hadronic archive. Denominator equivalence, source-specific local background labels, local uncertainty propagation, and correction/background covariance are not source-proven. |

EP-99-104 Section 13.1 is important but not sufficient: it states the official
fit used an input error matrix including statistical errors, experimental
systematic errors and correlations, luminosity statistical/systematic errors,
LEP beam-energy uncertainties, and theory uncertainties for Bhabha inputs.
That is a final-fit covariance semantics statement, not the actual matrix for
the accepted local corrected-cross-section rows.

## Beam-Energy Table 2 Convention

`table2_beam_energy_convention_status = inactive_ambiguous_source_convention`

The current Table 2 transcription records the printed base numbers and a
superscript-square flag. Until the convention is resolved from a source or by
reviewed official package semantics, the beam-energy component cannot be
activated as a numerical covariance. A final covariance cannot omit this term
while still claiming parity with EP-99-104 Section 13.1, because beam-energy
uncertainties are explicitly part of the official fit input error matrix.

## Correction, Background, And Off-Peak Applicability

The reviewed correction/background extension keeps
`correction_background_applicability.current_passes=false`. Table 9 values are
published external-input candidates only. They do not prove local compact
denominator equivalence, source-specific tau/two-photon/Bhabha/muon/beam-gas/
cosmic background applicability, correction uncertainty propagation, or
correction/background covariance.

The new off-peak extension keeps off-peak acceptance blocked. Local data span
off-peak scan energies, but local detector-level MC is peak-only, and no
schema-matched acceptance-versus-energy correction with uncertainty and
covariance has been recovered. EP-99-104 official off-peak context remains
published external context only, not an activated local compact-archive
correction.

These gaps are fatal for final full covariance construction because the final
covariance would have to cover the accepted corrected cross-section rows after
corrections, backgrounds, off-peak acceptance, luminosity, and beam-energy
effects are all applied.

## Final Corrected-Cross-Section Covariance Constructability

The final corrected-cross-section covariance cannot be constructed from the
current evidence. The strict pass criteria are not met:

| Required proof | Status |
| --- | --- |
| All active covariance components identified and source-proven | Not met. Correction/background, off-peak acceptance, beam-energy convention, and Ref. 41/equivalent final covariance are incomplete. |
| Exact accepted-row mapping | Not met. Local compact files remain candidate-mapped by year/energy, not officially mapped by run-period/luminosity denominator. |
| Correction/background applicability | Not met. EP-99-104 Table 9 is candidate-only for the local compact aftercut denominator. |
| Off-peak applicability | Not met. Peak-only local detector MC and no schema-matched external correction. |
| Beam-energy convention | Not met. Table 2 numerical convention inactive pending source/review resolution. |
| Full covariance semantics for corrected local rows | Not met. EP-99-104 names official fit error-matrix classes but does not provide the final local row covariance matrix. |
| Final matrix construction and validation | Not performed. No final covariance was constructed, no final PSD validation was performed, and no condition number was validated. |
| Independent review of final full covariance | Not available. Existing reviews pass only scoped readiness/source-recovery artifacts with non-passing blockers. |

Preparation matrices and row-level candidate covariances therefore remain
preparation evidence only. They do not authorize Phase 4b execution or any
final fit product.

## Authorization Status

| Flag | Value |
| --- | --- |
| `phase4b_execution_authorized` | `false` |
| `phase4b_10_percent_validation_authorized` | `false` |
| `ten_percent_validation_executed` | `false` |
| `analysis_note_update_authorized` | `false` |
| `analysis_note_updated` | `false` |
| `pdf_update_authorized` | `false` |
| `pdf_updated` | `false` |
| `human_gate_authorized` | `false` |
| `human_gate_package_ready` | `false` |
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
| `local_alpha_s_authorized` | `false` |
| `alpha_s_authorized` | `false` |

## Anti-Circularity Status

`table21_used_for_covariance_or_calibration = false`

No covariance, luminosity, efficiency, correction, background, archive
fraction, acceptance factor, or calibration was inferred from EP-99-104 Table
21 or from selected-count residuals. Table 21 remains validation/context only.

## Blocker Verdict

`full_fit_covariance.current_status =
"row_level_candidate_covariance_not_final_fit_covariance"`

`full_fit_covariance.current_passes = false`

The next required evidence is still an official Ref. 41/ALEPH 99-086 covariance
package or equivalent reviewed source package that supplies the final
cross-section covariance semantics and matrices, exact accepted-row mapping,
correction/background/off-peak applicability, beam-energy convention, and
complete uncertainty propagation for local corrected cross-section rows.

## Machine-Readable Output

- `phase4_inference/input_recovery/outputs/full_covariance_extension_20260525T000000Z.json`
