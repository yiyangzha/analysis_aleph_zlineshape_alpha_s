# Phase 4a Hadronic Applicability Diagnostic Plan

## Scope

This targeted executor pass stays inside the corrected hadronic-only
preparation branch. It will not revive the D19 thrust path, will not fabricate
local lepton channels, and will not quote final `M_Z`, `Gamma_Z`, or
`sigma0_had`. The output is diagnostic readiness evidence only.

The compatibility limitation is recorded here and in the session log:
repository instructions require analysis subagents to run as `model: "opus"`,
but this execution interface exposes no opus model override. This pass
therefore proceeds under the inherited model.

## Inputs

- Existing hadronic continuation table:
  `phase4_inference/4a_expected/outputs/hadronic_lineshape_input_table.json`.
- Existing hadronic branch status:
  `phase4_inference/4a_expected/outputs/results/hadronic_lineshape_status.json`.
- Phase 3 archived selected yields:
  `phase3_selection/outputs/hadronic_yields_corrected_scope.json`.
- Phase 3 MC efficiency candidates:
  `phase3_selection/outputs/hadronic_efficiency_inputs_corrected_scope.json`.
- Published ALEPH Table 4 and Table 21 transcriptions in
  `phase4_inference/src/aleph_ep_99_104_inputs.py`.
- Published ALEPH Table 9 correction candidates from
  `phase4_inference/input_recovery/outputs/hadronic_correction_candidates_ep_99_104.json`.

## Formula And Anti-Tautology Guard

For each local 1992-1995 row with an archived selected yield and an ALEPH
Table 21 published hadronic cross section, compute:

`sigma_raw = N_selected / L_pub`

and for each local MC efficiency candidate:

`sigma_candidate = N_selected / (L_pub * epsilon_candidate)`.

The luminosity `L_pub` is the published ALEPH Table 4 luminosity in nb^-1,
so the rates are in nb. Published Table 21 cross sections are used only as
external validation/reference targets. No parameter is tuned to improve
agreement and no luminosity is derived from local counts.

Rows with `ratio_only_due_luminosity = true` or Table 4 luminosity status
`indicative_from_selected_hadrons` are marked diagnostic-only and excluded
from independent absolute compatibility summaries.

Published ALEPH Table 9 charged-track/calorimeter candidates will be kept as
reference candidates unless the script can apply a source-explicit formula
without ambiguous denominator semantics. If applied, they must be labelled as
published-selection candidate diagnostics, not activated local corrections.

## Outputs

- `phase4_inference/4a_expected/outputs/hadronic_applicability_diagnostics.json`
- `phase4_inference/4a_expected/outputs/hadronic_applicability_diagnostics.csv`
- `phase4_inference/4a_expected/outputs/figures/hadronic_applicability_cross_sections.{pdf,png}`
- `phase4_inference/4a_expected/outputs/HADRONIC_APPLICABILITY.md`

The JSON will include model-level compatibility summaries, row-level
residuals/ratios/pulls, provenance labels, uncertainty assumptions, and figure
captions. The CSV will flatten the row diagnostics for review.

## Uncertainties

This pass will compute diagonal diagnostic pulls only:

- local rate statistical uncertainty from selected-count Poisson statistics;
- MC efficiency uncertainty from the binomial uncertainty serialized in the
  Phase 3 efficiency candidate file;
- ALEPH Table 21 reference uncertainty from quadrature of the published
  statistical and experimental systematic terms.

No full covariance is available for this diagnostic, so the artifact will not
call the summary a final chi2.

## Pixi Tasks

Add `p4a-hadronic-applicability` for the new script. Include it in the active
hadronic Phase 4a chain and in `all` after `p4a-hadronic-continuation`, because
the diagnostic depends on the continuation table.

## Verification

Run:

- `pixi run p4a-hadronic-applicability`
- `pixi run p4a-check`
- `pixi run p4b-check`
- `pixi run lint-plots`
- `git diff --check`
- `pixi run d19-thrust-downstream-gate`, expected to fail with
  `D19 unsupported_downscope_required`.

