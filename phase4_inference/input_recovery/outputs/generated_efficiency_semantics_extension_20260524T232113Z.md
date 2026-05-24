# Generated Efficiency Semantics Extension

Date: 2026-05-24 UTC

This is a targeted Phase 4b input-recovery extension for the
`full_generated_to_selected_efficiency` blocker. It audits local MC `t`,
`tgen`, and `tgenBefore` semantics and existing Phase 3/4 artifacts only.
It does not run Phase 4b 10 percent validation, update analysis-note or PDF
files, run local fits, derive cross sections, use Table 21 or selected-count
residuals as an efficiency source, or quote final physics results.

Process limitation: repository instructions require subagents to use
`model: "opus"`, but this API exposes no opus option. This execution cannot
claim opus compliance.

Interface limitation: this session does not expose a Read tool. Required
context was read with Pixi-managed Python full-file reads rather than shell
chunk readers.

## Source Basis

| Source | Use |
| --- | --- |
| `prompt.md` | Corrected hadronic-only scope, exact provenance labels, and no-final-result guards. |
| `AGENTS.md` | Pixi, anti-circularity, review, and Phase 4b process rules. |
| `phase4_inference/CLAUDE.md` | Phase 4 inference gates, MC coverage rule, and human-gate constraints. |
| `COMMITMENTS.md` | Binding D8, D11, D14, D16, D21, and hadronic-lineshape blocker commitments. |
| `phase3_selection/outputs/hadronic_generated_to_selected_efficiency.json` | Existing generated-to-selected blocker ledger and candidate efficiency options. |
| `phase3_selection/outputs/HADRONIC_BLOCKER_HANDOFF_SCOPE_REOPEN_20260524T.md` | Phase 3 non-final handoff status. |
| `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_generated_before_semantics_v6.json` | v6 generated-before denominator audit. |
| `phase4_inference/4b_partial/outputs/HADRONIC_LINESHAPE_GATE_v6.md` | v6 blocker and gate status. |
| `phase4_inference/input_recovery/outputs/run_period_local_metadata.md` | Local period, luminosity, and MC coverage metadata status. |
| `phase4_inference/4a_expected/outputs/HADRONIC_OFFPEAK_ACCEPTANCE.md` | Off-peak detector-MC and acceptance coverage contract. |
| `phase4_inference/4b_partial/outputs/PHASE4B_INPUT_RECOVERY_READINESS_EXTENSION_20260524T221920Z.md` | Current downstream readiness ledger. |
| `/sandbox/work/mc/LEP1MC1994_recons_aftercut-*.root` | Local MC tree-count and branch audit. |

All provenance labels in the machine-readable artifact are restricted to
`measured_from_archived_data`, `measured_from_MC`,
`published_external_input`, and `theory_input`.

## Local MC Semantics Audit

The local MC audit inspected 40 `LEP1MC1994_recons_aftercut-*.root` files
through Pixi-managed Python and `uproot`.

| Quantity | Value | Interpretation |
| --- | ---: | --- |
| MC files | 40 | Local detector-level MC archive. |
| `t` entries | 771597 | Reconstructed aftercut MC entries. |
| `tgen` entries | 771597 | Entry-paired with `t`; not an independent generated-before denominator. |
| `tgenBefore` entries | 973769 | Larger than `t`; supports a generated-before candidate interpretation only. |
| `passesAll` true in `t` | 731006 | Candidate selected numerator inside the local MC archive. |
| `passesAll / t` | 0.9473935228 | Conditional selected-reconstructed retention, not full generated-to-selected efficiency. |
| `passesAll / tgen` | 0.9473935228 | Paired generated/reconstructed retention, not generated-before efficiency. |
| `passesAll / tgenBefore` | 0.7506975474 | Near-peak generated-before candidate only. |
| `t` energy values | 91.199997 GeV only | No scan-wide MC energy coverage. |
| `tgenBefore` energy values | 91.199997 GeV only | No off-peak generated-before coverage. |

