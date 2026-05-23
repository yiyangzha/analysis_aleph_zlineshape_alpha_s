# Phase 4a Corrected-Scope Plan

Date: 2026-05-23

## Execution Constraints Recorded

- Executor template: `/sandbox/work/jfc/src/agents/executor.md`.
- Role boundary: Phase 4a executor only. This pass will not write AN prose,
  will not compile PDFs, and will not commit.
- Model limitation: repository process requests `model: "opus"` for
  subagents, but this spawn interface exposes no opus override. The
  limitation is recorded in the session log and this executor proceeds under
  the inherited model.
- File-read fallback: no dedicated full-file Read tool is exposed here.
  Required context was read through complete-file shell reads; `rg` is also
  unavailable, so discovery used `find`.
- Conventions applicability: `conventions/unfolding.md` applies to the
  thrust detector-to-particle correction and covariance. `conventions/extraction.md`
  applies only as a guard for counting/ratio-derived quantities and
  luminosity circularity; no independent local four-channel extraction is
  active in Phase 4a.

## Phase Visibility

```
Phase 1: Strategy — executor + 4-bot review
Phase 2: Exploration — executor + self-review
Phase 3: Selection — executor + 1-bot review
Phase 4a: Expected results — executor + note writer + typesetter + 4-bot+bib review
Phase 4b: 10% data validation — executor + note writer + typesetter + 4-bot+bib review + human gate
Phase 4c: Full data results — executor + note writer + 1-bot review
Phase 5: Final documentation — executor + note writer + typesetter + 5-bot review
```

## Scope

This Phase 4a executor will replace the stale broad-blocked expected-results
artifact with a corrected-scope expected inference artifact. The independent
four-channel ALEPH reproduction remains blocked by the current hadronic
`aftercut` ntuples, so no local e+e-, mu+mu-, tau+tau-, local `R_l`, local
`N_nu`, or local `R_l`-based `alpha_s(M_Z)` result will be fabricated.

The active Phase 4a work is:

- Hadronic lineshape preparation and formal fit-readiness status using the
  published ALEPH luminosity and beam-energy transcriptions already recovered
  from CERN-EP-99-104, without deriving luminosity from local counts.
- MC-only expected thrust correction/unfolding results using split MC
  pseudo-data, with validation and covariance diagnostics.
- Thrust-based `alpha_s(M_Z)` readiness assessment. A numerical `alpha_s`
  value will be quoted only if a cited perturbative prediction, hadronization
  correction, fit range, and validated covariance treatment are available.
- Published-input-derived `R_l` and `N_nu` reference quantities only as
  external/reference values with provenance and D21 independence labels.

Phase 4a will use no real-data final results. Archived data may appear only as
upstream inventory/provenance status inherited from Phase 2/3, not as a
Phase 4a measured value.

## Scripts To Write Or Update

1. `phase4_inference/src/p4a_expected_thrust.py`
   - Read Phase 3 corrected-scope JSON outputs and local MC ROOT files.
   - Build deterministic even/odd event-key MC splits for derivation and
     validation pseudo-data.
   - Construct the nominal `tau = 1 - Thrust` detector-to-particle correction
     using `t -> tgen`, with the binning from the Phase 3 response JSON.
   - Produce bin-by-bin corrected MC pseudo-data, a response matrix, correction
     factors, split-sample closure, graded stress tests, covariance components,
     an alternative matrix-unfolding cross-check, and truth-branch semantic
     cross-checks using matched `tgenBefore` where possible.
   - Write machine-readable JSON under
     `phase4_inference/4a_expected/outputs/results/`.

2. `phase4_inference/src/p4a_expected_status.py`
   - Read ALEPH CERN-EP-99-104 input transcriptions, Phase 3 selected-yield
     handoff, blocked lepton evidence, and commitments.
   - Write the hadronic-lineshape fit-readiness JSON and the published
     external reference JSON for `R_l`, `N_nu`, and validation targets.
   - This script will not fit local data counts or compute observed
     cross sections.

3. `phase4_inference/src/plot_p4a_expected.py`
   - Read only Phase 4a machine-readable outputs.
   - Produce publication-style PDF and PNG figures under
     `phase4_inference/4a_expected/outputs/figures/`.
   - Keep analysis and plotting separated per methodology/11-coding.md.

