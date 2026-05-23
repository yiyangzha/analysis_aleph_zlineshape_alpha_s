# Phase 4b Regression Ticket: Corrected-Thrust 10 Percent Validation Alarm

Date: 2026-05-23  
Investigator session: `investigator_phase4b_regression_20260523T`  
Triggering phase: Phase 4b fixed-seed 10 percent data validation  
Recommended first fix phase: **Phase 4b sample definition/application**

## Origin

The immediate failing component is the Phase 4b corrected-thrust validation. The arbiter classifies the Phase 4b gate as REGRESS because `partial_validation_comparisons.json` records full-covariance chi2 = 34.800622 for 9 dof, chi2/ndf = 3.866736, p = 6.460568e-05, max pull = 2.959619, and global status `review_required_chi2_alarm`. The same finding is reported by the physics, critical, and constructive reviews.

The evidence is not sufficient to assign a unique underlying physics origin yet. The first fix must be in Phase 4b because the current 4b implementation forms a single aggregate thrust spectrum from all fixed-seed selected data, spanning all years and scan groups, then applies the frozen Phase 4a near-peak correction factors and covariance to that aggregate. In `phase4_inference/src/p4b_partial_data.py`, `data_records()` includes every data file with a `t` tree, `build_partial_data()` accumulates one global `tau_counts` array, and `build_thrust_outputs()` applies `expected["correction_factors"]` to that global spectrum. The code serializes scan-group selected yields, but not scan-group thrust spectra or per-partition corrected residuals.

This matters because Phase 1 D19 is binding: the nominal thrust alpha_s path uses peak data only with the local 1994/near-peak detector response unless a validated scan-dependent response is recovered. It also says scan-inclusive thrust may be reported only as a separately labelled cross-check after energy-dependent response closure passes. Phase 1 also requires an off-peak acceptance treatment when scan data are used with single-energy MC.

Therefore the first origin candidate is a Phase 4b sample-definition/application mismatch: the primary readiness validation may be treating scan-inclusive data as if the near-peak response were valid for all scan groups. This does not prove that Phase 4a or Phase 3 is sound; it defines the required diagnostic stop point.

## Origin Candidates And Diagnostic Sequence

1. **Phase 4b sample definition/application - first fix phase.**
   - Evidence: the 10 percent sample contains all six data files and all scan groups. `partial_hadronic_yields.json` has selected counts of 244,682 peak, 12,960 near-peak-side, 12,443 low-scan, and 19,046 high-scan events. The current thrust result uses one aggregate `raw_detector_selected_tau_counts` vector, not partitioned vectors.
   - Required diagnostic: produce fixed-seed thrust diagnostics for peak-only, 1994/near-peak-only if distinct from the peak group, near-peak-side, low-scan, high-scan, and combined off-peak/sideband groups. Use only the already-unblinded 10 percent event keys and the frozen Phase 4a inputs.
   - Stop point: if peak-only and 1994/near-peak-only pass the predeclared chi2/pull criteria while off-peak groups fail, the origin is Phase 4b scope/application plus missing scan-dependent response. The nominal 4b validation should become peak-only; scan-inclusive thrust stays a labelled cross-check until an energy-dependent response uncertainty or off-peak response is implemented.

2. **Phase 4a response/covariance model.**
   - Evidence: Phase 4a MC split closure passes, chi2 = 7.182719 for 9 dof, p = 0.618102, and the alternative NNLS and stress tests pass. However, the Phase 4b detector-level data/MC ratios have a coherent tail deficit, and the corrected 10 percent comparison has p = 6.460568e-05 after adding data statistics and the carried Phase 4a model covariance.
   - Required diagnostic: if the peak-matched 10 percent partition still fails, decompose residuals by covariance eigenmode, covariance component, and bin contribution. Audit normalization-constraint handling, response semantics (`tgen` vs `tgenBefore`), correction-method covariance, and whether the Phase 4a model covariance undercovers real data/MC shape differences.
   - Stop point: if the peak-matched residual is incompatible before any scan contamination, regress to Phase 4a and revise the expected response/covariance model non-destructively.

3. **Phase 3 selection/input modelling.**
   - Evidence: Phase 3 validates the reconstructed `Thrust` branch on a 1000-event slice and prepares a `t -> tgen` response, but it explicitly warns that branch presence and recomputation do not prove final particle-level semantics. Phase 3 also records the single-energy MC limitation for off-peak use.
   - Required diagnostic: if the detector-level peak data/MC ratio already fails before correction, or if the failing partition aligns with selection-sensitive variables, trace the issue to Phase 3 selection, energy dependence, branch semantics, and data/MC modelling inputs.
   - Stop point: if the discrepancy is visible at detector level in the peak-matched sample and cannot be explained by Phase 4a covariance/application, regress to Phase 3.

4. **Phase 1 strategy commitment scope.**
   - Evidence: D19 permits scan-inclusive thrust only as a cross-check after energy-dependent response closure. The current Phase 4b artifact lists D10/D17 commitments but does not list or clear D19 in `partial_commitment_status.json`.
   - Required diagnostic: if the intended primary 4b validation remains scan-inclusive, a formal Phase 1 strategy revision is required before continuing. If the intended nominal result is peak-only, no strategy revision is needed; Phase 4b must align its primary validation with D19 and demote scan-inclusive output to cross-check status.

## Impact Trace

Invalidated until regression is resolved:

