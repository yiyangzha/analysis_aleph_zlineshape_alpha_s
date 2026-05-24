# Fixer Session: Hadronic Corrections Acceptance Provenance

Date: 2026-05-24
Role: fixer
Scope: targeted Phase 4a hadronic correction-candidate review iteration

## Process Notes

- Governing role definition read: `agents/fixer.md`.
- Model limitation: repository instructions require analysis subagents to run with `model: "opus"`, but this invocation tool exposes no opus override. I proceeded under the inherited model as instructed.
- Tooling limitation: `rg` is not installed and no dedicated Read tool is exposed in this interface, so local shell reads/searches were used as fallback.
- Scope guard: this fixer only addresses the row-level `acceptance` provenance class in the hadronic lineshape input table generator. It does not activate the published ALEPH off-peak evidence as a local correction, change D19 status, change local lepton or `R_l` paths, or quote final hadronic fit results.

## Finding Under Fix

1. Category B: the row-level `acceptance` block in `hadronic_lineshape_input_table.json` cites ALEPH published off-peak evidence while labeling provenance as `measured_from_MC`, contradicting the published-input contract.

## Resolution Log

- B1 RESOLVED IN SOURCE: changed `phase4_inference/src/p4a_hadronic_continuation.py` so the row-level `acceptance` block uses `published_external_input` provenance through `PROVENANCE_PUBLISHED`. The status remains `published_offpeak_evidence_available_not_local_correction`, preserving the blocker that the evidence is not an activated local correction.
- Regenerated the affected outputs with `pixi run p4a-hadronic-continuation` and `pixi run p4a-hadronic-artifact`. The generated input table now has 27 row-level `acceptance` blocks with `published_external_input` provenance. The hadronic continuation markdown artifact had no content diff after regeneration.

## Neighborhood Check

- Checked the adjacent row-level provenance blocks. `mc_efficiency` remains `measured_from_MC`, `background` remains `published_external_input`, and `theory_model` remains `theory_input`.
- Checked the branch status surfaces after regeneration. Final hadronic fit inputs remain `blocked_for_final_fit`; the off-peak evidence remains a non-activated candidate; local lepton and `R_l` paths remain blocked; D19 remains `unsupported_downscope_required`.

## Verification

| Check | Result |
| --- | --- |
| `pixi run p4a-hadronic-continuation` | PASS |
| `pixi run p4a-hadronic-artifact` | PASS |
| structured provenance/status check | PASS: 27 acceptance blocks use `published_external_input`; fit and local-lepton blockers remain in place |
| `pixi run p4a-check` | PASS: Phase 4a forbidden-result consistency check passed |
| `pixi run p4b-check` | PASS: Phase 4b partial artifact checks passed |
| `git diff --check` | PASS |
| `pixi run d19-thrust-downstream-gate` | EXPECTED FAIL: `D19 unsupported_downscope_required: downstream Phase 4 rerun is blocked by the Phase 3 gate` |

## Scope Guard Outcome

- The published ALEPH off-peak evidence is still not activated as a local correction.
- The final hadronic fit remains blocked and no final hadronic fit results were quoted.
- D19 and local lepton/`R_l` blocked statuses were preserved.
