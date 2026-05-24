# Critical Re-review: Run-Period Recovery Diagnostic

Date: 2026-05-24 UTC  
Reviewer: fresh critical re-reviewer  
Fix commit reviewed: `e24455a fix(phase4a): correct run-period source recovery claims`

## Scope

This is a targeted Phase 4a input-recovery diagnostic re-review only. It does
not approve final `M_Z`, `Gamma_Z`, `sigma0_had`, cross sections, local
lepton-channel quantities, local `R_l`, local `N_nu`, or alpha_s results.

Artifacts re-reviewed:

- `phase4_inference/input_recovery/outputs/run_period_source_recovery.md`
- `phase4_inference/input_recovery/outputs/run_period_source_recovery.json`
- `phase4_inference/input_recovery/outputs/run_period_local_metadata.md`
- `phase4_inference/input_recovery/outputs/run_period_local_metadata.json`
- `phase4_inference/input_recovery/outputs/UNBLOCKING_REQUEST.md`

Context reviewed:

- `phase4_inference/4a_expected/review/validation/run_period_recovery_source_validation_20260524T.md`
- `phase4_inference/4a_expected/review/constructive/run_period_recovery_constructive_review_20260524T.md`
- `experiment_log.md`

Process limitation: repository instructions request `model: "opus"` for
subagents, but this spawn interface exposes no opus override. This review was
performed under the inherited model and records that limitation. The dedicated
Read tool, `rg`, and `jq` were unavailable; complete markdown/context reads
used shell fallbacks where practical, and JSON validation/inspection used
`pixi run py`.

## Verdict

**PASS for the targeted diagnostic conclusion.** The fixed artifacts resolve
the prior Category A/B findings for this diagnostic and introduce no new
Category A or B blockers in the reviewed artifact set.

The diagnostic remains a blocker-preserving source-recovery result:
`partial_source_found` plus `local_metadata_insufficient`, with final hadronic
cross sections and final lineshape parameters still blocked.

## Prior Findings

### A1. Unsupported DPHEP run ranges and event counts

**Resolved.** The unsupported 1995 DPHEP range/count strings are removed from
the active source-recovery markdown and JSON. The markdown now states that the
artifact "no longer claims DPHEP-supported low/peak/high run ranges or event
counts" and that the previously transcribed strings were removed rather than
replaced with new numbers
(`run_period_source_recovery.md:63-67`). The JSON carries the same non-final
claim in `recovered_semantics.limited_1995_context`
(`run_period_source_recovery.json:53-55`).

Scoped stale-string searches over the re-reviewed source/local/unblocking
artifacts found no remaining instances of the prior unsupported range/count
claims: `41600`, `41750`, `41751`, `41950`, `41951`, `42499`, `10440`,
`53977`, or `13572`.

### A2. Over-specific CLAS 16 thrust-axis wording

**Resolved.** CLAS 16 is now described only as track-count, track-quality,
angular, and total charged-energy context
(`run_period_source_recovery.md:76-80`;
`run_period_source_recovery.json:28-30`). Searches found no remaining
`thrust-axis` or `thrust axis` wording in the re-reviewed artifacts. The only
remaining `thrust` occurrences are explicit D19 non-revival guards, which are
appropriate.

### B1. Missing local ROOT `RunNo` namespace/conversion condition

**Resolved in the reviewed artifacts.** The source-recovery markdown now says
DPHEP 1995 run context is not usable as a local ROOT `RunNo` cross-check
unless an explicit run-number namespace/conversion or file-provenance mapping
is recovered (`run_period_source_recovery.md:69-74`). The unblocking request
also explicitly asks for that namespace/conversion or file-provenance mapping
(`run_period_source_recovery.md:101-103`, `run_period_source_recovery.md:118-124`,
and `UNBLOCKING_REQUEST.md:188-192`). The JSON mirrors the same request in the
source-recovery sidecar (`run_period_source_recovery.json:55` and
`run_period_source_recovery.json:70`).

## Consistency Checks

- `run_period_source_recovery.json` is valid JSON and is consistent with the
  markdown on executive status, scope flags, DPHEP range/count removal, CLAS 16
  wording, namespace/conversion caveat, and blocked impact.
- `run_period_local_metadata.json` is valid JSON and remains consistent with
  the markdown diagnostic conclusion: local `RunNo` is provenance-only, no
  official Table 4 run boundaries are locally available, no luminosity
  denominator or archive-fraction semantics are recovered, and local Table 4
  matching remains nearest-energy candidate-only.
- The local metadata markdown continues to omit the zero-entry `Something.root`
  row from the human inventory while the JSON includes 47 file records. This is
  a residual clarity issue already identified as Category C in the source
  validation review; it does not affect the diagnostic conclusion.
- `UNBLOCKING_REQUEST.md` now contains the explicit local ROOT `RunNo` /
  DPHEP namespace-conversion request required by the constructive review.

## Non-blocking Scope Note

The repository also contains the older machine-readable sidecar
`phase4_inference/input_recovery/outputs/unblocking_request.json`, last touched
before this fix. It was not in the requested re-review artifact set. It is
valid JSON and contains no stale DPHEP ranges/counts, but its P2
`explicit_access_request` has not been updated with the new DPHEP/local-ROOT
`RunNo` namespace-conversion sentence. If future tooling treats that legacy
sidecar as an active unblocking artifact, it should be refreshed for
markdown/JSON parity. I do not count this as an A/B blocker for this scoped
re-review because the reviewed `UNBLOCKING_REQUEST.md` and the current
run-period source-recovery JSON both contain the required request.

## Final Classification

- Category A: none remaining.
- Category B: none remaining in the reviewed artifact set.
- Category C: optional refresh of legacy `unblocking_request.json` if it is
  still consumed as an active machine-readable unblocking request; optional
  note in `run_period_local_metadata.md` explaining the zero-entry
  `Something.root` JSON record.

Overall: **PASS for the targeted Phase 4a run-period input-recovery
diagnostic.** This PASS is not an approval of final `M_Z`, `Gamma_Z`,
`sigma0_had`, or any full lineshape result.
