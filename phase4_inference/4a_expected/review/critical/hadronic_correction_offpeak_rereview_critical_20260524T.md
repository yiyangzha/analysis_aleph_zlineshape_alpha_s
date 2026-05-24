# Critical Re-Review: Hadronic Correction/Background and Off-Peak Acceptance Phase Guards

Date: 2026-05-24 UTC

Reviewer role: fresh critical re-reviewer.

Process limitation: repository instructions request subagents with `model: "opus"`, but this spawn interface exposes no opus model override. I proceeded under the available interface and record this as a process limitation, not a physics finding. A dedicated Read tool is also not exposed here; full-file shell reads were used where needed. `rg` was unavailable locally, so grep-style fallbacks were used.

## Scope Reviewed

Fix commit under re-review: `6f8e91c` (`fix(phase4a): enforce hadronic phase guards`).

Reviewed artifacts and code:

- `phase4_inference/4a_expected/outputs/HADRONIC_CORRECTION_CONTRACT.md`
- `phase4_inference/4a_expected/outputs/hadronic_correction_contract.json`
- `phase4_inference/4a_expected/outputs/HADRONIC_OFFPEAK_ACCEPTANCE.md`
- `phase4_inference/4a_expected/outputs/hadronic_offpeak_acceptance.json`
- `phase4_inference/src/check_expected_artifact.py`
- Previous blocker review: `phase4_inference/4a_expected/review/constructive/hadronic_correction_offpeak_constructive_review_20260524T.md`

This re-review only evaluates whether the targeted Category B phase-transition guard blocker is resolved and whether the fix introduced new Category A/B issues in these preparation contracts. It does not approve final physics results.

## Verdict

PASS for the targeted preparation-contract blocker.

The prior Category B finding is resolved. Both contracts now explicitly state source preparation only, no Phase 4b authorization, no Phase 4c authorization, no human-gate/unblinding package, and no final results. The same guard state is present in both JSON files, and `p4a-check` enforces both the exact JSON guard object and the markdown guard phrases for both artifacts.

No new Category A or Category B findings were identified in the reviewed scope.

## A Findings

None.

## B Findings

None.

## Verification Details

Markdown guard text is present in both contracts:

- `HADRONIC_CORRECTION_CONTRACT.md` includes: "This contract is source preparation only; it authorizes no Phase 4b, no Phase 4c, no human-gate/unblinding package, and no final results." It also lists the guard summary with `source_preparation_only = true`, `phase4b_authorized = false`, `phase4c_authorized = false`, `human_gate_package_ready = false`, `unblinding_authorized = false`, and `final_results_authorized = false`.
- `HADRONIC_OFFPEAK_ACCEPTANCE.md` includes the same phase-transition sentence and guard-summary booleans.

The JSON guard objects in both files exactly match:

```json
{
  "source_preparation_only": true,
  "phase4b_authorized": false,
  "phase4c_authorized": false,
  "human_gate_package_ready": false,
  "unblinding_authorized": false,
  "final_results_authorized": false
}
```

`check_expected_artifact.py` now defines `REQUIRED_PHASE_TRANSITION_GUARDS`, calls `require_phase_transition_guards` for both the hadronic correction and off-peak contracts, and requires the guard phrase plus all six guard-summary strings in both markdown phrase-check lists.

Validation command:

```bash
pixi run p4a-check
```

Result: passed, with `Phase 4a forbidden-result consistency check passed`.

I also ran a direct JSON assertion for both `phase_transition_guards` objects, and both matched the expected booleans exactly.

## Regression Checklist

- Validation test failures without three documented remediation attempts: no. The targeted `p4a-check` enforcement passes.
- Single systematic > 80% of total uncertainty: not applicable; these contracts do not build a final uncertainty budget.
- GoF toy distribution inconsistent with observed chi2: not applicable; no fit is performed in these contracts.
- Flat-prior gate excluding > 50% of bins: not applicable.
- Tautological comparison presented as independent validation: no new issue. The contracts preserve diagnostic-only treatment for Table 21/archive-fraction information and do not use those inputs as corrections.
- Visually identical distributions that should be independent: not applicable; no figures are reviewed here.
- Result > 30% relative deviation from a well-measured reference value: not applicable; no final physics result is quoted.
- Binding Phase 1 commitments silently replaced: no evidence in this targeted guard fix.
- Fit chi2 identically zero: not applicable; no fit is performed.

No phase regression is triggered by this targeted re-review.
