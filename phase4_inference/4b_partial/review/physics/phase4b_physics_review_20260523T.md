# Phase 4b Physics Review

Reviewer: physics reviewer  
Session: `phase4b_physics_review_20260523T`  
Date: 2026-05-23  
Inputs reviewed:
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v1.pdf`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v1.md`
- `phase4_inference/4b_partial/outputs/INFERENCE_PARTIAL.md`
- `phase4_inference/4b_partial/outputs/results/`
- `phase4_inference/4b_partial/outputs/figures/`
- `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED.md`
- `phase4_inference/4a_expected/outputs/results/`

## Verdict

**REGRESS recommended.** Do not approve Phase 4b for human-gate clearance and do not proceed to Phase 4c full-data unblinding.

The note correctly states that the 10% validation is not a pass, but the physics result is a real validation failure: the corrected 10% thrust comparison has full-covariance chi2/ndf = 34.8006/9 = 3.8667, p = 6.46e-05, maximum absolute pull = 2.96, and status `review_required_chi2_alarm`. The residual pattern is coherent in the figures and table, not an isolated bin fluctuation.

## Category A Findings

### A1. The primary 10% corrected-thrust validation fails and blocks approval

The Phase 4b artifact and note report the primary comparison as full-covariance chi2/ndf = 34.8006/9 = 3.8667 with p = 6.46e-05, plus a secondary comparison to the Phase 4a corrected expected density with chi2/ndf = 43.0460/9 = 4.7829 and p = 2.11e-06. The note states this at `ANALYSIS_NOTE_4b_v1.md:452-459`, and the per-bin table at `ANALYSIS_NOTE_4b_v1.md:499-514` shows the same coherent structure: data are high in the low-tau peak and low through the tail, with pulls of -2.96 in 0.16-0.20 and -2.59 in 0.20-0.30.

The figures `partial_detector_thrust_data_mc_ratio`, `partial_corrected_thrust_vs_expected`, and `partial_corrected_thrust_pulls` confirm the pathology visually. The detector-level data/MC ratio is not a bulk factor-of-two normalization failure, but it has a coherent shape trend. After correction, the same shape tension survives as a high full-covariance chi2. This is exactly the kind of 10% validation alarm that should stop the unblinding sequence.

Required resolution: spawn a regression investigator before any human-gate presentation. The investigation should identify whether the origin is the Phase 4b sample definition, Phase 4a response/covariance model, off-peak energy composition, missing background/ISR/model uncertainty, or a bug in the correction/covariance application. Do not resize the systematic covariance or tune correction factors after seeing the 10% data.

### A2. The all-scan 10% thrust comparison appears inconsistent with the peak-restricted thrust-response commitment

The Phase 1 strategy states that the nominal thrust alpha-s path uses peak data only, restricted to the local 1994/near-peak detector response unless a validated scan-dependent response is recovered; scan-inclusive thrust is allowed only as a separately labelled cross-check after energy-dependent response closure passes (`phase1_strategy/outputs/STRATEGY.md:40`). The same strategy states that off-peak acceptance with single-energy MC is not applicable only for a peak-only thrust result, and must be propagated if scan data are used (`phase1_strategy/outputs/STRATEGY.md:419`).

Phase 4b instead applies the Phase 4a near-peak correction to the deterministic 10% selected hadronic sample across the archived files. The split totals include all six 1992-1995 data files and all scan groups, with 289,131 selected events, and the note explicitly acknowledges that the MC is a single-energy near-peak sample while the data include scan metadata (`ANALYSIS_NOTE_4b_v1.md:448-450`). That comparison may be useful as a cross-check, but it should not be the primary readiness validation for a peak-response thrust branch unless scan-dependent response closure and covariance are active.

Required resolution: in the regression investigation, rerun the fixed-seed Phase 4b thrust diagnostics in at least these partitions before deciding whether the method itself fails: peak-only data matching the Phase 4a response, 1994/near-peak-only data if distinct from the peak scan group, and the off-peak/sideband scan groups separately. If the peak-only comparison still fails, regress to the Phase 4a response/covariance model. If only scan-inclusive partitions fail, keep scan-inclusive thrust out of the primary result until energy-dependent response corrections and uncertainties are implemented.

## Category B Findings

None.

## Category C Findings

None.

## Checks

Blinding is preserved in the reviewed artifacts. I found no full-data observed result, no local lepton-channel result, no local `R_l`, no local `N_nu`, no local `R_l`-based alpha-s, and no count-derived luminosity. The blinding guard records `full_unblinding_performed = false` and lists the forbidden outputs as absent.

The note honestly frames the validation alarm. It does not call the 10% validation a pass, and it states that Phase 4c remains blocked pending review and explicit human approval. That honesty does not clear the physics issue; it means the artifact is reviewable and correctly exposes the blocker.

The method has some resolving power: the 10% data comparison is sensitive enough to reject the carried Phase 4a expectation at high significance. The unresolved question is whether it rejects the physics model/covariance, the use of scan-inclusive data with a peak response, or the implementation. That question must be answered before unblinding.

## Recommendation

Recommend **REGRESS**, with the first investigation focused on the Phase 4b sample definition and the Phase 4a thrust response/covariance. Do not proceed to the human gate or Phase 4c until a re-reviewed Phase 4b artifact resolves the alarm.

## Counts

- Category A: 2
- Category B: 0
- Category C: 0
