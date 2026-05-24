# Period/Luminosity Mapping Source Extension Plan

Date: 2026-05-24 UTC  
Session: `period_luminosity_mapping_extension_20260524T224955Z`

## Scope

Execute a targeted Phase 4b input-recovery extension for the hadronic
lineshape blocker `exact_local_period_and_luminosity_denominator_mapping`.
The task is limited to source recovery and blocker-status documentation. It
will not run Phase 4b 10 percent validation, will not update any Phase 4b
analysis-note markdown/TeX/PDF, and will not quote final physics results.

## Process Limitations

- Repository instructions require analysis subagents to use `model: "opus"`,
  but this API exposes no opus option. This execution cannot claim opus
  compliance and will record that limitation in every produced artifact.
- No dedicated Read tool is exposed in this interface, and `rg` is not
  installed. Required context was inspected with non-mutating full-file shell
  fallbacks.

## Inputs Already Read

- `prompt.md`
- `AGENTS.md`
- `phase4_inference/CLAUDE.md`
- `COMMITMENTS.md`
- `phase4_inference/input_recovery/outputs/run_period_source_recovery.md`
- `phase4_inference/input_recovery/outputs/run_period_local_metadata.md`
- `phase4_inference/4a_expected/review/validation/run_period_recovery_source_validation_20260524T.md`
- `phase4_inference/4b_partial/outputs/PHASE4B_INPUT_RECOVERY_READINESS_EXTENSION_20260524T221920Z.md`
- `phase3_selection/outputs/hadronic_period_luminosity_map.json`
- `phase4_inference/src/aleph_ep_99_104_inputs.py`
- `experiment_log.md`
- `/sandbox/work/jfc/src/agents/executor.md`

## Investigation Steps

1. Search public sources for official or preservation documentation that maps
   ALEPH local archived ROOT file metadata (`RunNo`, file name, `Energy`, year)
   to EP-99-104 Table 4 rows and luminosity denominators.
2. Check DPHEP/FCC/ALEPH open-data context carefully. Use only values visibly
   supported by sources. Do not reuse previously rejected 1995 run/count
   strings, and separately assess whether any DPHEP evidence proves a namespace
   or conversion to local ROOT `RunNo`.
3. Review local source artifacts and current machine-readable mapping status
   for consistency with the required provenance labels:
   `measured_from_archived_data`, `measured_from_MC`,
   `published_external_input`, and `theory_input`.
4. Write a timestamped markdown artifact and matching JSON under
   `phase4_inference/input_recovery/outputs/`.
5. Append a concise entry to `experiment_log.md` and a detailed session log
   under `phase4_inference/input_recovery/logs/`.

## Output Status Rules

- Use `source_confirmed_but_not_blocker_resolving` for public context that is
  relevant but lacks proof of local `RunNo` namespace and luminosity-denominator
  mapping.
- Use `candidate_only_not_activated` for diagnostic nearest-energy or inferred
  mappings.
- Use `blocked_exact_mapping_not_recovered` if no official/source-supported
  exact mapping is recovered.
- If no blocker is resolved, set
  `exact_local_period_and_luminosity_denominator_mapping.current_passes=false`.
