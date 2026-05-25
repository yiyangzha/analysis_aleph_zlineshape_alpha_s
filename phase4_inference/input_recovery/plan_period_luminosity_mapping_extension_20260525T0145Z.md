# Plan: Period/Luminosity Mapping Extension

Session: `period_luminosity_mapping_extension_20260525T0145Z`  
Role: executor  
Scope: targeted Phase 4b input-recovery executor extension for
`exact_local_period_and_luminosity_denominator_mapping`

## Process Limitations

- Repository instructions require all analysis subagents to use `model:
  "opus"`. This API does not expose opus or a subagent-spawning interface to
  the executor. This session cannot claim opus-subagent compliance. The
  limitation will be recorded in this plan, the session log, the markdown
  artifact, the JSON artifact, and `experiment_log.md`.
- This interface does not expose a dedicated Read tool. I will use
  non-mutating full-file shell reads for small/medium text inputs and
  Pixi-managed full-file JSON loading/summarization for large machine-readable
  inputs. `rg` is not installed, so file discovery uses `find`.
- No commit will be made. The orchestrator will verify and commit.

## Required Context

Read or inspect with non-mutating fallbacks:

- `/sandbox/work/jfc/src/agents/executor.md`
- `phase4_inference/CLAUDE.md`
- `experiment_log.md`
- Prior period/luminosity source extension markdown, JSON, and critical review
  from `20260524T224955Z`
- `phase4_inference/input_recovery/outputs/run_period_local_metadata.md/json`
- `phase3_selection/outputs/hadronic_period_luminosity_map.json`
- `phase4_inference/src/aleph_ep_99_104_inputs.py`
- Latest readiness rollup markdown and JSON from `20260525T0125Z`

## Execution Steps

1. Maintain the session log incrementally under
   `phase4_inference/input_recovery/logs/executor_period_luminosity_mapping_extension_20260525T0145Z.md`.
2. Search primary or credible sources only for exact run-period/luminosity
   mapping evidence: CERN CDS, ALEPH notes, LEP EWWG, CERN Indico DPHEP/FCC
   preservation material, the SEV User Guide, and ALEPH run/luminosity catalog
   references. Random mirrors may be used only as pointers to primary sources.
3. Build a source manifest with URLs, local source cache locations outside the
   repo where downloads are needed, checksums, and a short relevance verdict.
4. Inspect local metadata only at grouping/summary level: file/year/Energy/RunNo
   distributions, candidate alignment to ALEPH EP-99-104 Table 4 rows, and
   any source-mentioned run overlaps. Do not process large event payloads beyond
   metadata/grouping diagnostics.
5. Test whether local `RunNo`, file name, year, and `Energy` metadata can be
   source-supported to exact Table 4 period/luminosity rows. Nearest-energy
   matching and Table 21 agreement remain diagnostics only, not proof.
6. Write small derived diagnostics under
   `phase4_inference/input_recovery/outputs/period_luminosity_mapping_20260525T0145Z/`
   only if they help document source/local evidence.
7. Produce the markdown artifact and machine-readable JSON sidecar with:
   current status/pass for the blocker, source manifest, local metadata
   diagnostic summary, prior-finding comparison, all authorization flags false,
   Table 21 anti-circularity policy, allowed provenance labels only, and
   evidence paths.
8. Run a Pixi-managed JSON guard verifying blocker status/pass, authorization
   flags, provenance labels, source/derived path existence, no luminosity from
   counts, and no Table 21 input use.
9. Run `git diff --check`.

## Non-Negotiable Guards

- Do not derive luminosity from event counts or cross-section targets.
- Do not use ALEPH EP-99-104 Table 21 for tuning, calibration, luminosity
  mapping, efficiency/correction choice, covariance construction, benchmark,
  or fit input. It is validation-only.
- Do not fabricate leptonic measurements, local `R_l`, `Gamma_l`, `N_nu`,
  alpha_s, event-shape/thrust, fits, cross sections, or final results.
- Keep every authorization flag false unless every required blocker passes;
  that is not expected in this extension.
- Use only allowed provenance labels:
  `measured_from_archived_data`, `measured_from_MC`,
  `published_external_input`, and `theory_input`.

## Expected Outcome

The expected result is an improved source/local audit ledger, not a physics
activation. If no primary source proves the exact local compact-archive
period/luminosity-denominator mapping, the blocker remains
`blocked_exact_mapping_not_recovered` with `current_passes=false`.
