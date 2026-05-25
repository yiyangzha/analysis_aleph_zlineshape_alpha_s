# Critical Review: Reference-Input Phase 4b Contract

Session: `reference_input_contract_20260525Trefinput`

Reviewer role: critical reviewer. Repository instructions require subagents with
`model: "opus"`, but this API does not expose an opus override. I record that
process limitation and apply the same standards.

## Verdict

PASS for this contract artifact only.

No Category A or Category B issues were found in the gate/contract scope. This
PASS authorizes the reference-input Phase 4b 10 percent validation package to be
prepared and reviewed. It does not approve any 10 percent numerical result,
analysis-note PDF, Phase 4c result, full unblinding, or final physics result.

## Scope Checked

Artifacts reviewed:

- `phase4_inference/input_recovery/outputs/reference_input_contract_20260525Trefinput.md`
- `phase4_inference/input_recovery/outputs/reference_input_contract_20260525Trefinput.json`
- `COMMITMENTS.md`
- `phase4_inference/input_recovery/logs/executor_reference_input_contract_20260525Trefinput.md`

This is a narrow contract review, not a review of statistical execution,
figures, systematic propagation, or an analysis note. No compiled PDF or
figures exist for this contract artifact, so the figure and PDF checks are not
applicable here.

## Findings

No Category A findings.

No Category B findings.

No Category C findings required before proceeding.

## Evidence

The contract correctly separates the two ledgers. The markdown states that the
previous blockers are "real only for the strict independent ALEPH reproduction
contract" and "not hard blockers" for the reference-input hadronic analysis at
`reference_input_contract_20260525Trefinput.md:7-9`. The ledger table marks
strict independent reproduction as "Still blocked" and the reference-input
hadronic validation as "Not blocked" at lines 29-32. The JSON mirrors this:
strict independent reproduction has status `blocked` and lists the missing
exact denominator mapping, off-peak detector MC, local covariance, and local
lepton channels at `reference_input_contract_20260525Trefinput.json:20-29`,
while the reference-input path has status `not_blocked` at lines 30-33.

The v6 row-level candidate fit is retired for the active path. The markdown
states that it is retired because the row-level period/luminosity mapping is
not validated and has large Table 21 pulls at
`reference_input_contract_20260525Trefinput.md:23-25`. The JSON records
`retired_for_active_phase4b: true` at
`reference_input_contract_20260525Trefinput.json:35-39`. `COMMITMENTS.md`
also records the v6 row-level candidate fit as retired for active Phase 4b at
lines 127-129.

The provenance contract is explicit and narrow. The only allowed labels are
`measured_from_archived_data`, `measured_from_MC`, `published_external_input`,
and `theory_input` in the markdown at
`reference_input_contract_20260525Trefinput.md:34-48` and in the JSON at
`reference_input_contract_20260525Trefinput.json:13-19`. The reference-input
path assigns selected hadronic yields to `measured_from_archived_data`,
published luminosities and correction/background/acceptance inputs to
`published_external_input`, local MC use to `measured_from_MC`, and the fit
model to `theory_input` at JSON lines 41-62.

The contract does not authorize fabricated local lepton or derived local
claims. The markdown guard forbids fabricated e, mu, and tau channels and
forbids local `R_l`, local `Gamma_l`, local `N_nu`, local `alpha_s`, and
independent local lepton-channel claims at
`reference_input_contract_20260525Trefinput.md:68-70`. The JSON has matching
guards at `reference_input_contract_20260525Trefinput.json:96-105`.
`COMMITMENTS.md` remains consistent: independent local lepton counts are
blocked at lines 51-55, and local `R_l`, local `Gamma_l`, local `N_nu`, and
local R_l-based alpha_s remain blocked at line 54.

The contract correctly prevents Phase 4c/full-unblinding leakage. The markdown
states that the contract alone must not be treated as Phase 4c or
full-unblinding authorization at
`reference_input_contract_20260525Trefinput.md:71-72`, and its authorization
section says it does not produce the 10 percent result, analysis-note update,
compiled PDF, human-gate package, Phase 4c result, or final physics result at
lines 101-106. The JSON explicitly sets `phase4c_authorized`,
`full_unblinding_authorized`, and `final_physics_results_authorized` to false
at `reference_input_contract_20260525Trefinput.json:107-115`.

The `COMMITMENTS.md` update preserves the strict-independent blockers while
making them non-blocking for the reference-input path. The dedicated section at
`COMMITMENTS.md:93-134` states that the six v6 blockers remain binding for
strict independent ALEPH reproduction but are no longer hard blockers for the
corrected three-energy-point reference-input hadronic validation contract. The
same section gives the required reference-input treatment for published
luminosities, correction/background inputs, local MC boundaries, off-peak
acceptance/correction inputs, covariance/reference uncertainties, and the cited
ISR-convoluted Breit-Wigner validation fit at lines 99-126.

The executor log is consistent with the artifact. It records the human
correction, the process limitation around unavailable opus override, the
ledger split, v6 retirement, and the updated blocker ledger in
`phase4_inference/input_recovery/logs/executor_reference_input_contract_20260525Trefinput.md:1-17`.

## Residual Risks

This PASS does not check actual numerical input values, citations, covariance
approximations, or fit behavior. The next Phase 4b package must still identify
the concrete published ALEPH/reference luminosity, background, correction,
acceptance, covariance, and theory inputs with citations and provenance labels.

The older Phase 4a scope-reopen note in `COMMITMENTS.md:165-169` still records
the six hadronic lineshape blockers as non-passing for the earlier status
package. That is not a contract failure because the later dedicated
reference-input section at `COMMITMENTS.md:93-134` explicitly narrows those
blockers to the strict-independent path and authorizes the reference-input
Phase 4b path. Downstream executors should treat the later contract section as
the controlling update for the active Phase 4b reference-input workflow.

## Regression Checklist

- Validation test failures without three documented remediation attempts: not
  applicable; this contract contains no validation-test result.
- Single systematic greater than 80 percent of total uncertainty: not
  applicable; no systematic budget is evaluated here.
- GoF toy distribution inconsistent with observed chi2: not applicable; no
  GoF toys or observed fit are present.
- Flat-prior gate excluding more than 50 percent of bins: not applicable.
- Tautological comparison presented as independent validation: not present in
  this contract; the artifact requires published/reference inputs to be
  labelled by provenance and not claimed as independent local results.
- Visually identical distributions that should be independent: not applicable;
  no figures are present.
- Result with greater than 30 percent relative deviation from a well-measured
  reference value: not applicable; no numerical result is quoted.
- Binding commitments silently replaced: not found in this contract. The
  contract formally records the revised reference-input path and keeps strict
  independent blockers in their own ledger.
- Fit chi2 identically zero: not applicable; no fit result is quoted.

No regression trigger is raised by this contract artifact.
