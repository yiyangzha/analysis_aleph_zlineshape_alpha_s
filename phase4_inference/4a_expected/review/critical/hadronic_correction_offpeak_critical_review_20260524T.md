# Critical Review: Hadronic Correction/Background and Off-Peak Acceptance Contracts

Verdict: PASS for the targeted preparation-contract scope. I found no Category A or B blockers. This review does not approve final corrected cross sections or final `M_Z`, `Gamma_Z`, or `sigma0_had` results.

## Process Notes

- Repository instructions request `model: "opus"` for subagents, but this spawn interface exposed no model override. I proceeded under the available interface and record this as a process limitation.
- No dedicated Read tool was exposed; `rg` was also unavailable. I used non-mutating shell reads and `pixi run py` checks.
- No figure review was required because the two scoped artifacts produce no figures.
- No BibTeX validation was required because this scoped review did not change an AN bibliography.

## Evidence Checked

- Agent definition: `/sandbox/work/jfc/src/agents/critical_reviewer.md`.
- Review methodology: `/sandbox/work/jfc/src/methodology/06-review.md` sections 6.3 and 6.4.
- Context artifacts: `prompt.md`, `phase4_inference/CLAUDE.md`, `phase4_inference/4a_expected/outputs/HADRONIC_CONTINUATION.md`, `phase4_inference/4a_expected/outputs/HADRONIC_APPLICABILITY.md`, and relevant `experiment_log.md` entries.
- Scoped artifacts and code: the two markdown contracts, two JSON contracts, their two generator scripts, `phase4_inference/src/check_expected_artifact.py`, and `pixi.toml`.

## Findings

No Category A findings.

No Category B findings.

Category C:
- The reproduction blocks in the two contract markdown files use `pixi run py ...` even though named tasks now exist. This is acceptable because it still uses pixi and the tasks are wired, but naming the task in the reproduction block would make the preferred path clearer.

## Verification Details

JSON/markdown consistency:
- The correction contract markdown lists the six JSON correction components: `hadronic_trigger_efficiency`, `charged_track_hadronic_selection`, `calorimeter_hadronic_selection`, `combined_hadronic_selection_systematics`, `offpeak_acceptance_and_detector_mc`, and `isr_convoluted_breit_wigner_fit_contract` at `HADRONIC_CORRECTION_CONTRACT.md:23-30`.
- The correction JSON contains six activation-matrix components and three background-applicability components; my consistency probe found zero JSON component IDs missing from the markdown.
- The off-peak JSON contains 27 Table 4 coverage rows, 12 local candidate rows, and 4 local off-peak rows; the four local off-peak rows are all present in `HADRONIC_OFFPEAK_ACCEPTANCE.md:62-65`.

No correction activated from Table 21 agreement/archive fractions:
- The correction markdown explicitly says no correction factor, efficiency, background normalization, archive fraction, luminosity, or acceptance factor is derived from Table 21 agreement or implied archive fractions at `HADRONIC_CORRECTION_CONTRACT.md:81-83`.
- The correction JSON guards are all false for `derive_correction_from_table21_agreement`, `derive_correction_from_local_archive_fraction`, `derive_luminosity_from_counts`, `fit_mz_gamma_z_sigma0_had`, and `quote_final_corrected_cross_sections`; `allowed_use_of_table21_or_archive_fraction` is `external_diagnostic_only_not_correction`.
- The off-peak markdown states Table 21 agreement, implied archive fractions, and selected-rate ratios are not used to infer acceptance at `HADRONIC_OFFPEAK_ACCEPTANCE.md:20-22`, and repeats that Table 21/archive-fraction diagnostics are insufficient to unblock the correction at `HADRONIC_OFFPEAK_ACCEPTANCE.md:88-95`.
- The off-peak JSON guards are all false for `uses_table21_agreement_for_correction`, `uses_archive_fraction_for_correction`, `derives_luminosity_from_counts`, and `applies_ep_99_104_offpeak_decrease_to_local_archive`.

Final result/blocking status:
- The correction contract states every published component remains candidate-only and no final corrected cross sections or lineshape fit is performed at `HADRONIC_CORRECTION_CONTRACT.md:5-7`.
- Its component table keeps all six candidates at `blocked_for_final_cross_sections` at `HADRONIC_CORRECTION_CONTRACT.md:23-30`, and the final-result guard keeps final cross sections and fitted `M_Z`, `Gamma_Z`, and `sigma0_had` blocked at `HADRONIC_CORRECTION_CONTRACT.md:89-91`.
- The off-peak contract states no final corrected cross sections, final lineshape parameters, or active off-peak correction at `HADRONIC_OFFPEAK_ACCEPTANCE.md:3-5`.
- Its status table keeps `local_detector_mc_peak_only`, `missing_local_offpeak_mc`, `missing_schema_matched_acceptance_model`, and `blocked_for_final_cross_sections` true at `HADRONIC_OFFPEAK_ACCEPTANCE.md:9-16`.

Checker behavior:
- `pixi run p4a-check` passed on the current tree.
- I exercised `check_expected_artifact.py` in memory with representative bad states. It failed as expected for a truthy correction activation flag, a truthy Table 21 correction guard, an unblocked correction executive status, a truthy off-peak activation flag, an active off-peak decision, and a row-level active off-peak correction.
- The relevant checker code rejects truthy final-result/anti-tautology flags in `require_no_truthy_final_flags` at `check_expected_artifact.py:124-152`, enforces correction candidate-only/blocked guards at `check_expected_artifact.py:155-218`, enforces off-peak blocked status at `check_expected_artifact.py:221-257`, and scans both markdown contracts for required blocked phrases at `check_expected_artifact.py:590-608`.

Pixi wiring and script hygiene:
- `pixi.toml:87-88` defines `p4a-hadronic-correction-contract` and `p4a-hadronic-offpeak-acceptance`.
- `pixi.toml:93` wires both scripts into `p4a` before `write_hadronic_continuation.py` and `check_expected_artifact.py`.
- `pixi.toml:102` wires both scripts into `all`.
- `grep` found no bare `print(` calls in `p4a_hadronic_correction_contract.py`, `p4a_hadronic_offpeak_acceptance.py`, or `check_expected_artifact.py`.

## Regression Checklist

- Validation test failures without 3 documented remediation attempts: no targeted validation failures found.
- Single systematic > 80% of total uncertainty: not applicable to these non-final preparation contracts.
- GoF toy distribution inconsistent with observed chi2: not applicable; no fit is performed.
- Flat-prior gate excluding > 50% of bins: not applicable.
- Tautological comparison presented as independent validation: not found; Table 21/archive fractions are diagnostic-only.
- Visually identical distributions that should be independent: not applicable; no figures in scope.
- Result with > 30% relative deviation from a well-measured reference: not applicable; final results are unquoted.
- Binding strategy commitments silently replaced: not found in this targeted scope; the contracts preserve the hadronic-only blocked/preparation status.
- Fit chi2 identically zero: not applicable; no fit is performed.
