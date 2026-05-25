# ISR Activation Build And Benchmark Extension

Date: 2026-05-25 UTC
Scope: targeted Phase 4b executor extension for the
`isr_convoluted_fit_implementation` blocker.

## Executive Status

`partial_builds_dizet_selftest_pass_zfitter_diff_fail_topaz0_unbuilt`

This pass builds on
`phase4_inference/input_recovery/outputs/isr_activation_feasibility_20260524T230152Z.md`
and its JSON sidecar. The previously acquired ZFITTER v6.42, DIZET v6.45, and
TOPAZ0 v4.0 public payloads were copied into a new temporary work area,
checksummed, license/access checked, and unpacked only under `/tmp`.

No third-party source was committed or unpacked into the repository. The
orchestrator authorized a pixi-managed Fortran compiler continuation after the
first missing-compiler attempt. `pixi add fortran-compiler` updated
`pixi.toml`, and `pixi install` resolved the environment. `pixi.lock` was
also resolved/updated on disk, but it is ignored by git in this repository.

After the pixi-managed compiler install, DIZET v6.45 built and its three
shipped self-tests passed exact `diff` against the shipped expected outputs.
ZFITTER v6.42 built only after dropping two obsolete g77 flags rejected by
modern gfortran and adding conservative legacy compatibility flags; its
shipped exact `diff original.log zfitr642.log` self-test did not pass because
of formatting and small last-digit numerical differences. TOPAZ0 v4.0 did not
produce an executable: the direct CPC deck compile failed, and a temporary
skip-header probe still failed at link time on unresolved external routines.

The blocker remains non-passing:
`isr_convoluted_fit_implementation.current_passes=false`.

## Process Limitation

Repository instructions require subagents to use `model: "opus"`, but this
API exposes no opus model option and no subagent-spawning control. This
execution cannot claim opus compliance. This limitation is recorded here, in
the JSON artifact, in the plan, in the session log, and in
`experiment_log.md`. The evidence standard is not softened because of this
limitation.

This interface exposes no dedicated Read tool. Required context was read with
non-mutating pixi-managed full-file reads or other non-mutating shell
fallbacks when appropriate. Python commands used `pixi run py`; no bare
`python`, `pip`, or `conda` was used.

## Authorization Guard

All authorization flags are false.

| Flag | Value |
| --- | --- |
| `phase4b_execution_authorized` | `false` |
| `ten_percent_validation_executed` | `false` |
| `analysis_note_updated` | `false` |
| `pdf_updated` | `false` |
| `human_gate_package_ready` | `false` |
| `phase4b_human_gate_authorized` | `false` |
| `phase4c_authorized` | `false` |
| `full_unblinding_performed` | `false` |
| `final_results_authorized` | `false` |
| `final_fits_authorized` | `false` |
| `final_hadronic_lineshape_results_authorized` | `false` |
| `cross_sections_authorized` | `false` |
| `event_shape_thrust_path_authorized` | `false` |
| `local_lepton_results_authorized` | `false` |
| `local_R_l_authorized` | `false` |
| `local_Gamma_l_authorized` | `false` |
| `local_N_nu_authorized` | `false` |
| `local_alpha_s_authorized` | `false` |
| `alpha_s_authorized` | `false` |
| `fit_performed` | `false` |
| `benchmark_executed` | `false` |
| `code_payload_committed_to_repo` | `false` |
| `third_party_code_integrated` | `false` |
| `third_party_code_built` | `false` |

Allowed provenance labels remain exactly
`measured_from_archived_data`, `measured_from_MC`,
`published_external_input`, and `theory_input`.

## Table 21 Boundary

ALEPH Table 21 is validation-only. It was not used for tuning, calibration,
luminosity mapping, correction/efficiency choice, covariance construction,
benchmarking, or fit input. No local ALEPH data were used in this build and
benchmark feasibility pass.

## License And Access Boundary

