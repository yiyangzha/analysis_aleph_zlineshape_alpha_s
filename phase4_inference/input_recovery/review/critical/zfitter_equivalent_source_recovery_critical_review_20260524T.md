# Critical Review: ZFITTER-Equivalent Source Recovery Extension

Date: 2026-05-24 UTC

Reviewer scope: focused critical review of the ZFITTER/TOPAZ0/DIZET-equivalent source-recovery extension only. This is not a full Phase 4a or Phase 4b AN/PDF review. No figures, new analysis scripts, integrated external code, or final physics values were reviewed because none are in scope for this artifact.

Process limitation: repository instructions require reviewer subagents with `model: "opus"`, but this session's API exposes no opus model selector. This review cannot claim opus compliance. A dedicated Read tool is also not exposed in this interface; requested files were inspected using non-mutating full-file shell fallbacks.

## Verdict

PASS for the scoped source-recovery artifact.

No Category A or Category B findings were found. The artifact correctly records source candidates without activating an implementation or weakening the existing hadronic lineshape blockers.

## Category A Findings

None.

## Category B Findings

None.

## Category C Findings

1. The artifact's verification section is phrased as "Planned verification" rather than recording completed verification. This is not blocking because the JSON is syntactically valid and this review independently ran JSON/guard assertions plus `git diff --check`, but a future source-recovery artifact should record completed verification commands when they have been run. Evidence: `phase4_inference/input_recovery/outputs/zfitter_equivalent_source_recovery_20260524T.md` lines 146-153.

## Evidence Checks

- Official/source candidates are distinguished from activated implementation. The markdown says source candidates were found but no implementation was acquired, built, benchmarked, reviewed, or activated; the ISR blocker remains non-passing (lines 11-14). The activation guard states `source_candidate_found` is not equivalent to `implementation_activated` and lists the required activation criteria (lines 102-118). The JSON mirrors this: `executive_status="source_candidates_found_not_activated"` and `authorization.implementation_activated=false` (JSON lines 5 and 38-50).

- Authorization guards are false where required. The markdown table has `implementation_activated=false`, `blocker_passes=false`, `phase4b_execution_authorized=false`, `human_gate_package_ready=false`, `phase4c_authorized=false`, and `final_results_authorized=false` (lines 23-31). The JSON also has `blocker_passes=false`, `phase4b_execution_authorized=false`, `ten_percent_validation_executed=false`, `human_gate_package_ready=false`, `phase4c_authorized=false`, `full_unblinding_performed=false`, `final_results_authorized=false`, `fit_performed=false`, `fortran_code_integrated=false`, and `code_payload_downloaded=false` (JSON lines 38-50).

- No external Fortran integration, pixi build, or benchmark is claimed. The markdown states no external Fortran code was integrated and no code payload was downloaded beyond metadata/header probes (lines 16-17), and process limitations say probes were limited to headers/metadata/snippets and no scripts or broad phase tasks were run (lines 40-43). The experiment log independently records that no external Fortran code was integrated, no code payload was downloaded beyond metadata/header probes, no pixi build was attempted, and no benchmark was run (experiment log lines 2008-2010).

- The ISR-convoluted implementation blocker remains non-passing. The markdown blocker-impact table updates only `isr_convoluted_fit_implementation` from `reduced_toy_diagnostic_not_zfitter_equivalent` to `source_candidates_found_not_activated`, with no code acquired, built, benchmarked, or reviewed (line 124). The JSON records the same updated status and `passes=false` with the reason that no implementation was acquired, built through pixi, benchmarked, reviewed, or connected to full-covariance non-circular inputs (JSON lines 287-294).

- Source candidates are not used to quote or fit local data, Table 21, final resonance parameters, `R_l`, `N_nu`, or alpha-s. The artifact states that no local archived data, 10% validation, Phase 4b package, Phase 4c output, full unblinding, final hadronic lineshape values, event-shape values, local lepton values, local `R_l`, local `Gamma_l`, local `N_nu`, or alpha-s value was produced (lines 16-21). The JSON scope marks these as not authorized (JSON lines 13-30), and `fit_performed=false` (JSON line 48).

