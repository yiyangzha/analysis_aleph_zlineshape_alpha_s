# Phase 4b Note Writer Session Log

## Compatibility limitation

The analysis instructions require subagents to use `model: "opus"`, but this
tool environment exposes no `opus` model option. I proceeded with the available
inherited model, as explicitly requested for this Phase 4b note-writing task.

## Plan before writing

Source AN: `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v3.md`.
Target AN: `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v1.md`.
Numerical source of truth: Phase 4b JSON files under
`phase4_inference/4b_partial/outputs/results/`, with Phase 4a JSON files used
only for carried expected-methodology context.

Section update plan:

1. Front matter and abstract
   - Retitle as Phase 4b fixed-seed 10% partial-unblinding validation.
   - State no full-data observed result is quoted and full data remains blocked
     pending Phase 4b review PASS plus explicit human approval.
   - Preserve corrected-scope exclusions: no local lepton-channel result, no
     local `R_l`, no local `N_nu`, no local `R_l`-based alpha-s, and no
     count-derived luminosity.
2. Change Log
   - Add a new top entry for Phase 4b v1 dated 2026-05-23.
   - Keep earlier Phase 4a entries below without rewriting their substance.
3. Data samples
   - Add a 10% partial-unblinding data table from `partial_split_manifest.json`
     and `partial_hadronic_yields.json`: seed `2026052304`, hash method,
     selected-key digest, entries scanned/retained, selected hadronic count,
     tau-in-bin count, and file-level split diagnostics.
   - Add blinding-guard table from `blinding_guard.json`.
4. Corrections and unfolding
   - Keep the Phase 4a correction method stable.
   - Add a clearly labelled Phase 4b paragraph explaining that the frozen Phase
     4a correction factors are applied to fixed-seed 10% detector-level data
     only for validation diagnostics.
5. Statistical method and validation
   - Add a Phase 4b partial-data validation subsection with the full-covariance
     alarm exactly from `partial_validation_comparisons.json`:
     chi2/ndf = 34.8006/9 = 3.8667, p = 6.46e-05, max pull = 2.96, status
     `review_required_chi2_alarm`.
   - Present this as a validation finding requiring review, not a pass.
   - Add covariance diagnostics from `partial_covariance_diagnostics.json`.
6. Results
   - Add expected versus 10% partial-data corrected thrust table from
     `partial_thrust_data_result.json` and `partial_validation_comparisons.json`.
   - Keep Phase 4a expected table, but label it as the frozen expected baseline.
   - Do not promote the 10% diagnostic shape to a final observed result.
7. Comparisons and cross-checks
   - Add 10% detector-level data/MC ratio and split/yield cross-check prose.
   - Keep published-reference comparison limitations stable.
8. Human gate and unblinding checklist
   - Add a dedicated section stating Phase 4c full data cannot proceed unless
     Phase 4b review and human approval clear the validation alarm.
9. Reproducibility and appendices
   - Add Phase 4b pixi tasks and JSON inventory.
   - Add commitment-status carry-forward and blinding guard rows from Phase 4b
     JSON.

Figure placement plan:

- Data Samples: `partial_split_fraction_by_file.pdf`,
  `partial_hadronic_yields_by_scan_group.pdf`.
- Statistical Method and Validation: `partial_detector_thrust_data_mc_ratio.pdf`,
  `partial_covariance_correlation.pdf`.
- Results: `partial_corrected_thrust_vs_expected.pdf`,
  `partial_corrected_thrust_pulls.pdf`.
- Results or limitations: `partial_lineshape_readiness.pdf`.
- Preserve all required Phase 4a figures referenced by the source AN by copying
  or otherwise ensuring the corresponding PDFs are available under the Phase 4b
  output-local `figures/` directory.

Table plan:

- Existing Phase 4a data/MC inventory, selection, systematics, stress-test,
  expected-result, readiness, published-reference, and appendix tables stay.
- New Phase 4b tables:
  - partial-unblinding reproducibility summary,
  - blinding guard and forbidden-output checklist,
  - file-level split diagnostics,
  - scan-group selected-yield diagnostics,
  - corrected 10% thrust diagnostic per-bin table,
  - partial covariance diagnostics,
  - human-gate checklist,
  - Phase 4b result JSON inventory.

