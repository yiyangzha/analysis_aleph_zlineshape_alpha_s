# Executor Session Log: ISR Activation Build And Benchmark

Date: 2026-05-25 UTC

## Start And Plan

- Started from `/sandbox/work/jfc/src/agents/executor.md` for the targeted
  Phase 4b `isr_convoluted_fit_implementation` input-recovery build and
  benchmark extension.
- Process limitation: repository instructions require subagents with
  `model: "opus"`, but this API exposes no opus model option and no
  subagent-spawning control. This execution cannot claim opus compliance. The
  limitation does not lower the evidence standard.
- Tooling limitation: this interface exposes no dedicated Read tool. Required
  context is read with non-mutating pixi-managed full-file reads or other
  non-mutating shell fallbacks when appropriate.
- Wrote
  `phase4_inference/input_recovery/plan_isr_activation_build_benchmark_20260525T.md`
  before license/access boundary checks, unpacking, build attempts, benchmark
  attempts, or artifact writing.
- Scope guard: no Phase 4b 10 percent validation, AN/PDF update, local ALEPH
  data use, ALEPH Table 21 tuning, local fit, human gate, Phase 4c, full
  unblinding, final fit, cross-section result, event-shape/thrust result,
  local lepton result, local `R_l`/`Gamma_l`/`N_nu`, local alpha-s, or alpha-s
  authorization will be produced by this pass.

## License And Access Boundary

- Reused the prior temporary payloads under
  `/tmp/isr_activation_feasibility_20260524T230152Z/payloads` and copied them
  to `/tmp/isr_activation_build_benchmark_20260525T/payloads`.
- Verified checksums against the prior feasibility artifact:
  ZFITTER `ed9a0806f61fbed169c6da39d1aaaa53f03130d945f9843bb27d425d0867efe1`,
  DIZET `fd1b860fb0b20e0bf757e08a57acfc5c4b4d52636a2d13f2117f8998b724d327`,
  and TOPAZ0 `ca7ea335ef7e833e7b1872e4a1b930d9735e1594216746358843a08acda545a5`.
- Checked saved payload metadata in `/tmp/isr_activation_feasibility_20260524T230152Z`.
  ZFITTER and TOPAZ0 carry CPC license metadata allowing academic/non-profit
  use by the acquiring researcher/group while prohibiting redistribution
  without written permission. DIZET carries GPLv3 metadata.
- Checked archive-internal readme/license-like files. ZFITTER contains
  `00README` with build and self-test instructions but no separate license
  override. DIZET contains `README.txt`, a `Makefile`, test programs, and
  expected test outputs but no separate license override. TOPAZ0 is a single
  gzipped Fortran deck with CPC metadata outside the archive.
- Boundary decision: temporary local unpack/build attempts under `/tmp` are
  consistent with the visible CPC/GPL metadata for academic/non-profit
  feasibility testing, provided no third-party source or executable is
  committed or redistributed. This pass does not integrate the code into the
  analysis.

## Temporary Unpack, Build, And Benchmark Attempts

- Unpacked all three payloads only under
  `/tmp/isr_activation_build_benchmark_20260525T/unpacked`.
- ZFITTER v6.42 unpack succeeded. The package-provided `00README` describes a
  `g77`-style compile command and self-test against `original.log`. The build
  attempt using the analogous `gfortran` command failed with exit code `127`
  because `gfortran` is not available.
- DIZET v6.45 unpack succeeded. The package includes `Makefile`, `test1.f`,
  `test2.f`, `test3.f`, and expected `*_out.txt` files. `make all` failed
  with exit code `2` because `gfortran` is not available.
- TOPAZ0 v4.0 unpack succeeded into a single Fortran source deck
  `acnt_v3_0.f`. The direct `gfortran` build attempt failed with exit code
  `127` because `gfortran` is not available.
- Benchmarks were not run for any package because no executable was produced.
  Placeholder benchmark logs record `not_run_build_failed`.
- I did not edit `pixi.toml` or run `pixi install`. A future reviewed build
  attempt needs a pixi-managed Fortran compiler dependency, with candidates
  identified by `pixi search` as conda-forge `gfortran_linux-64` or the
  `fortran-compiler` metapackage.

## Artifact Decision

- The evidence from the first build attempt supported
  `temporary_unpack_completed_build_blocked_missing_fortran`; this was
  superseded by the pixi-managed Fortran continuation below.
- The blocker remains non-passing: a reviewed, built, benchmarked, cited
  ISR/lineshape implementation suitable for integration is still absent.
- ALEPH Table 21 was not used for tuning, calibration, luminosity mapping,
  correction/efficiency choice, covariance construction, benchmarking, or fit
  input. No local ALEPH data were used.

## Continuation: Pixi-Managed Fortran Compiler Authorized

- The orchestrator authorized continuing before finalization and adding a
  pixi-managed Fortran compiler dependency if needed. This is the maintained
  tool path required by the repository instructions.
- I will use pixi only for dependency changes and build retries. I will not
  use `pip`, `conda`, `apt`, or bare `python`.
- The no-third-party-source-in-repo boundary remains unchanged. Build retries
  and any executables will stay under `/tmp/isr_activation_build_benchmark_20260525T`.

## Continuation Results

- Ran `pixi add fortran-compiler`, which updated `pixi.toml` with
  `fortran-compiler = ">=1.11.0,<2"`. Ran `pixi install`; it completed
  successfully. `pixi.lock` was also resolved/updated on disk, but it is
  ignored by git in this repository.
- Verified the compiler through pixi:
  `.pixi/envs/default/bin/gfortran`, GNU Fortran 14.3.0 from conda-forge.
- An initial retry using `pixi run bash -lc` failed because the login shell
  dropped the pixi compiler path. Those logs are retained as failed command
  evidence. The corrected retries used `pixi run sh -c`.
- DIZET v6.45 built successfully with `make all` under the pixi environment.
  Executables produced under `/tmp`:
  `test1.exe`, `test2.exe`, and `test3.exe`. The package-provided self-tests
  passed exact `diff` against `test1_out.txt`, `test2_out.txt`, and
  `test3_out.txt`; all three diff logs are empty.
- ZFITTER v6.42 failed with the literal legacy README flags because modern
  gfortran rejects `-fugly-logint` and `-ftypeless-boz`. A conservative
  modern-gfortran retry using `-std=legacy -fallow-argument-mismatch` and
  dropping only those two rejected flags built `zfitr642.exe` under `/tmp`.
  The shipped exact self-test `diff original.log zfitr642.log` failed with 15
  removed and 15 added diff lines, mostly formatting plus small last-digit
  numerical differences. This is build evidence but not a benchmark PASS.
- TOPAZ0 v4.0 direct build failed because the CPC deck contains non-Fortran
  header records and later type mismatches. A temporary skip-header retry was
  attempted only under `/tmp`; it still failed at link time with unresolved
  external routines including `d01eaf`, `s14aaf`, `s09aaf`, `x02akf`,
  `x02ajf`, and `c05nbf`. No TOPAZ0 executable was produced.
- No local ALEPH data or ALEPH Table 21 information was used. Benchmarks were
  package self-tests only.
- Final status remains non-passing for the ISR implementation blocker:
  `partial_builds_dizet_selftest_pass_zfitter_diff_fail_topaz0_unbuilt`.
  DIZET self-test success is useful input-recovery evidence but does not by
  itself provide a reviewed ISR-convoluted hadronic lineshape implementation
  suitable for Phase 4b integration.
