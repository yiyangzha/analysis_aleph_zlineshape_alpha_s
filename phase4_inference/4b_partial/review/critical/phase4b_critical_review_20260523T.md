# Phase 4b Critical Review

Role: critical reviewer  
Phase: 4b 10 percent data validation  
Date: 2026-05-23  
Primary PDF: `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v1.pdf`  
Primary artifact: `phase4_inference/4b_partial/outputs/INFERENCE_PARTIAL.md`

## Compatibility Limitation

The analysis instructions require subagents to use `model: "opus"`, but this
tool environment exposes no `opus` model option. I proceeded with the available
inherited model as requested and recorded this limitation in the session log.

## Verdict

**REGRESS recommendation.**

Phase 4b does not pass. The corrected 10 percent thrust validation fails the
full-covariance comparison with the frozen Phase 4a expected truth reference:
`partial_validation_comparisons.json` records chi2 = 34.80062217311449 for 9
dof, chi2/ndf = 3.866735797012721, p = 6.460567728202473e-05, max pull =
2.9596185730944256, and status `review_required_chi2_alarm`. The AN quotes the
same values at lines 13, 452, 458, 641, and 692.

This is Category A and triggers the Phase Regression protocol. Methodology
§6.7 explicitly lists data/MC disagreement on observable inputs and closure or
validation failures with p < 0.05 as regression triggers. This comparison is
the Phase 4b data-readiness validation of the active thrust observable, and its
p-value is far below 0.05. Full-data Phase 4c unblinding must not proceed until
an investigator traces whether the origin is Phase 3 input modelling, Phase 4a
response/correction/covariance construction, the single-energy MC model, the
10 percent data composition, or another upstream component.

Final finding counts:

| Category | Count |
|---|---:|
| A | 2 |
| B | 0 |
| C | 0 |

## Category A Findings

### A1. The Phase 4b corrected-thrust validation fails and triggers regression

Evidence:

- `phase4_inference/4b_partial/outputs/results/partial_validation_comparisons.json`:
  full-covariance chi2 vs Phase 4a truth is 34.80062217311449 for 9 dof, p =
  6.460567728202473e-05, status `computed`; global Phase 4b status is
  `review_required_chi2_alarm`.
- The same JSON records the predeclared `chi2_ndf_high_alarm` threshold as 3.0;
  the observed chi2/ndf is 3.866735797012721.
- `ANALYSIS_NOTE_4b_v1.md` line 13 states "The Phase 4b validation finding is
  not a pass"; line 452 states "This is not a passed validation"; line 692 says
  Phase 4c is blocked unless the panel and human gate clear, resolve, or
  regress the finding.
- The maximum absolute pull is 2.9596185730944256, so this is not a one-bin
  >5 sigma pathology. It is a correlated/global shape disagreement.

Why this blocks:

The active Phase 4b validation test has p = 6.46e-05. Under §6.7, p < 0.05
validation failures and observable data/MC disagreements are regression
triggers. The note correctly refuses to tune the correction or covariance after
seeing the 10 percent data, but review cannot convert the alarm into a PASS
without a formal regression investigation and remediation trail.

Required action:

Open a regression ticket and investigate the upstream origin. At minimum, the
investigator should test the frozen Phase 4a response on data/MC subsamples by
year/scan group, check whether the single near-peak MC response is being applied
to off-peak partial data in a way that drives the tail pulls, examine whether
the Phase 4a covariance undercovers data/MC model differences, and verify the
truth/reco thrust semantics and normalization constraint handling. Re-run the
affected downstream artifacts non-destructively.

### A2. `partial_corrected_thrust_pulls.png` has a rendered legend collision

Evidence:

- Visual inspection of
  `phase4_inference/4b_partial/outputs/figures/partial_corrected_thrust_pulls.png`
  shows the legend entry `10 percent data pulls` drawn over the red +3
  threshold line. The threshold line is part of the physics content because it
  marks the predeclared warning level.
- The plotting source draws the data and threshold lines at
  `phase4_inference/src/plot_p4b_partial.py` lines 174-177 and then places the
  legend with the default location at line 180. No `mh.mpl_magic(ax)` or manual
  legend placement prevents the collision.
- `pixi run lint-plots` passes, so this is a rendered-figure failure rather
  than a code-grep failure.

Why this blocks:

The plotting appendix and critical-review template classify legend overlap with
plotted content as Category A. This figure is central to the validation alarm,
so the threshold marker must be unobscured in the reviewed PDF.

Required action:

Regenerate the pull figure with the legend moved away from the threshold lines
or with the threshold labels represented in a non-overlapping way, then rebuild
the PDF and re-review the figure.

## Mandatory Checks

### Number Consistency

The required Phase 4b spot checks are internally consistent between JSON,
artifact, and AN:

| Quantity | JSON evidence | AN/artifact evidence | Status |
|---|---:|---|---|
| split seed | `partial_split_manifest.json`: 2026052304 | AN lines 91 and 95; artifact line 5 | consistent |
| selected-key digest | `partial_split_manifest.json`: `835d24b1caca6aa95fc5ad0ad5caa19c` | AN lines 91 and 104; artifact line 7 | consistent |
| entries scanned | `partial_split_manifest.json.totals`: 3050610 | AN line 97; artifact line 7 | consistent |
| retained entries | `partial_split_manifest.json.totals`: 305413 | AN line 98; artifact line 7 | consistent |
| selected hadronic count | `partial_hadronic_yields.json.totals`: 289131 | AN line 100; artifact line 7 | consistent |
| blinding flags | `blinding_guard.json`: `fixed_seed_10_percent_only=true`, `full_unblinding_performed=false`, `phase4c_approval_required=true` | AN lines 135 and 142-144 | consistent |
| chi2/ndf | `partial_validation_comparisons.json`: 34.800622/9 = 3.866736 | AN lines 13, 452, 458, 692 | consistent |
| p-value | `partial_validation_comparisons.json`: 6.4605677e-05 | AN lines 13, 452, 458, 692 | consistent |
| max pull | `partial_validation_comparisons.json`: 2.9596186 | AN lines 13, 452, 692 | consistent |
| status | `partial_validation_comparisons.json`: `review_required_chi2_alarm` | AN lines 13, 452, 521, 778 | consistent |

