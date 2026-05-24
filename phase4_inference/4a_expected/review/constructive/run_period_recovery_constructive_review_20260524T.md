# Constructive Review: Run-Period Recovery Diagnostic

Review date: 2026-05-24 UTC

Artifacts reviewed:

- `phase4_inference/input_recovery/outputs/run_period_source_recovery.md`
- `phase4_inference/input_recovery/outputs/run_period_source_recovery.json`
- `phase4_inference/input_recovery/outputs/run_period_local_metadata.md`
- `phase4_inference/input_recovery/outputs/run_period_local_metadata.json`

Context reviewed:

- `prompt.md`
- `phase4_inference/CLAUDE.md`
- `phase4_inference/4a_expected/outputs/HADRONIC_CONTINUATION.md`
- `phase4_inference/4a_expected/outputs/HADRONIC_APPLICABILITY.md`
- `phase4_inference/4a_expected/outputs/HADRONIC_PERIOD_MAPPING.md`
- `phase4_inference/input_recovery/outputs/UNBLOCKING_REQUEST.md`
- `experiment_log.md`

Process limitation: repository instructions request `model: "opus"` for
analysis subagents, but this spawn interface exposes no opus override. This
review was performed under the inherited model and records that limitation.
The dedicated Read tool and `jq`/`rg` were unavailable; complete markdown files
were read with shell fallbacks, and the large JSON artifact was inspected via
`pixi run py`.

## Verdict

**NOT PASS for the targeted diagnostic until B1 is fixed.**

The diagnostic is directionally constructive and honest: it does not quote
final cross sections or final `M_Z`, `Gamma_Z`, or `sigma0_had`; it preserves
D19 as out of scope; it keeps archive-fraction and Table 9 correction
semantics as candidate-only; and it makes the right external-source request in
broad terms. The remaining blocker is a specific over-soft framing of the 2024
DPHEP 1995 run-range source against the newly recovered local metadata.

## Findings

### B1. The 1995 DPHEP run-range context is not cross-checked against the local 1995 `RunNo` range

`run_period_source_recovery.md` lists the DPHEP 1995 examples as low
`41600-41750`, peak `41751-41950`, and high `41951-42499`
(`phase4_inference/input_recovery/outputs/run_period_source_recovery.md:68`).
It then says these run ranges "plausibly correspond" to the 1995 scan subsets
and can be used as a future local metadata cross-check target
(`phase4_inference/input_recovery/outputs/run_period_source_recovery.md:72`,
`phase4_inference/input_recovery/outputs/run_period_source_recovery.md:135`).

The paired local metadata artifact reports the local 1995 file `RunNo` range
as `35482-37853`
(`phase4_inference/input_recovery/outputs/run_period_local_metadata.md:40`),
with candidate 1995 Table 4 assignments spanning `35482-37754`,
`37118-37818`, `35734-37747`, and `37121-37853`
(`phase4_inference/input_recovery/outputs/run_period_local_metadata.md:116`).
These local ranges do not overlap the DPHEP slide ranges. That mismatch is
stronger than the current text's "event counts differ" caveat and must be
spelled out before treating the DPHEP ranges as a useful local cross-check
target.

Required fix: revise the source-recovery diagnostic and JSON to state that
the DPHEP 1995 run ranges are disjoint from the observed local 1995 `RunNo`
range unless an explicit run-number namespace/conversion or file-provenance
mapping is recovered. Change the impact statement from "can be used as a
cross-check target" to a stricter conditional: usable only after source
validation that the DPHEP run-number convention applies to the local ROOT
`RunNo`, or after a documented conversion between the two. Add that specific
namespace/conversion request to the unblocking request.

This is B, not A, because the current artifact still reaches the conservative
fit-blocked conclusion and does not activate the source as a correction.

## Category C Suggestions

### C1. Make the branch decision explicit in one short decision table

The combined artifacts support this decision: continue non-final preparation
that does not fit or correct the lineshape, request external source material
before any reviewed non-circular hadronic fit, do not trigger phase regression
from this diagnostic alone, and do not downscope final hadronic lineshape
unless the external source request fails under the formal feasibility protocol.

That logic is present across the text, especially the final status
`active_preparation_fit_not_quoted`, but it would be clearer as a small table
with rows for "continue preparation", "regression", "downscope", and
"external-source request".

### C2. Mark the older unblocking request as historical for the hadronic-only continuation

`UNBLOCKING_REQUEST.md` still says the "current best status is formal pause
pending external input recovery" for the original four-channel scope. The new
diagnostics properly follow the corrected hadronic-only continuation in
`prompt.md`, but the relationship between the older four-channel pause and the
new hadronic preparation branch should be stated explicitly to avoid process
ambiguity.

## Positive Checks

- The local metadata artifact is appropriately non-final and repeatedly states
  that local counts are diagnostics only, not cross sections, corrections, or
  luminosity estimates.
- The source-recovery artifact asks for the right broad package: official
  run-period mapping, local archive metadata, prescale/skim semantics,
  ALEPH Ref. 41 covariance, and Table 9 denominator-equivalence or closure
  documentation.
- The partial 1995 source is not used to unblock the fit, and the artifacts do
  not revive D19 thrust or any local lepton-channel/R_l/N_nu path.

## Diagnostic Conclusion

After B1 is fixed, the diagnostic conclusion should be acceptable as:

- `partial_source_found` for public source recovery;
- `local_metadata_insufficient` for local metadata;
- hadronic branch remains `active_preparation_fit_not_quoted`;
- final hadronic cross sections and final `M_Z`, `Gamma_Z`, and
  `sigma0_had` remain blocked pending external source recovery and reviewed
  correction/covariance inputs.
