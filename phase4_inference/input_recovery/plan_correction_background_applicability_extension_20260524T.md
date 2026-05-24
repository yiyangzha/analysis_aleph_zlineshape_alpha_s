# Plan: Correction/Background Applicability Source Extension

Date: 2026-05-24 UTC
Session seed timestamp: `20260524T231945Z`

## Process Limitation

Repository instructions require analysis subagents to use `model: "opus"`, but
this API exposes no opus option. This execution cannot claim opus compliance.
No dedicated Read tool is exposed in this interface; required context will be
inspected with non-mutating full-file shell fallbacks.

## Scope

This is a targeted Phase 4b executor pass for the
`correction_background_applicability` blocker only. It will evaluate whether
existing local metadata, DPHEP/FCC CLAS 16 validation context, local compact
flags, or ALEPH EP-99-104 source text can move the blocker beyond
`candidate_only_not_activated`.

Strict standard: published ALEPH Table 9 values and FCC CLAS 16 examples are
not sufficient unless they prove denominator equivalence and source-specific
background applicability for the local compact aftercut archive.

## Inputs To Inspect

- `prompt.md`
- `AGENTS.md`
- `phase4_inference/CLAUDE.md`
- `COMMITMENTS.md`
- `phase4_inference/input_recovery/outputs/hadronic_correction_candidates_ep_99_104.md`
- `phase4_inference/input_recovery/outputs/hadronic_correction_candidates_ep_99_104.json`
- `phase4_inference/4a_expected/outputs/HADRONIC_CORRECTION_CONTRACT.md`
- `phase4_inference/4a_expected/outputs/hadronic_correction_contract.json`
- `phase4_inference/input_recovery/outputs/run_period_local_metadata.md`
- `phase4_inference/input_recovery/outputs/period_luminosity_mapping_source_extension_20260524T224955Z.md`
- `phase4_inference/input_recovery/review/critical/period_luminosity_mapping_source_extension_critical_review_20260524T224955Z.md`
- `phase4_inference/4b_partial/outputs/PHASE4B_INPUT_RECOVERY_READINESS_EXTENSION_20260524T221920Z.md`

## Execution Steps

1. Compare the correction/background requirements against existing source
   evidence and local metadata.
2. Classify each evidence class as blocker-resolving, candidate-only, or
   negative-context evidence.
3. Write a timestamped markdown artifact under
   `phase4_inference/input_recovery/outputs/`.
4. Write a matching timestamped JSON guard file with authorization booleans
   false and provenance labels restricted to the approved vocabulary.
5. Append a concise experiment-log entry and a session log.
6. Run Pixi-managed JSON guard checks and `git diff --check`.

## Non-Actions

- Do not run Phase 4b 10 percent validation.
- Do not update analysis-note markdown, TeX, or PDF files.
- Do not run local fits, derive cross sections, or quote final physics
  results.
- Do not activate correction, background, luminosity, or archive-fraction
  inputs from Table 21 agreement or selected-count agreement.

## Expected Verdict Criteria

The blocker can pass only if denominator equivalence, source-specific
background applicability, uncertainties, and covariance are source-proven and
reviewed for the local compact aftercut archive. Otherwise
`correction_background_applicability.current_passes` remains `false`.
