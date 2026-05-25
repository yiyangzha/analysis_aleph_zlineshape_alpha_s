# Critical Review: ISR Activation Build And Benchmark Extension

Date: 2026-05-25 UTC

Reviewer scope: focused critical review of
`phase4_inference/input_recovery/outputs/isr_activation_build_benchmark_20260525T.md`
and
`phase4_inference/input_recovery/outputs/isr_activation_build_benchmark_20260525T.json`,
with the associated plan, executor log, prior ISR feasibility artifact/review,
`experiment_log.md`, and the `pixi.toml` dependency change.

This is an input-recovery build/benchmark evidence review only. It is not a
full Phase 4b AN/PDF review, not a physics-result review, and not approval to
run the 10 percent validation or any unblinded/full-data step.

Process limitation: repository instructions require reviewer subagents with
`model: "opus"`, but this API exposes no opus model option or subagent model
control. This review therefore cannot claim opus compliance. This limitation
does not soften the evidence standard.

Tool limitation: this interface exposes no dedicated Read tool. I used
non-mutating full-file shell reads and Pixi-managed structured checks as the
available fallback.

## Verdict

PASS for the scoped ISR build/benchmark evidence artifact.

PASS applies only to the correctness of this ISR input-recovery
build/benchmark evidence. It does not authorize Phase 4b execution, 10 percent
validation, AN/PDF update, human gate, Phase 4c, full unblinding, final fits,
cross sections, event-shape/thrust work, local lepton results, local
`R_l`/`Gamma_l`/`N_nu`, local alpha-s, or alpha-s.

No Category A or Category B findings were found.

## Category A Findings

None.

## Category B Findings

None.

## Category C Findings

1. The markdown verification section still says "Planned final checks" and
   shows a placeholder `pixi run py - <<'PY' ... PY` block rather than the
   exact assertions run by the executor. Evidence: artifact lines 178-187. This
   is not blocking because the JSON is internally consistent and this review
   independently ran structured JSON and repository-boundary checks.

2. The authorization key `third_party_code_built=false` is easy to misread as a
   factual statement that no temporary build occurred, while the manifest
   correctly records DIZET and ZFITTER temporary builds under `/tmp`. Evidence:
   authorization line 78 and JSON lines 51-75 keep authorization flags false;
   factual build statuses are separately recorded at JSON lines 126-229. This
   is not blocking because the artifact text and manifest clearly distinguish
   temporary build evidence from integration authorization.

## Evidence Checks

1. The final status is conservative and matches the evidence. The markdown
   status is
   `partial_builds_dizet_selftest_pass_zfitter_diff_fail_topaz0_unbuilt`
   at lines 7-10 and repeats `current_passes=false` at lines 159-163. The JSON
   records the same `current_status` and `current_passes=false` at lines 26-32.

2. Pixi-managed Fortran was added through the approved environment path. The
   artifact states `pixi add fortran-compiler` and `pixi install` at lines
   17-21, and the JSON records `dependency_added =
   "fortran-compiler >=1.11.0,<2"` plus GNU Fortran 14.3.0 at lines 13-24.
   `pixi.toml` contains the dependency in `[dependencies]` at line 29. This is
   reasonable under the environment rules because it uses pixi/conda-forge, not
   `pip`, `conda`, or system package installation.

3. DIZET build/self-test evidence is accurately reported. The artifact states
   DIZET built and all three shipped self-tests passed exact diff at lines
   23-24 and 148-149. The JSON records `build_status=pass_pixi_fortran`,
   `build_exit_code=0`, and
   `benchmark_status=pass_exact_diff_against_shipped_outputs` at lines
   176-190. I checked the temporary logs: `dizet_build_pixi_fortran_sh.exit=0`,
   `dizet_benchmark_pixi_fortran.exit=0`, and `wc -c` reports 0 bytes for
   `dizet_test1.diff`, `dizet_test2.diff`, and `dizet_test3.diff`.

4. ZFITTER is not overclaimed. The artifact states modern gfortran rejected
   `-fugly-logint` and `-ftypeless-boz`, then a conservative retry built the
   executable, but the shipped exact diff failed at lines 132-136 and 150-153.
   The JSON records `build_exit_code=0`, `benchmark_status =
   fail_exact_diff_15_removed_15_added`, and `suitable_for_integration=false`
   at lines 142-159. I checked the temporary logs: the modern-flags build exit
   is 0, the benchmark exit is 1, and grepping the diff gives 15 removed and
   15 added non-header lines.

