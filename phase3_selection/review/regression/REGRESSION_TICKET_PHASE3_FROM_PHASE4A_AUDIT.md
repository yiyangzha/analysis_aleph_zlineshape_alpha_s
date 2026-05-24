# Regression Ticket: Phase 3 From Phase 4a Audit

Date: 2026-05-24 UTC  
Investigator session: `investigator_phase3_from_phase4a_20260524T`  
Triggering phase: Phase 4a regression audit committed in `d1d6abb`  
Trigger ticket: `phase4_inference/4a_expected/review/regression/REGRESSION_TICKET_PHASE3_FROM_PHASE4A_AUDIT.md`  
Origin phase to fix first: **Phase 3 selection and detector-level thrust/input modeling**  
Blocking: Phase 4b human gate and Phase 4c full-data unblinding  
Process limitation: repository instructions require subagents to use `model: "opus"`, but this tool invocation exposes no model override. This investigator proceeded with the inherited model and records the limitation here and in the session/regression logs.

## 1. Origin Hypothesis

The working origin is Phase 3 selected detector-level thrust and selection-input
modeling, not Phase 4a correction-factor or covariance tuning.

The issue is that Phase 3 hands Phase 4a a selected detector-level `t/Thrust`
target and `t -> tgen` response-preparation path even though Phase 3 already
documents poor selected data/MC modeling for thrust and several selection/input
variables. The Phase 4a audit then shows that the Phase 4b tension is already
visible at detector level before any correction is applied, so absorbing the
failure by changing Phase 4a correction factors, covariance sizes, binning, fit
ranges, or method choice would violate the no-tuning guard.

Evidence from Phase 4b and Phase 4a:

- The Phase 4b v2 arbiter fixes the original D19 scope error: `peak` is the
  primary validation partition and `all_scan` is cross-check only. The primary
  `peak` corrected-thrust validation still fails with chi2/ndf =
  35.54895677015289/9 = 3.9498840855725437 and p =
  4.7657858758371144e-05. The response-matched `1994_near_peak` diagnostic
  also fails with chi2/ndf = 38.14345019943581/9 = 4.238161133270646 and p =
  1.642807796952022e-05.
- `thrust_regression_audit_from_4b.json` records the detector-level cascade
  evidence. In the `peak` partition, detector-level data/MC ratios are
  0.9344491250464941 in tau 0.16-0.20 and 0.9615299114614473 in tau 0.20-0.30.
  In the `1994_near_peak` diagnostic, the same bins are 0.931589151707906 and
  0.9497182987614535. The audit status is `phase3_cascade_recommended`, and
  `used_for_nominal_phase4a_model` is false.
- `thrust_response_diagnostics.json` keeps the no-tuning guard explicit:
  no response, binning, method, covariance, or systematic choice is selected
  using the 10 percent data p-value. The nominal `t/Thrust -> tgen/Thrust`
  response has diagonal fraction 0.5889609661206611 and condition number
  11.985378155252175. The event-key matched `tgenBefore` response is numerically
  identical for selected pairs, but is not promoted to nominal without archive
  semantic documentation.
- The Phase 4a audit decomposes the response/covariance problem enough to stop
  a Phase 4a-only patch: the detector-level tail deficit precedes correction,
  and changing Phase 4a model choices after seeing the 10 percent residual is
  not allowed.

Evidence from Phase 3:

- `SELECTION.md` reports selected detector-level `Thrust` as poor diagnostic
  modeling: normalized-shape chi2/ndf = 6.571503312047378 after the stored
  archive `passesAll` selection. Other selected inputs also fail badly:
  `nParticle` chi2/ndf = 66.47423745085304, scalar visible momentum chi2/ndf =
  78.81056998122956, charged hadron multiplicity chi2/ndf =
  25.048639327435712, missing momentum chi2/ndf = 6.616353620214821, and
  aplanarity chi2/ndf = 14.455013005571633.
- The alternative explicit selections do not rescue thrust modeling. In
  `selection_comparison.json`, thrust chi2/ndf is 9.3808449183316 for the loose
  selection and 8.290734998680925 for the tight selection, while the stored
  archive selection remains the final diagnostic choice.
