# Phase 4b v7 Reference-Input Arbiter Verdict

Session: `analysis_note_4b_v7_reference_input_arbiter_20260525T`

Verdict: **PASS**

This is a pass for the corrected Phase 4b **reference-input hadronic** package
only. It is ready for the Phase 4b reference-input human gate. It does not
approve strict independent ALEPH reproduction, Phase 4c, full unblinding, final
physics results, local lepton quantities, local `R_l`, local `Gamma_l`, local
`N_nu`, or local alpha-s.

## Scope Ruling

The corrected contract is applied here:

- strict independent ALEPH reproduction remains blocked;
- the reference-input hadronic archived-data path is not blocked by strict-local
  missing inputs;
- the nominal lineshape fit may pass only as a published-reference
  cross-section/model-plumbing closure;
- the fit must not be presented as independent archived-data cross-section
  validation.

The current artifacts satisfy that contract. The AN states that the nominal fit
is a published-reference closure, fits published Table-21/reference cross
sections, uses diagonal published-reference uncertainties, and is not an
independent archived-data cross-section validation. The JSON authorization block
sets `independent_archived_data_cross_section_validation=false`,
`published_reference_closure_result=true`, and `phase4c_authorized=false`.

## Inputs Reviewed

- `agents/arbiter.md`
- `methodology/06-review.md`
- `methodology/03-phases.md`, Phase 4b content
- `conventions/extraction.md`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v7.pdf`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v7.md`
- `phase4_inference/4b_partial/outputs/INFERENCE_PARTIAL.md`
- `phase4_inference/4b_partial/outputs/REFERENCE_INPUT_HADRONIC_LINESHAPE_4B.md`
- `phase4_inference/4b_partial/outputs/results/hadronic_phase4b_scope_status.json`
- `phase4_inference/4b_partial/outputs/results/reference_input_hadronic_lineshape_fit.json`
- original v7 physics, critical, constructive, plot, and BibTeX reviews
- focused v7 reference-input physics, critical, constructive, plot, and BibTeX
  re-reviews

The compiled PDF was read with Poppler `pdftotext` through `pixi exec --spec
poppler`; it extracts as a seven-page PDF and contains the corrected contract
language.

## Independent Checks

- `pixi run p4b-check`: PASS.
- `pixi run lint-plots`: PASS, no plotting violations in 53 files.
- `ANALYSIS_NOTE_4b_v7.log` grep for `Overfull`, undefined references,
  citation warnings, LaTeX errors, fatal errors, and emergency stops: no
  matches.
- The PDF text includes the corrected statements that the nominal fit is a
  published-reference closure and not independent archived-data validation.
- The note's headline fit numbers match the JSON: ISR-template amplitude
  `44.0908 nb`, uncertainty `0.0316931 nb`, chi2/ndf `4.04865/2`, and
  `p = 0.132083`.

## Structured Adjudication Table