No stale-number discrepancy above the 1 percent Phase 4b threshold was found in
these required spot checks.

### Corrected Scope And Forbidden Outputs

The corrected scope is respected. `blinding_guard.json` lists the forbidden
outputs as absent, `partial_thrust_data_result.json` records
`full_data_result_status.quoted = false` and `alpha_s_status.quoted = false`,
and the output result directory contains only:

- `blinding_guard.json`
- `partial_commitment_status.json`
- `partial_covariance_diagnostics.json`
- `partial_hadronic_yields.json`
- `partial_input_provenance.json`
- `partial_split_manifest.json`
- `partial_thrust_data_result.json`
- `partial_validation_comparisons.json`

A filename scan under `phase4_inference/4b_partial/outputs/results/` found no
local lepton-channel, local `R_l`, local `N_nu`, local `R_l` alpha-s,
count-derived luminosity, or full-data observed result JSON.

### PDF And Log Health

`ANALYSIS_NOTE_4b_v1.log` records:

`Output written on ANALYSIS_NOTE_4b_v1.xdv (44 pages, 868820 bytes).`

The compiled PDF exists and is 782K. A grep for undefined citations,
undefined references, LaTeX errors, warnings, and overfull/underfull boxes in
the Phase 4b log returned only the successful output line. `pdfinfo` and
`pdftotext` are not installed in this environment, so I could not perform an
independent text extraction from the PDF.

### Figure Quality

New Phase 4b figure inspection:

| Figure | Review status |
|---|---|
| `partial_split_fraction_by_file.png` | Pass: split points and uncertainties are legible; no data/label overlap observed. |
| `partial_hadronic_yields_by_scan_group.png` | Pass: log-scale yield comparison is legible; large whitespace is acceptable because the peak group dominates. |
| `partial_detector_thrust_data_mc_ratio.png` | Pass: data/MC ratio stays roughly 0.94-1.02; no >20 percent bulk normalization mismatch is visible. |
| `partial_corrected_thrust_vs_expected.png` | Pass as a display of the failed validation: the tail deficit is visible and consistent with the quoted pulls. |
| `partial_corrected_thrust_pulls.png` | Category A: legend overlaps the +3 threshold line. |
| `partial_covariance_correlation.png` | Pass: colorbar is full height and the matrix is legible. |
| `partial_lineshape_readiness.png` | Pass: readiness states are readable; no physics result is implied. |

`pixi run lint-plots` also passed with "No plotting violations found in 23
file(s)", so the remaining figure issue is visual rather than mechanical.

### Convention Coverage

Unfolding/event-shape convention coverage is adequate at Phase 4b depth except
for the failed data validation itself. The AN and JSON retain the particle-level
definition, covariance, alternative-method cross-check, MC closure/stress
history, and the truth-semantics blocker for final alpha-s. Extraction
conventions for local `R_l`, `N_nu`, and count-derived luminosity are not
activated because those branches remain blocked by corrected scope; no
fabricated extraction result is present.

### §6.8 Validation Target Rule

No local lineshape parameter, local `R_l`, local `N_nu`, or alpha-s result is
extracted in Phase 4b, so the §6.8 published-reference pull rule is not directly
triggered by a reported physics parameter. The blocking issue is instead the
§6.7 Phase Regression trigger from the failed 10 percent data validation.

## Regression Checklist

| Check | Status |
|---|---|
| Any validation test failures without 3 documented remediation attempts? | Yes. The Phase 4b corrected-thrust validation fails with p = 6.46e-05; regression investigation is required before remediation can be accepted. |
| Any single systematic >80 percent of total uncertainty? | No new Phase 4b systematic is introduced. Phase 4a dominance was already adjudicated in the final arbiter PASS; Phase 4b carries that covariance unchanged. |
| Any GoF toy distribution inconsistent with observed chi2? | Not applicable; no GoF toy distribution is used here. |
| Any flat-prior gate excluding >50 percent of bins? | No flat-prior or bin-exclusion gate is used. |
| Any tautological comparison presented as independent validation? | No. Published `R_l`/`N_nu` rows remain external context, and the Phase 4b comparison is explicitly a data-readiness validation. |
| Any visually identical distributions that should be independent? | No such issue found in the inspected Phase 4b figures. |
| Any result with >30 percent relative deviation from a well-measured reference? | Not applicable because no final physics result is quoted. |
| All binding strategy commitments fulfilled or formally carried? | The active Phase 4b commitment table carries D1, D5, D7, D8, D10, D11, D15, D17, D18, and D21 with explicit statuses; the validation-status row remains alarmed. |
| Is the fit chi2 identically zero? | No fit result is quoted. The relevant chi2 is high, not zero. |

Because the first checklist item is checked, regression is required even though
the note correctly labels the alarm and blocks Phase 4c.

## Commands Run

| Command | Result |
|---|---|
| `pixi run p4b-check` | PASS: Phase 4b artifact checks passed. |
| `pixi run lint-plots` | PASS: no plotting violations found in 23 files. |
| `git diff --check` | PASS. |

Additional environment limitations during review: `rg`, `jq`, `pdfinfo`, and
`pdftotext` were unavailable; `find`, `grep`, `pixi run py`, TeX log checks,
and rendered PNG inspection were used as fallbacks.