- `SELECTION_CORRECTED_SCOPE.md` reactivates the hadronic/thrust branch for
  Phase 4a handoff, but its thrust validation is branch-mechanics preparation:
  a 1000-event data slice and a 1000-event MC slice recompute `t/Thrust` to
  median absolute deltas around 1e-5. That confirms branch arithmetic on two
  small slices; it does not validate full selected detector-level thrust
  modeling, year/file dependence, or archive-selection semantics.
- Phase 3 defines selected hadronic yields using stored `passesAll` plus finite
  `Energy`, `Thrust`, `nParticle`, and `nChargedHadrons`. The component flag
  `passesNeuNch` is read but intentionally excluded from the final archive
  cutflow because including it would define a stricter component-flag
  intersection than the stored sample. This is a plausible origin surface for
  a selected-tail composition problem and must be audited quantitatively.
- Phase 3 data span 1992-1995 and local energies from 89.377998 to
  93.043999 GeV; the local detector-level MC is single-energy 1994 MC at
  91.199997 GeV. Phase 3 prepares 2,444,238 selected `peak` data events,
  131,391 `near_peak_side`, 123,613 `low_scan`, and 190,301 `high_scan`, but
  Phase 4a/4b nominal thrust corrections are near-peak MC-based. The file/year
  and energy composition matching must therefore be checked at the detector
  level before a corrected thrust validation can be trusted.

## 2. Impact Trace

### Phase 3 outputs affected

These Phase 3 artifacts are in scope for a non-destructive regression update or
superseding version:

- `phase3_selection/outputs/SELECTION.md`, because it already records selected
  thrust as poor diagnostic modeling and supplies the detector-level plots later
  copied downstream.
- `phase3_selection/outputs/SELECTION_CORRECTED_SCOPE.md`, because it activates
  the corrected hadronic/thrust handoff but leaves detector-level thrust
  modeling, selected-branch semantics, and archive-selection semantics as
  Phase 4a handoff issues.
- `phase3_selection/outputs/thrust_branch_validation_corrected_scope.json`,
  because it validates branch mechanics on limited slices, serializes `t ->
  tgen` response preparation, and leaves `tgenBefore` semantics unresolved.
- `phase3_selection/outputs/variable_quality.json` and
  `phase3_selection/outputs/hadronic_histograms.npz`, because they contain the
  selected detector-level data/MC thrust and input-variable evidence.
- `phase3_selection/outputs/hadronic_yields_corrected_scope.json`, because the
  selected-yield and local scan-group counts depend on the same `passesAll` plus
  finite-variable selection definition.
- Phase 3 diagnostic figures, especially `selected_thrust`, selected
  event-shape/input-variable ratio plots, and selection-comparison plots, if the
  fixer changes or supersedes the selection, branch choice, binning used for
  diagnostics, or composition grouping.
- Phase 3 code that constructs these outputs:
  `corrected_scope_processing.py`, `hadronic_diagnostics.py`,
  `plot_hadronic_diagnostics.py`, and `write_selection_corrected_scope.py`.

The older Phase 3 recovery evidence for missing independent lepton channels,
luminosity non-derivation, and local four-channel blockers is reusable unless
the fixer intentionally changes the measurement scope. The Phase 3 exact local
energy/file inventory is reusable as input, but any selected counts or
histograms must be regenerated if the selected event definition changes.

### Phase 4a artifacts affected

All Phase 4a thrust expected-inference products that consume Phase 3 selected
thrust or the Phase 3 `t -> tgen` response-preparation contract are blocked
until Phase 3 is fixed and reviewed:

