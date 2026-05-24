# Phase 4b v6 Hadronic Lineshape Gate Plan

Timestamp: 2026-05-24T16:49:46Z

This is a Phase 4b executor plan only. No analysis scripts, result JSON,
figures, AN files, or commits are to be modified until the orchestrator
approves this plan.

## Process And Scope

Phase tracking required by `AGENTS.md`:

```
Phase 1: Strategy — executor + 4-bot review
Phase 2: Exploration — executor + self-review
Phase 3: Selection — executor + 1-bot review
Phase 4a: Expected results — executor + note writer + typesetter + 4-bot+bib review
Phase 4b: 10% data validation — executor + note writer + typesetter + 4-bot+bib review + human gate
Phase 4c: Full data results — executor + note writer + 1-bot review
Phase 5: Final documentation — executor + note writer + typesetter + 5-bot review
```

Current status: Phases 1, 2, 3, and 4a are complete for the current
hadronic-preparation scope. Phase 4b is in progress and remains
human-gate blocked. Phase 4c remains unauthorized.

Repository process limitation: analysis subagents are required to be spawned
with `model: "opus"`, but this tool exposes no model override. This v6 pass
therefore uses the inherited model available in the current interface.

Tooling limitation: this interface exposes no dedicated Read tool. I used
non-mutating full-file shell reads and Pixi-managed structured JSON
inspection as the available fallback. `rg` is unavailable in this
environment, so local searches use `grep` or structured parsers.

Scope constraints preserved:

- This is Phase 4b, not Phase 4c.
- The active path is hadronic-only: archived hadronic selected yields,
  published ALEPH Table 4 luminosities/energies, candidate correction and
  efficiency inputs, and non-final fit diagnostics.
- No final local `M_Z`, `Gamma_Z`, `sigma0_had`, local e/mu/tau, local
  `R_l`, local `N_nu`, `alpha_s`, D19 thrust result, or full-data result
  will be quoted.
- D19 remains `unsupported_downscope_required`.
- Table 21 remains validation-only. It will not set luminosity, corrections,
  efficiencies, fit targets, nuisance priors, or model choices.

## Governing Inputs Read

The plan is based on:

- `AGENTS.md`
- `phase4_inference/CLAUDE.md`
- `/sandbox/work/jfc/src/agents/executor.md`
- `methodology/03-phases.md` Phase 4 and fit/GoF sections
- `methodology/06-review.md` Phase 4b, human gate, regression, and
  validation-target sections
- `methodology/appendix-plotting.md`
- `conventions/extraction.md`
- `COMMITMENTS.md`
- `phase1_strategy/outputs/STRATEGY.md`
- `phase4_inference/4b_partial/outputs/HADRONIC_LINESHAPE_GATE.md`
- `phase4_inference/4b_partial/review/arbiter/phase4b_v5_arbiter_20260524T.md`
- current v5 status, scan-input, and fit-diagnostic JSON
- `phase4_inference/src/aleph_ep_99_104_inputs.py`
- `phase4_inference/src/p4b_hadronic_lineshape_gate.py`
- `phase3_selection/outputs/hadronic_efficiency_inputs_corrected_scope.json`
- `experiment_log.md`

I also inspected existing Phase 4a hadronic preparation contracts for
correction/background applicability, off-peak acceptance, covariance, period
mapping, and ISR model readiness to avoid redoing already-failed recovery
paths without new evidence.

## Fastest Compliant Route

The fastest compliant v6 route is not another three-scan-point toy fit. It
is a two-outcome gate:

1. Add independent information using the twelve row-level ALEPH Table 4
   candidate inputs instead of the three scan-group aggregate, validate the
   generated-before denominator semantics as far as the local MC allows, and
   construct a row-level candidate covariance and reduced-parameter fit
   diagnostic with cited fixed external line-shape constants if used.
2. If any human-gate blocker remains after those audits, produce an explicit
   evidence-based downscope recommendation rather than promoting the package
   to human-gate readiness.

The likely outcome from the currently available evidence is a reviewed
downscope package, not an unblocked human-gate package, because exact
period/luminosity denominator mapping, schema-matched off-peak detector MC or
acceptance covariance, ALEPH Ref. 41/equivalent full covariance, and a
ZFITTER-equivalent ISR/EW fit implementation remain unavailable locally.

## Planned Scripts After Approval

I will add versioned scripts rather than overwrite v5 behavior:

