# Phase 4b v7 Reference-Input Physics Re-Review

Session: `analysis_note_4b_v7_reference_input_rereview_physics_20260525T`

Role: physics reviewer, following `agents/physics_reviewer.md`.

Verdict: **PASS for the focused Phase 4b reference-input physics re-review.**

This pass is under the corrected contract only. Strict independent ALEPH
reproduction remains blocked, and I am not using those strict-local blockers as
a failure condition for this re-review. The active package is now framed as a
published-reference cross-section/model-plumbing closure plus local
selected-yield accounting and a local generated-before cross-check. It is not
presented as an independent archived-data cross-section validation, and it does
not authorize Phase 4c, full unblinding, or final physics outputs.

## Inputs Reviewed

- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v7.pdf`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v7.md`
- `phase4_inference/4b_partial/outputs/INFERENCE_PARTIAL.md`
- `phase4_inference/4b_partial/outputs/REFERENCE_INPUT_HADRONIC_LINESHAPE_4B.md`
- `phase4_inference/4b_partial/outputs/results/reference_input_hadronic_lineshape_fit.json`
- v7 physics, critical, constructive, BibTeX, and plot review findings
- `phase4_inference/logs/fixer_4b_v7_reference_input_review_fixes_20260525T.md`

The requested top-level `results/reference_input_hadronic_lineshape_fit.json`
does not exist in this checkout; the corresponding current artifact is under
`phase4_inference/4b_partial/outputs/results/`.

## Re-Checked Prior A/B Findings

| Prior issue | Re-review status | Evidence |
|---|---|---|
| Table-21-derived fit presented as independent archived-data validation | **Resolved.** | The PDF abstract and Section 3 state that the nominal fit is a published-reference closure, fits the published Table-21/reference cross sections, and is not an independent archived-data cross-section validation. The JSON `scope_warning` and `authorization.independent_archived_data_cross_section_validation=false` agree. |
| Diagonal reference uncertainties described as full covariance | **Resolved for the nominal fit.** | The note table says `diagonal ref. uncertainties`; `INFERENCE_PARTIAL.md` says `diagonal published-reference cross-section uncertainties`; JSON has `published_reference_corrected.full_covariance_used=false` with the same covariance label. |
| Forbidden outputs authorized | **Resolved.** | JSON authorization booleans for `phase4c_authorized`, `full_unblinding_authorized`, `final_physics_results_authorized`, local lepton results, local `R_l`, local `Gamma_l`, local `N_nu`, and local alpha-s are all false. The PDF Human Gate Boundary repeats that these are unauthorized. |
| Machine-readable guard confusion | **Acceptable under corrected contract.** | The current JSON has a dedicated `ledgers.reference_input_hadronic_validation` entry with `status=review_ready`, `human_gate_package_ready_after_panel_pass=true`, and `phase4c_authorized=false`; strict-independent blockers are separately retained. Some older strict-ledger fields still say final local cross-section machinery is blocked, but they are explicitly strict/local preparation state, not blockers for the reference-input path. |
| CODATA and bibliography provenance | **Resolved for the active note.** | The PDF cites Tiesinga et al. for CODATA 2018 constants, and `references.bib` now contains `CODATA2018Constants`. The previous Farhi title mismatch is corrected. |
| Plot lint and rendering blockers | **Resolved.** | `pixi run lint-plots` reports no violations. The v7 TeX log grep for overfull, undefined reference, citation, fatal, error, and warning strings is clean. |

## Figure Inspection

I inspected the three figures referenced by `ANALYSIS_NOTE_4b_v7.md`.

- `partial_split_fraction_by_file.png`: split fractions are visually consistent
  with the 10 percent target. No physics issue.
- `partial_hadronic_yields_by_scan_group.png`: the 10 percent selected yields
  agree with the Phase 3 scaled expectation; this supports the selected-yield
  accounting claim only.
- `reference_input_hadronic_lineshape_fit.png`: the plot now distinguishes the
  published-reference fit input from the local generated-before cross-check.
  The local cross-check visibly differs at the peak, consistent with the
  reported local-reference pull and the statement that the local candidate is
  not promoted to a final efficiency.

No v7 note figure is a data/MC ratio comparison used as a physics gate. The
legacy thrust material remains audit-only and does not revive D19 thrust or
alpha-s.

## Physics Assessment

The current package makes the correct physics distinction. The selected-yield
checks are local archived-data accounting. The nominal lineshape fit is a
published-reference closure of the ISR-template plumbing with fixed published
ALEPH `M_Z` and `Gamma_Z`; the fitted normalization is not `sigma0_had`.
Because the effective factors are derived from the same published reference
cross sections used in the nominal fit, the package correctly states that the
fit cannot test a local normalization bias absorbed by those factors.

The local generated-before candidate remains the relevant non-tautological
cross-check. Its failed fit, chi2/ndf `55.8236/2` with
`p = 7.55e-13`, is explicitly reported and is not hidden as a successful
detector-correction validation.

## Residual C-Level Note

Some strict-local status fields in `hadronic_phase4b_scope_status.json` still
use language such as `requires_reviewed_non_circular_inputs_before_human_gate`
or mark final local correction/covariance machinery as blocked. I do not treat
this as an A/B issue in this focused re-review because the same artifact now
has explicit dual ledgers and the reference-input ledger is clear. A future
cleanup could move legacy strict-local status fields under the strict ledger to
reduce reviewer confusion.

## Checks

- `pixi run p4b-check`: PASS.
- `pixi run lint-plots`: PASS.
- v7 PDF text extracted with temporary Poppler via `pixi exec --spec poppler
  pdftotext -layout`: PASS for corrected contract wording.
- v7 TeX log grep for overfull/citation/undefined/fatal/error/warning strings:
  no matches.

## Approval Boundary

I approve the focused v7 reference-input physics package for the Phase 4b
reference-input human-gate review boundary after the full panel process. This
does not approve strict independent ALEPH reproduction, Phase 4c execution,
full unblinding, final hadronic lineshape parameters, local lepton quantities,
local `R_l`, local `Gamma_l`, local `N_nu`, or local alpha-s.
