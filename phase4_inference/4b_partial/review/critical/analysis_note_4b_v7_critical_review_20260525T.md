# Phase 4b v7 Critical Review

Session: `analysis_note_4b_v7_critical_review_20260525T`

Reviewer role: critical reviewer. Repository instructions require
`model: "opus"` for analysis subagents, but this API does not expose opus; I
record this limitation and do not soften the review standard.

Artifacts reviewed:

- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v7.pdf`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v7.md`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v7.tex`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v7.log`
- `phase4_inference/4b_partial/outputs/INFERENCE_PARTIAL.md`
- `phase4_inference/4b_partial/outputs/REFERENCE_INPUT_HADRONIC_LINESHAPE_4B.md`
- `phase4_inference/4b_partial/outputs/results/reference_input_hadronic_lineshape_fit.json`
- `phase4_inference/src/p4b_reference_input_lineshape.py`
- `phase4_inference/input_recovery/outputs/reference_input_contract_20260525Trefinput.md`

Verdict: **FAIL for Phase 4b v7 as a human-gate package.** This is not because
the strict independent ALEPH reproduction ledger remains blocked; those
blockers are correctly separated. The active reference-input package fails
because the nominal "reference-corrected archived-data" fit is algebraically a
published Table 21/reference cross-section fit, with point-by-point correction
factors derived from the same published values used as the validation target.

## Category A Findings

### A1. The nominal reference-input lineshape validation is tautological

The v7 note states that "local archived data provide selected hadronic yields"
and that published inputs provide missing correction and normalization
information (`ANALYSIS_NOTE_4b_v7.md:95-99`). The implementation does not just
apply independent published correction inputs to the 10 percent local yields.
It sets the nominal fit vector equal to the published reference cross sections:

- `p4b_reference_input_lineshape.py:194-200` builds
  `reference_fit = fit_template(... y=vectors["table21_reference_nb"],
  covariance=reference_cov, ...)`.
- `p4b_reference_input_lineshape.py:202-203` defines the effective correction
  factors as `table21_reference_nb / sigma_nb`, with uncertainties
  `table21_reference_uncertainty_nb / sigma_nb`.
- The resulting JSON confirms that the nominal "candidate_sigma_nb" values are
  exactly the Table 21/reference values: 9.93463916990921, 30.513744671622554,
  and 14.169504290586179 nb
  (`reference_input_hadronic_lineshape_fit.json:122,134,146`).
- The local generated-before candidate before this back-substitution is
  10.237323597550294, 31.807933345729918, and 14.046033820520593 nb
  (`reference_input_hadronic_lineshape_fit.json:65,77,89`), with a failed local
  candidate fit, chi2/ndf = 55.823572854524585/2 and
  p = 7.552055528678908e-13
  (`reference_input_hadronic_lineshape_fit.json:48-62`).
- The correction factors are therefore exactly the ratios needed to force the
  local candidate onto the reference vector: 0.9704332460767857,
  0.9593123935453322, and 1.008790415261937
  (`reference_input_hadronic_lineshape_fit.json:20,29,38`).

This violates the anti-tautology requirement in `methodology/06-review.md:467-474`:
presenting tautological agreement as validation is Category A. It also violates
the extraction convention that calibration independence is mandatory and that
deriving a correction by assuming the primary result equals a reference value is
a diagnostic, not a calibration (`conventions/extraction.md:62-68`). The
commitment tracker is explicit that "Table 21 remains validation-only and
cannot calibrate or tune the local inputs" (`COMMITMENTS.md:104-107`).

Required resolution: either use independent published correction/background/
acceptance inputs that are not the same three published cross sections being
validated, or relabel this product as a published-reference model reproduction
or tautological external-reference overlay. It cannot be the Phase 4b archived
10 percent hadronic validation gate in its current form.

### A2. The anti-tautology guards falsely report that Table 21 was not used for correction

Several machine-readable and prose guards say Table 21 is validation-only:

