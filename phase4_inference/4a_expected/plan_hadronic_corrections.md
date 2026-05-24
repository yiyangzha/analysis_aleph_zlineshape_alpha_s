# Plan: Hadronic Correction Applicability Contract

Timestamp: 2026-05-24T12:13:46Z

## Process Limitation

Repository instructions request executor subagents with `model: "opus"`, but
this spawn interface exposes no model override. This pass proceeds under the
available interface and records the limitation in this plan, the session log,
`experiment_log.md`, and the final response.

## Scope

Produce a non-final, source-traced contract for hadronic correction and
background applicability in the ALEPH Z-lineshape preparation branch. The
contract will reduce the current blocker as far as the existing sources allow,
but it will not activate final corrected cross sections or final lineshape
parameters unless a source proves local denominator equivalence.

## Source Inventory

I will inventory these official ALEPH correction/background candidates:

- Hadronic trigger efficiency and uncertainty from EP-99-104 trigger text.
- Charged-track hadronic selection efficiency, tau background, two-photon
  background, negligible Bhabha/muon status, and systematic uncertainties from
  EP-99-104 Sections 8.1 and Table 9.
- Calorimeter hadronic selection efficiency, tau/two-photon/Bhabha
  backgrounds, negligible muon status, and systematic uncertainties from
  EP-99-104 Section 8.2 and Table 9.
- Combined hadronic selection overlap, combined systematic uncertainty, and
  correlation candidates from EP-99-104 Section 8.3 and Table 9.
- Off-peak acceptance and detector-MC evidence from EP-99-104 Sections 6.2
  and 8.1.
- Correction/covariance fit-input requirements from the existing covariance
  contract and Section 13 fit contract where they constrain applicability.

I will keep these candidates separate from local compact archive
applicability. Published candidates will remain `published_candidate_only`
unless the current sources prove the local compact archive denominator matches
the official generated-to-selected denominator used by ALEPH.

## Local-Denominator Equivalence Checks

Checks that can be performed from current artifacts:

- Inventory local event fields that could bear on selection equivalence:
  `RunNo`, `EventNo`, `year`, `Energy`, `particleWeight`, `passesAll`,
  `passesNTupleAfterCut`, `passesTotalChgEnergyMin`, `passesNTrkMin`,
  `passesSTheta`, `passesMissP`, `passesISR`, `passesWW`, `passesNeuNch`,
  `passesLEP1TwoPC`, `process`, `isMC`, and `subDir`.
- Compare those fields against the published charged-track and calorimeter
  selection concepts only as semantic evidence, not as a closure proof.
- Reuse the existing local metadata and period-mapping diagnostics to state
  whether the archive contains period labels, luminosity denominators,
  prescale/archive-fraction fields, background channel labels, or a full
  generated event denominator.
- Check current input recovery products for any source that explicitly maps
  local `recons_aftercut` files to EP-99-104 Table 9 corrections.

Checks that cannot be completed from current sources:

- Prove that `passesAll` or the local aftercut archive is identical to the
  official ALEPH charged-track or calorimeter hadronic selections.
- Prove that local selected counts are complete selected samples rather than a
  documented skim, subsample, or preselected archive.
- Derive source-specific tau, two-photon, Bhabha, muon, beam-gas, or cosmic
  background yields for the local denominator.
- Validate local off-peak efficiency or acceptance using matched off-peak
  detector-level MC.
- Convert Table 21 agreement or implied archive fractions into correction
  factors. This is forbidden by the anti-circularity guard.

## Outputs

I will write:

- `phase4_inference/4a_expected/outputs/HADRONIC_CORRECTION_CONTRACT.md`
- `phase4_inference/4a_expected/outputs/hadronic_correction_contract.json`
- `phase4_inference/src/p4a_hadronic_correction_contract.py` if useful for
  reproducible JSON/markdown generation
- `phase4_inference/logs/executor_hadronic_corrections_20260524T.md`

The JSON will include:

- `executive_status`
- `process_limitations`
- `source_basis`
- `published_correction_candidates`
- `local_field_inventory_for_equivalence`
- `denominator_equivalence_checks`
- `background_applicability_components`
- `correction_activation_matrix`
- `blocked_statuses`
- `anti_circularity_guards`
- `external_source_request`
- `final_result_guard`

Required statuses will be used explicitly where applicable:

- `published_candidate_only`
- `local_denominator_not_proven`
- `missing_background_channel_labels`
- `missing_selection_equivalence_source`
- `blocked_for_final_cross_sections`

## Anti-Circularity Guard

No correction factor, efficiency, background, archive fraction, luminosity, or
acceptance factor will be derived from Table 21 agreement or from local
archive fractions. Table 21 and local diagnostic fractions may be cited only
as external consistency diagnostics already known to be non-final. The
contract will not quote final corrected cross sections or fit `M_Z`,
`Gamma_Z`, or `sigma0_had`.

## Verification Plan

- Validate JSON with `pixi run py -m json.tool
  phase4_inference/4a_expected/outputs/hadronic_correction_contract.json`.
- If a script is added, run `pixi run py -m py_compile
  phase4_inference/src/p4a_hadronic_correction_contract.py` and `pixi run py
  phase4_inference/src/p4a_hadronic_correction_contract.py`.
- Run `pixi run p4a-check`, `pixi run p4b-check`, and `git diff --check`.

## Expected Outcome

The expected outcome is a clearer contract, not an unblock. With current
sources, all official ALEPH hadronic correction/background components are
expected to remain candidate-only for the local compact aftercut archive until
selection equivalence, denominator completeness, background channel
applicability, and covariance treatment are documented by an external source or
validated closure package.
