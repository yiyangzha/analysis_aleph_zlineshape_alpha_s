# Phase 4b v6 Physics Review

Verdict: **PASS** for the **v6 status/downscope package only**.

This is not a human-gate approval, not an unblinding approval, not a final
measurement approval, and not authorization for Phase 4c. Human gate and
Phase 4c remain blocked.

## Process Limitations

- The repository process asks subagents to run with `model: "opus"`, but this
  interface exposes no opus model override. I used the inherited model.
- This interface has no dedicated Read tool. I used safe full-file alternatives:
  full-file `perl` reads for markdown/templates and `pixi run py` JSON dumps for
  machine-readable artifacts.
- The analysis-local `agents/` directory is empty. I used the source role
  definition at `/sandbox/work/jfc/src/agents/physics_reviewer.md`.
- `rg` was unavailable, so I used `find`/`grep` for inventory and targeted text
  checks.

## Findings

| Category | Finding | Evidence | Required action |
|---|---|---|---|
| A | None for this status/downscope package. | The PDF Abstract and Current Scope state that v6 is status/downscope only and does not authorize human gate, Phase 4c, full unblinding, final results, or final local hadronic/leptonic/alpha-s quantities. `hadronic_lineshape_gate_v6_status.json` has `human_gate_package_ready=false`, `phase4c_authorized=false`, `final_results_authorized=false`, and `downscope_recommendation=formal_review_required`. | None for v6 status PASS. |
| B | None for this status/downscope package. | The row-level candidate inputs, Table 21 comparisons, generated-before audit, candidate covariance, and reduced fit are consistently presented as diagnostic/downscope evidence, not as final measurement inputs. | None for v6 status PASS. |
| C | Minor wording/plot-label risk: the phrases “full covariance used” and the blocker-matrix axis “Passes human gate” could be misread out of context. | PDF Section 5/Table 7 says “full covariance used in reduced fit=true” while the same section says the covariance is `row_level_candidate_covariance_not_final_fit_covariance`. Figure `hadronic_lineshape_v6_blocker_matrix.png` shows one green row under a “Passes human gate” axis, while PDF Figure 6 caption states that the single passing diagnostic row does not authorize Phase 4c. | If a v7 is produced, consider saying “full row-level candidate covariance used” and relabeling the figure axis to “Criterion diagnostic status”. Not blocking. |

## Verification

**No final measurement exists.** The PDF Abstract states this is a
status/downscope update and explicitly says it is not a Phase 4b human-gate
approval package, does not request full unblinding, does not authorize Phase
4c, and does not authorize final results. PDF Section 7 repeats that there is
no final local $M_Z$, $\Gamma_Z$, $\sigma^0_{had}$, local lepton result,
local `R_l`, local `Gamma_l`, local `N_nu`, alpha-s, or D19 thrust result.
The JSON guards agree: `hadronic_phase4b_scope_status.json.global_guards`
sets `final_results_authorized=false`, `full_unblinding_performed=false`,
`human_gate_package_ready=false`, `phase4c_authorized=false`, and all
forbidden-output quote guards to false.

**Table 21 is validation-only, not calibration.** The PDF Abstract says Table
21 is only a validation overlay and is not used for calibration, tuning,
luminosity, corrections, efficiency, or fit choices. PDF Section 3 repeats
that the Table 21 columns are not calibration, luminosity, correction,
efficiency, or fit-target inputs. The machine-readable guard
`hadronic_lineshape_row_inputs_v6.json.anti_tautology_guards.table21_used_for_calibration=false`
confirms this. The same JSON marks every row’s `table21_validation` as
`validation_only_not_correction=true`.

**The row-level diagnostics are physically interpreted as blockers.** The
candidate cross-section and ratio figures show large inconsistencies with the
published validation overlay. In `hadronic_lineshape_row_inputs_v6.json`,
examples include `1995:peak` with candidate/Table 21 ratio `1.7668734608910102`
and validation pull `54.510130067964866`, `1995:peak-pre-scan` with ratio
`0.7224025841974805` and pull `-49.56752736928675`, and
`1994:peak-no-sical` with ratio `1.2746992388232088` and pull
`38.34032212075215`. PDF Figure 3 and Table 5 describe these excursions as
diagnostic blocker evidence, not as corrections or a local lineshape
measurement.

**The reduced fit is correctly treated as non-final.** PDF Section 5/Table 8
reports `fit status=computed_reduced_diagnostic_not_final`, `n points=10`,
`n parameters=1`, `ndf=9`, `chi2=5,327.12`, `p-value=0.0`, and maximum
absolute diagonal residual pull `54.02`. The JSON file
`hadronic_lineshape_reduced_fit_v6.json` gives `chi2=5327.120088477479`,
`p_value=0.0`, `full_covariance_used=true`, and
`final_result_authorization.final_results_authorized=false`. Its model is a
toy Lorentzian with no ISR convolution, no gamma/Z interference, no
electroweak corrections, and no beam-energy spread correction. The note
therefore correctly interprets this as a poor diagnostic fit and not a
ZFITTER/TOPAZ0/MIZA-equivalent final extraction.

**The remaining blockers are substantive physics blockers.** The unblockability
matrix JSON lists six criteria with `needed_before_human_gate=true` and
`passes_human_gate=false`: exact local period and luminosity denominator
mapping, correction/background applicability, full generated-to-selected
efficiency, off-peak acceptance or detector MC, full fit covariance, and
ISR-convoluted fit implementation. PDF Section 6/Table 9 reproduces the same
status and recommends reviewed downscope or recovery of external inputs rather
than Phase 4c authorization.

**The figures are plausible and not misrepresented.** I inspected the rendered
PDF and the referenced figure images:

- `partial_split_fraction_by_file.png`: file-level fractions are visually
  centered near 0.10 with binomial uncertainties; this matches
  `partial_entry_fraction=0.10011538675871383` and
  `max_abs_split_or_yield_pull=1.6828462048822432` in
  `hadronic_phase4b_scope_status.json`.
- `partial_hadronic_yields_by_scan_group.png`: the 10 percent yields agree
  with the Phase 3 scaled expectation at the level shown in PDF Table 4; the
  note correctly limits this to split/yield mechanics.
- `hadronic_lineshape_v6_row_cross_sections.png` and
  `hadronic_lineshape_v6_table21_ratios.png`: the large row-level spread and
  validation ratios are visible by eye and are described as downscope evidence.
- `hadronic_lineshape_v6_covariance_correlation.png`: the correlation matrix is
  mostly diagonal with small off-diagonal candidate correlations; this is
  consistent with `hadronic_lineshape_covariance_v6.json.diagnostics.rank=12`,
  `min_eigenvalue=0.010262436787971018`, and
  `is_psd_with_tolerance=true`, while the note explicitly says it is not the
  final covariance.
- `hadronic_lineshape_v6_reduced_fit_residuals.png`: residuals include very
  large positive peak residuals, consistent with the JSON row residuals
  including `1995:peak` residual `22.444132871772002 nb` and diagonal pull
  `54.01608769228262`.
- `hadronic_lineshape_v6_blocker_matrix.png`: six criteria are blocking and
  only the diagnostic fit-triviality row passes; the caption and Table 9 state
  that this does not authorize Phase 4c.

## Approval Boundary

I approve v6 only as an honest status/downscope package. I do **not** approve
human gate, full unblinding, final local hadronic parameters, local lepton
quantities, alpha-s, D19 thrust revival, or Phase 4c readiness. Human gate and
Phase 4c remain blocked until the six hadronic blockers in
`hadronic_lineshape_unblockability_matrix_v6.json` are resolved or formally
downscoped by the collaboration.
