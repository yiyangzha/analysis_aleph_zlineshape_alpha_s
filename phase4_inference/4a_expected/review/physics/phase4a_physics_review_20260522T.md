# Phase 4a Physics Review

Reviewer: Phase 4a physics reviewer

Artifact under review:
`phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v1.pdf`

## Verdict

PASS.

I find no Category A or Category B physics issues. The Phase 4a note is a
blocked-method note, and that status is physically honest. It does not hide a
feasible measurement of `M_Z`, `Gamma_Z`, `sigma0_had`, `R_l`, `N_nu`, or
`alpha_s(M_Z)` from the current inputs.

## Evidence Reviewed

- Compiled PDF read with Poppler via pixi:
  `pixi exec --spec poppler pdfinfo phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v1.pdf`
  reports 38 pages. `pdftotext` was also run on the compiled PDF.
- Phase 4a guard check:
  `pixi run p4a-check` passed and reported "forbidden-result consistency
  check passed".
- `phase4_inference/4a_expected/outputs/expected_diagnostics.json` has
  `can_quote.M_Z_Gamma_Z_sigma0_had = false`,
  `can_quote.R_l_N_nu_alpha_s = false`, and all six physics result fields
  set to `null`.
- `phase3_selection/outputs/strategy_blockers.json` records the full
  measurement status as `blocked` and lists the missing inputs for both the
  lineshape and ratio/width/QCD parts.
- `phase4_inference/4a_expected/outputs/blocker_matrix.json`,
  `commitment_status.json`, `INFERENCE_EXPECTED.md`, and prior artifacts
  `STRATEGY.md`, `EXPLORATION.md`, and `SELECTION.md` were reviewed for
  consistency.
- All 20 figure paths referenced in
  `ANALYSIS_NOTE_4a_v1.md` were inspected using their PNG counterparts.

## Physics Assessment

The blocked status is justified. The requested `R_l`, `N_nu`, and
`alpha_s(M_Z)` extraction requires hadronic, e+e-, mu+mu-, and tau+tau-
channel inputs or citable per-channel counts. The note's PDF Section 3 and
Table 3 report zero strict two-charged data seeds, zero electron PID seeds,
zero muon PID seeds, only 15 low-multiplicity data seeds, and no validated
channel labels. That blocks the counting-ratio measurement; treating the
hadronic sample as the full four-channel measurement would be wrong.

The absolute lineshape observables are also blocked for real physics reasons.
PDF Section 2 and Table 1 mark the integrated luminosity as missing for every
data period and explicitly do not derive it from event counts. The Phase 3
recovery JSON reports zero local luminosity/beam-energy auxiliary candidates.
Without independent luminosity and beam-energy inputs, an event-count versus
energy curve would mix Z-line shape, delivered luminosity, and archive
preselection, so it cannot produce an honest `M_Z`, `Gamma_Z`, or
`sigma0_had` measurement.

The off-peak correction blocker is also real. `expected_diagnostics.json`
records data spanning 89.37799835205078 to 93.04399871826172 GeV with 301
unique reconstructed-energy values, while local detector-level MC is at
91.19999694824219 GeV with one unique reconstructed-energy value. A
scan-dependent detector correction from that MC alone would be an assumption,
not a validated correction.

The note is not too conservative. A hadronic-only diagnostic study is feasible
and is presented, but the note correctly refuses to turn it into the requested
Z-lineshape, invisible-width, or `R_l`-based `alpha_s(M_Z)` measurement. The
PDF abstract, Introduction, Results, Conclusions, and Known Limitations all
state this consistently.

## Figure Inspection

The figures support the blocked-method story rather than contradicting it.
The data/MC diagnostic figures are mostly unit-area shape comparisons, not
rate validation:

- Energy coverage shows off-peak data points but only near-peak MC. This is
  correctly treated as a missing off-peak-MC/acceptance blocker.
- Phase 2 charged and particle multiplicity have visibly non-flat ratio
  behavior, with `chi2/ndf = 36.09` and `90.99`, respectively. The note labels
  these as diagnostic warnings and does not use them as calibrated inputs.
- Phase 2 and Phase 3 visible-momentum plots show broad data/MC disagreement:
  the selected visible-momentum diagnostic has `chi2/ndf = 78.81`.
  PDF Section 3 and Table 6 reject it as a precision input.
- Missing momentum and missing transverse momentum have better visual
  agreement in some regions, but the note still does not use them as a
  tau-pair or invisible-width measurement because labels and sideband closure
  are absent.
- The selected thrust, sphericity, aplanarity, charged-multiplicity, and
  visible-momentum figures show tail or shape disagreements. The note treats
  these as poor or marginal diagnostic modelling, not validation.

I do not see a data/MC plot being used to claim a working model despite a
visible disagreement. The poor modelling is carried into the blocker and
limitations discussion rather than covered by ad hoc systematics.

## Statistical and Systematic Checks

No result-level statistical model exists in Phase 4a, and that is appropriate.
There is no covariance matrix, no result chi2, no p-value, no closure pull, no
toy goodness-of-fit, and no systematic impact table because there is no active
measurement model. This is not suspiciously good agreement; it is an explicit
absence of a constructible model.

The diagnostic `chi2/ndf` values are normalized-shape diagnostics, not
goodness-of-fit tests for a physics extraction. The note says this in PDF
Section 3 and does not promote those numbers to validation.

No arbitrary systematic variation is introduced. The systematic completeness
section marks the required sources as blocked rather than assigning placeholder
uncertainties. That is the correct physics choice at this stage.

## Strategy and Convention Drift Check

I checked the Phase 1 decisions D1-D15 against the Phase 4a commitment table.
The executor has not silently replaced the strategy with a textbook default:

- D1 and D14 are enforced by not deriving luminosity and not quoting absolute
  lineshape outputs.
- D5, D6, and D7 are enforced by not pretending that four channels can be
  selected from the local `aftercut` files.
- D9 and D10 are enforced by not replacing the invisible-width method or
  `R_l`-based `alpha_s(M_Z)` with missing-energy or event-shape substitutes.
- D11 is enforced by not inventing systematic variations while the inputs are
  absent.
- D15 is enforced because the note preserves the original goal and labels the
  hadronic work as diagnostic only.

The extraction convention requires MC pseudo-data, independent closure,
efficiency/background modelling, per-subperiod checks, and uncertainty
propagation once an extraction exists. `commitment_status.json` correctly
marks these as blocked or not applicable because the extraction cannot be
constructed.

## Findings

No Category A findings.

No Category B findings.

No Category C findings requiring action before PASS.

## Publication Approval Judgment

I would not approve this as a physics result, but that is not what the note
claims to be. I would approve this Phase 4a artifact as an honest blocked-method
record. The scientifically correct next step is input recovery and strategy
revision, not 10% unblinding.
