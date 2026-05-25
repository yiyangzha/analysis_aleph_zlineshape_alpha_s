# Phase 5 Analysis Note Plan

## Scope

The final note will document the corrected reference-input hadronic archived-data analysis. It will not present a strict independent ALEPH reproduction, the retired v6 row-level candidate fit, D19 thrust, local lepton channels, local `R_l`, local `Gamma_l`, local `N_nu`, local alpha-s, or any final official ALEPH-style physics result.

The active result is:

- local archived data selected hadronic yields at three scan aggregates;
- published ALEPH luminosity and reference cross-section inputs;
- local MC only as a hadronic selection/generated-before support cross-check;
- a published-reference ISR-convolved Breit-Wigner model-plumbing closure;
- a full-data selected-yield scaling check against the approved fixed-seed 10 percent sample.

## Source Material Read

The note-writer instructions and phase instructions were read from the available source checkout and analysis root. The required role and methodology files are not present under the analysis root, so the available copies in `/sandbox/work/jfc/src/` were used for reading only. The final writing will use the fuller 4a technical note for method structure, the corrected 4b v7 reference-input note for the active contract, and the 4c v1 note plus JSON payload for full-data numbers.

## Section Structure

1. Abstract
2. Change Log
3. Introduction
4. Data Samples
5. Event Selection
6. Reference Inputs and Provenance
7. Corrections and Lineshape Model
8. Systematic Uncertainties and Covariance
9. Statistical Method and Validation
10. Results
11. Comparison and Resolving Power
12. Reproducibility
13. Limitations and Future Directions
14. Conclusions
15. Appendices for validation ledger, figure audit, retired v6 diagnostics, D19 thrust audit, and machine-readable outputs

## Figures

Main text figures will use the Phase 5 aggregated paths:

- Sample characterization: `phase2_charged_multiplicity`, `phase2_energy_coverage`, `phase2_missing_momentum`, `phase2_thrust`, `phase2_visible_momentum`.
- Selection: `phase3_archive_cutflow`, `phase3_nminus1_charged_multiplicity`, `phase3_nminus1_visible_momentum`, `phase3_selected_charged_multiplicity`, `phase3_selected_thrust`, `phase3_selection_approach_comparison`.
- Provenance/readiness: `phase4a_hadronic_applicability_cross_sections`, `phase4a_hadronic_lineshape_readiness`, `phase4a_hadronic_period_mapping_archive_fraction`, `phase4b_partial_lineshape_readiness`.
- Validation/results: `phase4b_partial_hadronic_yields_by_scan_group`, `phase4b_reference_input_hadronic_lineshape_fit`, `phase4c_full_hadronic_yields_by_scan_group`, `phase4c_full_vs_partial_hadronic_yield_ratio`, `phase4c_reference_input_hadronic_lineshape_fit_full`.

The note will include `<!-- COMPOSE: ... -->` comments for figure groups and `<!-- FLAGSHIP -->` for the final full-data reference-input lineshape closure. Audit appendices will include selected v6 and D19 figures only as limitations, not results.

## Results Tables

The AN will include:

- provenance ledger;
- archived data sample summary;
- MC sample summary;
- selected-yield summary by scan group;
- fixed-seed 10 percent versus full-data selected-yield check;
- published-reference cross-section and model residual table;
- local generated-before candidate cross-check table;
- effective reference correction/provenance table;
- covariance component table;
- validation summary table;
- strict-independent blocker ledger;
- future-work ledger.

## Systematic Sources

The active reference-input path has no final local systematic error budget because final physics results are not authorized. It will still document the active uncertainty components with origin, method, numerical scale, and interpretation:

- selected-count statistical uncertainty;
- published luminosity statistical uncertainty;
- published reference cross-section uncertainty used in the closure;
- effective reference correction scale factors;
- local MC generated-before candidate uncertainty;
- missing correlated covariance components as limitations.

D19 thrust systematics are appendix/audit-only and will not be treated as active result uncertainties.

## Change Log Entries

The Phase 5 entry will state that the final note:

- consolidates the corrected reference-input hadronic result;
- updates all active numbers to the full-data selected-yield check;
- keeps strict-independent reproduction as a documented limitation;
- retires v6 row-level candidate fit from the result path;
- keeps D19 thrust blocked and audit-only;
- adds figure-composition annotations and the final validation/provenance ledger.

## Checks To Run

Before finishing this sub-task:

- copy the relevant existing BibTeX entries into `phase5_documentation/outputs/references.bib`;
- run the Phase 5 markdown content gates as far as possible;
- verify every `figures/*.pdf` reference in `ANALYSIS_NOTE_5_v1.md` resolves under `phase5_documentation/outputs/`;
- run `git diff --check`;
- log exact checks and residual limitations in `phase5_documentation/logs/note_writer_5_v1_20260525T.md` and `experiment_log.md`.