- Markdown and JSON are consistent on the central status. The markdown executive status is `source_candidates_found_not_activated` (line 9); the JSON executive status is the same (JSON line 5). Markdown flag values (lines 23-31) match JSON authorization values (JSON lines 38-50). The markdown blocker-impact table (lines 122-129) matches JSON blocker updates and pass flags (JSON lines 287-329).

- Other hadronic blockers remain non-passing. In the reviewed artifact, `full_fit_covariance`, `exact_local_period_and_luminosity_denominator_mapping`, `correction_background_applicability`, `full_generated_to_selected_efficiency`, and `offpeak_acceptance_or_detector_mc` remain unchanged/non-passing in markdown (lines 125-129) and JSON (`passes=false` for all, JSON lines 295-329). The Phase 4b readiness JSON also has `blockers_currently_passing_count=0` (line 176), with every blocker `current_passes=false` (lines 22-24, 49-51, 75-77, 101-103, 128-130, and 154-156).

- Source-probe qualifications are appropriately conservative. The SANC probe is labelled partial because direct curl did not complete and indexed evidence was used only as metadata (markdown line 50; JSON lines 85-99). TOPAZ0 is identified as v4.0 while the ALEPH contract names TOPAZ0 4.4, leaving a version gap (markdown lines 93-100; JSON lines 191-207 and 272-285). DIZET v6.45 is described as plausible but not an ALEPH ZFITTER 6.10-equivalent lineshape implementation (markdown lines 80-91; JSON lines 155-170). The ALEPH model contract records ZFITTER 6.10 as primary and TOPAZ0 4.4 as a cross-check (hadronic ISR model contract JSON lines 86-101), and the reviewed artifact requires ALEPH 6.10 compatibility checks before activation (markdown lines 109-115 and 135-140).

- Ref. 41/covariance status remains blocked. The Ref. 41 recovery JSON records `blockers_promoted_to_passing=false` and no Phase 4b/4c/final authorization (lines 4-17). It classifies the LAPP evidence as bibliographic only and not usable as a covariance source (lines 157-171), with actual Ref. 41 package, equivalent official covariance/run-period package, official mapping, luminosity denominator mapping, and local RunNo namespace all unrecovered (lines 173-179). This supports keeping full covariance and period mapping non-passing.

## Narrow Verification Run

I ran a Pixi-managed assertion script over the reviewed JSON and upstream guard JSONs. It checked the required false authorization flags, all six blocker `passes=false` states, markdown guard phrases, Phase 4b readiness `blockers_currently_passing_count=0`, Ref. 41 no-promotion status, and the ISR contract's `blocked_for_final_fit=true` / `missing_zfitter_equivalent=true` status. All assertions passed.

I also ran `git diff --check`; it produced no output and exited successfully.

## Regression Checklist

- Validation test failures without three remediation attempts: not introduced by this artifact. No validation test or fit was run; the artifact is source metadata only.
- Single systematic > 80% of total uncertainty: not applicable. No systematic budget or final uncertainty is produced.
- GoF toy distribution inconsistent with observed chi2: not applicable. No GoF toys or observed chi2 are produced.
- Flat-prior gate excluding > 50% of bins: not applicable. No binning or flat-prior gate is used.
- Tautological comparison presented as independent validation: not introduced. Table 21 remains validation-only in the readiness artifact, and the source-recovery artifact does not compare local data to Table 21.
- Visually identical independent distributions: not applicable. No figures are produced.
- Result > 30% relative deviation from a well-measured reference: not applicable. No result is quoted.
- Binding strategy decisions silently replaced: no evidence in this artifact. The activation guard preserves the existing requirement for ZFITTER-equivalent implementation, full covariance, non-circular corrected inputs, and compatibility review before use.
- Fit chi2 identically zero or algebraically circular: not applicable. No fit is performed.

No regression trigger is introduced or hidden by the reviewed source-recovery extension.
