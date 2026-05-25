# Arbiter Log: Phase 4b v7 Reference-Input Package

Session: `arbiter_4b_v7_reference_input_20260525T`

Verdict written to:
`phase4_inference/4b_partial/review/arbiter/analysis_note_4b_v7_reference_input_arbiter_20260525T.md`

## Actions

1. Read `agents/arbiter.md` and applied the arbiter prompt template.
2. Read review methodology and Phase 4b requirements from:
   - `methodology/06-review.md`
   - `methodology/03-phases.md`
   - `conventions/extraction.md`
3. Read corrected Phase 4b artifacts:
   - `ANALYSIS_NOTE_4b_v7.md`
   - `ANALYSIS_NOTE_4b_v7.pdf`
   - `INFERENCE_PARTIAL.md`
   - `REFERENCE_INPUT_HADRONIC_LINESHAPE_4B.md`
   - `hadronic_phase4b_scope_status.json`
   - `reference_input_hadronic_lineshape_fit.json`
4. Read original v7 review failures from physics, critical, constructive, plot,
   and BibTeX reviewers.
5. Read focused v7 reference-input re-reviews from physics, critical,
   constructive, plot, and BibTeX reviewers.
6. Read the fixer log
   `phase4_inference/logs/fixer_4b_v7_reference_input_review_fixes_20260525T.md`.
7. Extracted the compiled PDF text with:
   `pixi exec --spec poppler pdftotext -layout phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v7.pdf -`.
8. Ran independent checks:
   - `pixi run p4b-check`: PASS.
   - `pixi run lint-plots`: PASS.
   - grep of the current v7 TeX log for overfull boxes, undefined references,
     citation warnings, LaTeX errors, fatal errors, and emergency stops: no
     matches.
9. Adjudicated all prior Category A/B findings and completed the regression
   checklist.

## Decision Summary

All prior Category A and B findings are resolved under the corrected
reference-input contract.

The prior tautology finding is resolved because the current package labels the
nominal lineshape fit as a published-reference cross-section/model-plumbing
closure and does not present it as independent archived-data cross-section
validation. The local generated-before candidate remains visible as a failed
cross-check and is not promoted to a detector-correction validation.

The strict independent ALEPH reproduction ledger remains blocked, but those
strict-local blockers are not blockers for the corrected reference-input
human-gate package. The reference-input ledger is review-ready after panel pass,
while Phase 4c, full unblinding, and final physics results remain unauthorized.

Final arbiter verdict: **PASS**, ready for the Phase 4b reference-input human
gate only.