| Package | Metadata evidence | Archive-internal evidence | Boundary decision |
| --- | --- | --- | --- |
| ZFITTER v6.42 | Saved dataset metadata carries the CPC license. The CPC text permits academic/non-profit use by the acquiring person/group and prohibits redistribution without written permission. | `00README` gives build and self-test instructions; no separate license override was found inside the archive. | Temporary local unpack/build feasibility testing under `/tmp` is allowed; committing or redistributing source/executable is not allowed. |
| DIZET v6.45 | Saved dataset metadata carries GPLv3. | `README.txt`, `Makefile`, test programs, and expected test outputs were present; no separate license override was found inside the archive. | Temporary local unpack/build feasibility testing under `/tmp` is allowed. |
| TOPAZ0 v4.0 | Saved dataset metadata carries the CPC license. The CPC text permits academic/non-profit use by the acquiring person/group and prohibits redistribution without written permission. | The payload is a single gzipped Fortran deck; no separate license override was found inside the archive. | Temporary local unpack/build feasibility testing under `/tmp` is allowed; committing or redistributing source/executable is not allowed. |

This pass does not make a legal determination beyond the practical analysis
boundary: no third-party source or executable is placed in git, no
redistribution occurs, and any future integration still needs review.

## Temporary Manifest

Temporary work area:
`/tmp/isr_activation_build_benchmark_20260525T`

| Package | Archive path | SHA256 | Unpacked path | Build command | Build log | Benchmark command | Benchmark log | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ZFITTER v6.42 | `/tmp/isr_activation_build_benchmark_20260525T/payloads/zfitter_3s638dgjgh_1.zip` | `ed9a0806f61fbed169c6da39d1aaaa53f03130d945f9843bb27d425d0867efe1` | `/tmp/isr_activation_build_benchmark_20260525T/unpacked/zfitter/zfitr642` | `pixi run sh -c "cd .../zfitr642 && gfortran -std=legacy -fallow-argument-mismatch -g -fno-automatic -fdollar-ok -fno-backslash -finit-local-zero -fno-second-underscore *.f -o zfitr642.exe"` | `/tmp/isr_activation_build_benchmark_20260525T/logs/zfitter_build_pixi_fortran_modern_flags.log` | `./zfitr642.exe > zfitr642.log && diff -u original.log zfitr642.log` | `/tmp/isr_activation_build_benchmark_20260525T/logs/zfitter_benchmark_pixi_fortran.diff` | Build succeeded; exact shipped diff failed, so benchmark `fail_exact_diff`. |
| DIZET v6.45 | `/tmp/isr_activation_build_benchmark_20260525T/payloads/dizet_2fr58v92xc_1.zip` | `fd1b860fb0b20e0bf757e08a57acfc5c4b4d52636a2d13f2117f8998b724d327` | `/tmp/isr_activation_build_benchmark_20260525T/unpacked/dizet/DIZET_v6.45` | `pixi run sh -c "cd .../DIZET_v6.45 && make clean && make all"` | `/tmp/isr_activation_build_benchmark_20260525T/logs/dizet_build_pixi_fortran_sh.log` | Run `test1.exe`, `test2.exe`, `test3.exe` and exact-diff against shipped `test*_out.txt`. | `/tmp/isr_activation_build_benchmark_20260525T/logs/dizet_benchmark_pixi_fortran.log`; diff logs `dizet_test1.diff`, `dizet_test2.diff`, `dizet_test3.diff` | Build succeeded; all shipped self-tests passed exact diff. |
| TOPAZ0 v4.0 | `/tmp/isr_activation_build_benchmark_20260525T/payloads/topaz0_k5mzn97gnk_1.zip` | `ca7ea335ef7e833e7b1872e4a1b930d9735e1594216746358843a08acda545a5` | `/tmp/isr_activation_build_benchmark_20260525T/unpacked/topaz0/acnt_v3_0.f` | Direct `pixi run sh -c "cd .../topaz0 && gfortran -O2 acnt_v3_0.f -o topaz0.exe"`; temporary skip-header probe with `-std=legacy -fallow-argument-mismatch`. | `/tmp/isr_activation_build_benchmark_20260525T/logs/topaz0_build_pixi_fortran_sh.log`; `/tmp/isr_activation_build_benchmark_20260525T/logs/topaz0_build_pixi_fortran_skip_header.log` | Not run; no executable produced. | `/tmp/isr_activation_build_benchmark_20260525T/logs/topaz0_benchmark_pixi_fortran_skip_header.log` | Build failed; direct deck has header/type issues, skip-header probe has unresolved external routines. |