- `hadronic_phase4b_scope_status.json:48` reports
  `uses_table21_or_archive_fraction_for_correction=false`.
- `hadronic_lineshape_scan_group_inputs.json:5` and repeated row-level fields
  report `table21_used_for_calibration=false`.
- `INFERENCE_PARTIAL.md:262` says Table 21 is "used only as a validation
  overlay".
- `INFERENCE_PARTIAL.md:276` says the published Table 21 cross sections are
  "not used to choose, tune, or calibrate the generated-before efficiency".

Those statements are inconsistent with the active v7 reference-input script:
`p4b_reference_input_lineshape.py:202-203` derives the applied correction
factors directly from the Table 21/reference values, and
`p4b_reference_input_lineshape.py:194-200` fits those values as the nominal data
vector. This is not a strict-local-reproduction blocker; it is a false
provenance/guard statement inside the corrected reference-input path.

Required resolution: update the guards and text to match the actual
algebra, or change the algebra so Table 21/reference cross sections are no
longer used to derive the nominal correction factors or nominal fit vector.

### A3. Uncited numerical constants enter the ISR model

`p4b_reference_input_lineshape.py:32-36` hard-codes
`ALPHA_EM_0 = 1.0 / 137.035999084`,
`ELECTRON_MASS_GEV = 0.00051099895000`,
`S_PRIME_OVER_S_MIN = 0.1`, and `ISR_QUADRATURE_POINTS = 160`. The JSON records
only generic source labels such as "PDG/CODATA constants" and ALEPH equation
labels (`reference_input_hadronic_lineshape_fit.json:169-181`), while
`ANALYSIS_NOTE_4b_v7.md` cites only `ALEPHZedometry1999` for the lineshape
inputs. There is no exact CODATA/PDG citation in `references.bib` for
alpha(0) or the electron mass, and the numerical integration cutoff and
quadrature choice are not justified as either cited physics inputs or numerical
convergence settings.

The repository instructions state that every number entering the analysis must
come from a citable source and that uncited numerical constants are Category A.

Required resolution: cite exact sources for alpha(0), electron mass, and the
ISR integration cutoff if it is physics-motivated; document `160` as a
numerical convergence setting with a convergence check, or cite the numerical
prescription if it is externally specified.

## Category B Findings

### B1. The current package has contradictory human-gate and readiness statuses

The v7 note says it is ready for the Phase 4b reference-input human-gate review
after PDF compilation (`ANALYSIS_NOTE_4b_v7.md:150-154`). In contrast:

- `hadronic_phase4b_scope_status.json:41,122,194,215` reports
  `human_gate_package_ready=false`.
- `partial_commitment_status.json:27,37` reports
  `phase4b_human_gate_status = blocked_by_phase3_d19_downscope`.
- `INFERENCE_PARTIAL.md:222-223` still says the ISR-convolved fit model is
  `contract_recovered_not_implemented` and full fit covariance is `blocked`.
- `INFERENCE_PARTIAL.md:343-349` says D21 is preserved, D8 remains
  readiness-only, and `phase4b_human_gate_status` is blocked by D19.

The corrected contract does allow the strict-local blockers to become
limitations/provenance notes for this path, but the machine-readable handoff
still mixes old blocker-state, D19-thrust state, and v7 reference-input state.

Required resolution: produce a coherent current-scope status JSON and
executor artifact for v7. Strict independent reproduction should remain
blocked; the reference-input human-gate flag should reflect the reviewed
current path after A1/A2 are fixed.

### B2. Mandatory plot lint currently fails

`pixi run lint-plots` fails with two violations:

- `phase4_inference/src/p4b_reference_input_lineshape.py:188` bare underscore
  in label `local_generated_before_candidate_isr_template_fit`.
- `phase4_inference/src/p4b_reference_input_lineshape.py:196` bare underscore
  in label `published_reference_corrected_isr_template_fit`.

These appear to be fit-label strings rather than visible axis labels, so the
physics impact is probably low. Still, the required plot lint is not clean.