4. `phase4_inference/src/write_inference_expected_corrected_scope.py`
   - Write `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED.md`.
   - Include figure references, validation tables, systematic completeness
     tables, blocked/downscoped items, and code references.

5. `phase4_inference/src/check_expected_artifact.py`
   - Replace the old null-result-only checker with corrected-scope checks:
     no real-data Phase 4a result fields, required result JSON exists, no
     local leptonic or `R_l` claims, no luminosity back-substitution, and
     required figures are present as PDF and PNG.

`pixi.toml` will be updated with separate tasks for every new script and with
`p4a`/`all` chained through the corrected Phase 4a workflow. The existing
`py = "python"` task will be preserved.

## Expected Results And Machine Outputs

The note writer should be able to cite numbers directly from JSON, not from
prose transcription. Planned output files:

- `outputs/results/thrust_expected_result.json`: corrected expected thrust
  density, binning, covariance components, closure metrics, correction factors,
  and systematic impacts.
- `outputs/results/thrust_validation.json`: split closure, stress tests,
  remediation attempts if any validation fails, alternative method cross-check,
  and covariance diagnostics.
- `outputs/results/hadronic_lineshape_status.json`: published-input status,
  local mapping status, required missing inputs, and why no lineshape parameter
  is quoted in Phase 4a unless the fit-readiness checks pass.
- `outputs/results/published_reference_quantities.json`: external ALEPH/LEP
  `R_l`, `N_nu`, lineshape validation targets, provenance labels, and D21
  independence classifications.
- `outputs/results/commitment_status_phase4a.json`: Phase 4a status of D1-D21,
  extraction commitments, unfolding commitments, and active/downscoped branches.

## Figures

The Phase 4a figure set will include PDF and PNG for:

- `thrust_response_matrix`: MC response/correction validation for
  `t -> tgen`.
- `thrust_correction_factors`: bin-by-bin correction factors with MC
  statistical uncertainties.
- `thrust_expected_distribution`: corrected MC pseudo-data expected thrust
  distribution compared with MC validation truth, with total uncertainty.
- `thrust_closure_pulls`: split-sample closure residuals/pulls.
- `thrust_stress_tests`: graded 5%, 10%, 20%, and 50% stress-test outcomes.
- `thrust_covariance_correlation`: total covariance correlation diagnostics.
- `thrust_systematic_impacts`: per-source shifts for active systematic and
  cross-check sources.
- `hadronic_lineshape_readiness`: non-result readiness/status plot for the
  hadronic lineshape branch, showing which required inputs are active,
  partial, or blocked.

Every figure will use `matplotlib` + `mplhep`, ALEPH Open Simulation/Open Data
labels as appropriate, no titles, no absolute font sizes, and both PDF and
PNG outputs.

## Validation Checks

For thrust correction/unfolding:

- Split-sample closure using statistically independent MC halves.
- Graded stress tests at 5%, 10%, 20%, and 50% truth-shape deformation, as
  required by `conventions/unfolding.md`.
- Alternative method cross-check using a response-matrix unfolding or a
  documented coarser/moment fallback if the matrix method is unstable.
- Full-covariance chi2 for closure and method comparisons, using a reduced
  normalized-distribution covariance where the full covariance is rank
  deficient by construction.
- Covariance validation: PSD eigenvalue check, reduced-covariance condition
  number, and correlation-matrix visualization.
- Correction-factor sanity: finite positive factors in all quoted bins, no
  pathologically empty bins, and factor range compared to the OPAL-style
  method-parity expectation.

If a validation fails, the artifact will document at least three concrete
remediation attempts before accepting a limitation, such as coarser binning,
matrix-unfolding cross-check, fit-range/bin exclusion review, or truth-branch
semantic variation.

For hadronic lineshape:

- Confirm no count-derived luminosity is used.
- Confirm ALEPH published luminosity/beam-energy inputs are cited and
  machine-readable.
- Confirm exact period mapping, covariance activation, off-peak acceptance,
  backgrounds, and ISR-convoluted fit model are present before any fitted
  parameter is quoted.
- If any required input remains incomplete, formally keep the branch in
  preparation/downscoped status with evidence rather than producing a fake
  Asimov fit.

## Systematic Sources

Systematic sources are split by branch and every variation must be measured or
cited:

