# Arbiter Verdict: Run-Period/Source Recovery Diagnostic

Session: `run_period_recovery_20260524T`  
Fix commit adjudicated: `e24455a fix(phase4a): correct run-period source recovery claims`

## Scope

This arbitration covers only the targeted Phase 4a run-period/source recovery diagnostic:

- `phase4_inference/input_recovery/outputs/run_period_source_recovery.md`
- `phase4_inference/input_recovery/outputs/run_period_source_recovery.json`
- `phase4_inference/input_recovery/outputs/run_period_local_metadata.md`
- `phase4_inference/input_recovery/outputs/run_period_local_metadata.json`
- `phase4_inference/input_recovery/outputs/UNBLOCKING_REQUEST.md`

This PASS does not approve final hadronic cross sections, `M_Z`, `Gamma_Z`, `sigma0_had`, Phase 4b, Phase 4c, local lepton results, `R_l`, `N_nu`, `alpha_s`, or D19 thrust. It does not unblock final physics results.

## Inputs Read

Required context and artifacts were read:

- `prompt.md`
- `phase4_inference/CLAUDE.md`
- `experiment_log.md`
- all five scoped diagnostic artifacts listed above

Required reviews were read:

- physics review: `phase4_inference/4a_expected/review/physics/run_period_recovery_physics_review_20260524T.md`
- critical review: `phase4_inference/4a_expected/review/critical/run_period_recovery_critical_review_20260524T.md`
- constructive review: `phase4_inference/4a_expected/review/constructive/run_period_recovery_constructive_review_20260524T.md`
- source validation: `phase4_inference/4a_expected/review/validation/run_period_recovery_source_validation_20260524T.md`
- fresh critical re-review: `phase4_inference/4a_expected/review/critical/run_period_recovery_rereview_critical_20260524T.md`
- fresh source re-review: `phase4_inference/4a_expected/review/validation/run_period_recovery_source_rereview_20260524T.md`

The repository instructions request subagents with `model: "opus"`, but this spawn interface exposes no opus override. I recorded that limitation here and in the session log.

## Adjudication Table

| # | Finding | Source | Their Cat | Final Cat | Rationale |
|---|---------|--------|-----------|-----------|-----------|
| 1 | Unsupported DPHEP 1995 run ranges and event counts in source artifact | Source validation | A | Resolved | Commit `e24455a` removed the unsupported range/count claims rather than replacing them with new unreviewed numbers. The source re-review and critical re-review both found no remaining stale strings in the active source/unblocking artifacts. My independent grep over `run_period_source_recovery.md`, `run_period_source_recovery.json`, and `UNBLOCKING_REQUEST.md` also found no remaining stale range/count strings. |
| 2 | Over-specific CLAS 16 thrust-axis wording | Source validation | A | Resolved | Commit `e24455a` now limits the CLAS 16 claim to track count, track-quality, angular, and total charged-energy context. The re-reviews found no remaining unsupported thrust-axis wording; remaining `thrust` usage is only the D19 non-revival guard. |
| 3 | DPHEP/local ROOT `RunNo` namespace/conversion condition was too soft | Constructive | B | Resolved | Commit `e24455a` states that DPHEP 1995 context is not usable as a local ROOT `RunNo` cross-check unless an explicit run-number namespace/conversion or file-provenance mapping is recovered. The same request appears in the source artifact, JSON sidecar, and `UNBLOCKING_REQUEST.md`. |
| 4 | Source-strength token parity between markdown and JSON | Critical | C | C | Non-blocking audit improvement only. The source status is semantically consistent and no final result depends on exact token parity. |
| 5 | Non-tree `Something.root` is present in JSON but omitted from markdown inventory | Critical, source validation | C | C | Non-blocking clarity issue. The file has no `t` tree and contributes no selected-event input to the diagnostic conclusion. |
| 6 | Large nearest-energy residuals should be summarized more explicitly | Critical | C | C | Non-blocking clarity issue. The artifact repeatedly labels nearest-energy matching as diagnostic-only and does not promote it to official period membership. |
| 7 | Machine-readable false flags for local lepton, local `R_l`, local `N_nu`, and local `R_l` alpha_s are absent from `run_period_source_recovery.json` | Physics | C | C | Non-blocking automation improvement. The markdown and broader scope guards explicitly keep those paths blocked, and the diagnostic does not revive them. |
| 8 | Legacy `unblocking_request.json` lacks the new namespace/conversion sentence | Critical re-review | C | C | Non-blocking because it is outside the requested artifact set and the reviewed `UNBLOCKING_REQUEST.md` plus current source-recovery JSON contain the required request. Refresh it only if future tooling consumes that legacy sidecar as active. |

## Arbiter Checks

The fixed diagnostic supports the limited conclusions `partial_source_found` and `local_metadata_insufficient`.

Independent structured checks passed:

- `run_period_source_recovery.json` and `run_period_local_metadata.json` parse as valid JSON through `pixi run py -m json.tool`.
- `run_period_source_recovery.json` reports `executive_status: partial_source_found`, `final_cross_sections_derived: false`, `final_lineshape_parameters_quoted: false`, and `d19_thrust_revived: false`.
- `run_period_local_metadata.json` reports `executive_status: local_metadata_insufficient`.
- The active source artifact rejects treating local `N_selected/(L_Table4*sigma_Table21)` patterns as source evidence, so it does not introduce a circular archive-fraction correction.
- The local metadata artifact keeps nearest-energy Table 4 matching candidate-only and says local `RunNo`, `year`, and `Energy` do not establish official period labels, luminosity denominators, or archive sampling semantics.

## Regression Checklist

- Validation failures without 3 documented remediation attempts? No open validation failure remains for this diagnostic. The initial A1/A2 source-validation failures were fixed in `e24455a` and checked by fresh critical and source re-reviews.
- Single systematic >80% of total uncertainty? N/A. This diagnostic produces no final systematic uncertainty budget.
- GoF toy inconsistency? N/A. This diagnostic produces no GoF toy result.
- Flat-prior gate excluding >50% of bins? N/A. This diagnostic performs no fit or bin-exclusion procedure.
- Tautological comparison presented as independent validation? No. The artifact explicitly rejects using Table 21 agreement or `N_selected/(L_Table4*sigma_Table21)` as source evidence for archive fractions.
- Visually identical independent distributions? N/A. This diagnostic produces no figures or independent distribution comparison.
- Result >30% from reference? N/A. No final hadronic cross section, electroweak parameter, lepton result, `alpha_s`, or D19 thrust result is produced.
- Phase 1 decision commitments silently replaced? No evidence in this scoped diagnostic. It preserves the corrected hadronic-only preparation scope and keeps final local lepton/`R_l`/`N_nu`/`alpha_s`, final lineshape, and D19 thrust blocked.
- Fit chi2 identically zero? N/A. This diagnostic performs no fit.

## Verdict

PASS

This is PASS only for the targeted non-final source/local metadata recovery diagnostic after `e24455a`. It confirms that all Category A/B findings raised against the diagnostic were resolved for this scoped artifact set. It does not approve or unblock final hadronic cross sections, `M_Z`, `Gamma_Z`, `sigma0_had`, Phase 4b, Phase 4c, local lepton results, `R_l`, `N_nu`, `alpha_s`, or D19 thrust.