- `phase4_inference/4b_partial/outputs/INFERENCE_PARTIAL.md`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v1.{md,tex,pdf,log}`
- `phase4_inference/4b_partial/outputs/results/partial_thrust_data_result.json`
- `phase4_inference/4b_partial/outputs/results/partial_validation_comparisons.json`
- `phase4_inference/4b_partial/outputs/results/partial_covariance_diagnostics.json`
- `phase4_inference/4b_partial/outputs/arrays/partial_thrust_arrays.npz`
- Phase 4b thrust figures: `partial_detector_thrust_data_mc_ratio`, `partial_corrected_thrust_vs_expected`, `partial_corrected_thrust_pulls`, and `partial_covariance_correlation`
- The Phase 4b human-gate PDF and checklist

Reusable with caveats:

- The deterministic split seed, hash method, selected-key digest, and blinding guard are reusable if the same 10 percent event keys are used.
- `partial_split_manifest.json` and `partial_hadronic_yields.json` are reusable as split/yield diagnostics, but they must be augmented with partitioned thrust outputs.
- Phase 3 corrected-scope selected yields and thrust branch-validation outputs are reusable unless the Phase 4b/4a diagnostics trace the detector-level issue back to selection/input modelling.
- Phase 4a expected outputs are reusable as frozen inputs for the first Phase 4b diagnostic pass. They become invalidated for downstream use only if the peak-matched Phase 4b diagnostic fails and the origin is assigned to Phase 4a response/covariance.
- Phase 1 strategy remains valid if the nominal validation is corrected to peak-only and scan-inclusive results are labelled cross-checks. It must be revised only if the analysis chooses scan-inclusive thrust as nominal without validated scan-dependent response.

## Required Scope

Concrete code/output changes for the fix agent:

1. Extend `phase4_inference/src/p4b_partial_data.py` to accumulate thrust counts by fixed partitions while preserving the existing deterministic 10 percent split:
   - `peak`
   - `1994_near_peak` or equivalent, if distinct from the coarse `peak` scan group
   - `near_peak_side`
   - `low_scan`
   - `high_scan`
   - `off_peak_sideband` = non-peak scan groups
   - `all_scan` retained only as a cross-check
2. For each partition, serialize detector-level counts/density, data/MC ratio against the Phase 4a detector MC, corrected density using frozen Phase 4a factors, data-stat covariance, total diagnostic covariance, pulls, chi2/ndf, p-value, and status.
3. Add an eigenmode or whitened-residual decomposition for the failing comparison(s), plus covariance-component diagnostics using data-stat-only, Phase 4a-model-only, and total covariance. These are diagnostics only.
4. Enforce the no-tuning rule in prose and machine-readable metadata: do not retune correction factors, resize systematics, drop bins, or choose fit ranges based on the 10 percent residuals.
5. Regenerate Phase 4b figures to show the primary peak-matched diagnostic and the scan-inclusive cross-check separately. Regenerate `partial_corrected_thrust_pulls.png` with the legend moved away from the +3 threshold line.
6. Update `INFERENCE_PARTIAL.md` and `ANALYSIS_NOTE_4b_v1` or a new non-destructive v2 with pull RMS, counts of |pull| > 2 and |pull| > 3, partition diagnostics, and the decision rule for clear/iterate/regress.
7. Update `partial_commitment_status.json` to include D19 explicitly.

Do not use any data outside the already-unblinded fixed 10 percent sample. Do not proceed to Phase 4c full data.

## Downstream Cascade

Minimum cascade after the Phase 4b fix:

1. Re-run the Phase 4b executor chain: `pixi run p4b-partial`, `pixi run p4b-plots`, `pixi run p4b-artifact`, and `pixi run p4b-check`.
2. Rebuild the Phase 4b analysis note and PDF through the established pandoc/TeX path.
3. Re-run `pixi run lint-plots`.
4. Fresh Phase 4b 4-bot+bib review is required before human gate.
5. Human gate remains blocked until the re-reviewed compiled PDF is presented and explicitly approved.
6. If peak-matched diagnostics fail, regress to Phase 4a response/covariance, rebuild Phase 4a expected outputs, then re-run Phase 4b and re-review.
7. If detector-level peak diagnostics point to selection/input modelling, regress to Phase 3, re-run affected Phase 3 outputs, then rebuild Phase 4a and Phase 4b.
8. If a formal scan-inclusive nominal thrust scope is chosen, regress to Phase 1 for a strategy revision, then re-run affected downstream phases.

Phase 4c and Phase 5 must not run until Phase 4b passes review and the human gate approves.

## Regression Triggers Met

Methodology section 6.7 triggers met:

- **Validation failure with p < 0.05 without documented remediation.** The primary corrected 10 percent thrust validation has p = 6.460568e-05 and status `review_required_chi2_alarm`.
- **Data/MC disagreement on an observable/input.** The detector-level thrust data/MC ratio shows a coherent shape trend, and the corrected shape comparison remains incompatible with the Phase 4a expected reference.
- **Binding strategy commitment not cleared.** D19 requires peak-only nominal thrust use unless scan-dependent response closure exists; the current primary 4b comparison is scan-inclusive without partition diagnostics.

Local non-regression issue that must still be fixed:

- `partial_corrected_thrust_pulls.png` has a legend overlap with the +3 threshold line. This is a required local plot fix, not the physics origin of the regression.

## Estimate

- Phase 4b partition diagnostics and serialization: 2 to 3 agent-hours.
- Plot updates, AN/artifact update, and checks: 1.5 to 2.5 agent-hours.
- Fresh Phase 4b review cycle after fixes: 1 to 2 agent-hours.
- If escalation to Phase 4a is required: add 3 to 5 agent-hours.
- If escalation to Phase 3 is required: add 4 to 8 agent-hours.
- If Phase 1 strategy revision is required: add 2 to 4 agent-hours plus downstream re-review.
