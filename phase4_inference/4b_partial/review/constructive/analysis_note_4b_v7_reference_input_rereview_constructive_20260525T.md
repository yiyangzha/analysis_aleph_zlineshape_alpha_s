# Phase 4b v7 Reference-Input Focused Constructive Rereview

Reviewer: constructive  
Date: 2026-05-25 UTC  
Role definition used: `/sandbox/work/jfc/src/agents/constructive_reviewer.md`  
Package commit: `165cde5`  

## Verdict

**CONSTRUCTIVE PASS for the corrected reference-input Phase 4b human-gate package.**

I find no Category A or B approval-quality issues in the corrected v7 package
under the corrected contract:

- Strict independent ALEPH reproduction blockers remain strict-only blockers.
- The reference-input hadronic path may proceed with explicit published-input
  provenance.
- The selected-yield accounting is local.
- The nominal fit is clearly a published-reference closure, not an independent
  archived-data cross-section validation.
- The local generated-before candidate is shown to fail as independent
  cross-section support.
- Phase 4c, full unblinding, local lepton quantities, alpha-s, and final
  physics results remain unauthorized.

This pass does **not** approve strict independent reproduction, Phase 4c, full
unblinding, or final results.

## Files Read

Full-file reads were used for the requested text artifacts. The compiled PDF
was read by decoding the full PDF byte stream and extracting all seven page
content streams because `pdftotext`, `pdfinfo`, `mutool`, `qpdf`, and
Ghostscript were not available in the environment.

- `/sandbox/work/jfc/src/agents/constructive_reviewer.md`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v7.pdf`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v7.md`
- `phase4_inference/4b_partial/outputs/INFERENCE_PARTIAL.md`
- `phase4_inference/4b_partial/outputs/REFERENCE_INPUT_HADRONIC_LINESHAPE_4B.md`
- `phase4_inference/4b_partial/review/constructive/analysis_note_4b_v7_constructive_review_20260525T.md`

Additional full-file evidence reads:

- `phase4_inference/4b_partial/outputs/results/hadronic_phase4b_scope_status.json`
- `phase4_inference/4b_partial/outputs/results/reference_input_hadronic_lineshape_fit.json`
- `phase4_inference/4b_partial/outputs/results/partial_commitment_status.json`
- `phase4_inference/4b_partial/outputs/references.bib`

## Checks Run

- `pixi run p4b-check`: PASS, `Phase 4b partial artifact checks passed`.
- `pixi run lint-plots`: PASS, `No plotting violations found in 53 file(s)`.

## Prior Finding Closure

| Prior item | Rereview status |
|---|---|
| A1 plot lint failure | Resolved. `pixi run lint-plots` passes. |
| A2 blocker ledger still old-contract | Resolved for approval quality. The package now has separate strict-independent and reference-input ledgers, with `reference_input_human_gate_package_ready_after_panel_pass=true` and strict independent reproduction still blocked. |
| A3 CODATA constants provenance | Resolved. The AN cites CODATA 2018, the BibTeX contains `CODATA2018Constants`, and the JSON records the exact alpha(0) and electron-mass provenance with DOI. |
| B1 nominal fit could read as local cross-section validation | Resolved. The AN, focused artifact, and JSON now identify the nominal fit as a published Table-21/reference cross-section ISR-template closure. |
| B2 effective correction factor definition | Resolved. The factors are labelled as effective Table-21/reference scale factors, with published-reference-only uncertainties and a warning that they are not reusable detector corrections. |
| C1 near-peak-side aggregation ambiguity | Resolved. The AN states `244,682 + 12,960 = 257,642`. |

## Focused Evidence

The v7 AN tells the truth clearly in the abstract and scope sections. It says
the strict independent reproduction ledger remains blocked, while the corrected
reference-input hadronic ledger is not blocked by those strict-local criteria.
It also states that the selected-yield part is local and the nominal lineshape
fit is a published-reference closure.

The focused reference-input artifact is consistent with that framing. Its
provenance table separates fixed-seed selected hadronic yields
(`measured_from_archived_data`), local generated-before MC
(`measured_from_MC`), published ALEPH luminosity/correction/reference inputs
(`published_external_input`), and the ISR model (`theory_input`).

The nominal fit is not presented as an independent measurement. The JSON says
`independent_archived_data_cross_section_validation=false`,
`published_reference_closure_result=true`, and the nominal fit input role is
`published Table-21/reference cross sections for model-plumbing closure`. The
fit has `chi2/ndf = 4.04865/2` and `p = 0.132083`, so the fit-triviality alarm
is not present for the corrected one-parameter closure.

The non-tautological local cross-check is preserved and not hidden. The local
generated-before candidate gives `chi2/ndf = 55.8236/2`, `p = 7.55e-13`, and a
peak local-reference pull of `19.801`. The package correctly uses this as the
reason not to promote the local generated-before candidate to an independent
efficiency or cross-section support path.

The authorization guards are consistent with the human-gate boundary:
`phase4c_authorized=false`, `full_unblinding_authorized=false`,
`final_physics_results_authorized=false`, and all local lepton, `R_l`,
`Gamma_l`, `N_nu`, and alpha-s outputs are unauthorized.

## Findings

No Category A, B, or material Category C findings.

## Constructive Guidance

The human-gate presentation should keep the same narrow question as the AN:
approval is only for proceeding to the corresponding Phase 4c full-data
reference-input check with the same provenance labels. Phase 4c must not turn
published external inputs into independent local measurements, and the failed
local generated-before candidate should remain visible as the central local
cross-check.

No phase regression is triggered by this focused constructive rereview.
