# Phase 4b v7 Reference-Input Re-review -- Critical Reviewer

Session: `analysis_note_4b_v7_reference_input_rereview_20260525T`  
Artifact: `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v7.{md,pdf}`  
Commit reviewed: `165cde5d20bdbb40100bc49eaadd804e09b03e33`

## Verdict

**PASS for the focused corrected-contract re-review.** I find no Category A or
Category B blockers in the requested focus areas: tautology framing, diagonal
covariance labelling, ledger split, Table-21/reference use, constants
provenance, and forbidden-claim guards.

This is a narrow pass for the Phase 4b **reference-input hadronic** package. It
does not approve strict independent ALEPH reproduction, full unblinding, Phase
4c execution, final results, local lepton quantities, local `R_l`, local
`Gamma_l`, local `N_nu`, or local alpha-s.

## Evidence For Prior A/B Fixes

### Tautology / Independence Framing -- PASS

The note states the nominal fit is a published-reference closure, not an
independent archived-data validation: the abstract says the fitted vector is
published Table-21/reference cross sections and the result is "not an
independent archived data cross-section validation" (`ANALYSIS_NOTE_4b_v7.md`
lines 21-28). The focused artifact repeats the same contract (`REFERENCE_INPUT_HADRONIC_LINESHAPE_4B.md`
lines 9-12), and the JSON scope warning says the fit is a
"published-reference closure" and "not an independent archived-data
cross-section validation" (`reference_input_hadronic_lineshape_fit.json` lines
172-173).

The local generated-before candidate is explicitly kept as a failed/nonfinal
cross-check: the note quotes `55.8236/2`, `p=7.55e-13` and explains why the
published-reference inputs are used instead (`ANALYSIS_NOTE_4b_v7.md` lines
154-155). The focused artifact states the scale factors are published external
inputs and do not validate the local generated-before efficiency
(`REFERENCE_INPUT_HADRONIC_LINESHAPE_4B.md` lines 56-62).

### Diagonal Covariance Label -- PASS

The note labels the nominal covariance as "diagonal ref. uncertainties"
(`ANALYSIS_NOTE_4b_v7.md` line 124). The machine-readable fit uses
`"covariance_label": "diagonal published-reference cross-section uncertainties"`
and `"full_covariance_used": false` (`reference_input_hadronic_lineshape_fit.json`
lines 112-128). There is no hidden full-covariance claim for the nominal
published-reference closure.

### Ledger Split -- PASS

The note separates the ledgers: strict independent reproduction remains blocked
(`ANALYSIS_NOTE_4b_v7.md` lines 12-15), while the reference-input package is no
longer blocked by those strict-local criteria (`ANALYSIS_NOTE_4b_v7.md` lines
67-68). The executor artifact states the same split (`INFERENCE_PARTIAL.md`
lines 5-7 and 213-228).

The machine-readable ledger matches the corrected contract. The reference-input
ledger has `status: review_ready`, `human_gate_package_ready_after_panel_pass:
true`, and `phase4c_authorized: false` (`hadronic_phase4b_scope_status.json`
lines 205-212). The strict-independent ledger remains `status: blocked` with
`human_gate_package_ready: false` (`hadronic_phase4b_scope_status.json` lines
214-222). I do not classify the strict-independent blockers as failures of this
focused re-review because they are isolated in their own ledger as requested.

### Table-21 / Reference Use -- PASS

The executor artifact states Table 21 is used only as an explicit
published-reference input for the downscoped closure and that
`table21_used_for_calibration=false` remains serialized for retired strict-local
candidate comparisons (`INFERENCE_PARTIAL.md` line 265). The active validation
section states the nominal fit uses the three published reference cross
sections and is not an independent local cross-section validation
(`INFERENCE_PARTIAL.md` line 308).

The scope JSON guard has
`uses_published_reference_cross_sections_for_closure: true` and
`uses_table21_or_archive_fraction_for_correction: false`
(`hadronic_phase4b_scope_status.json` lines 50-51). The focused artifact also
states Table 21 is not used for tuning, calibration, period mapping, covariance
construction, or the retired v6 row-level fit (`REFERENCE_INPUT_HADRONIC_LINESHAPE_4B.md`
lines 72-74).

### Constants Provenance -- PASS

