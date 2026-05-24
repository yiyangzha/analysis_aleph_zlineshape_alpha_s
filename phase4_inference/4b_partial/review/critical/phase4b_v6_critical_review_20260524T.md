# Phase 4b v6 Critical Review

Review role: critical reviewer  
Artifact: Phase 4b v6 status/downscope package  
Verdict: **ITERATE**

This verdict is for the status/downscope package only. It does not authorize
the Phase 4b human gate, full unblinding, final local hadronic parameters,
local lepton quantities, local `R_l`, local `N_nu`, alpha-s, D19 thrust
revival, or Phase 4c.

## Findings

### A1. `hadronic_lineshape_v6_blocker_matrix` fails the plotting standard

The rendered blocker-matrix figure has a legend drawn inside the heatmap data
region and uses labels mechanically derived from JSON identifiers. The plotted
cells are the content of this figure, so the legend obscures plot content; the
green legend patch is also visually confusable with an additional status cell
inside the red blocking region.

Evidence:

- Visual inspection of
  `phase4_inference/4b_partial/outputs/figures/hadronic_lineshape_v6_blocker_matrix.png`
  shows the legend inside the red heatmap area.
- `phase4_inference/src/plot_p4b_hadronic_lineshape_gate_v6.py:155`
  constructs display labels via `item["criterion"].replace("_", " ")`, leaving
  machine-derived strings such as `offpeak acceptance or detector mc` and
  `isr convoluted fit implementation`.
- `phase4_inference/src/plot_p4b_hadronic_lineshape_gate_v6.py:170-176`
  places `ax.legend(..., loc="best", ...)` on the blocker-matrix axes.
- `methodology/appendix-plotting.md:86-105` requires legend placement that
  avoids content overlap and states legend-data overlap is Category A.
  `methodology/appendix-plotting.md:106-108` requires publication-quality
  labels, not code identifiers.
- The independent plot validator reached the same blocking conclusion in
  `phase4_inference/4b_partial/review/validation/phase4b_v6_plot_validation_20260524T.md`.

Required action: map blocker criterion IDs to explicit display strings, move
the status key outside the heatmap data region or otherwise prevent overlap,
regenerate the PDF/PNG, rebuild the v6 PDF if embedded, and re-review the
figure.

### B1. Stale machine-readable status sources conflict with v6 D8/fit state

The v6 note and v6 fit JSON correctly describe a reduced non-final toy-fit
diagnostic, but the still-shipped commitment status says D8 has "no fit." The
same inherited scope-status JSON omits the v6 `full_generated_to_selected_efficiency`
human-gate blocker from its `remaining_blockers`, even though the note calls
that status file part of the controlling status.

Evidence:

- `phase4_inference/4b_partial/outputs/results/partial_commitment_status.json:12`
  says `D8: Hadronic lineshape remains readiness-only; Phase 4b adds split
  diagnostics but no fit.`
- The v6 note says it adds a reduced toy-fit diagnostic at
  `ANALYSIS_NOTE_4b_v6.md:21-24`, `:40-43`, and `:305-329`.
- `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_reduced_fit_v6.json:25`
  has `fit_status = computed_reduced_diagnostic_not_final`.
- `ANALYSIS_NOTE_4b_v6.md:67-70` names both
  `hadronic_lineshape_gate_v6_status.json` and `hadronic_phase4b_scope_status.json`
  as controlling status sources.
- `hadronic_phase4b_scope_status.json:226-256` lists only five remaining
  blockers and omits `full_generated_to_selected_efficiency`; the v6 status JSON
  lists all six required blockers, including that one.

Required action: update or version the commitment/scope status for v6 so D8
explicitly distinguishes "non-final reduced toy diagnostic" from a final
hadronic lineshape fit, and so every machine-readable blocker source either
contains all six v6 blockers or is no longer described as controlling v6
status.

### B2. The v6 AN uses published inputs but contains zero bibliography citations

The v6 note references published ALEPH Table 4 luminosities, Table 21
cross-sections, ALEPH Ref. 41, and ZFITTER/TOPAZ0-equivalent requirements, but
the markdown contains no Pandoc bibliography citations. This weakens the note
as a standalone review document and conflicts with the AN citation/reproducible
number standard.

Evidence:

- `grep -n "\\[@" phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v6.md`
  returned no matches.
- The BibTeX validator reports `Literal [@] bibliography citations in AN v6 = 0`,
  `Real bibliography citation keys used in AN v6 = 0 unique keys`, and
  `Orphaned bibliography entries = 12` at
  `phase4_inference/4b_partial/review/validation/phase4b_v6_bibtex_validation_20260524T.md:40-45`.
- The note uses external-source concepts without citations at
  `ANALYSIS_NOTE_4b_v6.md:178`, `:182`, `:292`, `:310`, and `:353-354`.
- `methodology/analysis-note.md:431-447` requires BibTeX citations with
  verified sources, and `methodology/02-inputs.md:29-45` requires numerical
  reference values and published cross-sections/luminosities to come from
  retrievable, citable sources.

Required action: add explicit citations for the ALEPH published tables and
fit-model/source requirements used by the v6 status note, or state that the
status package is intentionally non-standalone and point to the cited upstream
artifact that carries each external source.

## Verified Checks

