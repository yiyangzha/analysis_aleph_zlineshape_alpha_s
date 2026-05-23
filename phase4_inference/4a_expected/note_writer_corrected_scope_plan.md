# Phase 4a Corrected-Scope Analysis Note Plan

Session: `note_writer_phase4a_corrected_scope_20260523T`

Output note: `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v2.md`

This plan is written before any corrected-scope AN prose. It supersedes the
stale blocked-scope `ANALYSIS_NOTE_4a_v1.md` for Phase 4a note-writing
purposes while preserving v1 as an audit artifact.

## Scope and Numeric Source Contract

- Corrected-scope AN body will present a coherent hadronic-lineshape and
  thrust-readiness story, not the stale global-blocked narrative.
- Independent local e+e-, mu+mu-, tau+tau-, local `R_l`, local `N_nu`, local
  `R_l`-based `alpha_s(M_Z)`, and count-derived luminosity remain forbidden.
- No observed-data result will be quoted in Phase 4a.
- All Phase 4a result numbers will come from JSON under
  `phase4_inference/4a_expected/outputs/results/`. Upstream diagnostic
  counts/chi2 values used to explain Phase 2/3 evidence will come from
  machine-readable JSON in `phase2_exploration/outputs/` and
  `phase3_selection/outputs/`.
- Exact provenance labels from JSON will be used where available:
  `measured_from_archived_data`, `measured_from_MC`,
  `published_external_input`, and
  `published_external_input_derived_reference`.

## Bibliography Plan

- Preserve existing references in
  `phase4_inference/4a_expected/outputs/references.bib`:
  `ALEPHZedometry1999`, `LEPEWWG2006`, `OPALZedometry2000`,
  `L3ZPole2000`, `BaikovChetyrkinKuehn2010`,
  `BaikovChetyrkinKuehnRittinger2012`, `PDGQCD2025`.
- Add only verified missing event-shape/Rivet entries if cited in v2:
  ALEPH event-shape/QCD reference, OPAL event-shape reference(s), a thrust
  definition/foundation reference if needed, and a Rivet/stable-particle
  reference if the D19 lifetime threshold is discussed with a citation.
- Citation use in the note:
  ALEPH/LEP Z-pole method and published context; OPAL/L3 as method context;
  Baikov/PDG for the blocked `R_l` alpha-s path; event-shape references for
  thrust correction/readiness; Rivet or reference-analysis source for the
  stable-particle threshold.

## Section Structure

The corrected AN will use pandoc-compatible markdown with bibliography
metadata matching the existing v1 style.

1. YAML metadata and abstract.
2. `# Change Log {-}` as first content section.
3. `# Introduction`
   - Original physics goal, corrected continuation scope, and provenance
     discipline.
   - Clear statement that fully independent four-channel reproduction is
     blocked while hadronic lineshape and thrust paths remain feasible.
4. `# Data Samples`
   - Data summary table from JSON.
   - MC summary table from JSON.
   - Input-provenance table from `input_provenance.json`.
   - Published-input status paragraph without quoting `M_Z`, `Gamma_Z`, or
     `sigma0_had`.
5. `# Event Selection`
   - Stored `passesAll` hadronic archive selection and finite event-level
     checks.
   - Blocked lepton evidence table and prose.
   - Archive cutflow, N-1 plots, selected-variable diagnostic figures, and
     decision that diagnostics are not final precision inputs.
6. `# Corrections and Unfolding`
   - Define `tau = 1 - T`, normalized density, detector-level and particle-level
     branch choices, and D19 semantic caveat.
   - Bin-by-bin correction formula, normalized-density formula, covariance
     propagation, response matrix role, and NNLS alternative method.
   - Closure, stress-test, and covariance validation descriptions.
7. `# Systematic Uncertainties`
   - One subsection for each source in `thrust_systematics.json`, following
     physical origin -> evaluation method -> numerical impact ->
     interpretation.
   - Summary budget table and systematic impact figure.
   - Conventions/reference completeness table.
8. `# Statistical Method and Validation`
   - Full-covariance chi2 equation with reduced covariance due to the
     normalized-density singularity.
   - Split closure, diagonal diagnostic, NNLS cross-check, stress tests,
     covariance condition, and remediation attempts.
9. `# Results`
   - MC-only expected thrust correction/readiness result table.
   - Hadronic-lineshape readiness table with `fit_quoted = false` and null
     physics-result fields.
   - `alpha_s_status.quoted = false` reason.
   - Explicit statement that observed results will be added only after valid
     Phase 4b/4c gates.
10. `# Comparisons`
    - Published-input `R_l` rows as external/reference context only with D21
      classification.
    - Method-context comparison to ALEPH/LEP/event-shape references, avoiding
      fake pulls when no local measurement exists.
