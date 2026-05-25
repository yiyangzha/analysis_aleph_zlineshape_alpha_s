# Phase 4b v7 Physics Review

Verdict: **FAIL for Phase 4b reference-input human-gate approval as written**.

This is not a failure of the corrected reference-input contract. I accept the
two-ledger framing: strict independent ALEPH reproduction remains blocked, and
the three-energy-point reference-input hadronic path is viable in principle.
The problem is narrower and physics-specific: the v7 nominal fit uses the
published reference cross sections as the fitted data vector and derives the
"effective correction" factors from those same reference cross sections. That
makes the reported agreement a published-reference closure, not a validation of
local archived-data hadronic cross sections.

## Process Limitations

- The repository requires reviewer subagents to run with `model: "opus"`, but
  this API does not expose an opus override. I used the available model and did
  not relax the physics standards.
- This API has no dedicated Read tool. I used repository-local full/targeted
  file reads through shell commands.
- `pdfinfo`, `pdftotext`, Ghostscript, and PDF conversion through ImageMagick
  were unavailable or blocked by policy. I verified the compiled PDF exists
  (`ANALYSIS_NOTE_4b_v7.pdf`, 104K), checked the build log (`Output written on
  ANALYSIS_NOTE_4b_v7.xdv`, 5 pages, no LaTeX error/warning hits), reviewed the
  compiled `.tex`, source markdown, JSON artifacts, and inspected every v7
  figure image referenced by the note.

## Findings

| Category | Finding | Evidence | Required action |
|---|---|---|---|
| A | The nominal reference-input fit is tautological if presented as archived-data validation. | In `phase4_inference/src/p4b_reference_input_lineshape.py`, the nominal `published_reference_corrected` fit is called with `y=vectors["table21_reference_nb"]` (lines 194-200), and the effective correction factors are computed as `table21_reference_nb / sigma_nb` (lines 202-203). The resulting JSON has `candidate_sigma_nb` exactly equal to `table21_reference_sigma_nb` for low, peak, and high scan points (`reference_input_hadronic_lineshape_fit.json` lines 122-155). The note then describes these as "fixed-seed archived-data hadronic cross sections after applying explicit published reference correction inputs" (`ANALYSIS_NOTE_4b_v7.md` lines 126-132). | Either reclassify this result everywhere as a published-reference ISR/Breit-Wigner closure or formula-reproduction check, with no Phase 4c/human-gate validation claim, or rebuild the three cross sections from local selected yields plus published luminosity and independently published correction/background/acceptance inputs. Published final Table 21 cross sections may remain an overlay/target, but cannot be the correction target and fitted y-vector for a claimed archived-data validation. |
| B | The covariance statement is misleading for the nominal fit. | `reference_input_hadronic_lineshape_fit.json` marks `full_covariance_used=true` (line 115), but the nominal reference covariance in the script is `np.diag(vectors["table21_reference_uncertainty_nb"] ** 2)` (line 194). The fit p-value `0.132083` is therefore a diagonal-published-uncertainty closure p-value, not a full ALEPH covariance test. | Rename the flag and text to "diagonal published reference uncertainties" or activate a reviewed published/reference covariance. Until then, do not use this p-value as a Phase 4b physics gate. |
| B | Machine-readable guards are internally inconsistent with v7's claimed human-gate readiness and Table 21/reference use. | `hadronic_phase4b_scope_status.json` still says `phase4b_status=requires_reviewed_non_circular_inputs_before_human_gate` (lines 14-20), `human_gate_package_ready=false` (line 41), and `uses_table21_or_archive_fraction_for_correction=false` (line 48). In contrast, `INFERENCE_PARTIAL.md` says the artifact is ready for reference-input human-gate review (line 396), and the nominal fit uses Table 21/reference cross sections as the fitted values. | Regenerate the blocker/guard ledger for the reference-input contract. It should preserve strict-only blockers, but explicitly record whether published final cross sections are being used as external inputs and whether the package is a validation package or a reference closure. |
| C | The lineshape figure hides the tautology visually. | `reference_input_hadronic_lineshape_fit.png` shows the "Published reference" squares and "Reference-corrected input" points on top of each other at all three energies. The caption does not say this equality is by construction. | If kept as a closure figure, state "reference-corrected input equals the published reference by construction" and show the local generated-before candidate as a separate marker or residual panel. |

## Figure Inspection

I inspected the three figures embedded in `ANALYSIS_NOTE_4b_v7.md`.

- `partial_split_fraction_by_file.png`: the file-level 10 percent split
  fractions are visually consistent with the target. No physics issue.
- `partial_hadronic_yields_by_scan_group.png`: the partial selected yields
  agree with the Phase 3 scaled expectation at the level shown in the table.
  This supports split/yield mechanics only, as stated.
- `reference_input_hadronic_lineshape_fit.png`: the fitted curve is plausible
  for a fixed-shape ISR-convolved Breit-Wigner amplitude fit, but the plotted
  reference-corrected points are coincident with the published reference
  points by construction. This is the Category A tautology above.

No v7 PDF figure is a data/MC ratio comparison. The failed thrust/data-MC
material is retained in `INFERENCE_PARTIAL.md` as legacy audit history and is
not used by the v7 note as a Phase 4b gate.

## Physics Checks

The strict-independent blockers are correctly separated from the active
reference-input path. I am not treating missing exact row-level mapping,
off-peak detector MC, local lepton channels, or locally constructed official
covariance as hard blockers for this downscoped path.

The local generated-before failure is handled honestly in one respect:
`ANALYSIS_NOTE_4b_v7.md` reports the local-only candidate fit
`chi2/ndf = 55.8236/2` with `p = 7.55e-13`, and does not promote that local
MC candidate to a final efficiency. However, replacing that failed candidate
with correction factors derived from the final published cross sections
removes the independent content of the nominal validation.

The fit interpretation is otherwise appropriately cautious: fixed published
`M_Z` and `Gamma_Z` avoid a three-point, three-parameter trivial fit, and the
floating normalization is not described as `sigma0_had`. Local `R_l`,
`Gamma_l`, `N_nu`, local alpha-s, lepton channels, Phase 4c, full unblinding,
and final physics results remain unauthorized in the note and JSON.

## Approval Boundary

I approve the **contract direction** and the **10 percent split/yield mechanics
check**. I do **not** approve v7 as a Phase 4b physics validation package for
human-gate passage or Phase 4c preparation until the Category A tautology is
resolved or the result is explicitly downgraded to a published-reference
closure with no validation/gate claim.
