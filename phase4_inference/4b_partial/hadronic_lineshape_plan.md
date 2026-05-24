# Phase 4b Hadronic Lineshape Gate Continuation Plan

Session: `executor_phase4b_hadronic_lineshape_gate_20260524T`  
Started: 2026-05-24T15:14:40Z

## Scope

Implement a non-destructive Phase 4b hadronic-lineshape gate attempt that moves beyond status-only documentation while preserving all current final-result guards. This pass uses fixed-seed 10 percent selected hadronic yields, published ALEPH Table 4 luminosities scaled by the fixed split fraction, and explicitly labelled candidate correction/background choices. It does not fabricate local leptonic channels, local `R_l`, local `N_nu`, local alpha-s, or D19 thrust results.

The repository instructions require all analysis subagents to run with `model: "opus"`, but this spawn interface exposes no model override. That limitation is recorded in the session log and experiment log.

## Scripts To Write Or Update

1. Add `phase4_inference/src/p4b_hadronic_lineshape_gate.py`.
   - Read the existing Phase 4a hadronic input table and contracts plus the fixed-seed Phase 4b partial-yield outputs.
   - Build a candidate 10 percent hadronic cross-section input table for the 12 archived-data-assigned ALEPH Table 4 rows.
   - Use `partial_selected_count = round_or_exact fixed_seed_fraction * assigned_selected_count` by nearest-energy row mapping where the Phase 4b fixed-seed output does not already provide row-level counts. The source remains the fixed-seed 10 percent split and Phase 4a row assignment; this is a candidate preparation input, not a final unblinding.
   - Use published ALEPH Table 4 luminosities scaled by `partial_fraction = 0.1`; never derive luminosity from counts, Table 21 agreement, or archive fractions.
   - Evaluate explicitly labelled correction scenarios:
     - `raw_selected_rate`: no efficiency/background correction, diagnostic only.
     - `published_charged_track_candidate`: ALEPH Table 9 charged-track efficiency/background candidates, candidate-only.
     - `published_calorimeter_candidate`: ALEPH Table 9 calorimeter efficiency/background candidates, candidate-only.
     - `local_aftercut_retention_candidate`: local MC conditional retention efficiency, candidate-only because the denominator is reconstructed aftercut archive entries, not full generated-to-selected efficiency.
   - Build covariance at the best justified level for each scenario: selected-count Poisson statistics, Table 4 luminosity statistical uncertainty where available, activated candidate efficiency/background uncertainties only for candidate scenarios, and a missing-components ledger for all inactive full-fit covariance pieces.
   - Run a clearly labelled non-final analytic Breit-Wigner-like diagnostic fit using source-labelled candidate cross sections. Since a ZFITTER-equivalent ISR implementation and full covariance remain unavailable, mark the fit as `diagnostic_not_final` and do not authorize or quote final `M_Z`, `Gamma_Z`, or `sigma0_had`.

2. Add `phase4_inference/src/plot_p4b_hadronic_lineshape_gate.py`.
   - Produce `candidate_hadronic_cross_sections.{pdf,png}`.
   - Produce `candidate_hadronic_fit_residuals.{pdf,png}`.
   - Produce `candidate_hadronic_covariance_correlation.{pdf,png}`.
   - Follow repository plotting rules: CMS style, `(10, 10)` figures, no titles, experiment label, PDF+PNG output, and no absolute font sizes.

3. Update `phase4_inference/src/check_partial_artifact.py`.
   - Require the new JSON and markdown gate artifacts.
   - Enforce no final-result authorization, no count-derived luminosity, no Table 21 tuning, candidate-only correction labels, explicit missing covariance/model components, and PDF/PNG figure presence.

4. Update `phase4_inference/src/write_inference_partial_corrected_scope.py` only if needed to add a concise pointer to the new gate artifact and current status without rewriting the existing Phase 4b status package.

5. Update `pixi.toml`.
   - Add named tasks `p4b-hadronic-lineshape-gate` and `p4b-hadronic-lineshape-plots`.
   - Insert both into `p4b` and `all` before `p4b-artifact`/`p4b-check`, preserving existing tasks.

## Figures To Produce

- `phase4_inference/4b_partial/outputs/figures/candidate_hadronic_cross_sections.{pdf,png}`: candidate cross sections vs. published `sqrt(s)` for raw and candidate correction scenarios.
- `phase4_inference/4b_partial/outputs/figures/candidate_hadronic_fit_residuals.{pdf,png}`: residuals for the non-final diagnostic fit, using the scenario chosen only for diagnostic stress testing.
- `phase4_inference/4b_partial/outputs/figures/candidate_hadronic_covariance_correlation.{pdf,png}`: currently active candidate covariance correlation matrix.

## JSON And Artifact Outputs

- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_gate_inputs.json`
  - Row-level candidate cross-section inputs, luminosities, selected yields, correction choices, uncertainties, provenance classes, and anti-tautology guards.
- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_fit_diagnostic.json`
  - Non-final analytic/toy fit diagnostic, fit status, parameters labelled diagnostic only, residuals, chi2, and explicit reasons it is not an authorized measurement.
- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_gate_status.json`
  - Blocker ledger, removed-blocker list, remaining-blocker list, final-result guards, human-gate readiness boolean, and phase-transition authorization booleans.
- `phase4_inference/4b_partial/outputs/HADRONIC_LINESHAPE_GATE.md`
  - Human-readable summary of implemented inputs, validation status, candidate-only corrections, diagnostic fit limitations, covariance completeness, blockers removed, blockers retained, and human-gate readiness.

## Blockers This Pass Intends To Remove

- Move beyond status-only by producing a machine-readable 10 percent hadronic cross-section candidate table from archived selected yields and published Table 4 luminosities.
- Provide an explicit candidate covariance matrix including selected-count statistics and Table 4 luminosity statistical uncertainties where available.
- Provide correction/background scenario accounting with honest denominator and applicability semantics, rather than silently activating candidates.
- Provide a non-final analytic/toy fit diagnostic that exercises the fit plumbing without claiming a final ISR-convoluted measurement.
- Add reproducibility tasks and checker coverage so future review can distinguish candidate diagnostics from final authorized results.

## Blockers This Pass Will Leave Explicitly Blocked

- Exact official local period/run-boundary and luminosity-denominator mapping remains blocked for rows whose assignment depends on nearest local energy metadata.
- Published correction/background candidates remain candidate-only because local compact aftercut denominator equivalence and source-specific background channel labels are not proven.
- The local MC conditional retention efficiency remains candidate-only because its denominator is reconstructed aftercut entries, not a full generated-to-selected denominator.
- Off-peak detector acceptance remains blocked because local detector MC is near-peak only and no schema-matched off-peak correction with covariance is active.
- Full fit covariance remains incomplete: correction/background covariance, luminosity correlated systematics, beam-energy covariance semantics, and final corrected-cross-section covariance are not all activated.
- A ZFITTER-equivalent ISR-convoluted Breit-Wigner implementation remains unavailable in this turn, so any analytic fit is diagnostic only and final `M_Z`, `Gamma_Z`, or `sigma0_had` are not authorized.
- Human gate remains blocked unless the generated gate status proves all required inputs, covariance, model, and review prerequisites are satisfied. The expected outcome is still blocked, but with better diagnostics.
