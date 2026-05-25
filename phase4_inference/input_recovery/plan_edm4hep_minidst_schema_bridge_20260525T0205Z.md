# Phase 4b Input-Recovery Executor Extension Plan: EDM4hep/Mini-DST Schema Bridge

Session: `20260525T0205Z`

## Mandatory Progress Tracker

- Phase 1: Strategy — executor + 4-bot review — complete upstream; not modified in this extension
- Phase 2: Exploration — executor + self-review — complete upstream; not modified in this extension
- Phase 3: Selection — executor + 1-bot review — complete upstream; not modified in this extension
- Phase 4a: Expected results — executor + note writer + typesetter + 4-bot+bib review — complete upstream; not modified in this extension
- Phase 4b: 10% data validation — executor + note writer + typesetter + 4-bot+bib review + human gate — targeted input-recovery extension in progress
- Phase 4c: Full data results — executor + note writer + 1-bot review — pending human gate; not authorized by this extension
- Phase 5: Final documentation — executor + note writer + typesetter + 5-bot review — pending; not authorized by this extension

## Model Limitation

Repository instructions require all analysis subagents to be spawned with `model: "opus"`. This API session does not expose subagent spawning or opus model selection to the orchestrator. I will record this limitation explicitly in this plan, the session log, the markdown artifact, the JSON artifact, and `experiment_log.md`. This is a process limitation only; it does not soften physics, provenance, authorization, or review standards.

## Executor Definition

The executor definition at `/sandbox/work/jfc/src/agents/executor.md` was read before starting. This targeted extension follows the executor's plan-first workflow, session logging, artifact writing, and self-check requirements. No commit will be made.

## Scope

Targeted Phase 4b input-recovery extension for Mini-DST/ALPHA/EDM4hep schema-bridge leads that could affect:

- `correction_background_applicability`
- `full_generated_to_selected_efficiency`
- `offpeak_acceptance_or_detector_mc`

This is evidence inventory and status evaluation only. It does not activate corrections, derive physics results, tune to Table 21, alter luminosity mapping, construct covariance, or authorize unblinding.

## Inputs to Inspect

- Existing artifacts:
  - `phase4_inference/input_recovery/outputs/correction_background_applicability_extension_20260524T231945Z.md`
  - `phase4_inference/input_recovery/outputs/correction_background_applicability_extension_20260524T231945Z.json`
  - `phase4_inference/input_recovery/outputs/generated_efficiency_semantics_extension_20260524T232113Z.md`
  - `phase4_inference/input_recovery/outputs/generated_efficiency_semantics_extension_20260524T232113Z.json`
  - `phase4_inference/input_recovery/outputs/offpeak_acceptance_extension_20260525T000000Z.md`
  - `phase4_inference/input_recovery/outputs/offpeak_acceptance_extension_20260525T000000Z.json`
  - `phase4_inference/4b_partial/outputs/PHASE4B_INPUT_RECOVERY_READINESS_ROLLUP_20260525T0125Z.md`
  - `phase4_inference/4b_partial/outputs/PHASE4B_INPUT_RECOVERY_READINESS_ROLLUP_20260525T0125Z.json`
  - `experiment_log.md`
- Source leads:
  - `https://arxiv.org/pdf/2603.15493`
  - `https://rcs.web.cern.ch/index.php/node/3215`
  - Linked Indico material from CERN RCS node 3215 if accessible
  - `https://cds.cern.ch/record/805824`
  - `https://cds.cern.ch/record/805894`
  - EP-99-104 official paper if needed for denominator contract

## Execution Steps

1. Create session directories and maintain incremental log entries.
2. Inspect existing blocker artifacts and reviews only for status context and required guard flags.
3. Retrieve source metadata and, where practical, PDFs into `/tmp`; compute checksums for downloaded raw files. Do not commit large raw third-party files.
4. Extract a small derived source manifest and schema/selection bridge inventory covering class 16 hadronic cuts, Mini-DST run-record semantics, ALPHA/LOOK/SEV bank or field names, MC qq sample/energy metadata, and ALPHA-vs-FCCAnalyses validation statements.
5. Check local access to `/eos/experiment/aleph/EDM4HEP/` and `/cvmfs`; record absence or light metadata only.
6. Compare source-backed bridge evidence to local compact ROOT branch/flag names at metadata level only: `passesAll`, `passesNTupleAfterCut`, `passesLEP1TwoPC`, `RunNo`, `Energy`, `isMC`, `process`, `t`, `tgen`, `tgenBefore`.
7. Decide per-blocker statuses conservatively. Passing status requires direct source-supported mapping to local compact aftercut schema and denominator/correction semantics.
8. Write markdown and JSON artifacts, plus small derived CSV/JSON tables if useful.
9. Run a pixi-managed JSON guard that verifies status/pass flags, all authorization flags false, Table 21 use flags false, allowed provenance labels only, expected source/derived paths exist, no large raw third-party files under the repo, and no final physics result authorization.
10. Run `git diff --check`.

## Guardrails

- Table 21 is validation-only and not used for tuning, calibration, luminosity mapping, efficiency/correction choice, covariance construction, benchmark, or fit input.
- No fabricated leptonic measurements, local $R_l$, $\Gamma_l$, $N_\nu$, $\alpha_s$, event-shape/thrust, fits, cross sections, or final results.
- All authorization flags remain false.
- Provenance labels are restricted to `measured_from_archived_data`, `measured_from_MC`, `published_external_input`, and `theory_input`.
- Use pixi for Python checks; no bare `python`, `pip`, or `conda`.

## Expected Outputs

- `phase4_inference/input_recovery/logs/executor_edm4hep_minidst_schema_bridge_20260525T0205Z.md`
- `phase4_inference/input_recovery/outputs/edm4hep_minidst_schema_bridge_20260525T0205Z.md`
- `phase4_inference/input_recovery/outputs/edm4hep_minidst_schema_bridge_20260525T0205Z.json`
- Optional small derived files under `phase4_inference/input_recovery/outputs/edm4hep_minidst_schema_bridge_20260525T0205Z/`
- Concise appended `experiment_log.md` entry