| # | Finding | Source | Their Cat | Final Cat | Rationale |
|---|---|---:|---:|---:|---|
| 1 | Nominal fit is tautological if presented as archived-data validation | Physics, Critical, Constructive | A/B | Resolved | The current AN and JSON now present the nominal fit as a published-reference cross-section/model-plumbing closure. The limitation is explicit: it is not independent archived-data cross-section validation and cannot test local normalization bias absorbed by effective reference factors. This is not a regression trigger because the tautology is no longer presented as independent validation. |
| 2 | Table-21/reference use and anti-tautology guards were misleading | Critical | A | Resolved | The current scope JSON records `uses_published_reference_cross_sections_for_closure=true`; the focused artifact states Table 21 is not used for tuning, calibration, period mapping, covariance construction, or the retired v6 row-level fit. The active use is an explicit published-reference closure input, not a local detector correction. |
| 3 | Nominal covariance described as full covariance despite diagonal uncertainties | Physics, Critical | B | Resolved | The AN table says `diagonal ref. uncertainties`; the JSON says `covariance_label = diagonal published-reference cross-section uncertainties` and `full_covariance_used=false` for the nominal closure. |
| 4 | Current-scope/readiness ledger mixed old strict-local blockers with the reference-input gate | Physics, Critical, Constructive | A/B | Resolved for approval; residual C cleanup only | The machine-readable artifact now has separate `reference_input_hadronic_validation` and `strict_independent_reproduction` ledgers. The reference-input ledger is `status=review_ready`, `human_gate_package_ready_after_panel_pass=true`, and `phase4c_authorized=false`. Some older strict-local status strings remain, but they are isolated by the dual-ledger framing and do not contradict the current human-gate boundary. |
| 5 | CODATA constants and ISR model constants lacked citable provenance | Critical, Constructive | A | Resolved | The AN cites `CODATA2018Constants`; the BibTeX re-review passes; the JSON records CODATA 2018 provenance and DOI for alpha(0) and electron mass. |
| 6 | Plot lint failed on bare-underscore labels | Constructive, Plot | A/B | Resolved | Focused plot re-review and arbiter check both find `pixi run lint-plots` passes with no violations. |
| 7 | PDF render had overfull vbox and hbox warnings | Plot, Critical, Constructive | A/B | Resolved | Focused plot/PDF re-review passes. Arbiter grep of the current v7 log finds no `Overfull` entries or undefined/citation warning matches. |
| 8 | Reference-input figure hid the tautology by overlapping reference-corrected and published points | Physics, Critical, Plot | C / implied by A | Resolved | The current figure includes the local generated-before candidate as a separate open-square cross-check and the caption states the fitted points are published reference inputs. |
| 9 | Effective correction factors needed clearer labels and uncertainty warning | Constructive | B | Resolved | The AN now labels them as effective Table-21/reference scale factors with reference-only uncertainty and states they are not reusable detector corrections and do not validate the local generated-before efficiency. |
| 10 | Near-peak-side aggregation was ambiguous | Constructive | C | Resolved | The AN states that `near peak side` is folded into the peak aggregate and gives `244,682 + 12,960 = 257,642`. |
| 11 | `Farhi1977Thrust` BibTeX title mismatch | BibTeX | A | Resolved | Focused BibTeX re-review passes; the local BibTeX title now matches DOI metadata. |
| 12 | Orphaned bibliography entries | BibTeX | C | C | The re-review records 11 orphaned entries as warnings only. They do not block Phase 4b because cited entries are present and valid. |

No Category A or Category B findings remain.

## Regression Checklist

- Validation test failures without three remediation attempts: **not
  triggered for the corrected package**. The local generated-before candidate
  has chi2/ndf `55.8236/2` and `p = 7.55e-13`, but it is explicitly a failed
  cross-check and is not promoted to validation. D19 thrust remains downscoped
  and legacy-audit only.
- Single systematic > 80% of total uncertainty: **not applicable**. No final
  systematic budget is claimed for this reference-input closure.
- GoF toy distribution inconsistent with observed chi2: **not applicable**. No
  GoF toys are claimed; the nominal one-parameter closure has chi2/ndf
  `4.04865/2`, `p = 0.132083`.
- Flat-prior gate excluding > 50% of bins: **not applicable**.
- Tautological comparison presented as validation: **not triggered**. The
  package explicitly labels the comparison as a published-reference closure and
  not independent validation.
- Visually identical distributions that should be independent: **not found**.
  The local generated-before candidate is separately shown as a cross-check.
- Result with > 30% relative deviation from a well-measured reference:
  **not triggered**. No independent local physics result is reported. The
  failed local candidate is used only to justify not promoting the local
  efficiency path.
- Binding commitments silently replaced: **not found in the corrected scope**.
  The package keeps D19/thrust, local lepton, local `R_l`, local `N_nu`, and
  alpha-s boundaries unauthorized.
- Fit chi2 identically zero: **not triggered**. The nominal closure chi2 is
  `4.048650452985379`, not zero.

## Human Gate Readiness

The package is ready for the **Phase 4b reference-input human gate**. The
human-gate question must remain narrow: whether the selected-yield accounting,
published-reference closure, and provenance contract are acceptable for the
corresponding Phase 4c full-data reference-input check.

Phase 4c, full unblinding, strict independent reproduction, and final physics
results remain unauthorized until explicit human approval.

Final verdict: **PASS**.
