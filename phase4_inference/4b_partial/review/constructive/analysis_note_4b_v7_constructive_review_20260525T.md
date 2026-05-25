# Phase 4b v7 Constructive Review

Reviewer: constructive  
Date: 2026-05-25 UTC  
Role definition: `/sandbox/work/jfc/src/agents/constructive_reviewer.md`  
Package:
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v7.pdf`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v7.md`
- `phase4_inference/4b_partial/outputs/INFERENCE_PARTIAL.md`
- `phase4_inference/4b_partial/outputs/REFERENCE_INPUT_HADRONIC_LINESHAPE_4B.md`
- `phase4_inference/4b_partial/outputs/results/reference_input_hadronic_lineshape_fit.json`

## Verdict

**NEEDS ITERATION before constructive PASS.**

The corrected reference-input hadronic path is viable and should not be blocked
by the strict independent ALEPH reproduction ledger. The package is also
substantially more honest than v6: it retires the row-level v6 fit, forbids
local lepton and alpha-s claims, and quantifies the local generated-before
candidate failure.

However, the v7 package is not yet internally consistent enough for a Phase 4b
human-gate handoff. The remaining issues are not the old strict-reproduction
blockers. They are current-package problems: the machine-readable blocker
ledger still encodes the old human-gate block, the plot lint task fails, the
nominal reference-input fit has little independent resolving power because it
fits published Table 21 values exactly, and two theory constants lack specific
citable provenance.

## Process Limitations

- The repository requires review subagents to use `model: "opus"`, but this API
  does not expose opus/model selection. I used the available model and did not
  soften standards.
- This interface does not expose the dedicated Read tool. I used non-mutating
  shell reads and pixi-managed checks.
- `pdftotext`, `pdfinfo`, `mutool`, `qpdf`, and Ghostscript were not available
  in the base shell, so PDF inspection was limited to the compiled TeX/log and
  artifact inventory. The PDF exists and the LaTeX log reports a 5-page output.

## Evidence Checked

- `pixi run p4b-check` passed: `Phase 4b partial artifact checks passed`.
- `pixi run lint-plots` failed with two violations in
  `phase4_inference/src/p4b_reference_input_lineshape.py:188` and `:196`.
- The nominal fit numbers in the AN match the JSON: chi2/ndf = `4.04865/2`,
  p-value = `0.132083`, ISR-template amplitude = `44.0908 nb`
  (`ANALYSIS_NOTE_4b_v7.md:103-110`,
  `reference_input_hadronic_lineshape_fit.json:104-119`).
- The local generated-before candidate failure is clearly quantified:
  chi2/ndf = `55.8236/2`, p-value = `7.55206e-13`, and the peak
  local-reference pull is `19.801`
  (`ANALYSIS_NOTE_4b_v7.md:115-136`,
  `reference_input_hadronic_lineshape_fit.json:18-46`, `:47-63`).
- The v7 note correctly states that local lepton channels, local `R_l`, local
  `Gamma_l`, local `N_nu`, local alpha-s, Phase 4c, full unblinding, and final
  results remain unauthorized (`ANALYSIS_NOTE_4b_v7.md:31-37`, `:148-160`).

## Findings