- `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED.md`
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v3.{md,tex,pdf}`
- `phase4_inference/4a_expected/outputs/results/thrust_expected_result.json`
- `phase4_inference/4a_expected/outputs/results/thrust_validation.json`
- `phase4_inference/4a_expected/outputs/results/thrust_systematics.json`
- `phase4_inference/4a_expected/outputs/results/thrust_response_diagnostics.json`
- `phase4_inference/4a_expected/outputs/results/thrust_covariance_decomposition.json`
- `phase4_inference/4a_expected/outputs/results/thrust_reduced_covariance_diagnostics.json`
- `phase4_inference/4a_expected/outputs/results/thrust_regression_audit_from_4b.json`
- Any Phase 4a commitment/status JSONs that classify D19 support.

The Phase 4a audit machinery, response/covariance diagnostic code, ALEPH source
transcriptions, no-count-derived-luminosity guards, and hadronic-lineshape
readiness material are reusable. If Phase 3 marks thrust unsupported, Phase 4a
must rebuild the expected artifact and note around that downscope rather than
retrying correction tuning.

### Phase 4b artifacts affected

The Phase 4b v2 validation package remains evidence of the failed state only.
It is not a PASS package and cannot be used for human-gate approval:

- `phase4_inference/4b_partial/outputs/INFERENCE_PARTIAL.md`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v2.{md,tex,pdf}`
- `phase4_inference/4b_partial/outputs/results/partial_thrust_data_result.json`
- `phase4_inference/4b_partial/outputs/results/partial_validation_comparisons.json`
- `phase4_inference/4b_partial/outputs/results/partial_covariance_diagnostics.json`
- `phase4_inference/4b_partial/outputs/results/partial_thrust_partition_diagnostics.json`
- `phase4_inference/4b_partial/outputs/arrays/partial_thrust_arrays.npz`
- All Phase 4b thrust validation, pull, covariance, partition-summary, and
  whitened-residual figures.

Reusable Phase 4b pieces are the fixed 10 percent split seed `2026052304`, the
BLAKE2b event-key hash method, selected-key digest
`835d24b1caca6aa95fc5ad0ad5caa19c`, the blinding guard, and the partitioning
roles: `peak` primary, `1994_near_peak` response-matched diagnostic,
side/scan partitions as diagnostics, and `all_scan` as cross-check only.

### Phase 4c status

Phase 4c remains fully blocked. No full-data corrected thrust, full-data
alpha_s extraction, or full-data unblinding may proceed until Phase 3 is fixed
and reviewed, Phase 4a is rebuilt and reviewed, Phase 4b is rerun with the same
fixed 10 percent split and passes full review, and the human gate explicitly
approves the compiled Phase 4b PDF.

## 3. Scope For The Phase 3 Fixer

The fixer must produce a plan first, then implement non-destructive Phase 3
regression outputs. Do not patch Phase 4a or Phase 4b prose around the failure.
Do not choose a Phase 3 selection, branch, binning, or support/downscope outcome
because it improves the Phase 4b 10 percent p-value.

Expected rework scale: 4 to 8 agent-hours for Phase 3 investigation,
implementation, figures, artifact writing, and local verification, plus the
downstream Phase 4a/4b rebuild and review time.

Concrete Phase 3 tasks:

1. **Selected `t` branch semantics.**
   - Audit whether reconstructed `t/Thrust` is the correct detector-level
     branch for the D19 `tau = 1 - Thrust` correction target. Compare available
     thrust-like reconstructed branches: `Thrust`, `ThrustCorr`,
     `ThrustCorrInverse`, `ThrustWithMissP`, `Thrust_charged`,
     `Thrust_neutral`, and `nChargedHadrons_GT0p4Thrust`.
   - Extend recomputation beyond the current 1000-event 1992 data and
     `LEP1MC1994_recons_aftercut-001.root` slices. Use a stratified check over
     data years/files/scan groups and representative MC files, or justify a
     narrower scope from file-level invariance evidence.
   - Serialize detector-level branch comparisons in the same tau bins used by
     Phase 4a/4b: [0.00, 0.02, 0.04, 0.06, 0.08, 0.10, 0.12, 0.16, 0.20, 0.30,
     0.50]. Include tail ratios for 0.16-0.20 and 0.20-0.30 by file/year/group.
   - Keep truth-branch semantics separate: `tgen` and `tgenBefore` still require
     documented particle-level interpretation. Do not promote `tgenBefore` to
     nominal solely because selected event-key matching gives identical binned
     distributions.

