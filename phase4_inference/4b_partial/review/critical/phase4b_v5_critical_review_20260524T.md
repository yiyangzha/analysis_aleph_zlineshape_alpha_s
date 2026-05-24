# Phase 4b v5 Critical Review

Review role: critical reviewer  
Artifact: `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v5.pdf` and markdown/JSON sources  
Verdict: ITERATE

## Findings

### A1. Candidate covariance figure violates the plotting standard and has misleading axis labels

`phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v5.md:229` includes `figures/candidate_hadronic_covariance_correlation.pdf` as the scan-aggregate candidate covariance figure. The rendered PNG shows tick labels `low_scan` and `high_scan`, exposing raw JSON identifiers with underscores, and both axes are labelled `ALEPH Table 4 row` even though the caption says this is the three scan-group aggregate covariance.

The source confirms the issue: `phase4_inference/4b_partial/outputs/results/hadronic_lineshape_gate_covariance.json:50` serializes row labels `low_scan`, `peak`, `high_scan`; `phase4_inference/src/plot_p4b_hadronic_lineshape_gate.py:124` and `:125` put those raw labels directly on the axes; `:126` and `:127` label both axes as `ALEPH Table 4 row`. This conflicts with the artifact's own scan-group semantics and with the plotting appendix requirement that rendered labels be publication quality, not raw code identifiers.

The same plotting function also uses a manually positioned colorbar axis: `phase4_inference/src/plot_p4b_hadronic_lineshape_gate.py:128` creates `cax = fig.add_axes(...)` and `:129` calls `fig.colorbar(im, cax=cax)`. `methodology/appendix-plotting.md` allows 2D colorbars through `mh.hist2dplot(..., cbarextend=True)` or `fig.colorbar(..., cax=cax)` where `cax` comes from `mh.utils.make_square_add_cbar` or `append_axes`. This manual `fig.add_axes` pattern is outside the allowed 2D colorbar patterns.

Required fix: regenerate `candidate_hadronic_covariance_correlation.{pdf,png}` with human-facing scan-group labels such as `low scan`, `peak`, and `high scan`; label both axes as scan groups rather than Table 4 rows; and use an approved colorbar helper. Re-run `pixi run lint-plots`, inspect the rendered PNG/PDF, rebuild the v5 PDF if the figure is embedded, and re-review the fixed figure.

## Verified Checks

- Scope enforcement: the note states it is a `status/diagnostic` update and not a human-gate approval package at `ANALYSIS_NOTE_4b_v5.md:11` through `:14`; it also states the next valid action is not Phase 4c at `:334`.
- Global guards: the note table at `ANALYSIS_NOTE_4b_v5.md:71` through `:82` quotes `final_results_authorized=false`, `full_unblinding_performed=false`, `human_gate_package_ready=false`, `phase4c_authorized=false`, no count-derived luminosity, no Table-21 correction, no local lepton/`R_l`/`N_nu`, and no alpha-s. These match `hadronic_lineshape_gate_status.json:9`, `:22`, `:35`, and `hadronic_phase4b_scope_status.json:38` through `:45`.
- Generated-before scan aggregate: the note rows at `ANALYSIS_NOTE_4b_v5.md:183` through `:185` match the JSON primary scenario `generated_before_to_reconstructed_selected_efficiency_candidate`. The JSON-to-note spot check found low-scan `10.2373 ± 0.0927` nb with pull `3.1169`, peak `31.8079 ± 0.0654` nb with pull `18.6053`, and high-scan `14.0460 ± 0.1035` nb with pull `-1.1336`.
- Table 21 calibration guard: `hadronic_lineshape_gate_status.json:83` sets `table21_used_for_calibration=false`, every serialized comparison grepped from the JSON carries `false`, and the note states the same at `ANALYSIS_NOTE_4b_v5.md:189`.
- Generated-before not silently activated as final: `phase4_inference/src/p4b_hadronic_lineshape_gate.py:275` through `:288` sets the generated-before scenario status to `candidate_only_semantics_require_review_not_final` and documents the unresolved `tgenBefore` denominator semantics. The note repeats this limitation at `ANALYSIS_NOTE_4b_v5.md:176` through `:180`.
- Fit triviality guard: `hadronic_lineshape_fit_diagnostic.json:18` sets `fit_triviality_alarm=true`; the note table at `ANALYSIS_NOTE_4b_v5.md:244` through `:255` reports `n points = 3`, `n parameters = 3`, `chi2 = 6.925e-25`, `ndf = 0`, `p-value = null`, and `fit triviality alarm = true`.
- Remaining blockers: the six blocker rows at `ANALYSIS_NOTE_4b_v5.md:276` through `:281` match `hadronic_lineshape_gate_status.json:36` onward: local period/luminosity mapping, correction/background applicability, full generated-to-selected efficiency semantics, off-peak acceptance or detector MC, full fit covariance, and ISR-convoluted fit implementation.
- Forbidden outputs: grep over `ANALYSIS_NOTE_4b_v5.md`, `INFERENCE_PARTIAL.md`, and `HADRONIC_LINESHAPE_GATE.md` found only guarded/negative uses of final-result, human-gate, Phase 4c, full-unblinding, local lepton, local `R_l`, local `N_nu`, and alpha-s language.

