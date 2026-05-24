# Phase 4a Hadronic Correction Candidate Plan

## Scope

This is a targeted executor pass for the corrected hadronic-only lineshape
continuation. The pass will recover citable ALEPH hadronic correction
candidates from CERN-EP-99-104 and local recovered-source artifacts. It will
not quote final `M_Z`, `Gamma_Z`, or `sigma0_had`, and it will not revive the
D19 thrust path or blocked local e/mu/tau, local `R_l`, local `Gamma_l`,
local `N_nu`, or local `R_l` alpha_s paths.

## Inputs To Read

- Executor role definition and Phase 4 instructions.
- Phase/methodology/tool/coding/plotting requirements.
- `conventions/extraction.md` as active; `conventions/unfolding.md` only to
  confirm unfolding is inactive for this extraction-style continuation.
- Existing prompt, commitments, logs, Phase 4a continuation artifacts, input
  recovery artifacts, Phase 3 hadronic corrected-scope products, and pixi
  tasks.
- ALEPH final Z paper CERN-EP-99-104 / EPJ C 14 (2000) 1-50 / DOI
  `10.1007/s100520000319`, extracted through a pixi-managed public-source
  path.

## Source-Recovery Work

1. Extract the ALEPH final Z paper text with `pixi exec --spec poppler
   pdftotext -layout` if no local text exists.
2. Search the extracted text for hadronic selection efficiency, background,
   systematic uncertainty, off-peak MC/acceptance treatment, and fit-model
   sections.
3. Record only source-cited numeric candidates with explicit source locations
   such as section, table, and paper page.
4. Distinguish values that are official ALEPH published correction candidates
   from values that are usable in the local compact aftercut selection. Keep
   local applicability and covariance blockers unless the paper directly
   resolves them for this local dataset.

## Code And Artifact Updates

1. Extend `phase4_inference/src/aleph_ep_99_104_inputs.py` with citable
   hadronic correction candidate structures for:
   - charged-track and calorimeter selection efficiencies;
   - tau, two-photon, Bhabha, muon, beam-gas, and cosmic background
     candidates where available;
   - Table 9 systematic components and combined systematic error;
   - off-peak MC and acceptance-energy-dependence evidence;
   - Section 13 ISR-convoluted Breit-Wigner and fit covariance/model contract.
2. Add a focused source recovery JSON/MD under
   `phase4_inference/input_recovery/outputs/` summarizing these candidates and
   their limitations.
3. Update `p4a_hadronic_continuation.py` so the input table separates local MC
   candidate efficiency from published ALEPH hadronic correction candidates.
   It must preserve unresolved full-efficiency, local-applicability,
   off-peak-acceptance, and covariance/model blockers.
4. Update `write_hadronic_continuation.py` so the addendum summarizes the
   candidate corrections and explicitly states that none is activated as a
   final local correction.
5. Append to `experiment_log.md`, `retrieval_log.md`, and
   `phase4_inference/logs/executor_hadronic_corrections_20260524T.md`.

## Verification

Run, through pixi:

- `pixi run p4a-hadronic-continuation`
- `pixi run p4a-hadronic-artifact`
- `pixi run p4a-check`
- `pixi run p4b-check`
- `pixi run lint-plots`
- `git diff --check`
- `pixi run d19-thrust-downstream-gate`, expected to fail with
  `unsupported_downscope_required`

If no scripts are added, `pixi.toml` task wiring remains unchanged.
