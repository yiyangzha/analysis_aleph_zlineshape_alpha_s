# Critical Re-Review: Phase 4a Hadronic Covariance and ISR Model Contracts

Date: 2026-05-24 UTC

Reviewer role: fresh critical re-reviewer

Fix under review: `7a92f7b fix(phase4a): validate hadronic covariance contract`

Scope:
- `phase4_inference/src/check_expected_artifact.py`
- `phase4_inference/4a_expected/outputs/HADRONIC_COVARIANCE_CONTRACT.md`
- `phase4_inference/4a_expected/outputs/hadronic_covariance_contract.json`
- `phase4_inference/4a_expected/outputs/HADRONIC_ISR_MODEL_CONTRACT.md`
- `phase4_inference/4a_expected/outputs/hadronic_isr_model_contract.json`

Process limitation: repository instructions request `model: "opus"` for analysis subagents, but this spawn interface exposes no opus override. I proceeded under the available interface and recorded this limitation here and in the session log. No dedicated Read tool was exposed; file inspection used shell fallbacks. `rg` is unavailable in this environment.

## Verdict

PASS for the targeted preparation-contract re-review. The prior Category B finding is resolved, and I found no new Category A or Category B issue in the targeted covariance/ISR contract integration.

This PASS is limited to the Phase 4a preparation contracts and checker integration. It does not approve final physics results, final hadronic lineshape fitting, or unblinding.

## Prior Finding Resolution

Resolved: `p4a-check` now requires and sanity-checks the hadronic covariance contract.

Evidence:
- `check_expected_artifact.py` defines `HADRONIC_COVARIANCE_JSON` and `HADRONIC_COVARIANCE` at lines 44-45.
- Both covariance artifacts are included in the required-file list at lines 234-235, so missing contract files now fail `p4a-check`.
- The JSON is loaded at line 259.
- `require_covariance_contract(hadronic_covariance, aleph_inputs)` is called at line 336.
- `require_covariance_contract` checks the executive status, final-fit guard, final-result flags, component inventory, preparation-only status for active components, selected-count and Table 4 matrix dimensions, inactive beam-energy treatment, missing required sources, readiness-table blockers, and summary/readiness status consistency.
- The covariance markdown is scanned for forbidden result claims and required blocking/status phrases at lines 359 and 406-416.

## Checks Performed

- Ran `pixi run p4a-check`: passed with `Phase 4a forbidden-result consistency check passed`.
- Inspected the fixed diff in `7a92f7b`; the only code change under review is integration of covariance-contract validation into `check_expected_artifact.py`.
- Inspected the covariance and ISR markdown/JSON contract files.
- Ran an in-memory negative check of `require_covariance_contract`; it raises on:
  - `final_fit_unblocked = True`
  - a true `no_final_results` guard
  - missing selected-count non-final/preparation scope text
  - a matrix attached to a missing required source
  - treating the inactive beam-energy printed-base matrix as PSD-applicable

## Contract State Verified

Covariance contract:
- Executive status is `partial_covariance_contract_recovered_not_fit_ready`.
- `final_fit_unblocked` is false.
- `no_final_results` guards are all false.
- Active preparation components are present for selected-count, Table 4 luminosity statistical, and Table 5/7 luminosity systematic covariance sources.
- Selected-count covariance is 12x12, preparation-only, and not a final fit input.
- Table 4 luminosity statistical covariance is checked against the measured Table 4 row count and is 25x25.
- Table 2 beam-energy printed-base matrix remains `inactive_ambiguous_source_convention` with PSD not applied.
- `hadronic_correction_background_covariance`, `aleph_ref41_full_covariance_package`, and `final_corrected_cross_section_covariance` remain blocking missing required sources.

ISR model contract:
- Executive status preserves `contract_recovered`, `toy_sanity_only`, `missing_zfitter_equivalent`, `missing_full_covariance`, and `blocked_for_final_fit`.
- `fit_performed` and `final_results_quoted` remain false.
- Anti-tautology/toy guards continue to prevent fitting local archived data, Table 21 cross sections, local/published cross sections, archived yields, or final lineshape parameters.

## Findings

Category A: none.

Category B: none.

Category C: none.

## Notes

This re-review is intentionally narrower than a full Phase 4a physics review. Remaining physics blockers explicitly recorded by the contracts, including the missing Ref. 41/full covariance package, missing ZFITTER-equivalent model, and unresolved local correction applicability, remain blockers for final fitting rather than defects in these preparation contracts.
