# Critical Review: Phase 4a Hadronic Covariance and ISR Model Contracts

Date: 2026-05-24 UTC

Reviewer role: critical reviewer

Scope:
- `phase4_inference/4a_expected/outputs/HADRONIC_COVARIANCE_CONTRACT.md`
- `phase4_inference/4a_expected/outputs/hadronic_covariance_contract.json`
- `phase4_inference/src/p4a_hadronic_covariance_contract.py`
- `phase4_inference/4a_expected/outputs/HADRONIC_ISR_MODEL_CONTRACT.md`
- `phase4_inference/4a_expected/outputs/hadronic_isr_model_contract.json`
- `phase4_inference/src/p4a_hadronic_isr_model_contract.py`
- relevant `pixi.toml` tasks and `phase4_inference/src/check_expected_artifact.py`

Process limitation: repository instructions request `model: "opus"` for analysis subagents, but this spawn interface exposes no opus override. I proceeded under the inherited model and record this limitation here and in the session log. No dedicated Read tool is exposed in this interface; file inspection used shell fallbacks.

No figure review was required or performed because these contract artifacts produce no figures. No BibTeX validation was required because this targeted review did not change the analysis-note bibliography.

## Verdict

FAIL for targeted contract readiness. I found no Category A issue in the contract content, but one Category B integration issue blocks PASS for these preparation contracts.

## Findings

### B1. `p4a-check` does not require or sanity-check the covariance contract

`pixi.toml` wires the covariance contract generator as a standalone task at line 86 and includes `p4a_hadronic_covariance_contract.py` in both the `p4a` chain at line 91 and the `all` chain at line 100. However, `phase4_inference/src/check_expected_artifact.py` has no analogous integration for the covariance contract. The checker defines and requires the ISR contract files at lines 42-43 and 105-106, reads `hadronic_isr_model_contract.json` at line 129, and checks ISR readiness/toy guard fields at lines 184-205 and required markdown phrases at lines 265-272. A targeted search for `HADRONIC_COVARIANCE`, `hadronic_covariance`, and `COVARIANCE_CONTRACT` found no hits in `check_expected_artifact.py`.

Impact: `pixi run p4a-check` can pass while the covariance contract is missing, stale, or internally inconsistent. I ran `pixi run p4a-check`; it passed with only the existing forbidden-result consistency message, which confirms the current checker does not exercise covariance readiness. Because this review task explicitly asks whether `check_expected_artifact` integration is correct, this is a Category B completeness flaw.

Required fix: add `HADRONIC_COVARIANCE_CONTRACT` and `hadronic_covariance_contract.json` to `check_expected_artifact.py`; require their existence; load the JSON; check `executive_status == "partial_covariance_contract_recovered_not_fit_ready"`, `final_fit_unblocked is False`, active preparation components have dimensions/units/status/validation, missing components remain missing, the beam-energy component remains `inactive_ambiguous_source_convention` with PSD not evaluated, and the markdown contains the non-final/final-fit-blocked statements.

## Checks Passed

- JSON parseability: both contract JSON files passed `pixi run py -m json.tool`.
- Script syntax: `pixi run py -m py_compile` passed for both contract scripts and `check_expected_artifact.py`.
- No bare `print(` calls were found in the two contract scripts or in `check_expected_artifact.py`.
- JSON/markdown consistency spot checks passed for 27 key fields: covariance executive status, final-fit statement, readiness rows, matrix summaries, ISR executive status rows, and ISR blocker requests.
- Covariance matrix validation is honest in the serialized payload. Independent recomputation found:
  - selected-count covariance: 12x12, symmetric, minimum eigenvalue 60632.0, JSON PSD field true.
  - Table 4 luminosity statistical covariance: 25x25, symmetric, minimum eigenvalue 16.5609930304, JSON PSD field true.
  - Table 5/7 luminosity systematic relative covariance: 7x7, symmetric, minimum eigenvalue 2.9687653815144397e-07, JSON PSD field true.
  - Table 2 beam-energy printed-base matrix: 7x7, symmetric, but status is inactive and JSON `psd_status` is `not_evaluated_for_inactive_or_non_covariance_source`; this correctly avoids activating the ambiguous convention.
- Source traceability is adequate for contract scope. The covariance contract cites ALEPH EP-99-104 transcriptions, the hadronic input table, run-period recovery artifacts, and Phase 1 commitments. The ISR contract cites ALEPH EP-99-104 Section 13/Eqs. 11-13, Ref. 41 as missing, and the local transcription path.
- The ISR toy is clearly toy-only. JSON `executive_status` has `toy_sanity_only: true`, `fit_performed: false`, and `final_results_quoted: false`; the toy payload has `uses_local_or_published_cross_sections: false`, `uses_final_lineshape_parameters: false`, and `uses_archived_data_yields: false`.
- Pixi generation task wiring is present: `p4a-hadronic-isr-model` at `pixi.toml:85`, `p4a-hadronic-covariance-contract` at `pixi.toml:86`, and both scripts appear in `p4a` and `all`.

## Category Summary

- Category A: none.
- Category B: 1, `p4a-check` missing covariance-contract integration.
- Category C: none.

PASS is not granted for this targeted review until B1 is fixed. This review does not approve final results.
