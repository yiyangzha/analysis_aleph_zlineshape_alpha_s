# Phase 4b v3 Physics Review

Role: physics reviewer  
Session: `phase4b_physics_review_v3_20260524T`  
Date: 2026-05-24  
Review target: `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v3.pdf`

## Verdict

**ACCEPT AS AN ACCURATE BLOCKED/DOWNSCOPED STATUS PACKAGE ONLY.**

Do not approve the Phase 4b human gate. Do not approve full-data
unblinding. Do not authorize Phase 4c.

The v3 note honestly presents the current physics scope. It no longer tries
to convert the failed 10 percent thrust validation into an approval package.
It correctly treats the current local D19 thrust path as
`unsupported_downscope_required`, keeps the Phase 4a/4b thrust products as
audit history, and preserves the hadronic selected-yield/readiness and
published-input context without claiming final physics measurements.

## Process Notes

- The analysis process requires subagents to use `model: "opus"`, but this
  tool does not expose a model override. I proceeded under the requested
  physics-reviewer role and record that limitation here.
- The compiled PDF exists and the TeX log records successful output of a
  14-page document. Direct PDF text extraction and page rasterization tools
  were not available in this environment (`pdftotext`, `pdfinfo`, `mutool`,
  `qpdf`, and `gs` were absent; ImageMagick PDF rendering was blocked by
  security policy). I therefore checked the PDF-facing content through the
  markdown source, generated TeX, TeX log, included figure list, and direct
  PNG inspection of every figure included by v3.
- I did not edit analysis artifacts. I created this review, the matching
  session log, and a review support contact sheet for figure inspection.

## Inputs Reviewed

- Role definition: `/sandbox/work/jfc/src/agents/physics_reviewer.md`
- Note target: `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v3.md`
- TeX/PDF build products: `ANALYSIS_NOTE_4b_v3.tex`, `ANALYSIS_NOTE_4b_v3.log`,
  `ANALYSIS_NOTE_4b_v3.pdf`
- Status artifacts: `phase4_inference/4b_partial/outputs/INFERENCE_PARTIAL.md`,
  `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED.md`,
  `phase3_selection/outputs/SELECTION_PHASE3_REGRESSION_FROM_4A.md`
- Key JSONs:
  `phase3_selection/outputs/phase3_regression_d19_status_from_4a.json`,
  `phase4_inference/4b_partial/outputs/results/partial_commitment_status.json`
- Strategy and commitment drift checks: `phase1_strategy/outputs/STRATEGY.md`,
  `COMMITMENTS.md`, `/sandbox/work/jfc/src/conventions/unfolding.md`,
  `/sandbox/work/jfc/src/conventions/extraction.md`
- Direct figure inspection: all 12 figures included by
  `ANALYSIS_NOTE_4b_v3.md`, using the PNG counterparts.

## Physics Checks

### Current scope

Pass. The abstract, status tables, human-gate section, and conclusions all
state that v3 is blocked-status/downscope documentation, not a Phase 4b
approval package. The document explicitly says the local archive supports only
hadronic selected-yield accounting, local scan-group readiness diagnostics,
published-input context, and fixed-seed 10 percent audit records.

### Forbidden or fabricated outputs

Pass. I found no claim of local lepton-channel measurements, local `R_l`, local
`N_nu`, local `R_l`-based `alpha_s`, local D19 thrust `alpha_s`, count-derived
luminosity, full-data observed thrust, final lineshape parameters, or Phase 4c
outputs. The note repeatedly states these are blocked, absent, or not
authorized.

This is consistent with `partial_commitment_status.json`, which records:

- `phase4b_human_gate_status = blocked_by_phase3_d19_downscope`
- `phase4c_status = blocked`
- `downstream_d19_downscope.d19_status = unsupported_downscope_required`
- superseded uses: `thrust_alpha_s`, `observed_thrust_result`,
  `phase4b_human_gate`, and `phase4c`

### D19 downscope