2. **`passesAll` versus component-flag behavior.**
   - Quantify the relationship between stored `passesAll` and the available
     component flags: `passesNTupleAfterCut`, `passesTotalChgEnergyMin`,
     `passesNTrkMin`, `passesSTheta`, `passesMissP`, `passesISR`, `passesWW`,
     and `passesNeuNch`.
   - Produce selected counts, thrust/tau histograms, and data/MC ratios for at
     least these candidate definitions: stored `passesAll`; cumulative component
     intersection excluding `passesNeuNch`; cumulative component intersection
     including `passesNeuNch`; and the existing explicit loose/tight diagnostic
     selections.
   - Determine whether `passesNeuNch` or any other component flag creates
     period-dependent or tail-dependent behavior that was hidden by the current
     final-mask cutflow.
   - Any chosen archive-selection definition must be justified by ntuple
     semantics or predeclared MC/data-quality criteria, not by the 10 percent
     p-value.

3. **Year/file/energy composition matching.**
   - Rebuild detector-level thrust diagnostics by file, branch-year metadata,
     exact local energy, and scan group using the existing Phase 3 inventory.
   - Explicitly compare `peak` data against the 1994 single-energy MC at
     91.199997 GeV and isolate the `1994_near_peak` subset used as the
     Phase 4b response-matched diagnostic.
   - Report whether the tail deficit is concentrated in specific files,
     years, local-energy rows, scan groups, or the whole selected peak sample.
   - Preserve the existing rule that local MC is near-peak only unless a cited
     acceptance-versus-energy correction or additional off-peak MC is activated.

4. **Detector-level thrust tail modeling.**
   - Reproduce the detector-level data/MC comparison in Phase 4a/4b tau bins
     before correction, not just in the older 50-bin `Thrust` plotting grid.
   - Quantify bin pulls, ratio uncertainties, chi2/ndf, and tail-bin effects for
     normalized shapes under each audited branch and selection definition.
   - Compare the same diagnostics to the existing full selected Phase 3
     histogram evidence so the new ticketed result explains why the old
     selected-thrust chi2/ndf = 6.571503312047378 did or did not predict the
     Phase 4b tail deficit.

5. **Selected event-shape and selection-input diagnostics.**
   - Extend the variable-quality table to the selected event-shape branches and
     selection inputs relevant to the thrust target: thrust variants,
     `nParticle`, `nChargedHadrons`, scalar visible momentum, `missP`, `missPt`,
     `Sphericity`, and `Aplanarity`.
   - Provide per-variable decisions with support/downscope implications, not
     only plot-only captions. If inputs remain poorly modeled, specify whether
     they invalidate thrust correction support or require a restricted selected
     sample with documented semantics.
   - Regenerate individual 10 by 10 ratio plots as needed, save PDF and PNG,
     run plot linting, and ensure captions do not present poor modeling as
     acceptable validation.

6. **Support or downscope decision.**
   - End the Phase 3 fix with an explicit status for D19 thrust support:
     `supported_for_phase4a`, `supported_only_with_restricted_conditions`, or
     `unsupported_downscope_required`.
   - If the local archive cannot validate detector-level thrust after the
     branch, selection, and composition audits, mark thrust-based alpha_s
     unsupported/downscoped for this local archive. Do not leave the failure as
     a Phase 4a correction-tuning problem.
   - If a restricted support path is chosen, the restriction must be defined
     before looking at any revised Phase 4b p-value and must be traceable to
     archive documentation, MC-only closure/response behavior, or Phase 3
     detector-level diagnostics.

Required Phase 3 outputs for the fixer:

- A versioned/superseding Phase 3 regression artifact, for example
  `phase3_selection/outputs/SELECTION_PHASE3_REGRESSION_FROM_4A.md`.
- Machine-readable JSONs for branch semantics, `passesAll`/component-flag
  behavior, year/file/energy composition, detector-level tau-bin ratios, and
  D19 support/downscope status.
- Updated or superseding figures for any detector-level comparisons used in the
  decision.
- Updated pixi tasks and `all` chain only if new scripts are added.
- A Phase 3 review package with a fresh independent Phase 3 review and plot
  validation if figures change.