## Regression Checklist

- Validation test failures without three remediation attempts: not newly triggered by this status package. The unresolved D19 thrust failure remains explicitly downscoped/audit-only in `INFERENCE_PARTIAL.md:9` and `ANALYSIS_NOTE_4b_v5.md:293` through `:304`.
- Single systematic > 80% of total uncertainty: no final systematic budget is claimed in v5; candidate covariance is diagnostic only.
- GoF toy distribution inconsistent with observed chi2: no toy GoF distribution is claimed; the toy fit is explicitly underconstrained with `fit_triviality_alarm=true`.
- Flat-prior gate excluding > 50% of bins: not applicable to this diagnostic status package.
- Tautological comparison presented as independent validation: not found. Table 21 is labelled validation-only and `table21_used_for_calibration=false`.
- Visually identical independent distributions: not observed in the five rendered note figures inspected.
- Result > 30% from well-measured reference: no final result is quoted. Candidate Table 21 pulls include low-scan `3.1169` and peak `18.6053`, but the note correctly treats them as scale diagnostics, not final measurements.
- Binding commitments drift: no drift found for the status package. [D1]/[D14] count-derived luminosity and final lineshape fits remain blocked; [D7]/[D18]/[D21] local and published-input `R_l`/`N_nu` boundaries remain guarded; [D8] hadronic lineshape remains preparation-only; [D10]/[D19] thrust alpha-s remains downscoped/audit-only.
- Fit chi2 identically zero: checked. The v5 fit chi2 is `6.925e-25` with `ndf=0`; the note and JSON both raise `fit_triviality_alarm=true`, so the alarm is not being misrepresented as validation.

## Checks Run

- `pixi run p4b-check` PASS.
- `pixi run p4a-check` PASS.
- `pixi run lint-plots` PASS, but it did not catch A1's rendered-label/manual-colorbar issue.
- `git diff --check` PASS.
- JSON-to-note spot check: 24 checks, 0 failures after using the note's display labels for blocker names.
- Figure-reference existence check: PASS, no missing referenced PDFs.
- TeX log smoke grep for warnings/errors/undefined refs/overfull boxes: PASS, no matches.
- PDF availability smoke check: `file` reports `ANALYSIS_NOTE_4b_v5.pdf` as PDF version 1.5, size 155K. `pdfinfo` and `pdftotext` are not installed in this environment, so text/page-count smoke checks with those tools were unavailable.

## Counts

- Category A: 1
- Category B: 0
- Category C: 0

The package should iterate on A1 before the critical reviewer can PASS v5.