The only improved semantics supported by this audit is a stricter wording:
`tgenBefore` may be retained as a local near-peak generated-before candidate
because it is consistently larger than `t` across the 40 MC files, while
`tgen` must be treated as entry-paired to `t`. This does not prove the final
denominator definition for ALEPH cross-section efficiency, does not prove
selection equivalence to the official ALEPH denominator, and does not provide
scan-wide applicability.

## Existing Artifact Consistency

The existing Phase 3 and v6 artifacts already contain the central candidate
counts:

| Candidate | Numerator | Denominator | Value | Status |
| --- | ---: | ---: | ---: | --- |
| Reconstructed aftercut retention | 731006 | 771597 | 0.9473935228 | conditional on reconstructed aftercut archive |
| Paired `tgen` retention | 731006 | 771597 | 0.9473935228 | not generated-before denominator |
| `tgenBefore` generated-before candidate | 731006 | 973769 | 0.7506975474 | near-peak candidate only |

The extension agrees with `hadronic_generated_to_selected_efficiency.json`
and `hadronic_lineshape_generated_before_semantics_v6.json`. It does not add
new evidence that would convert the v6 near-peak candidate into a final
scan-wide generated-to-selected efficiency.

## Missing Proof For Activation

The blocker remains non-passing because all activation requirements are not
met:

| Requirement | Status |
| --- | --- |
| Source-proven generated-before denominator definition | Missing. `tgenBefore > t` supports a candidate interpretation but is not documentation of the official denominator. |
| Scan-wide MC energy coverage or validated energy-dependence model | Missing. Local MC `t` and `tgenBefore` are at 91.199997 GeV only. |
| Off-peak applicability to local compact archive | Missing. Existing off-peak contract keeps detector MC or schema-matched acceptance blocked. |
| Selection-equivalence proof to ALEPH official hadronic efficiency denominator | Missing. Local `passesAll` numerator is not proven equivalent to the published denominator definition. |
| Final uncertainty model | Missing. Candidate binomial statistical uncertainties exist, but not complete systematic uncertainty. |
| Efficiency covariance across scan points | Missing. No final scan-point covariance is source-proven for this efficiency. |
| Review approval for final use | Missing. This is an executor extension, not a review pass. |

Near-peak-only generated-before candidates do not become scan-wide final
efficiency without energy-dependence or coverage evidence, denominator proof,
and uncertainties/covariance.

## Anti-Tautology And Authorization Guards

Table 21 was not used for efficiency, correction, tuning, luminosity,
calibration, or fit choices. Selected-count residuals and candidate
cross-section residuals were not used to infer efficiency.

| Guard | Value |
| --- | --- |
| `table21_used_for_efficiency_or_correction` | `false` |
| `efficiency_inferred_from_selected_counts` | `false` |
| `efficiency_inferred_from_table21_residuals` | `false` |
| `cross_section_back_substitution_used` | `false` |
| `phase4b_execution_authorized` | `false` |
| `phase4b_human_gate_authorized` | `false` |
| `phase4c_authorized` | `false` |
| `full_unblinding_authorized` | `false` |
| `final_results_authorized` | `false` |
| `local_R_l_authorized` | `false` |
| `local_N_nu_authorized` | `false` |
| `alpha_s_authorized` | `false` |

## Blocker Verdict

`full_generated_to_selected_efficiency.current_passes = false`.

Verdict: `still_blocked_near_peak_candidate_only`.

The local files support a better-documented near-peak `tgenBefore` candidate
and a stricter rejection of `tgen` as a generated-before denominator. They do
not support a reviewed scan-wide final generated-to-selected efficiency for a
hadronic lineshape fit.

## Machine-Readable Output

- `phase4_inference/input_recovery/outputs/generated_efficiency_semantics_extension_20260524T232113Z.json`

## Validation

Completed:

- `pixi run py -m json.tool phase4_inference/input_recovery/outputs/generated_efficiency_semantics_extension_20260524T232113Z.json`
- Pixi-managed custom guard check for blocker, anti-tautology,
  authorization, and provenance-label requirements.
- `git diff --check`