- `phase4_inference/src/p4b_hadronic_lineshape_gate_v6.py`
  - Reads existing Phase 4a and v5 JSON artifacts.
  - Builds row-level 10% cross-section candidate inputs for the twelve local
    assigned ALEPH Table 4 rows.
  - Audits exact period/luminosity denominator status from existing
    diagnostics and local metadata.
  - Audits `tgenBefore` generated-before denominator semantics from local MC
    branch/tree evidence.
  - Builds a row-level candidate covariance from selected-count statistics,
    published luminosity statistical terms where available, existing
    luminosity systematic source covariance where defensible, and common MC
    efficiency uncertainty for the generated-before candidate.
  - Runs a reduced-parameter fit diagnostic only if it can be sourced without
    new uncited constants. Any fixed `M_Z` or `Gamma_Z` values will be read
    from cited local source artifacts or the strategy, not from memory.
  - Writes a machine-readable blocker matrix and human-gate decision.

- `phase4_inference/src/plot_p4b_hadronic_lineshape_gate_v6.py`
  - Produces only publication-rule-compliant PDF/PNG figures, with explicit
    uncertainties for all derived quantities and ALEPH Open Data labels.

- `phase4_inference/src/check_partial_artifact.py`
  - Adds v6 checks after the v6 outputs exist:
    `phase4c_authorized=false`, no final-parameter quotes, no Table 21
    calibration, no count-derived luminosity, row/covariance consistency,
    fit triviality status, and explicit human-gate/downscope decision.

- `pixi.toml`
  - Adds `p4b-hadronic-lineshape-gate-v6` and
    `p4b-hadronic-lineshape-plots-v6`.
  - Adds them to `p4b` and `all` only after outputs/checks are stable.

No AN update is planned in this executor pass. A later note-writer/typesetter
task must update and compile the Phase 4b AN if v6 passes review or if the
orchestrator wants the downscope package rendered for human review.

## Planned Machine-Readable Outputs

Primary artifact:

- `phase4_inference/4b_partial/outputs/HADRONIC_LINESHAPE_GATE_v6.md`

Result files:

- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_gate_v6_status.json`
- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_row_inputs_v6.json`
- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_row_inputs_v6.csv`
- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_period_mapping_v6.json`
- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_generated_before_semantics_v6.json`
- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_covariance_v6.json`
- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_reduced_fit_v6.json`
- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_unblockability_matrix_v6.json`

If the audit proves one or more blockers cannot be resolved from the
available archived inputs, `hadronic_lineshape_gate_v6_status.json` will
carry:

- `human_gate_package_ready: false`
- `phase4c_authorized: false`
- `final_results_authorized: false`
- `downscope_recommendation: "formal_review_required"`
- `required_external_inputs`: exact source requests for period mapping,
  correction/background applicability, off-peak acceptance, full covariance,
  and ISR/EW fit implementation.

## Planned Figures

All figures will be written to
`phase4_inference/4b_partial/outputs/figures` as PDF and PNG:

- `hadronic_lineshape_v6_row_cross_sections.{pdf,png}`:
  twelve row-level generated-before candidate cross sections with explicit
  candidate uncertainties. Table 21 may appear only as a validation-only
  overlay and will be serialized with `table21_used_for_calibration=false`.

- `hadronic_lineshape_v6_table21_ratios.{pdf,png}`:
  row-level ratios or pulls to Table 21 references, with rows marked as
  independent validation versus ratio-only/indicative-luminosity diagnostics.
  This figure is for discrepancy localization, not calibration.

- `hadronic_lineshape_v6_covariance_correlation.{pdf,png}`:
  row-level candidate covariance correlation matrix using the approved
  mplhep square colorbar helper.

- `hadronic_lineshape_v6_reduced_fit_residuals.{pdf,png}`:
  residuals for the reduced-parameter diagnostic fit if such a fit is
  defensible. If not, the script will not create a fake fit figure; the JSON
  will record `fit_not_performed_reason`.

- `hadronic_lineshape_v6_blocker_matrix.{pdf,png}`:
  compact visual summary of blockers, attempted evidence, and pass/fail
  status, with no physics-result values.

## Blocker-Specific Plan

`exact_local_period_and_luminosity_denominator_mapping`

- Use the twelve row-level candidate assignments only as
  same-year/nearest-energy diagnostic mappings.
- Serialize rows with large residuals, indicative luminosity rows, and
  rows lacking official run-boundary proof.
- Pass condition for human gate: an official source maps local `RunNo` or
  file provenance to ALEPH Table 4 period labels, luminosity denominators,
  and any archive/prescale semantics.
- Expected v6 result from current evidence: still blocked.

`correction_background_applicability`

- Keep EP-99-104 Table 9 published correction/background values as
  candidate-only unless local compact-aftercut denominator equivalence and
  background channel applicability are proven.
- Do not use Table 21 agreement, implied archive fractions, or count ratios
  to set corrections.
- Pass condition for human gate: source-specific efficiency/background
  applicability and covariance for the local archive denominator.
- Expected v6 result from current evidence: still candidate-only.

`full_generated_to_selected_efficiency`

- Audit `tgenBefore`, `tgen`, and `t` file-by-file using local MC. Record
  branch availability, entry counts, energy coverage, selection flag meaning,
  and whether the selected numerator is compatible with a generated-before
  denominator.