| Source | Branch | Variation size source | Phase 4a action |
|---|---|---|---|
| MC statistical uncertainty | Thrust | Split MC counts/toys from local MC | Propagate to correction factors and covariance. |
| Correction method | Thrust | Measured difference between bin-by-bin and response-matrix method | Include impact if both methods validate; otherwise document failed cross-check. |
| Truth-tree semantics | Thrust | Measured `tgen` vs matched `tgenBefore` shift | Treat as semantic cross-check/systematic candidate; blocks final particle-level alpha_s if unresolved. |
| Stress non-closure | Thrust | Graded convention stress tests | Validation and possible bias component only when justified by measured residuals. |
| Luminosity | Lineshape | ALEPH Table 5-7 uncertainties/correlations | Preparation only until exact period mapping and covariance activation are reviewed. |
| Beam energy | Lineshape | ALEPH Table 2 / published scan energies | Preparation only until covariance convention is resolved. |
| Hadronic efficiency/acceptance | Lineshape/thrust | Local MC near-peak efficiency plus cited/off-peak inputs if recovered | Near-peak thrust usable; scan lineshape remains blocked without off-peak treatment. |
| Backgrounds | Lineshape/thrust | Published ALEPH or MC/control estimates | Blocked unless source-specific uncertainties are recovered; no flat placeholders. |
| ISR/FSR and perturbative theory | Lineshape/thrust alpha_s | Cited LEP/ZFITTER/event-shape theory sources | Required before quoting lineshape parameters or thrust alpha_s. |
| Hadronization/nonperturbative model | Thrust alpha_s | Generator comparisons or published correction uncertainties | Blocks alpha_s if not implemented. |

## Formal Blocked Or Downscoped Items

- Independent local e+e-, mu+mu-, tau+tau- yields: blocked by Phase 2/3
  evidence of hadronic aftercut ntuples, no strict two-prong data population,
  constant `process = -1`, and no validated compact-PID mapping.
- Local independent `R_l`, local `Gamma_l`, local `N_nu`, and local
  `R_l`-based `alpha_s(M_Z)`: blocked by missing lepton-channel inputs.
- Hadronic lineshape fitted values: active preparation only unless period
  mapping, covariance, background, off-peak acceptance, and ISR-convoluted
  model checks pass.
- Thrust-based `alpha_s(M_Z)`: no numerical result unless corrected thrust
  validation passes and cited perturbative/hadronization theory inputs are
  implemented.
- Published-input `R_l` and `N_nu`: allowed only as external reference or
  formula-reproduction quantities, never as independent local measurements.

Exact evidence needed to activate blocked/downscoped branches:

- Hadronic lineshape fitted values need reviewed per-period luminosity,
  beam-energy values, luminosity/beam-energy covariance, hadronic background
  fractions with uncertainties, off-peak acceptance/efficiency treatment, and
  an ISR-convoluted fit model. If any item is missing, Phase 4a reports
  readiness only.
- Independent local `R_l`, `N_nu`, and leptonic widths need inclusive or
  leptonic archived samples, validated e/mu/tau labels or lepton-ID schema,
  channel efficiencies, channel backgrounds, and covariance. Current Phase
  2/3 evidence blocks these.
- Thrust-based `alpha_s(M_Z)` needs validated corrected thrust covariance,
  an independent/published theory prediction with fit range, hadronization
  corrections and uncertainties, and method validation. Without these it
  remains readiness-only.

## INFERENCE_EXPECTED.md Artifact Structure

1. Summary and corrected-scope status.
2. Input provenance and machine-readable handoff table.
3. Hadronic lineshape readiness and blocked-input matrix.
4. Thrust expected correction method, covariance, and MC-only expected result.
5. Validation: split closure, stress tests, alternative method, covariance
   PSD/condition number, truth-branch semantic checks.
6. Systematic completeness table versus unfolding/extraction conventions and
   reference analyses.
7. Published-input-derived `R_l`/`N_nu` reference status with independence
   labels.
8. Open issues for Phase 4b/4c and code reference.

## Required Final Verification

Before finishing this executor pass, run:

- `pixi run p4a`
- `pixi run all`
- `pixi run lint-plots`
- `git diff --check`

The executor will not commit; the orchestrator will inspect and commit.
