# Fixer Session: Hadronic Continuation Plot Layouts

Date: 2026-05-24
Role: fixer
Scope: corrected-scope Phase 4 hadronic continuation review iteration

## Process Notes

- Governing role definition read: `/sandbox/work/jfc/src/agents/fixer.md`.
- Model limitation: repository instructions require analysis subagents to run with `model: "opus"`, but this invocation tool exposes no opus override. I proceeded under the inherited model as instructed.
- Read-tool limitation: no dedicated Read tool is exposed in this interface. I used complete-file local reads as the fallback. One discovery command used `head` while locating `theory_input` occurrences; no analysis content was edited from that truncated output.
- Scope guard: no physics methods, event counts, branch status logic, D19 status, full-data status, or unblinding status will be changed.

## Findings Under Fix

1. Category A: Phase 4b whitened-residual legends collide with ALEPH/energy labels.
2. Category A: Phase 4a hadronic readiness label overlaps upper-left readiness markers.
3. Category C: prose provenance table should mirror the `theory_input` provenance class.

## Resolution Log

- A1 RESOLVED: removed the redundant legend from
  `plot_whitened_residuals` in `phase4_inference/src/plot_p4b_partial.py`.
  The threshold lines remain visible and are described by the existing figure
  captions. Regenerated both `partial_whitened_residuals_peak` and
  `partial_whitened_residuals_all_scan` PNG/PDF pairs with `pixi run
  p4b-plots`; visual inspection confirms the ALEPH/energy label band is clear.
- A2 RESOLVED: changed `plot_lineshape_readiness` in
  `phase4_inference/src/plot_p4a_expected.py` to use the above-axes mplhep
  label placement (`loc=0`). Regenerated `hadronic_lineshape_readiness` with
  `pixi run p4a-plots`; visual inspection confirms the label no longer
  overlaps readiness markers.
- C1 RESOLVED: changed `phase4_inference/src/write_hadronic_continuation.py`
  so the generated prose provenance table includes
  `ISR-convoluted Breit-Wigner model requirement | theory_input` whenever the
  machine-readable input table declares the `theory_input` provenance class.
  Regenerated `HADRONIC_CONTINUATION.md` with `pixi run
  p4a-hadronic-artifact`.

## Neighborhood Check

- Checked the related Phase 4b whitened-residual plot pair together because
  both shared the same legend placement. The redundant legend is removed for
  both partitions.
- Checked the neighboring Phase 4a and Phase 4b plot tasks with
  `pixi run lint-plots`; no plot-lint violations remain in 29 files.
- Checked the hadronic continuation source/output pair after regeneration;
  only the requested `theory_input` prose row was added to the addendum.

## Verification

| Check | Result |
| --- | --- |
| `pixi run p4a-plots` | PASS |
| `pixi run p4b-plots` | PASS |
| `pixi run p4a-hadronic-artifact` | PASS |
| `pixi run p4a-check` | PASS: Phase 4a forbidden-result consistency check passed |
| `pixi run p4b-check` | PASS: Phase 4b partial artifact checks passed |
| `pixi run lint-plots` | PASS: no plotting violations found in 29 files |
| `git diff --check` | PASS |
| `pixi run d19-thrust-downstream-gate` | EXPECTED FAIL: `D19 unsupported_downscope_required: downstream Phase 4 rerun is blocked by the Phase 3 gate` |

## Scope Guard Outcome

- D19 remains `unsupported_downscope_required`.
- The D19 downstream gate still intentionally fails.
- No physics methods, event counts, branch status logic, full-data status,
  unblinding status, local lepton quantities, count-derived luminosities, or
  final hadronic `M_Z`/`Gamma_Z`/`sigma0_had` values were changed or quoted.