Pass. The D19 downscope is physically justified and is not framed as a
success. The reviewed Phase 3 JSON records:

| Gate | chi2/ndf | p-value | max abs pull | status |
|---|---:|---:|---:|---|
| nominal peak `Thrust` | 23.23012479024515 | 4.1419635703757814e-40 | 8.677930983137099 | `fail_chi2_alarm` |
| `1994_near_peak` `Thrust` | 22.45166577685869 | 1.2225575164546584e-38 | 8.09201014318464 | `fail_chi2_alarm` |

The note rounds these numbers appropriately and preserves the correct status
`unsupported_downscope_required`. It also preserves the no-tuning guard: the
10 percent data are used only to diagnose the failure origin and not to tune
selection, branch choice, binning, correction factors, covariance sizes,
systematic magnitudes, fit ranges, or method choice.

### Treatment of the failed Phase 4b validation

Pass. The earlier fixed-seed 10 percent thrust diagnostic remains visible as
audit history. The v3 note quotes the peak corrected-thrust alarm
chi2/ndf = 35.5490/9 = 3.9499 with p = 4.77e-05 and does not bypass it. The
document correctly states that the reviewed Phase 3 detector-level failure is
the controlling downstream status evidence.

### Convention and commitment drift

Pass for a blocked-status package. Phase 1 originally made thrust-based
`alpha_s` active under D19/D20, but `COMMITMENTS.md` now formally records the
D19 support state as `unsupported_downscope_required` and downscopes the current
local thrust path. v3 follows that formal revision. It does not silently replace
the Phase 1 thrust definition with an alternative branch, charged-only
observable, scan-inclusive nominal result, or data-tuned operating point.

The extraction-side guard is also preserved: no luminosity is back-calculated
from selected counts, and the hadronic lineshape branch remains readiness-only
until independent luminosity/energy mapping, backgrounds, off-peak acceptance,
ISR model, and active covariance are complete.

### Figure inspection

Pass. I inspected every figure included by v3:

- `partial_split_fraction_by_file`
- `partial_hadronic_yields_by_scan_group`
- `partial_lineshape_readiness`
- `phase3_regression_nominal_tau_ratio`
- `phase3_regression_selection_tail_ratios`
- `phase3_regression_branch_tail_ratios`
- `phase3_regression_composition_tail_ratios`
- `phase3_regression_variable_quality`
- `partial_partition_chi2_summary`
- `partial_detector_thrust_data_mc_ratio`
- `partial_corrected_thrust_vs_expected`
- `partial_corrected_thrust_pulls`

The figures support the blocked/downscope narrative. The D19 detector-level
ratio plot visibly shows coherent shape disagreement and quotes chi2/ndf near
23 and 22 for peak and 1994 near-peak. The 10 percent detector and corrected
thrust plots show a coherent tail deficit rather than a gross normalization
failure; the note correctly treats those plots as audit diagnostics, not as
approval evidence. The readiness figure keeps lineshape fitted values blocked.

## Findings

### Category A

None against v3 as a blocked/downscoped status package.

The underlying physics failure remains Category A for any attempted Phase 4b
PASS or Phase 4c authorization, but v3 does not attempt that. It accurately
records the failure as the reason the human gate is blocked.

### Category B

None.

### Category C

None.

## Answers To Review Questions

- **Does v3 honestly and clearly state the current physics scope?** Yes.
- **Does it avoid fabricating local lepton channels, local `R_l`/`N_nu`, local
  `R_l` `alpha_s`, count-derived luminosity, full-data results, or Phase 4c
  outputs?** Yes.
- **Is the D19 thrust downscope physically justified and not framed as a
  success?** Yes.
- **Would I approve this document as an accurate blocked/downscoped status
  package?** Yes, with the explicit restriction that it is not human-gate
  approval and does not authorize full unblinding or Phase 4c.

## Finding Counts

- Category A: 0
- Category B: 0
- Category C: 0

