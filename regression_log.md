# Regression Log

## 2026-05-23T06:06:37Z - Corrected hadronic-only continuation scope

Investigator: corrected-scope regression investigation.

Trigger: the user corrected the project scope on 2026-05-23. The local ALEPH
`aftercut` ntuples still block independent four-channel reproduction and local
independent R_l/Gamma_l measurements, but they do not block the whole analysis.
Hadronic lineshape, thrust unfolding, thrust-based alpha_s, and
published-input-derived N_nu/R_l quantities must continue with explicit input
provenance.

Origin: Phase 1 strategy revision after Phase 2, especially decisions D10 and
D15 in `phase1_strategy/outputs/STRATEGY.md`. The stale conclusion propagated
to `COMMITMENTS.md`, `phase3_selection/outputs/SELECTION.md`, and
`phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED.md`.

Ticket: `phase1_strategy/REGRESSION_TICKET.md`.

Required cascade: revise Phase 1 strategy/commitments non-destructively and
re-review; reuse Phase 2 archaeology except for targeted thrust/provenance
additions if needed; extend/re-run Phase 3 for hadronic scan yields,
efficiency/provenance, and thrust-unfolding planning; rebuild Phase 4a expected
inference and AN/PDF under the corrected scope; do not advance Phase 4b until
the revised 4a passes review.

## 2026-05-23 UTC - Phase 4b regression investigation

Investigator: `investigator_phase4b_regression_20260523T`.

Trigger: Phase 4b 10 percent corrected-thrust validation failed with chi2 =
34.800622 for 9 dof, chi2/ndf = 3.866736, p = 6.460568e-05, max pull =
2.959619, and status `review_required_chi2_alarm`. The arbiter classified this
as a section 6.7 regression trigger and blocked the human gate.

Diagnosis: the first fix phase is Phase 4b sample definition/application. The
current implementation aggregates all fixed-seed selected data across scan
groups and applies frozen Phase 4a near-peak correction factors and covariance.
This conflicts with the D19 peak-response commitment unless partition
diagnostics show the scan-inclusive comparison is only a labelled cross-check.
The investigation cannot yet assign the underlying physics origin uniquely;
the ticket defines a stop-point diagnostic sequence that escalates to Phase 4a
or Phase 3 only if peak-matched diagnostics still fail or point upstream.

Ticket: `phase4_inference/4b_partial/review/regression/REGRESSION_TICKET.md`.

Required cascade: add fixed-seed partition thrust diagnostics and no-tuning
metadata in Phase 4b, fix the pull-plot legend overlap, regenerate Phase 4b
artifact/AN/PDF, and re-run fresh Phase 4b 4-bot+bib review before human gate.
Phase 4c remains blocked.