- No final/unauthorized outputs found in the v6 note. `ANALYSIS_NOTE_4b_v6.md:11-28`
  says the package is status/downscope only and quotes no final local `M_Z`,
  `Gamma_Z`, `sigma0_had`, local lepton, local `R_l`, local `Gamma_l`, local
  `N_nu`, alpha-s, or D19 thrust result. The guard table at `:72-88` sets
  `final_results_authorized=false`, `human_gate_package_ready=false`,
  `phase4c_authorized=false`, and all forbidden-output quote guards to false.
- Machine-readable guards match the no-authorization language:
  `hadronic_lineshape_gate_v6_status.json` has `human_gate_package_ready=false`,
  `phase4c_authorized=false`, `final_results_authorized=false`, and
  `downscope_recommendation=formal_review_required`.
- Table 21 is validation-only, not calibration/tuning. The note states this at
  `ANALYSIS_NOTE_4b_v6.md:178-182` and in the row-figure captions at `:209-222`.
  `hadronic_lineshape_row_inputs_v6.json` has
  `table21_used_for_calibration=false` globally and for every row.
- The reduced fit is not misrepresented as ISR/ZFITTER-equivalent validation.
  The note says it is non-final, fixes external reference parameters, fits only
  a toy amplitude, and is not ZFITTER/TOPAZ0/MIZA-equivalent at
  `ANALYSIS_NOTE_4b_v6.md:305-310`; the blocker table keeps
  `ISR-convoluted fit implementation` failed at `:354`.
- Fit values in the AN match JSON within display precision:
  `hadronic_lineshape_reduced_fit_v6.json` gives `n_points=10`,
  `n_parameters=1`, `ndf=9`, `chi2=5327.120088477479`, `p_value=0.0`,
  `fit_triviality_alarm=false`, and `full_covariance_used=true`; the note table
  reports the same at `ANALYSIS_NOTE_4b_v6.md:312-324`.
- All six v6 human-gate blockers are explicit in the v6-specific sources:
  `ANALYSIS_NOTE_4b_v6.md:347-355` and
  `hadronic_lineshape_gate_v6_status.json` list exact local period/luminosity
  denominator mapping, correction/background applicability, full generated-to-
  selected efficiency, off-peak acceptance or detector MC, full fit covariance,
  and ISR-convoluted fit implementation, all with `passes=false`/needed before
  human gate.

## Regression Checklist

- Validation failures: present and not dismissed. The largest row-level
  Table 21 validation discrepancy is `1995:peak`, ratio `1.7668734608910102`
  and pull `54.510130067964866`; the note treats these as downscope evidence,
  not calibration or a measurement.
- Dominant systematic >80% of total uncertainty: no final systematic budget is
  claimed in v6; candidate covariance is diagnostic only.
- GoF inconsistency: reduced toy fit has `chi2/ndf = 5327.120088477479/9` and
  `p_value=0.0`; the note labels this poor GoF as part of the blocked
  diagnostic status. No GoF toy distribution is claimed.
- Flat-prior gate excluding >50% of bins: not applicable to this
  status/downscope package.
- Tautological validation: not found. Table 21 calibration/correction flags are
  false, and the note states Table 21 is validation-only.
- Visually identical independent distributions: not observed in the new v6
  rendered figures inspected.
- >30% deviation from well-measured reference: present in candidate diagnostics
  (`1995:peak` is +76.7% vs Table 21), but not quoted as a result; human gate
  remains blocked.
- Fit triviality: cleared only for the reduced diagnostic (`ndf=9`,
  `fit_triviality_alarm=false`) and not used to authorize a final fit.
- Binding commitments: D1/D14 anti-circularity guards remain active; D19 thrust
  remains blocked. D8 traceability needs iteration because the commitment-status
  JSON still says "no fit" while v6 now includes a reduced non-final fit.

## Checks Run

| Check | Result |
|---|---|
| `pixi run p4b-check` | PASS |
| `pixi run lint-plots` | PASS, but it did not catch the rendered blocker-matrix overlap/label issue |
| `git diff --check` | PASS |
| PDF file smoke check | PASS: `ANALYSIS_NOTE_4b_v6.pdf` is a PDF document, 195K |
| TeX log grep for warnings/errors/undefined refs/overfull boxes | PASS: no matches |

## Process Limitations

- Repository process requires subagents with `model: "opus"`, but this tool
  exposes no opus/model override. I used the inherited model as instructed.
- This interface exposes no dedicated Read tool. I used non-mutating full-file
  shell reads and Pixi-managed JSON/Python inspection.
- `rg`, `pdfinfo`, and `pdftotext` are unavailable in this environment. I used
  `find`/`grep`, `file`, the TeX/log outputs, and rendered PNG inspection as
  fallbacks.

## Open Questions / Assumptions

- I assume the v6 package is intended to be reviewable as a status/downscope
  package, not as the final Phase 4b human-gate PDF. On that assumption, the
  large Table 21 pulls and p=0 toy-fit GoF are blockers/downscope evidence
  rather than standalone Category A physics failures.
- I did not treat the diagnostic toy amplitude in
  `hadronic_lineshape_reduced_fit_v6.json` as a forbidden final parameter
  because it is explicitly nested under `diagnostic_parameters_not_final_results`
  and the note omits it from the result tables.

## Authorization Boundary

Human gate and Phase 4c remain blocked. This review does not authorize human
gate presentation, full unblinding, final results, or Phase 4c.
