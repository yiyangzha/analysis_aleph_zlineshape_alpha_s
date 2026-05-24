# Plan: Hadronic Lineshape Covariance Contract

## Scope

This executor pass prepares a source-traced covariance contract for the
hadronic-only ALEPH Z-lineshape preparation branch. It will not quote or fit
final `M_Z`, `Gamma_Z`, or `sigma0_had`, and it will not derive luminosity,
efficiency, background corrections, archive fractions, or scale factors from
local event counts or from agreement with ALEPH Table 21.

Process limitation: the repository instructions request subagents with
`model: "opus"`, but this spawn interface exposes no opus override. This pass
therefore proceeds under the inherited model and records that limitation here,
in the session log, in `experiment_log.md`, and in the final response. Tooling
limitation: this interface also exposes no dedicated Read tool, and `rg` is not
installed locally; available shell and `pixi run py ...` fallbacks are used for
local inspection.

## Recovered Tables and Inputs

I will use only recovered local metadata and ALEPH source transcriptions:

- `phase4_inference/4a_expected/outputs/hadronic_lineshape_input_table.json`
  for the 27 ALEPH Table 4 rows and local selected-yield assignments.
- `phase4_inference/4a_expected/outputs/aleph_ep_99_104_inputs.json` and
  `phase4_inference/src/aleph_ep_99_104_inputs.py` for ALEPH CERN-EP-99-104
  Tables 2, 4, 5, 6, 7, 9, and the Section 13 covariance/model contract.
- `phase4_inference/input_recovery/outputs/run_period_source_recovery.md/json`
  and `phase4_inference/input_recovery/outputs/run_period_local_metadata.md/json`
  for recovered-source status, local metadata, and missing run-period/source
  semantics.
- `phase4_inference/input_recovery/outputs/UNBLOCKING_REQUEST.md` for exact
  external request deltas.
- `COMMITMENTS.md` and `phase1_strategy/outputs/STRATEGY.md` for binding
  anti-circularity and covariance commitments.

## Component Classification

I will classify the following components with one of:
`active_preparation_component`, `inactive_ambiguous_source_convention`,
`missing_required_source`, or `not_applicable_current_scope`.

- Statistical selected-count covariance: construct only for local archived
  rows with selected-count assignments, in selected-count units, as a
  preparation-only diagonal Poisson counting covariance. This is not a
  corrected cross-section covariance and is not a final fit input.
- Luminosity statistical covariance: construct only from ALEPH Table 4
  published luminosities and printed statistical errors where present, in
  luminosity units, as a preparation-only diagonal covariance. Rows with
  indicative luminosities or missing statistical errors remain inactive or
  missing for final fitting.
- Luminosity systematic/correlation covariance: construct a source-level
  period-group relative covariance from ALEPH Tables 5 and 7 using the
  transcribed total relative errors and printed correlation coefficients.
  Propagation to local scan rows remains non-final because exact run-period
  and local archive semantics are unresolved.
- Beam-energy covariance: preserve the ALEPH Table 2 printed-base matrix and
  special-point notes, but mark it inactive because the superscript-square
  convention is ambiguous in the current transcription. I will not guess a
  covariance convention or force PSD.
- Correction/background covariance: inventory ALEPH Table 9 and Section 8
  candidates, including correlations, but keep them inactive/missing for the
  local compact aftercut archive because selection-equivalence, denominator
  applicability, and source-specific covariance treatment are not recovered.
- Ref. 41 missing package: keep as a missing required source for the full
  cross-section/asymmetry covariance, systematic errors, and correlation
  matrices.

## Artifacts and Script

I will add `phase4_inference/src/p4a_hadronic_covariance_contract.py` to
generate:

- `phase4_inference/4a_expected/outputs/hadronic_covariance_contract.json`
- `phase4_inference/4a_expected/outputs/HADRONIC_COVARIANCE_CONTRACT.md`

I will add a named pixi task `p4a-hadronic-covariance-contract` and include it
in the active `p4a` and `all` task chains so the contract is reproducible with
the rest of Phase 4a.

## Validation and Anti-Circularity

For each constructed matrix, the script will record provenance, dimensions,
row labels, units, active status, symmetry, finite-value status, and PSD status
where applicable. It will not clip eigenvalues or otherwise force PSD unless a
source prescribes that operation, which none currently does.

Circularity prevention:

- No luminosity values are derived from local counts.
- No archive fractions or correction factors are derived from ALEPH Table 21
  agreement.
- No local efficiency, background, or correction is activated from the compact
  archive unless a source establishes applicability.
- No final fit covariance, corrected cross section, or final physics result is
  produced.

## Verification

After writing the script and artifacts, I will run:

- `pixi run p4a-hadronic-covariance-contract`
- `pixi run py -m json.tool phase4_inference/4a_expected/outputs/hadronic_covariance_contract.json`
- `pixi run p4a-check`
- `pixi run p4b-check`
- `git diff --check`