Additional logs:

- `/tmp/isr_activation_build_benchmark_20260525T/logs/archive_checksums.log`
- `/tmp/isr_activation_build_benchmark_20260525T/logs/zfitter_unpack.log`
- `/tmp/isr_activation_build_benchmark_20260525T/logs/dizet_unpack.log`
- `/tmp/isr_activation_build_benchmark_20260525T/logs/topaz0_unpack.log`

## Build Findings

The first build attempts, before the continuation authorization, failed
because `gfortran` was unavailable. After the continuation authorization,
`pixi add fortran-compiler` and `pixi install` provided GNU Fortran 14.3.0
through the pixi environment.

DIZET v6.45 built successfully with `make all`; the resulting executables are
`/tmp/isr_activation_build_benchmark_20260525T/unpacked/dizet/DIZET_v6.45/test1.exe`,
`test2.exe`, and `test3.exe`.

ZFITTER v6.42 did not build with the literal `00README` flags because modern
gfortran rejects `-fugly-logint` and `-ftypeless-boz`. A conservative
compatibility retry with `-std=legacy -fallow-argument-mismatch`, dropping
only those two rejected flags, built
`/tmp/isr_activation_build_benchmark_20260525T/unpacked/zfitter/zfitr642/zfitr642.exe`.

TOPAZ0 v4.0 did not build. Direct compilation failed on non-Fortran CPC header
records and type mismatches. A temporary skip-header probe under `/tmp` still
failed at link time because routines including `d01eaf`, `s14aaf`, `s09aaf`,
`x02akf`, `x02ajf`, and `c05nbf` were unresolved. These appear to be external
numerical-library dependencies that were not supplied by the archive.

## Benchmark Findings

Benchmarks were package-self-consistency only:

- DIZET: `test1.exe`, `test2.exe`, and `test3.exe` all passed exact `diff`
  against shipped `test1_out.txt`, `test2_out.txt`, and `test3_out.txt`.
- ZFITTER: the executable ran, but the exact `diff original.log zfitr642.log`
  failed. The diff has 15 removed and 15 added lines, dominated by formatting
  plus small last-digit numerical differences. This is not accepted as a
  benchmark pass without a reviewed tolerance criterion.
- TOPAZ0: no benchmark was run because no executable was produced. No separate
  expected output file was found in this pass, so a valid benchmark still
  needs a cited CPC example or other package self-consistency target before it
  can count.

## Blocker Verdict

`current_status=partial_builds_dizet_selftest_pass_zfitter_diff_fail_topaz0_unbuilt`

`current_passes=false`

This pass improves the evidence from plan-only to temporary unpack, a
pixi-managed Fortran compiler environment, one package with passing shipped
self-tests, one package with build-only evidence, and one package still not
buildable. It does not activate an ISR-convoluted fit implementation. The
blocker cannot pass because there is no reviewed evidence of a built,
benchmarked, cited ISR/lineshape implementation suitable for integration, and
there is no connection to non-circular full-covariance hadronic inputs. A
temporary successful build/self-test alone does not authorize Phase 4b.

## Machine-Readable Output

- `phase4_inference/input_recovery/outputs/isr_activation_build_benchmark_20260525T.json`

## Verification

Planned final checks:

```bash
pixi run py - <<'PY'
...
PY
git diff --check
```