The AN cites CODATA 2018 for the leading-log radiator constants
(`ANALYSIS_NOTE_4b_v7.md` lines 111-113). The machine-readable model records
`alpha_em_0 = 0.0072973525692838015` and gives the CODATA 2018 provenance with
DOI for the inverse fine-structure constant and electron mass
(`reference_input_hadronic_lineshape_fit.json` lines 184-187). Fixed ALEPH
`M_Z = 91.1885 GeV` and `Gamma_Z = 2.4951 GeV` are recorded as published
external inputs in the fit JSON (`reference_input_hadronic_lineshape_fit.json`
lines 119-122) and in the AN summary table (`ANALYSIS_NOTE_4b_v7.md` lines
118-123).

### Number Consistency -- PASS

Spot checks against machine-readable output match the AN:

| Quantity | AN evidence | JSON evidence |
|---|---|---|
| Partial entries and fraction | 305,413 and 0.100115 (`ANALYSIS_NOTE_4b_v7.md` lines 75-76) | 305413 and 0.1001153868 (`hadronic_phase4b_scope_status.json` lines 63-64) |
| Partial selected count | 289,131 (`ANALYSIS_NOTE_4b_v7.md` lines 75-76) | 289131 (`hadronic_phase4b_scope_status.json` line 66) |
| Scan-group selected counts | 19,046, 12,443, 12,960, 244,682 (`ANALYSIS_NOTE_4b_v7.md` lines 81-84) | same counts (`hadronic_phase4b_scope_status.json` lines 71-105) |
| Nominal fit | 44.0908, 0.0316931, 4.04865/2, p=0.132083 (`ANALYSIS_NOTE_4b_v7.md` lines 118-123) | 44.0907578, 0.031693119, chi2=4.04865045, ndf=2, p=0.13208294 (`reference_input_hadronic_lineshape_fit.json` lines 112-128) |
| Scale factors | 0.970433, 0.959312, 1.00879 (`ANALYSIS_NOTE_4b_v7.md` lines 134-136) | same effective-reference corrections (`reference_input_hadronic_lineshape_fit.json` lines 26-46) |

No stale-number discrepancy above the Phase 4b 1% threshold was found in these
focused checks.

### Forbidden Claims And Authorization Guards -- PASS

The AN keeps prohibited quantities unauthorized in the change log
(`ANALYSIS_NOTE_4b_v7.md` lines 39-40) and repeats the human-gate boundary:
no Phase 4c, full unblinding, local lepton results, local `R_l`, local
`Gamma_l`, local `N_nu`, local alpha-s, or final physics results are authorized
(`ANALYSIS_NOTE_4b_v7.md` lines 172-181).

The fit JSON authorization block agrees: `final_physics_results_authorized`,
`full_unblinding_authorized`, `independent_aleph_reproduction`,
`independent_archived_data_cross_section_validation`, local lepton/width/alpha-s
authorizations, and `phase4c_authorized` are all false, while only
`published_reference_closure_result` and `reference_input_phase4b_validation_result`
are true (`reference_input_hadronic_lineshape_fit.json` lines 4-14).

The scope JSON global guards also keep `final_results_authorized: false`,
`full_unblinding_performed: false`, `phase4c_authorized: false`, and all local
physics-result quote flags false (`hadronic_phase4b_scope_status.json` lines
38-48).

## Regression Checklist

- Validation failures without remediation: **not triggered for this corrected
  contract.** The local generated-before candidate has a poor p-value
  (`7.552e-13`) but is explicitly demoted to a cross-check and not promoted as
  validation.
- Single systematic >80% of total: **not applicable** to the narrow
  published-reference closure; no systematic budget is claimed as final.
- GoF toy distribution inconsistent with observed chi2: **not applicable**; no
  GoF toys are claimed. The nominal closure has chi2/ndf `4.04865/2`, p
  `0.132083`.
- Flat-prior gate excluding >50% of bins: **not applicable**.
- Tautological comparison presented as independent validation: **not present**.
  The tautology/closure limitation is explicitly stated.
- Visually identical distributions that should be independent: **not found in
  this focused document/ledger review**.
- Result >30% from well-measured reference: **not a reported result**. The
  local generated-before candidate discrepancy is reported as a reason not to
  use the local candidate as a final efficiency.
- Binding strategy/decision commitments silently replaced: **not observed in
  the focused scope**; D19, D21, D7, D8, and related guards are stated in
  `INFERENCE_PARTIAL.md` lines 342-351.
- Fit chi2 identically zero: **no**. Nominal chi2 is `4.048650452985379`; the
  retired underconstrained candidate path remains excluded from the active
  reference-input package.

## Findings

No Category A findings.

No Category B findings.

No Category C findings requiring action before this focused re-review pass.
