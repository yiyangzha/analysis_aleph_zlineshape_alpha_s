# Phase 4a v5 Physics Re-Review

Date: 2026-05-24 UTC

Reviewer role: physics reviewer, focused re-review after fix commit
`af91517 fix(phase4a): align v5 provenance labels`

Reviewed artifacts:

- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v5.md`
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v5.tex`
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v5.pdf`
- `phase4_inference/4a_expected/outputs/results/phase4a_scope_reopen_status_20260524T.json`
- `phase4_inference/4a_expected/review/physics/analysis_note_4a_v5_physics_review_20260524T.md`
- `phase4_inference/logs/fixer_4a_v5_provenance_labels_20260524T.md`
- `phase1_strategy/outputs/STRATEGY_SCOPE_REOPEN_20260524T.md`

Verdict: **PASS**

## Process Limitations

The local orchestrator spec requires all subagents to be spawned with
`model: "opus"`, but this spawn API exposes no model override. I proceeded
with the inherited available model, as instructed.

The requested Read tool is not exposed in this interface. I used
Pixi-managed Python full-file reads as the safe fallback and did not modify
analysis artifacts or code.

Direct PDF text extraction remains unavailable in this pixi environment:
`pdftotext`, `pdfinfo`, `mutool`, `pdftoppm`, `pdftocairo`, `gs`, and Python
PDF text packages are not available. I therefore checked the compiled package
by confirming the PDF exists, confirming fix commit `af91517` rebuilt the PDF,
checking the TeX source after normalizing generated line-break escapes,
checking raw and inflated PDF streams for stale plaintext labels, and checking
the TeX log for unresolved references, citations, `??`, fatal errors, and
LaTeX error lines.

## Focused A1 Resolution

**A1 is resolved.** The v5 markdown provenance ledgers and tables now use the
binding exact provenance labels:

- `measured_from_archived_data`
- `measured_from_MC`
- `published_external_input`
- `theory_input`

The fixed data inventory rows use `measured_from_archived_data`. The fixed
input-provenance contract uses `measured_from_archived_data`,
`measured_from_MC`, `published_external_input`, and `theory_input` in the
provenance column. The fixed scan-group inventory rows use
`measured_from_archived_data`.

The normalized TeX source contains the same labels after removing generated
`\allowbreak{}` and escaped-underscore formatting. I found no markdown or TeX
table/ledger cells with stale provenance labels such as `archived data`, `MC`,
`published input`, `published ref`, or `theory input`.

Remaining prose occurrences of words like `MC`, `data/MC`, `published inputs`,
or `archived data` are ordinary physics prose, figure captions, section
headings, or descriptions. They are not used as provenance labels.

## Scope Regression Check

No new physics-scope regression was introduced.

The status JSON keeps final-result and transition guards closed:
`final_results_authorized=false`, `full_unblinding_performed=false`,
`human_gate_package_ready=false`, `phase4b_human_gate_authorized=false`, and
`phase4c_authorized=false`.

The note and status package do not authorize final local `M_Z`, `Gamma_Z`,
`sigma0_had`, local lepton quantities, local `R_l`, local `Gamma_l`, local
`N_nu`, alpha-s, D19 revival, a replacement event-shape result, Phase 4c, a
human gate, or full unblinding.

Table 21 remains validation-only. The status JSON records
`table21_role=validation_only` and
`uses_table21_for_luminosity_efficiency_correction_or_fit=false`; the note
continues to describe Table 21 as an external validation/reference diagnostic,
not as a calibration, correction, luminosity, covariance, or fit input.

D19 remains blocked with `status=unsupported_downscope_required` and
`approved_for_phase4a=false`. D22 remains support-only with
`approved_for_phase4a=false`, `event_shape_measurement_approved=false`, and
`measurement_use_status=requires_future_fully_specified_phase1_addendum_review`.

## Checks Run

| Check | Result |
| --- | --- |
| `pixi run p4a-scope-reopen-check` | PASS: Phase 4a scope-reopen status checks passed |
| `pixi run p4a-check` | PASS: forbidden-result consistency check passed |
| `pixi run lint-plots` | PASS: no plotting violations in 48 files |
| Full-file markdown provenance-cell check | PASS: no stale provenance-label cells |
| Normalized TeX provenance-cell check | PASS: no stale provenance-label cells |
| Normalized TeX allowed-label counts | PASS: `measured_from_archived_data` 13, `measured_from_MC` 3, `published_external_input` 17, `theory_input` 2 |
| PDF header and rebuild check | PASS: PDF exists, begins with `%PDF-1.5`, and commit `af91517` changed the PDF from 723754 to 724375 bytes |
| Raw/inflated PDF stream stale-plaintext check | PASS: no stale plaintext provenance labels found |
| TeX log smoke check | PASS: no unresolved refs/citations, literal `??`, fatal errors, or LaTeX error lines found |

## Findings

No Category A findings.

No Category B findings.

## Regression Checklist

| Check | Assessment |
| --- | --- |
| Validation test failures without 3 documented remediation attempts? | No active validation failure is newly accepted. Known D19 and hadronic issues remain blockers/status evidence. |
| Any single systematic > 80% of total uncertainty? | No active final systematic budget is quoted in this status-only package. |
| GoF toy distribution inconsistent with observed chi2? | No final GoF toy distribution or observed fit is claimed. |
| Flat-prior gate excluding > 50% of bins? | Not applicable to this status-only package. |
| Tautological comparison presented as independent validation? | No. Table 21 remains validation-only and same-MC checks remain described as closure/audit material, not independent validation. |
| Visually identical distributions that should be independent? | No new evidence introduced by the provenance-label fix. |
| Result with >30% relative deviation from a well-measured reference? | No final result is quoted. |
| Binding commitments from the scope-reopen strategy fulfilled or formally downscoped? | Yes for the focused D16/A1 provenance-label requirement. D19 and D22 remain explicitly downscoped/blocked as required. |
| Fit chi2 identically zero or algebraically trivial? | No final fit is quoted. |

## Verdict

**PASS.** Fix commit `af91517` fully resolves the previous Category A A1
finding. I found no new Category A or Category B physics-scope findings in
this focused re-review.
