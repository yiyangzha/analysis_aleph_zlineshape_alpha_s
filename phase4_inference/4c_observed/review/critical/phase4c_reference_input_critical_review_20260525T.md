# Phase 4c Reference-Input Critical Review

Session: `20260525T`

Current HEAD reviewed: `8cf95f5`

Scope: corrected reference-input hadronic Phase 4c only. Strict independent
ALEPH reproduction remains blocked, the v6 row-level mapping remains retired,
and this review does not revive D19 thrust, local lepton channels, local
`R_l`, local `N_nu`, local alpha-s, or final ALEPH reproduction claims.

## Verdict

PASS. I find no current Category A or Category B issues for the corrected
reference-input hadronic Phase 4c contract.

The pre-fix plot-validation report is correctly treated as historical input:
it recorded A-level plot issues in the previous figures, but current `HEAD`
contains the committed fixes and the current rendered figures were reviewed
again here. I also read the current plot re-review file present in the
worktree; it independently records PASS for the fixed figures.

## Findings

- Category A: none.
- Category B: none.
- Category C: none.

## Evidence

### Scope and authorization

- The JSON authorization keeps the Phase 4c gate narrow:
  `phase4c_reference_input_execution_authorized=true` at
  `phase4_inference/4c_observed/outputs/results/reference_input_observed_hadronic.json:11`,
  while `final_physics_results_authorized=false` at line 4.
- The JSON scope explicitly sets `d19_thrust_revived=false` at line 957 and
  `independent_aleph_reproduction=false` at line 958.
- The artifact text states that strict independent ALEPH reproduction remains
  blocked and that no final local resonance, lepton, `N_nu`, alpha-s, D19
  thrust, or final physics result is quoted
  (`INFERENCE_OBSERVED.md:12-15`).
- The AN states the same boundary: the result is not an independent
  archived-data cross-section validation or ALEPH official reproduction
  (`ANALYSIS_NOTE_4c_v1.md:24-26`, `142-149`).

### Numerical consistency

- Full selected yields in JSON are low scan 123,613, peak 2,575,629, and high
  scan 190,301 (`reference_input_observed_hadronic.json:179`, `192`, `205`).
  Their sum is 2,889,543, matching the AN abstract at
  `ANALYSIS_NOTE_4c_v1.md:20-22`.
- I recomputed the fixed-split pulls from the JSON selected counts:
  low scan 0.774584, peak 0.164291, high scan 0.121494. These match the AN
  rounded values 0.775, 0.164, and 0.121 at `ANALYSIS_NOTE_4c_v1.md:22-23`
  and the artifact table at `INFERENCE_OBSERVED.md:42-46`.
- The primary published-reference closure has
  `chi2=4.048650452985379` and `p_value=0.13208293919277272` in JSON
  (`reference_input_observed_hadronic.json:214`, `230`). Recomputing
  `chi2.sf(4.048650452985379, 2)` gives 0.13208293919277272, matching the
  JSON, artifact (`INFERENCE_OBSERVED.md:74-82`), and AN
  (`ANALYSIS_NOTE_4c_v1.md:120-129`).
- The fitted ISR-template amplitude in JSON is 44.09075782115266 nb with
  uncertainty 0.0316931189818347 nb (`reference_input_observed_hadronic.json:222-223`),
  matching the AN rounded values 44.0908 and 0.0316931
  (`ANALYSIS_NOTE_4c_v1.md:120-123`).
- The local generated-before candidate cross-check is intentionally failing,
  not promoted: JSON reports `chi2=481.6068734980098` and
  `p_value=2.6326686179302472e-105`
  (`reference_input_observed_hadronic.json:152`, `168`), and the artifact
  labels it as a cross-check only (`INFERENCE_OBSERVED.md:52-64`).

### Plot and rendering checks

- The recorded initial plot-validation report found pre-fix A-level issues:
  `phase4c_reference_input_plot_validation_20260525T.md:24-38`. Current
  `HEAD` fixes the cited code paths: the scaled partial uncertainty now uses
  `sqrt(partial_count) / fraction` at
  `phase4_inference/src/plot_p4c_reference_input_observed.py:84`, the ratio
  plot now computes `ratio_yerr` at lines 117-121, and the full-yield y axis
  absorbs the `10^6` factor into the axis label at line 93.
- `pixi run lint-plots` passes on current `HEAD`: no plotting violations found
  in 57 files.
- The current plot re-review records the initial failed findings as resolved
  and gives a PASS verdict with no remaining Category A or B plot issues in
  `phase4_inference/4c_observed/review/validation/phase4c_reference_input_plot_rereview_20260525T.md`.
- Visual inspection of current PNGs:
  `full_hadronic_yields_by_scan_group.png` has no raw `1e6` offset text and
  shows nonzero scaled-partial errors; `full_vs_partial_hadronic_yield_ratio.png`
  has nonzero ratio uncertainties; `reference_input_hadronic_lineshape_fit_full.png`
  has readable labels, visible uncertainties, no legend-data overlap, and no
  unlabelled official-result implication.
- The compiled PDF exists at
  `phase4_inference/4c_observed/outputs/ANALYSIS_NOTE_4c_v1.pdf` with current
  post-fix modification time. Local PDF text-extraction tools (`pdftotext`,
  `pdfinfo`, `mutool`, `qpdf`, `gs`) were not available, so I inspected the
  current Markdown, generated TeX, PDF file presence, and rendered figure PNGs.

### Review-protocol checks

- Phase 4c GoF criterion is satisfied for the primary configuration:
  `chi2/ndf = 4.04865/2 = 2.0243 < 3` and `p = 0.132083 > 0.01`.
- The fit triviality gate is not triggered: the primary chi2 is nonzero, and
  the artifact explicitly frames the fit as a published-reference closure, not
  a local measurement.
- The >3-sigma local-candidate pulls are not hidden. The peak generated-before
  candidate has a Table-21/reference pull of 35.568 at
  `reference_input_observed_hadronic.json:837`; the AN reports the large pulls
  and states that this candidate cannot be promoted to an independent
  cross-section extraction (`ANALYSIS_NOTE_4c_v1.md:99-108`).
- `pixi run p4c-check` passes on current `HEAD`, including scope guards,
  provenance labels, figure existence, and published-reference framing.

## Residual Risk

The remaining limitations are the intended scope boundaries, not current
Phase 4c blockers: strict independent ALEPH reproduction still needs exact
local denominator mapping, off-peak detector MC or acceptance, local full
covariance, and local lepton channels. Phase 5 must preserve this result as a
reference-input hadronic validation/closure rather than rephrasing it as a
final independent ALEPH measurement.
