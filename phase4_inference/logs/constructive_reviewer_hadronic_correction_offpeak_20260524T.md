# Constructive Reviewer Session Log: Hadronic Correction/Off-Peak Contracts

Date: 2026-05-24 UTC

## Session Scope

Targeted constructive review of:

- `phase4_inference/4a_expected/outputs/HADRONIC_CORRECTION_CONTRACT.md`
- `phase4_inference/4a_expected/outputs/hadronic_correction_contract.json`
- `phase4_inference/4a_expected/outputs/HADRONIC_OFFPEAK_ACCEPTANCE.md`
- `phase4_inference/4a_expected/outputs/hadronic_offpeak_acceptance.json`

Write scope:

- `phase4_inference/4a_expected/review/constructive/hadronic_correction_offpeak_constructive_review_20260524T.md`
- `phase4_inference/logs/constructive_reviewer_hadronic_correction_offpeak_20260524T.md`

## Process Limitations

- Repository instructions request all subagents with `model: "opus"`, but this
  spawn interface exposes no opus model override. This review proceeded under
  the inherited model and records that limitation here and in the review.
- No dedicated Read tool is exposed in this interface. I used non-mutating shell
  reads and focused line lookups as the available fallback.
- No RAG MCP/corpus tools were exposed in this interface. This targeted review
  relied on local artifacts and already recovered/cited source context rather
  than new corpus queries.

## Files Read

- `/sandbox/work/jfc/src/agents/constructive_reviewer.md`
- `prompt.md`
- `phase4_inference/CLAUDE.md`
- `phase4_inference/input_recovery/outputs/UNBLOCKING_REQUEST.md`
- `phase4_inference/4a_expected/outputs/HADRONIC_COVARIANCE_CONTRACT.md`
- `phase4_inference/4a_expected/outputs/HADRONIC_CORRECTION_CONTRACT.md`
- `phase4_inference/4a_expected/outputs/hadronic_correction_contract.json`
- `phase4_inference/4a_expected/outputs/HADRONIC_OFFPEAK_ACCEPTANCE.md`
- `phase4_inference/4a_expected/outputs/hadronic_offpeak_acceptance.json`
- `experiment_log.md`
- `/sandbox/work/jfc/src/methodology/06-review.md`
- `/sandbox/work/jfc/src/conventions/extraction.md`
- `phase4_inference/src/check_expected_artifact.py`
- Prior constructive reviews in
  `phase4_inference/4a_expected/review/constructive/` for style and local
  convention.

## Review Summary

The contracts correctly avoid final corrected cross sections, final
`M_Z`/`Gamma_Z`/`sigma0_had`, correction activation, off-peak correction
activation, and Table 21/archive-fraction circularity. The external requests
are mostly actionable, with the off-peak request especially explicit about
schema mapping, denominator, closure, central values, uncertainties, and
covariance.

The review result is ITERATE because the contracts do not explicitly encode
the phase-transition stop: source preparation only, no Phase 4b, no Phase 4c,
no human-gate/unblinding package, and no final results. The checker also does
not require those contract-local booleans or phrases. This is Category B
because it could cause downstream misuse even though the final-result physics
guards are otherwise strong.

## Output

Wrote:

- `phase4_inference/4a_expected/review/constructive/hadronic_correction_offpeak_constructive_review_20260524T.md`
- `phase4_inference/logs/constructive_reviewer_hadronic_correction_offpeak_20260524T.md`