## 4. Non-Tuning Guard

The 10 percent Phase 4b data may diagnose the failure origin only. It must not
be used to tune Phase 3 selections, branch choices, binning, correction factors,
covariance sizes, systematic source magnitudes, fit ranges, or method choice to
improve the Phase 4b p-value.

Permitted inputs for a Phase 3 support or downscope decision are:

- archive documentation or branch semantics evidence;
- Phase 3 detector-level data/MC diagnostics that are not optimized against the
  Phase 4b p-value;
- MC-only response, closure, stress, and branch-comparison evidence;
- predeclared selection semantics from the archive flags;
- cited external uncertainty or validation evidence.

If the fixer uses the 10 percent tail ratios, it must label them as diagnostic
evidence for origin localization only and keep all nominal choices justified by
the allowed inputs above.

## 5. Downstream Cascade

Required cascade after the Phase 3 fix:

1. Re-run Phase 3 non-destructively and produce the superseding written
   artifact plus machine-readable outputs and figures.
2. Re-review Phase 3 with the required independent review. Include plot
   validation if any Phase 3 figures are changed or added.
3. Rebuild Phase 4a expected inference from the reviewed Phase 3 outputs.
   If Phase 3 changes the thrust support status, branch choice, selection
   definition, or detector-level composition, rebuild Phase 4a response,
   correction, covariance, closure/stress, figures, `INFERENCE_EXPECTED.md`,
   and the Phase 4a AN/PDF as needed.
4. Re-review Phase 4a at the level appropriate to the change. A changed D19
   thrust method or downscope requires a fresh 4-bot plus BibTeX review, not a
   narrow prose-only check.
5. Re-run Phase 4b fixed-seed validation with the exact same 10 percent split,
   seed `2026052304`, selected-key digest
   `835d24b1caca6aa95fc5ad0ad5caa19c`, and D19 partitioning roles. Do not
   access or produce Phase 4c full-data results.
6. Rebuild Phase 4b JSON outputs, arrays, figures, `INFERENCE_PARTIAL.md`, and
   `ANALYSIS_NOTE_4b_v*.{md,tex,pdf}`. Preserve the no-tuning metadata.
7. Run a fresh full Phase 4b 4-bot plus BibTeX review. The human gate may be
   re-presented only after a documented Phase 4b PASS on the compiled PDF.
8. Phase 4c remains blocked until the re-reviewed Phase 4b PDF is approved at
   the human gate.

## 6. Regression Triggers Met

Methodology section 6.7 triggers met:

- **Validation p < 0.05 after Phase 4b remediation.** D19 sample scope was
  corrected in Phase 4b v2, but `peak` still fails with p =
  4.7657858758371144e-05 and `1994_near_peak` fails with p =
  1.642807796952022e-05.
- **Data/MC observable disagreement.** The detector-level thrust/tau tail
  discrepancy is visible before correction in the 10 percent diagnostic, and
  Phase 3 already reports selected thrust data/MC chi2/ndf =
  6.571503312047378.
- **Selection/input modeling disagreement.** Phase 3 selected inputs used to
  define or diagnose the hadronic sample have large normalized-shape
  discrepancies, including `nParticle`, scalar visible momentum, charged
  multiplicity, missing momentum, and aplanarity.
- **Physics issue traceable to an earlier phase.** Phase 4a response/covariance
  auditing did not identify a no-tuning-consistent Phase 4a-only fix and
  explicitly recommends a Phase 3 cascade.

Triggers not currently claimed as met:

- No single named Phase 4a covariance source is confirmed to exceed the
  80 percent dominance threshold after the Phase 4a audit decomposition.
- No GoF toy distribution, flat-prior bin exclusion, visually identical
  independent distribution, final-parameter validation-target deviation, or
  zero-fit-chi2 trigger is the active reason for this ticket.

## 7. Stop Point

This investigator did not edit Phase 3 analysis code, regenerate Phase 3
outputs, or modify Phase 4a/4b artifacts. This ticket scopes the Phase 3 fix
and downstream cascade only. Phase 4b human-gate approval and Phase 4c remain
blocked.
