# Fixer Log: Phase 4b v7 Reference-Input Review Fixes

Session: `4b_v7_reference_input_review_fixes_20260525T`

## 2026-05-25 UTC

- Resolved the tautology finding by relabelling the nominal fit as a
  published-reference cross-section/model-plumbing closure. The note and
  artifacts now state that this is not an independent archived-data
  cross-section validation and cannot test a local normalization bias absorbed
  by the effective reference factors.
- Split the machine-readable status into a blocked strict independent
  reproduction ledger and a review-ready reference-input hadronic ledger. Phase
  4c, full unblinding, and final-result authorization remain false.
- Fixed plot-lint label strings, added the local generated-before candidate to
  the reference-input figure as a cross-check, and regenerated the figure.
- Fixed `Farhi1977Thrust` metadata and added `CODATA2018Constants` provenance
  for alpha(0) and the electron mass. The Phase 4a bibliography source was
  updated because the Phase 4b plotting task copies it into the 4b outputs.
- Regenerated outputs with `pixi run p4b`, rebuilt the v7 PDF with pandoc plus
  Tectonic, and verified `pixi run p4b-check`, `pixi run lint-plots`, and the
  final TeX log grep for overfull/undefined/citation warnings.