- If supported, mark it only as a near-peak MC generated-before candidate,
  not scan-wide final efficiency.
- Pass condition for human gate: generated-before denominator semantics
  reviewed, selection-equivalence established, and off-peak/period coverage
  uncertainty supplied.
- Expected v6 result from current evidence: possibly improved to
  near-peak candidate-reviewed evidence, but not a scan-wide final
  efficiency.

`offpeak_acceptance_or_detector_mc`

- Use existing local/Phase 4a evidence: local detector MC is peak-only while
  data include off-peak rows; EP-99-104 official off-peak MC context is not
  schema-matched to the local compact archive.
- Do not activate the published ALEPH off-peak efficiency-decrease statement
  as a local correction unless selection equivalence and covariance are
  supplied.
- Pass condition for human gate: accessible off-peak detector MC matching
  the local schema, or a citable acceptance-versus-energy correction with
  uncertainties and correlations for this archive.
- Expected v6 result from current evidence: still blocked.

`full_fit_covariance`

- Build the strongest non-final row-level candidate covariance possible
  from current source-backed terms.
- Validate symmetry, PSD status, finite values, condition number, rank, and
  whether any component dominates.
- Explicitly list missing final components: correction/background covariance,
  beam-energy covariance convention, ALEPH Ref. 41/equivalent full covariance,
  off-peak acceptance covariance, and final corrected-cross-section
  covariance.
- Pass condition for human gate: all final covariance components active and
  reviewable with source provenance.
- Expected v6 result from current evidence: improved diagnostic covariance,
  still not final.

`isr_convoluted_fit_implementation`

- Do not promote the current toy Lorentzian.
- If a reduced fit is run, it will be labelled as a diagnostic with fixed
  cited external `M_Z`/`Gamma_Z` or other source values and fewer free
  parameters than row-level points, so it avoids the v5 `ndf=0` triviality.
- Do not claim a ZFITTER-equivalent ISR-convoluted implementation unless all
  formulae, coefficients, units, and validation targets are cited and
  implemented.
- Pass condition for human gate: reviewed ISR/EW model parity with ALEPH
  contract, including photon exchange, gamma/Z interference, beam-energy
  treatment, and full covariance.
- Expected v6 result from current evidence: reduced non-final diagnostic
  only, with final ISR/EW fit still blocked.

`fit_triviality_alarm`

- The three-point/three-parameter fit remains invalid as validation.
- A v6 diagnostic fit may count only if it has positive degrees of freedom
  and nonzero chi2/p-value evaluation using the row-level covariance.
- Even if the triviality alarm is cleared for the diagnostic, final results
  remain unauthorized unless all other blockers are cleared.

## Human-Gate Readiness Criteria

`human_gate_package_ready` may be true only if all are true:

- Exact local period/luminosity denominator mapping is recovered or formally
  reviewed as sufficient for the limited scope.
- Correction/background applicability is active with source-specific
  uncertainties and covariance.
- Generated-to-selected efficiency semantics are reviewed and applicable to
  the selected data scope.
- Off-peak acceptance/detector MC coverage is active or the scope is
  formally narrowed so off-peak acceptance is not needed.
- Full fit covariance is constructed, PSD/condition/rank checked, and uses
  full covariance in chi2.
- ISR-convoluted Breit-Wigner or reviewed ZFITTER-equivalent model is active
  for any lineshape validation.
- Fit validation has positive degrees of freedom and no circular inputs.
- No Table 21, archive fraction, or count-derived luminosity calibration is
  used.
- No final full-data or Phase 4c output is produced.

If any item fails, v6 will not request human-gate approval. It will instead
produce the downscope recommendation and required external input list for
review.

## Verification After Approval

Planned Pixi-only checks:

```bash
pixi run p4b-hadronic-lineshape-gate-v6
pixi run p4b-hadronic-lineshape-plots-v6
pixi run p4b-check
pixi run p4a-check
pixi run lint-plots
git diff --check
```

I will also run JSON validation with Pixi-managed Python for all new v6 JSON
files. No bare `python`, `pip`, or `conda` will be used.

## Expected Decision After v6

Given the current evidence, v6 is expected to produce a stronger, reviewable
blocked/downscope package rather than a human-gate-ready package. The main
new value will be:

- row-level twelve-point diagnostics that remove the three-point fit
  triviality as the only fit check;
- a generated-before denominator semantics audit;
- a fuller row-level covariance diagnostic;
- an explicit proof ledger for why final local hadronic lineshape human-gate
  approval still requires external inputs or a formal scope change.

The review panel can then adjudicate whether the evidence supports a formal
downscope or whether the orchestrator should pause for external ALEPH period,
correction, covariance, off-peak MC, or ZFITTER-equivalent inputs.
