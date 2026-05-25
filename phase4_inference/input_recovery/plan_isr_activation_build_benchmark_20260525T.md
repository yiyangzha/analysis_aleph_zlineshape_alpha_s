# ISR Activation Build And Benchmark Plan

Date: 2026-05-25 UTC
Role: targeted Phase 4b executor extension for the
`isr_convoluted_fit_implementation` blocker.

## Process And Tool Limitations

Repository instructions require subagents to use `model: "opus"`, but this
API exposes no opus model option and no subagent-spawning control. This
execution cannot claim opus compliance. The limitation is recorded in this
plan, will be recorded in the session log, the markdown artifact, the JSON
artifact, and `experiment_log.md`, and does not lower the evidence standard.

This interface exposes no dedicated Read tool. Required full-file context is
read using non-mutating pixi-managed file reads or other non-mutating shell
fallbacks when appropriate. Python commands will run only through
`pixi run py`. No bare `python`, `pip`, or `conda` will be used.

## Scope Guard

This is an input-recovery/build-feasibility extension only. It does not run
Phase 4b 10 percent validation, does not update the analysis note or PDF, does
not use local ALEPH data, does not tune to ALEPH Table 21, does not perform
local fits, and does not authorize the human gate, Phase 4c, full unblinding,
final cross sections, event-shape/thrust work, local lepton results, local
`R_l`/`Gamma_l`/`N_nu`, local alpha-s, or alpha-s.

The prior artifact is:

- `phase4_inference/input_recovery/outputs/isr_activation_feasibility_20260524T230152Z.md`
- `phase4_inference/input_recovery/outputs/isr_activation_feasibility_20260524T230152Z.json`

The prior temporary payloads are expected under:

- `/tmp/isr_activation_feasibility_20260524T230152Z/payloads/zfitter_3s638dgjgh_1.zip`
- `/tmp/isr_activation_feasibility_20260524T230152Z/payloads/dizet_2fr58v92xc_1.zip`
- `/tmp/isr_activation_feasibility_20260524T230152Z/payloads/topaz0_k5mzn97gnk_1.zip`

Third-party source will not be committed or unpacked into the repository.
Any unpack/build attempt will happen only under
`/tmp/isr_activation_build_benchmark_20260525T`.

## Execution Steps

1. Record archive paths and SHA256 checksums from the prior temporary payload
   directory.
2. Perform a license/access boundary check from prior payload metadata and
   any license/readme files inside the archives. If license terms are unclear
   for temporary local build/benchmark, stop before build and record the
   blocker.
3. If the boundary check allows temporary local build/benchmark, unpack each
   archive into an isolated temporary directory under `/tmp`, preserving the
   original archives and checksums.
4. Inspect each package for build files, example cards, benchmark drivers, and
   license/readme content.
5. Try package self-consistency/example builds only with available
   pixi/system tooling. If a compiler or build tool is missing, do not install
   through `pip` or `conda`; record the missing pixi dependency that would be
   needed. This plan does not pre-authorize editing `pixi.toml`.
6. Benchmark only shipped package examples/cards or CPC-style self tests if a
   build succeeds. Do not use ALEPH Table 21 or local ALEPH data for tuning,
   calibration, luminosity mapping, correction/efficiency choice, covariance
   construction, benchmarking, or fit input.
7. Write the markdown artifact and matching JSON with a manifest of archive
   paths, checksums, unpacked paths if any, build commands, build log paths,
   benchmark commands, benchmark log paths, and pass/fail status per package.
8. Append a concise section to `experiment_log.md`.

## Continuation Authorization

The orchestrator authorized continuing this same task before finalization and
adding a pixi-managed Fortran compiler dependency if needed. The maintained
tool path is now:

1. Check what pixi can resolve for the current multi-platform workspace.
2. Add a Fortran compiler only through pixi, preferring
   `pixi add gfortran_linux-64` or `pixi add fortran-compiler` as resolvable.
3. Run `pixi install` if required by the pixi workflow.
4. Retry the isolated temporary builds under `/tmp` only, using the pixi
   environment.
5. If builds succeed, run only package-provided examples/self-tests and
   compare to shipped expected outputs where available.

This continuation still does not authorize Phase 4b execution or any physics
result. A successful temporary build/self-test is evidence for input recovery,
not integration approval.

## Final Status Target

The final conservative status for this continuation is
`partial_builds_dizet_selftest_pass_zfitter_diff_fail_topaz0_unbuilt` with
`current_passes=false`, unless a later reviewed pass supplies stronger
evidence. This status records DIZET package self-test success, ZFITTER
build-only evidence with failed exact diff, and TOPAZ0 remaining unbuilt.

## Output Artifacts

This pass will write:

- `phase4_inference/input_recovery/logs/executor_isr_activation_build_benchmark_20260525T.md`
- `phase4_inference/input_recovery/outputs/isr_activation_build_benchmark_20260525T.md`
- `phase4_inference/input_recovery/outputs/isr_activation_build_benchmark_20260525T.json`

## Required Status Contract

The artifact may improve status only as far as evidence supports. The blocker
will not pass unless there is reviewed evidence of a built, benchmarked, cited
ISR/lineshape implementation suitable for integration. A temporary successful
build alone is not enough to authorize Phase 4b.

The authorization object will keep all required flags false, including Phase
4b execution, 10 percent validation, AN/PDF update, human gate, Phase 4c, full
unblinding, final fits, cross sections, event-shape/thrust path, local lepton
results, local `R_l`/`Gamma_l`/`N_nu`, local alpha-s, and alpha-s.

Allowed provenance labels remain exactly:

- `measured_from_archived_data`
- `measured_from_MC`
- `published_external_input`
- `theory_input`

## Self-Checks

Before completion I will run:

- A pixi-managed JSON guard verifying all authorization flags are false,
  provenance labels are allowed, declared log paths exist, and no third-party
  source path is inside the repository.
- `git diff --check`.

No commit will be made by this executor extension.