Figure inventory classification:

- Required and already in Phase 4a source AN: all Phase 2/3 diagnostic figures
  copied into the Phase 4a output figure directory, plus Phase 4a correction,
  covariance, closure, stress, and readiness figures.
- Required new Phase 4b figures: the seven PDFs in
  `phase4_inference/4b_partial/outputs/figures/`.
- Optional excluded figures: duplicate upstream copies in
  `phase2_exploration/outputs/figures/` and `phase3_selection/outputs/figures/`
  are excluded because the Phase 4a output directory already contains the
  curated copies referenced by the AN.

Self-check plan:

- Verify every `figures/*.pdf` reference in the Phase 4b AN exists under
  `phase4_inference/4b_partial/outputs/figures/`.
- Spot-check key numerical values against Phase 4b JSON:
  seed, digest, split counts, selected counts, blinding guard, chi2/ndf,
  p-value, max pull, status, and selected per-bin thrust values.
- Count display equations, figure references, table labels, systematic
  subsections, comparison statements, and Corrections-section words.
- Run `git diff --check`.

## Writing milestone

Created `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v1.md` from
the approved Phase 4a v3 source note. Copied the carried Phase 4a PDF/PNG
figures into the Phase 4b output-local figures directory so inherited figure
paths remain valid for the Phase 4b typesetter. Verified the Phase 4b
`references.bib` is byte-identical to the Phase 4a v3 bibliography before
adding Phase 4b prose.

Updated sections:

- Abstract and Change Log for fixed-seed 10% partial-unblinding scope.
- Data Samples with split metadata, file-level split diagnostics, scan-group
  yields, split/yield figures, and blinding guard.
- Corrections and Unfolding with the frozen-correction Phase 4b application
  equation.
- Statistical Method and Validation with detector-level comparison,
  full-covariance validation alarm, comparison table, covariance table, and
  covariance figure.
- Results with the corrected 10% thrust per-bin table, corrected distribution
  and pull figures, and explicit `review_required_chi2_alarm` interpretation.
- Reproducibility with Phase 4b tasks and machine-readable JSON inventory.
- Human Gate and Conclusions with the explicit block on Phase 4c until review
  PASS and human approval clear the validation alarm.

## Verification milestone

Read all Phase 4b result JSON files requested for note writing:
`blinding_guard.json`, `partial_commitment_status.json`,
`partial_covariance_diagnostics.json`, `partial_hadronic_yields.json`,
`partial_input_provenance.json`, `partial_split_manifest.json`,
`partial_thrust_data_result.json`, and `partial_validation_comparisons.json`.
Also inspected `partial_thrust_arrays.npz`; keys are
`bin_centers_tau`, `bin_edges_tau`, `corrected_partial_counts`,
`corrected_partial_density`, `phase4a_corrected_expected_density`,
`phase4a_validation_truth_density`, `pulls_vs_phase4a_truth`,
`raw_detector_selected_tau_counts`, `total_diagnostic_correlation_density`,
and `total_diagnostic_covariance_density`.

Checks run:

- Figure reference existence: 40 markdown figure references, 35 unique PDF
  paths, 0 missing under `phase4_inference/4b_partial/outputs/figures/`.
- Numerical spot-check: verified 12 key Phase 4b values across 6 numerical
  tables/prose locations: seed, digest, entries scanned, partial entries,
  selected count, blinding guard, chi2, chi2/ndf, p-value, max pull, and
  validation status. Found 0 inconsistencies.
- Self-check counts: 11 display equations, 40 figure references, 32 table
  labels, 4 systematic subsections of 4 systematic sources, 2 comparison
  phrase occurrences and both have quantitative values in the same paragraph,
  Corrections and Unfolding section word count 714.
- Systematic subsection word counts: MC Statistical Uncertainty 158,
  Correction Method 155, Truth-Tree Semantics 192, Stress Non-Closure 173.
- `git diff --check`: PASS.