11. `# Cross-Checks`
    - Blocked independent local lepton branch evidence.
    - Anti-tautology/luminosity guard.
    - Truth-tree semantic comparison, explicit zero measured density impact,
      and semantic-blocker interpretation.
12. `# Limitations and Open Issues`
    - Hadronic lineshape missing inputs.
    - Thrust alpha-s missing theory, hadronization/nonperturbative correction,
      fit range, and particle-level semantic validation.
    - Independent local lepton branch blockers.
    - Phase 4b preconditions; do not request or imply human approval.
13. `# Reproducibility and Code`
    - Pixi tasks and machine-readable result files.
    - Reproduction contract at current corrected-scope Phase 4a depth.
14. `# Conclusions and Next Stage`
    - Concise readiness conclusion.
    - No observed-data result, no unblinding/human-gate language.
15. Appendices:
    - Extended Phase 2/3 diagnostic figure inventory.
    - Per-bin thrust table and covariance/validation details.
    - Limitation/commitment index.
    - Machine-readable JSON source inventory.

## Figure Placement and Inventory Classification

All figures will be referenced from output-local `figures/*.pdf` paths.

### Required Main-Text Figures

- `hadronic_lineshape_readiness.pdf`: Results or Data Samples/Results,
  required readiness summary.
- `energy_coverage.pdf`: Data Samples, required scan/MC coverage diagnostic.
- `charged_multiplicity.pdf`: Event Selection, required lepton-blocker
  evidence.
- `archive_cutflow.pdf`: Event Selection, required cutflow/accounting figure.
- `selection_approach_comparison.pdf`: Event Selection, required discarded
  approach/comparison evidence.
- `thrust_response_matrix.pdf`: Corrections and Unfolding, required response
  matrix.
- `thrust_correction_factors.pdf`: Corrections and Unfolding, required
  correction factor figure.
- `thrust_expected_distribution.pdf`: Results, required MC-only expected
  corrected distribution.
- `thrust_closure_pulls.pdf`: Statistical Method and Validation, required
  closure diagnostic.
- `thrust_covariance_correlation.pdf`: Statistical Method and Validation or
  appendix, required covariance/correlation diagnostic.
- `thrust_stress_tests.pdf`: Statistical Method and Validation, required
  stress-test diagnostic.
- `thrust_systematic_impacts.pdf`: Systematics, required impact figure.

### Required Appendix or Main-Text Diagnostic Figures

- Phase 2 variable-survey diagnostics:
  `aplanarity.pdf`, `missing_momentum.pdf`,
  `missing_transverse_momentum.pdf`, `particle_multiplicity.pdf`,
  `sphericity.pdf`, `thrust.pdf`, `visible_momentum.pdf`.
- Phase 3 selected-variable diagnostics:
  `selected_charged_multiplicity.pdf`,
  `selected_missing_momentum.pdf`, `selected_sphericity.pdf`,
  `selected_thrust.pdf`, `selected_visible_momentum.pdf`.
- Phase 3 N-1 diagnostics:
  `nminus1_charged_multiplicity.pdf`, `nminus1_missing_momentum.pdf`,
  `nminus1_missing_transverse_momentum.pdf`,
  `nminus1_visible_momentum.pdf`.

### Optional Exclusions

- Duplicate Phase 2/Phase 3 figures that are exact upstream copies will not be
  referenced by upstream path; the output-local copies will be used instead.
- PNG variants are excluded from the AN because the PDF variants exist.

### COMPOSE Comments

- Add `<!-- COMPOSE: 3x3 grid -->` before the Phase 2 diagnostic survey group.
- Add `<!-- COMPOSE: 2x2 grid -->` before Phase 3 N-1 plots.
- Add `<!-- COMPOSE: 3x2 grid -->` before selected-variable diagnostics.
- Add `<!-- COMPOSE: side-by-side -->` before thrust correction/response or
  closure/stress pairs where appropriate.
- Add `<!-- FLAGSHIP -->` before the corrected expected thrust distribution,
  response matrix, systematic impacts, and hadronic-lineshape readiness figure.

## Results Tables

1. Data sample summary:
   rows from `hadronic_lineshape_status.json` mapping summary and Phase 3
   selected-yield totals, with luminosity marked as published-input partial
   rather than used.
2. MC sample summary:
   local MC entries, selected finite pairs, derivation/validation split,
   `tgenBefore` match status, response diagonal fraction.
3. Input provenance:
   rows from `input_provenance.json`.
4. Hadronic scan-group selected-yield summary:
   `high_scan`, `low_scan`, `near_peak_side`, and `peak`.
5. Hadronic-lineshape readiness:
   all requirement rows from `hadronic_lineshape_status.json`.