Required resolution: rename or escape these labels, or update the lint rule if
it is truly a false positive for non-plot metadata.

### B3. The PDF build log has significant overfull output

The v7 PDF exists (`ANALYSIS_NOTE_4b_v7.pdf`, 104 KiB), and the build log ends
with `Output written on ANALYSIS_NOTE_4b_v7.xdv`
(`ANALYSIS_NOTE_4b_v7.log:885`). However the log reports:

- `Overfull \hbox (24.3043pt too wide)` at table line 374
  (`ANALYSIS_NOTE_4b_v7.log:861`, corresponding to
  `ANALYSIS_NOTE_4b_v7.tex:372-375`).
- `Overfull \vbox (224.44981pt too high)` while output is active
  (`ANALYSIS_NOTE_4b_v7.log:881`).

The environment lacks `pdftotext`, `pdfinfo`, `mutool`, and Python PDF readers,
so I could not extract page text from the compiled PDF here. I did inspect the
generated TeX, build log, and key PNG figures. A typesetter/rendering reviewer
should inspect the actual PDF pages and fix any off-page content before human
gate.

## Category C Findings

### C1. The reference-input figure visually hides the tautology

The `reference_input_hadronic_lineshape_fit.png` figure shows "Published
reference" and "Reference-corrected input" markers exactly overlapping. That is
expected from A1, but the caption in `ANALYSIS_NOTE_4b_v7.md:126-132` reads as
if the blue points are local archived-data cross sections after independent
published corrections. If this product is retained only as an external-reference
overlay, the legend and caption should say that explicitly.

## Checks That Passed

- The strict independent ALEPH reproduction blockers are not used as the review
  failure reason here. The contract correctly separates strict-local
  reproduction from the reference-input path
  (`reference_input_contract_20260525Trefinput.md:13-24`).
- The v6 row-level task remains present as named standalone tasks
  (`pixi.toml:108-109`) but is not in the active `pixi run p4b` chain
  (`pixi.toml:116`). The v7 note says the v6 row-level path is audit-only
  (`ANALYSIS_NOTE_4b_v7.md:60-63`).
- Forbidden local lepton, `R_l`, `Gamma_l`, `N_nu`, and alpha-s claims are
  absent as positive local results. The v7 note keeps them unauthorized
  (`ANALYSIS_NOTE_4b_v7.md:36-37,150-154`), and the reference-input JSON has
  all corresponding authorization booleans false
  (`reference_input_hadronic_lineshape_fit.json:5-13`).
- The headline v7 numerical values are internally consistent with the latest
  JSON: ISR-template amplitude 44.09075782115266 nb, amplitude uncertainty
  0.0316931189818347 nb, chi2/ndf 4.048650452985379/2, and
  p = 0.13208293919277272 in JSON
  (`reference_input_hadronic_lineshape_fit.json:105-119`) match the rounded
  values in `ANALYSIS_NOTE_4b_v7.md:101-109`.
- The 10 percent split numbers in the note match the machine-readable split
  outputs: 3,050,610 scanned entries, 305,413 retained entries,
  partial fraction 0.10011538675871383, selected count 289,131, seed
  2026052304, and digest `835d24b1caca6aa95fc5ad0ad5caa19c`
  (`partial_split_manifest.json:102-114`; `ANALYSIS_NOTE_4b_v7.md:67-70`).
- `pixi run p4b-check` passes, but it does not catch A1/A2.

## Required Before PASS

Resolve A1 and A2 first. The fastest acceptable path is to stop presenting the
current nominal fit as archived-data validation and either:

1. rebuild the three-point fit from local selected yields, published
   luminosities, and independent published correction/background/acceptance
   inputs that are not the same reference cross sections being fitted; or
2. relabel the current product as a tautological published-reference model
   reproduction and produce a separate, non-tautological Phase 4b validation
   artifact for the archived-data path.

Then fix the stale guards/status handoff and rerun the review.
