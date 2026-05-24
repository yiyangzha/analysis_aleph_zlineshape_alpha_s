# ISR Activation Feasibility Plan

Date: 2026-05-24 UTC
Role: Phase 4b executor for targeted `isr_convoluted_fit_implementation`
blocker extension.

## Process Limitation

Repository instructions require subagents to use `model: "opus"`, but this
API exposes no opus model option. This limitation will be recorded in every
artifact, the session log, and the experiment log.

No dedicated Read tool is exposed in this interface, and `rg` is unavailable.
Required context was read using non-mutating full-file shell fallbacks. All
Python execution and checks will use `pixi run py`; no bare `python`, `pip`, or
`conda` will be used.

## Scope

This pass is an activation-feasibility extension only. It will not run Phase
4b 10 percent validation, will not update analysis-note or PDF files, will not
run local fits, and will not quote final physics results.

The current prior status is `source_candidates_found_not_activated`. The
allowed outcomes are:

- `source_candidates_found_not_activated` if payload acquisition/build planning
  cannot be made clear enough.
- `activation_plan_ready_not_implemented` if public payload acquisition is
  possible under clear official/CPC licence metadata and the required
  acquisition/build/benchmark/review plan is explicit.

The blocker will not be marked passing unless code is acquired, built through
pixi, benchmarked, reviewed, and connected to non-circular full-covariance
inputs. That full activation is not expected in this pass.

## Candidate Triage

I will test and document these candidates:

| Candidate | Target evidence |
| --- | --- |
| DESY ZFITTER download/source access trail | Official access path, CPC links, request-only versions, and exact access blocker or request text. |
| ZFITTER v6.42 DOI `10.17632/3s638dgjgh.1` | Official dataset/CPC licence metadata, payload availability, manifest/checksum if public download is clearly licensed. |
| DIZET v6.45 DOI trail `10.1016/j.cpc.2023.108846` and program files DOI `10.17632/2fr58v92xc.1` | CPC article/program-file trail, official licence/access metadata, payload availability or blocker. |
| TOPAZ0 DOI `10.17632/k5mzn97gnk.1` | Official dataset/CPC licence metadata, version gap versus ALEPH TOPAZ0 4.4, payload availability, manifest/checksum if public download is clearly licensed. |

Any downloaded payload will go only to a temporary non-repo directory. No
third-party code will be committed, integrated, or built unless the plan and
licence/access conditions are clear and the build remains feasibility-only.

## Artifacts

This pass will write:

- `phase4_inference/input_recovery/outputs/isr_activation_feasibility_20260524T*.md`
- `phase4_inference/input_recovery/outputs/isr_activation_feasibility_20260524T*.json`
- `phase4_inference/input_recovery/logs/executor_isr_activation_feasibility_20260524T*.md`
- A concise appended entry in `experiment_log.md`

The JSON will include the required guards:

- `isr_convoluted_fit_implementation.current_passes=false` unless all
  activation criteria are actually satisfied and reviewed.
- Authorization booleans false for Phase 4b execution, human gate, Phase 4c,
  full unblinding, final results, local `R_l`/`N_nu`, and alpha-s.
- `code_payload_committed_to_repo=false`.
- Provenance labels restricted to `measured_from_archived_data`,
  `measured_from_MC`, `published_external_input`, and `theory_input`.

## Checks

Before completion I will run:

- A Pixi-managed JSON/guard check with `pixi run py`.
- `git diff --check`.

No broad phase task, local fit, AN/PDF build, or 10 percent validation will be
run.
