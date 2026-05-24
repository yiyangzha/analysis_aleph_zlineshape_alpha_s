# Critical Review: ISR Activation Feasibility Extension

Date: 2026-05-24 UTC

Reviewer scope: focused critical review of
`phase4_inference/input_recovery/outputs/isr_activation_feasibility_20260524T230152Z.md`
and
`phase4_inference/input_recovery/outputs/isr_activation_feasibility_20260524T230152Z.json`.
This is a source/access/build-plan review only. It is not a full Phase 4b
AN/PDF review, not a physics-result review, and not an approval to run the
10 percent validation or any unblinded/full-data step.

Process limitation: repository instructions require reviewer subagents with
`model: "opus"`, but this API exposes no opus model option. This review
therefore cannot claim opus compliance. A dedicated Read tool is also not
exposed in this interface; requested context was inspected with non-mutating
full-file shell fallbacks.

## Verdict

PASS for the scoped ISR activation-feasibility artifact.

No Category A or Category B findings were found. The status
`activation_plan_ready_not_implemented` is justified as a plan/readiness
status because the artifact records temporary non-repo public payload
acquisition, checksums, zip-level inventories, and a deferred
licence/build/benchmark/review plan, while keeping implementation activation
and every downstream physics authorization false.

## Category A Findings

None.

## Category B Findings

None.

## Category C Findings

1. The verification section records a placeholder command,
   `pixi run py -c "..."`, rather than the exact guard assertions run by the
   executor. This is not blocking because the JSON is valid and this review
   independently ran a Pixi-managed JSON/authorization/payload guard plus
   `git diff --check`. Evidence: artifact markdown lines 137-144.

## Review Questions

1. `activation_plan_ready_not_implemented` is justified, not merely
   `source_candidates_found_not_activated`. Evidence: the prior status is
   recorded as `source_candidates_found_not_activated` in JSON line 5, the
   updated status is `activation_plan_ready_not_implemented` in JSON lines
   59-63, and the plan is explicitly `ready_for_review_not_implemented` with
   `unpack`, `build`, `benchmark`, `review`, `analysis integration`, and
   `fit execution` listed as not implemented in JSON lines 147-167. The
   markdown makes the same limited claim at lines 11-17.

2. The artifact does not overclaim licence/access clarity at an activation
   level. It claims visible CPC/GPLv3 metadata and public download routes
   (markdown lines 63-65; JSON lines 78-82, 99-103, and 119-123), but it also
   requires future licence review before unpacking/building (markdown lines
   97-103; JSON lines 150-152) and explicitly provides a fallback to the
   previous status if the reviewer rejects the access interpretation or
   requires authenticated API metadata (markdown lines 128-131). The correct
   classification is no A/B finding for this scoped status; it is not a
   reviewed licence approval.

3. Third-party payloads were kept out of git and not integrated, unpacked into
   the repo, built, or benchmarked. Evidence: markdown lines 13-17 state the
   payloads were acquired into a temporary non-repo directory and no code was
   committed, unpacked into the repository, integrated, built, benchmarked,
   reviewed, or connected to fit inputs. Markdown lines 75-76 put the payloads
   under `/tmp/.../payloads`, and lines 92-93 say only zip inventory
   inspection was performed and no build was run. JSON lines 65-72 set
   `left_outside_git=true`, `code_payload_committed_to_repo=false`, and
   `payloads_unpacked_or_built=false`. My guard also found none of the named
   archives or contained payload names in `git ls-files` or the repository
   tree.

4. `isr_convoluted_fit_implementation.current_passes=false` remains correct.
   Evidence: markdown lines 19-20 and 118-126 state `current_passes=false`
   because the required activation criteria have not been met. JSON lines
   59-63 and 169-174 set `current_passes=false` and require reviewed
   licence/access approval, pixi-managed build logs, benchmark agreement,
   ALEPH ZFITTER 6.10 compatibility assessment, and connection to
   full-covariance non-circular inputs.

5. All requested authorization booleans remain false. Evidence: markdown
   lines 36-52 set Phase 4b execution, 10 percent validation, AN/PDF updates,
   human gate, Phase 4c, full unblinding, final results, local `R_l`, local
   `N_nu`, alpha_s, fit, benchmark, payload commit, integration, and build to
   `false`. JSON lines 39-57 additionally include
   `final_hadronic_lineshape_results_authorized=false`.

6. Provenance labels are restricted to the approved exact labels. Evidence:
   markdown lines 54-56 list only `measured_from_archived_data`,
   `measured_from_MC`, `published_external_input`, and `theory_input`; JSON
   lines 33-38 contain the same four labels and no others in the allowed-label
   list.

7. The ALEPH ZFITTER 6.10 compatibility issue and TOPAZ0 4.4 versus 4.0
   version gap are preserved. Evidence: the upstream ISR contract records
   primary `ZFITTER` version `6.10` and cross-check `TOPAZ0` version `4.4`.
   The reviewed JSON preserves the ZFITTER later-version compatibility issue
   in lines 91 and 156-157, and the TOPAZ0 gap in lines 118 and 132. The
   markdown also states TOPAZ0 4.0 does not close the ALEPH TOPAZ0 4.4 gap at
   line 65.

8. The artifact avoids using local archived data, Table 21, or fit outputs.
   Evidence: JSON scope marks local fit execution as not authorized at lines
   16-30 and `fit_performed=false` at lines 39-57. Markdown lines 15-17 say
   the payloads were not connected to local fit inputs, and lines 122-126 say
   the code was not connected to non-circular full-covariance inputs. A
   text guard found no `Table 21`, `fit output`, `fit outputs`, or archived
   selected-yield use in the artifact markdown.

## Narrow Verification Run

I ran:

```bash
pixi run py -m json.tool phase4_inference/input_recovery/outputs/isr_activation_feasibility_20260524T230152Z.json
```

The JSON parsed successfully.

I also ran a Pixi-managed guard over the reviewed JSON, the prior
ZFITTER-equivalent source-recovery JSON, the ISR model contract JSON, the
readiness extension, `git ls-files`, and the repository tree. The guard
checked the status transition, every required false authorization boolean,
`current_passes=false`, exact provenance labels, ZFITTER 6.10 and TOPAZ0
4.4/4.0 compatibility preservation, lack of forbidden local-data/Table 21/fit
language in the reviewed markdown, and absence of the named third-party
payloads from git and the repository tree. It passed.

I ran:

```bash
git diff --check
```

It produced no output and exited successfully.

## Regression Checklist

- Validation test failures without three remediation attempts: not applicable;
  no validation test or fit was run by this source/access artifact.
- Single systematic greater than 80 percent of total uncertainty: not
  applicable; no systematic budget is produced.
- GoF toy distribution inconsistent with observed chi2: not applicable; no
  GoF or observed chi2 is produced.
- Flat-prior gate excluding more than 50 percent of bins: not applicable; no
  binning or prior gate is used.
- Tautological comparison presented as independent validation: not introduced;
  the artifact does not use local data, Table 21, or fit outputs as
  validation.
- Visually identical independent distributions: not applicable; no figures are
  produced.
- Result more than 30 percent from a well-measured reference: not applicable;
  no result is quoted.
- Binding strategy decisions silently replaced: no evidence. The artifact
  preserves D8/D16/D21 and the six hadronic blocker gates by keeping Phase 4b,
  human gate, Phase 4c, full unblinding, final results, local `R_l`, local
  `N_nu`, and alpha_s unauthorized.
- Fit chi2 identically zero or algebraically circular: not applicable; no fit
  is performed.

No regression trigger is introduced by the scoped ISR activation-feasibility
artifact.

PASS
