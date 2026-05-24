# Phase 4a v5 Fresh Critical Re-Review

Date: 2026-05-24 UTC

Role: fresh added critical reviewer

Verdict: **PASS**

A1 resolved: **yes**

New Category A/B findings: **none**

## Review Boundary

This is a focused post-fix review of the Phase 4a v5 package after commit
`af91517 fix(phase4a): align v5 provenance labels`. I reviewed only whether
the provenance-label Category A finding is resolved and whether the v5 status
package remains guarded.

Process limitation: the repository requires subagents to use `model: "opus"`,
but this spawn interface exposes no model override. I proceeded with the
inherited model.

Tooling limitation: the dedicated Read tool is not exposed here. I used
non-mutating full-file reads and scans through `pixi run py` as the safe
fallback. `pdftotext` and Python PDF text libraries (`pypdf`, `PyPDF2`,
`fitz`, `pdfplumber`) were unavailable in the pixi environment, so I checked
the compiled PDF package through the rebuilt TeX source, LaTeX log, and PDF
header.

## Checks Run

- `pixi run p4a-scope-reopen-check`: passed.
- `pixi run p4a-check`: passed.
- `pixi run lint-plots`: passed, with no plotting violations in 48 files.
- `git diff --check`: passed.
- TeX log scan of `ANALYSIS_NOTE_4a_v5.log`: zero hits for unresolved
  references, citations, literal `??`, fatal errors, emergency stops, LaTeX
  errors, undefined control sequences, or overfull hboxes.
- PDF header check: `ANALYSIS_NOTE_4a_v5.pdf` exists, size 724375 bytes, and
  starts with `%PDF-1.5`.

## A1 Resolution

Resolved. The markdown provenance ledgers now use the exact binding labels:

- Data inventory: `ANALYSIS_NOTE_4a_v5.md` lines 50-58 use
  `measured_from_archived_data`.
- Input provenance contract: lines 72-83 use
  `measured_from_archived_data`, `measured_from_MC`,
  `published_external_input`, and `theory_input`.
- Scan-group provenance table: lines 89-94 use
  `measured_from_archived_data`.
- Published-input reference rows: lines 519-534 use
  `published_external_input`.

A full markdown scan counted the binding labels as:
`measured_from_archived_data` 13, `measured_from_MC` 3,
`published_external_input` 17, and `theory_input` 2. The same normalized TeX
scan, after undoing TeX underscore escaping and inserted `\allowbreak{}`,
found the same counts. The status JSON also lists exactly the allowed labels
and reports `provenance_labels_valid=true`.

I found stale prose terms such as "MC" and "data/MC" only in ordinary prose,
captions, or diagnostic descriptions, not as provenance-table values.

## Guard Verification

The v5 package remains guarded. The status JSON authorization flags are all
blocking: `human_gate_package_ready=false`,
`phase4b_human_gate_authorized=false`, `phase4c_authorized=false`,
`final_results_authorized=false`, and `full_unblinding_performed=false`.
The note repeats these flags in `ANALYSIS_NOTE_4a_v5.md` lines 443-451 and
again in the conclusion at line 656.

Final local lineshape values remain unauthorized. The note states that
`M_Z`, `Gamma_Z`, and `sigma0_had` are null and `fit_quoted=false` at line
399; the blocker table caption at line 464 says it deliberately contains no
final `M_Z`, `Gamma_Z`, or `sigma0_had` values.

Local lepton, `R_l`, `Gamma_l`, `N_nu`, and alpha-s branches remain blocked.
The guard table at lines 419-426 marks local e/mu/tau, local `R_l`, local
`Gamma_l`, local `N_nu`, and local `R_l` alpha-s as blocked. Line 468 records
the corresponding serialized false guards, including
`quotes_alpha_s=false`, `quotes_local_leptonic_results=false`,
`quotes_local_r_l=false`, `quotes_local_gamma_l=false`, and
`quotes_local_n_nu=false`.

D19 and replacement event-shape work remain non-active. Line 466 keeps D19 at
`unsupported_downscope_required`, with D22
`approved_for_phase4a=false`, `event_shape_measurement_approved=false`, and
`alpha_s_authorized=false`. The status JSON agrees:
`d19_current_path.approved_for_phase4a=false` and
`d22_replacement_event_shape_support.measurement_use_status` requires a
future fully specified Phase 1 addendum and review.

Table 21 remains validation-only and no count-derived luminosity is used.
The status JSON has `checks.luminosity_derived_from_counts=false`,
`checks.table21_used_for_calibration=false`, and
`hadronic_lineshape.table21_role="validation_only"`. The note repeats this
at line 468: "Table 21 remains validation-only, luminosity is not derived
from counts, and no published final cross-section agreement is used as a
calibration."

## Regression Checklist

- Validation test failures without three remediation attempts: no focused
  post-fix failure found. The active guard checks passed. The D19 failures
  remain downscoped blocker evidence, not accepted validation.
- Single systematic >80% of total uncertainty: no active final measurement
  systematic is promoted. The thrust covariance decomposition has no
  reduced-trace source above the 0.8 threshold; per-bin diagonal dominance
  entries remain in the downscoped D19 audit history and do not authorize a
  result.
- GoF toy distribution inconsistent with observed chi2: no final observed
  fit or GoF toy package is authorized in v5.
- Flat-prior gate excluding >50% of bins: not present in this status-only
  package.
- Tautological comparison presented as independent validation: not found.
  Published `R_l` rows are labelled `published_external_input`, and line 517
  says they are not local archived-data measurements.
- Visually identical distributions that should be independent: not found in
  the focused text/package checks.
- Result >30% relative deviation from reference: no final local `M_Z`,
  `Gamma_Z`, `sigma0_had`, local `N_nu`, local `R_l`, or alpha-s result is
  quoted.
- Binding commitments fulfilled for this focused fix: D1 remains guarded
  against count-derived luminosity, D16 exact provenance labels are now used,
  D19 remains downscoped, and D22 remains support-only. Evidence:
  `COMMITMENTS.md` lines 28, 43, 46, and 49; strategy addendum lines
  124, 139, 142, and 145.
- Fit chi2 identically zero: no final fit is quoted; `fit_quoted=false`.

No regression trigger is raised by this focused post-fix review.