| ID | Category | Finding | Evidence | Required or suggested fix |
|---|---|---|---|---|
| A1 | A | Plot lint fails, which is auto-blocking under the plotting/review protocol. | `pixi run lint-plots` reports bare underscores in labels at `phase4_inference/src/p4b_reference_input_lineshape.py:188` and `:196`. | Escape or rename those labels, or make the linter ignore non-rendered internal identifiers with a documented rule. Re-run `pixi run lint-plots`. |
| A2 | A | The blocker ledger is not fully updated for the corrected reference-input contract. The note says the reference-input package is human-gate ready after review, but the machine-readable status still says the package is not human-gate ready and remains blocked by old D19/strict-gate wording. | `ANALYSIS_NOTE_4b_v7.md:148-160` frames a narrow reference-input human gate. In contrast, `INFERENCE_PARTIAL.md:23` has `human_gate_package_ready = 0`, `INFERENCE_PARTIAL.md:347-350` still says `phase4b_human_gate_status = blocked_by_phase3_d19_downscope`, and `hadronic_phase4b_scope_status.json:36-49`, `:201-220`, `:226-257` still mark strict blockers as needed before human gate. | Split all machine-readable gate status into two ledgers: `strict_independent_reproduction` remains blocked, while `reference_input_hadronic_validation` is review-ready or human-gate-ready after panel PASS. Strict blockers should be limitations/provenance notes in the reference-input ledger, not `needed_before_human_gate=true`. |
| A3 | A | Two numeric constants entering the ISR radiator lack specific citable provenance. | The code hard-codes `ALPHA_EM_0 = 1.0 / 137.035999084` and `ELECTRON_MASS_GEV = 0.00051099895000` (`phase4_inference/src/p4b_reference_input_lineshape.py:32-35`). The JSON lists only `"PDG/CODATA constants for alpha(0) and electron mass"` (`reference_input_hadronic_lineshape_fit.json:169-187`), and `references.bib` has no CODATA/PDG constants citation for these values. | Add explicit citation keys and source fields for both constants, cite them in the artifact/AN, or replace them with values already sourced in a cited reference. |
| B1 | B | The nominal reference-input fit has almost no independent local resolving power, and the current prose/legend can still be read as fitting local archived-data cross sections. The nominal points are exactly the published Table 21 reference cross sections after applying factors computed as `Table21/local_candidate`. This is acceptable only as a published-reference overlay/model-plumbing validation, not as an independent local cross-section validation. | The implementation fits `y=vectors["table21_reference_nb"]` and computes `correction_factors = vectors["table21_reference_nb"] / vectors["sigma_nb"]` (`phase4_inference/src/p4b_reference_input_lineshape.py:194-203`). In the JSON, `candidate_sigma_nb` equals `table21_reference_sigma_nb` exactly for low, peak, and high scan points (`reference_input_hadronic_lineshape_fit.json:120-155`). The figure caption calls them "fixed-seed archived-data hadronic cross sections" (`ANALYSIS_NOTE_4b_v7.md:126-133`). | Rename the nominal series to something like `published_reference_cross_sections_for_local_rows`, state that the fit p-value tests the leading-log ISR template against published ALEPH cross sections, and state that the local data contribution is limited to selected-yield accounting plus the failed local-candidate cross-check. Add a one-sentence resolving-power statement: the current reference-input fit cannot distinguish a local normalization bias absorbed into the published effective correction factors. |
| B2 | B | The published effective correction factors need a sharper definition and uncertainty warning. The table calls them "Published correction factor" with "Reference uncertainty", but the factors are effective ratios to Table 21, not independently published acceptance/background corrections with a full covariance. | Factor values are serialized as `factor_applied_to_local_generated_before_candidate` and uncertainties as `uncertainty_from_published_reference_only` (`reference_input_hadronic_lineshape_fit.json:18-46`). The AN table does not state that the uncertainty omits local-candidate/covariance terms (`ANALYSIS_NOTE_4b_v7.md:115-123`). | Change table labels to "effective Table-21/reference scale factor" and "published-reference-only uncertainty"; state explicitly that these factors are not reusable detector corrections and do not validate the local generated-before efficiency. |
| C1 | C | The three-point aggregation should explain where `near_peak_side` goes. The split table has `peak = 244,682` and `near_peak_side = 12,960`, while the reference-input fit table uses `peak = 257,642`. | Split table: `ANALYSIS_NOTE_4b_v7.md:71-79`; reference-input fit rows: `REFERENCE_INPUT_HADRONIC_LINESHAPE_4B.md:40-44` and JSON `reference_input_hadronic_lineshape_fit.json:134-143`. | Add a sentence that the three-point path folds `near_peak_side` into the luminosity-weighted peak scan aggregate, giving `244,682 + 12,960 = 257,642`. |
| C2 | C | The compiled log shows rendering stress that should be handed to the rendering/typesetting reviewer. | `ANALYSIS_NOTE_4b_v7.log:861` reports an overfull hbox from `near_peak_side`, and `:881` reports an overfull vbox of `224.44981 pt`; the PDF output is 5 pages (`:885`). | Shorten table labels or adjust table/figure placement, then recompile. This is not a physics blocker by itself, but the human-gate PDF should not have content overflow. |

## Constructive Guidance

The fastest path to a strong v8 is not more recovery. Keep the reference-input
contract and make the distinction impossible to misread:

1. Make the machine-readable ledger dual-track: strict independent
   reproduction blocked; reference-input hadronic validation review-ready after
   panel PASS.
2. Rename the nominal fit output so it cannot be mistaken for a local corrected
   cross-section measurement. The current p-value is useful as an ISR-template
   sanity check on published ALEPH cross sections, not as a validation of local
   detector corrections.
3. Keep the failed local generated-before candidate as the central local-data
   diagnostic. It is the most informative non-tautological result in this
   package: the local candidate gives p = `7.55e-13` and a peak pull of
   `19.8`, so published effective inputs are required.
4. After the fixes, re-run `pixi run p4b-check` and `pixi run lint-plots`.

This review does not revive strict independent reproduction blockers for the
reference-input path. It also does not authorize Phase 4c, full unblinding,
local lepton results, local `R_l`, local `Gamma_l`, local `N_nu`, local
alpha-s, or final physics results.