6. Hadronic MC efficiency candidates:
   all four Phase 3 efficiency options with numerator, denominator,
   efficiency, statistical uncertainty, and limitation.
7. Thrust per-bin correction/result table:
   bin edges, center, correction factor and uncertainty, corrected expected
   density, total uncertainty, and validation truth density.
8. Validation summary:
   split closure full-covariance and diagonal chi2; NNLS cross-check; stress
   rows for 5%, 10%, 20%, and 50%; covariance diagnostics.
9. Systematics summary:
   four rows from `thrust_systematics.json` with variation source, status,
   maximum absolute density impact, and inclusion/interpretation.
10. Published-reference rows:
    selected or full set of `published_reference_quantities.json` `R_l` rows,
    clearly labelled external, with D21 classification.
11. Commitment/limitation table:
    rows from `commitment_status_phase4a.json` and key blocked branch evidence.

## Systematic Subsections

The following four subsections are required because they appear in
`thrust_systematics.json`:

1. MC statistical uncertainty
   - Origin: finite MC counts in detector/truth bins and correction factors.
   - Evaluation: event-category bootstrap equivalent for this binned chain.
   - Impact: maximum absolute density impact from JSON.
   - Interpretation: propagated statistical component.
2. Correction method
   - Origin: correction-model dependence between bin-by-bin and response
     inversion.
   - Evaluation: measured difference between bin-by-bin correction and NNLS.
   - Impact: maximum absolute density impact from JSON.
   - Interpretation: propagated as an outer-product component.
3. Truth-tree semantics
   - Origin: uncertainty in whether `tgen`/`tgenBefore` exactly implement the
     D19 particle-level definition.
   - Evaluation: matched `tgenBefore` minus `tgen` truth-density comparison.
   - Impact: zero measured density shift in the MC comparison.
   - Interpretation: still blocks final alpha-s because branch semantics are
     undocumented even though the measured density impact is zero.
4. Stress non-closure
   - Origin: residual dependence on prior-shape deformation.
   - Evaluation: graded 5%, 10%, 20%, and 50% closure residuals.
   - Impact: maximum absolute density residual from JSON.
   - Interpretation: validation-only diagnostic, not added to total covariance.

## Required Display Equations

Planned displayed equations:

1. Thrust definition.
2. Bin-by-bin correction factor.
3. Corrected bin counts.
4. Normalized density.
5. Statistical covariance propagation / bootstrap covariance.
6. Total covariance composition.
7. Full-covariance chi2 with reduced covariance.
8. NNLS response-matrix cross-check.
9. Stress-test weight formula.
10. Anti-tautology/luminosity guard.
11. Width or published-input guard expression, stated only as blocked/context.

Avoid standalone math for ±, <, >, ~, and use Unicode minus outside math where
needed.

## Change Log Entry

`Phase 4a v2 (corrected scope, 2026-05-23)`

- Supersedes stale Phase 4a v1 blocked-scope draft for corrected-scope note
  writing while preserving v1 for audit.
- Documents MC-only expected thrust correction and validation, hadronic
  lineshape readiness, and published-input reference context.
- Keeps independent four-channel reproduction, local `R_l`, local `N_nu`,
  local `R_l`-based alpha-s, observed-data results, and count-derived
  luminosity blocked.

## Sample Inventory Tables

### Data Summary Table Columns

`Sample/file`, `Year`, `Entries`, `Selected`, `Unselected`, `Local energy
coverage`, `Published luminosity status`, `Provenance`.

Data rows will be sourced from:

- `hadronic_lineshape_status.json.aleph_mapping.file_mappings`
- `hadronic_lineshape_status.json.phase3_hadronic_yield_summary`
- `phase3_selection/outputs/hadronic_yields_corrected_scope.json` if per-file
  selected counts are needed.

### MC Sample Table Columns

`Process/sample`, `Files`, `Tree entries`, `Selected finite pairs`,
`Energy coverage`, `Derivation pairs`, `Validation pairs`, `Generator metadata`,
`Intended use`.

MC rows will be sourced from:

- `thrust_expected_result.json.split_summary`
- `hadronic_lineshape_status.json.phase3_efficiency_options`
- `phase3_selection/outputs/hadronic_efficiency_inputs_corrected_scope.json`

## Planned Self-Checks Before Finish

- Verify every referenced `figures/*.pdf` exists in
  `phase4_inference/4a_expected/outputs/figures/`.
- Verify every citation key used in `ANALYSIS_NOTE_4a_v2.md` exists in
  `references.bib`.
- Run a lightweight markdown sanity check; do not compile PDF.
- Count and log: display equations, figure references, tables, systematic
  subsections, and numbers checked against JSON.
- Report numbers-consistency statement in the session log with count of key
  values/tables checked.