5. TOPAZ0 is not overclaimed. The artifact states direct compile and
   skip-header probe failed, with unresolved routines including `d01eaf`,
   `s14aaf`, `s09aaf`, `x02akf`, `x02ajf`, and `c05nbf` at lines 138-142. The
   JSON records no executable paths, direct `build_exit_code=1`,
   `secondary_build_status=fail_skip_header_unresolved_external_routines`,
   and `benchmark_status=not_run_unbuilt` at lines 200-228. I checked the
   temporary logs: both direct and skip-header build exit files contain 1, and
   the skip-header log contains the listed unresolved references.

6. The artifact correctly refuses to treat temporary package builds as a
   passing ISR-convoluted fit implementation. The markdown states that one
   package has passing shipped self-tests, one has build-only evidence, one is
   still not buildable, and this does not activate an ISR-convoluted fit at
   lines 165-172. The JSON records
   `temporary_successful_build_selftest_enough_for_phase4b=false` at lines
   231-239 and lists remaining evidence needed before passing at lines 240-246.

7. All authorization flags remain false. The markdown table sets the required
   Phase 4b, human-gate, Phase 4c, full-unblinding, final-fit, cross-section,
   event-shape, local lepton, `R_l`, `Gamma_l`, `N_nu`, local alpha-s, and
   alpha-s flags to false at lines 49-78. A Pixi-managed JSON guard found 24
   authorization keys and zero `true` values.

8. Table 21 was not used for tuning, calibration, luminosity mapping,
   correction/efficiency choice, covariance construction, benchmarking, or fit
   input. The artifact states this boundary at lines 84-89; JSON lines 40-49
   set every Table 21 use flag false. A grep over the target artifact, JSON,
   plan, and executor log found only boundary/negative-use statements for
   Table 21.

9. No third-party source or executable was committed or unpacked into the
   repository. The artifact states no source was committed or unpacked into the
   repository at lines 17-21 and no source/executable was placed in git at
   lines 99-101. JSON lines 77-83 set `inside_repository=false`,
   `third_party_source_unpacked_inside_repository=false`,
   `third_party_source_committed_to_repo=false`, and
   `executables_inside_repository=false`. My repository search found only
   analysis/review artifacts with `zfitter` in their names, and `git ls-files`
   found no ZFITTER/DIZET/TOPAZ0 source archive, unpacked source, or executable
   path.

10. Provenance labels are restricted to the approved set. Markdown lines 80-82
    and JSON lines 34-39 list exactly `measured_from_archived_data`,
    `measured_from_MC`, `published_external_input`, and `theory_input`.

11. The plan and executor log match the artifact. The plan required `/tmp`
    unpack/build only, no Table 21 or local ALEPH data use, and the exact
    conservative status at lines 40-42, 61-64, and 89-95. The executor log
    records the pixi compiler addition and the DIZET/ZFITTER/TOPAZ0 outcomes at
    lines 95-127. The experiment log records the same summary at lines 3-36.

## Regression Checklist

- Validation test failures without three documented remediation attempts: not
  applicable; this artifact is build/input-recovery evidence, not a Phase 4b
  validation test or physics fit.
- Any single systematic greater than 80 percent of total uncertainty: not
  applicable; no systematic budget is produced.
- GoF toy distribution inconsistent with observed chi2: not applicable; no GoF
  or observed chi2 is produced.
- Flat-prior gate excluding more than 50 percent of bins: not applicable; no
  binning or prior gate is used.
- Tautological comparison presented as independent validation: not introduced;
  package self-tests are explicitly labeled package-self-consistency only, and
  no local ALEPH data or Table 21 input is used.
- Visually identical independent distributions: not applicable; no figures are
  produced.
- Result with greater than 30 percent relative deviation from a well-measured
  reference value: not applicable; no physics result is quoted.
- Binding strategy decisions silently replaced: no evidence in this scoped
  artifact. The artifact keeps blocker status non-passing and does not replace
  the required ISR/lineshape implementation with a package self-test.
- Fit chi2 identically zero or within numerical precision: not applicable; no
  fit is performed.

No regression trigger is introduced by the scoped ISR build/benchmark
artifact.

PASS
