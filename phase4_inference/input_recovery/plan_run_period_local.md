# Local Run/Period Metadata Recovery Plan

Date: 2026-05-24

Scope: diagnostic source-recovery pass for the ALEPH hadronic Z lineshape blocker. This pass will determine whether local archived ALEPH data/MC files contain enough metadata to map selected hadronic events to the official ALEPH Table 4 data-taking period labels, run ranges, luminosity denominators, prescale/subsample semantics, or archive sampling fractions. It will not derive final cross sections or quote final fitted electroweak/QCD parameters. It will not revive D19 thrust.

## Inputs to Read

Required upstream analysis context:

| Path | Purpose |
|---|---|
| `prompt.md` | Physics question and founding analysis scope. |
| `AGENTS.md` | Process, tool, logging, and review constraints. |
| `phase4_inference/CLAUDE.md` | Phase 4 inference-specific requirements. |
| `phase4_inference/4a_expected/outputs/HADRONIC_CONTINUATION.md` | Current hadronic continuation status and blockers. |
| `phase4_inference/4a_expected/outputs/HADRONIC_APPLICABILITY.md` | Applicability decision for hadronic archive use. |
| `phase4_inference/4a_expected/outputs/HADRONIC_PERIOD_MAPPING.md` | Existing period-mapping attempt and official-period transcription context. |
| `phase4_inference/input_recovery/outputs/source_recovery.md` | Prior external source recovery findings. |
| `phase4_inference/input_recovery/outputs/local_recoverability.md` | Prior local archive recoverability findings. |
| `phase4_inference/input_recovery/outputs/UNBLOCKING_REQUEST.md` | Current missing-source request. |
| `phase4_inference/src/aleph_ep_99_104_inputs.py` | Transcribed ALEPH EP 99-104 Table 4 inputs and period definitions. |
| `phase1_strategy/outputs/STRATEGY.md` and `phase1_strategy/outputs/COMMITMENTS.md` | Binding commitments, only where needed. |

## Local Paths to Inspect

Primary local data roots:

| Path | Inspection target |
|---|---|
| `/sandbox/work/data` | Local archived ALEPH data files, directory naming, ROOT keys, tree branches, object metadata, possible selected-event branches. |
| `/sandbox/work/mc` | Local archived ALEPH MC files, directory naming, ROOT keys, tree branches, object metadata, generated/reconstructed counters, sample-type tags, event weights. |

For each relevant file, inspect path provenance, file size, ROOT keys, tree names, branch names, branch types, small diagnostic ranges for candidate fields, and any ROOT object titles or metadata strings that could encode run period, energy, sample type, prescale, archive fraction, or data-taking year.

## Scripts

I will first inspect existing input-recovery scripts and the local file inventory. If the existing scripts already expose the required metadata, I will reuse them. If not, I will add an optional script under `phase4_inference/src/` named `inspect_run_period_local.py` that:

1. Recursively inventories relevant files under `/sandbox/work/data` and `/sandbox/work/mc`.
2. Uses `uproot` through `pixi run py` to list ROOT keys, tree names, branch names, branch types, selected branch titles where available, and non-final diagnostic summaries for candidate branches.
3. Compares any local candidate `RunNo`, `year`, `Energy`, event-number, selection, weight, sample-type, generated-count, or reconstructed-count fields against the official Table 4 period definitions transcribed in `phase4_inference/src/aleph_ep_99_104_inputs.py`.
4. Writes JSON diagnostics to `phase4_inference/input_recovery/outputs/run_period_local_metadata.json` for auditability.

If I add the script, I will add a pixi task only if it is useful for reproducible reruns of this diagnostic pass.

## Artifact Structure

Primary written artifact: `phase4_inference/input_recovery/outputs/run_period_local_metadata.md`.

The artifact will contain:

| Section | Content |
|---|---|
| Executive status | Exactly one of `usable_source_found`, `local_metadata_insufficient`, or `ambiguous_requires_external_source`. |
| Source basis | List of upstream artifacts and local paths inspected. |
| Inventory table | Local files, roots, tree names, candidate fields, and whether the file is data or MC. |
| Candidate metadata fields | Field-by-field assessment of period/run/event/energy/selection/sample/weight/count semantics. |
| Table 4 matching test | Whether local `RunNo`/year/energy fields can be mapped to the transcribed ALEPH Table 4 period labels and boundaries. |
| Subsample and luminosity semantics | Whether local metadata establishes official luminosity denominators, prescales, archive sampling fractions, or selection fractions. |
| Non-final diagnostics | Provenance-tagged checks only; no physics correction use. |
| Remaining blockers | Concrete blockers that still prevent hadronic lineshape fitting. |
| External-source request | Exact missing source/data request required to unblock the analysis. |

Optional JSON fields:

| Field | Meaning |
|---|---|
| `executive_status` | Machine-readable status string. |
| `files` | Per-file inventory with path, size, kind, keys, trees, branches, and candidate fields. |
| `candidate_fields` | Aggregated candidate metadata fields and semantic assessment. |
| `table4_matching` | Matching outcome against transcribed Table 4 definitions. |
| `blockers` | Remaining blockers. |
| `external_request` | Exact missing-source request. |
| `limitations` | Tooling and process limitations, including unavailable model override. |

## Circularity Controls

This pass will not infer official luminosities, prescales, or correction factors by back-solving from selected event counts or observed rates. Archive fractions, event-count ratios, and local selected-event totals will be treated only as diagnostic provenance signals. Any numeric constants used for matching will come from the specified source artifacts or local file metadata, not memory. No final cross sections, `M_Z`, `Gamma_Z`, `sigma0_had`, or `alpha_s` result will be derived or quoted.

## Verification

After writing artifacts and any optional script, I will run:

| Command | Purpose |
|---|---|
| `pixi run p4a-check` | Phase 4a consistency checks. |
| `pixi run p4b-check` | Phase 4b consistency checks. |
| `pixi run lint-plots` | Required if figures/scripts touched; I will run it if any script is added. |
| `git diff --check` | Whitespace/conflict-marker check. |

Known expected D19 gate failures, if encountered, will be recorded as unrelated to this diagnostic pass and D19 will not be used.
