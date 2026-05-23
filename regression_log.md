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
