# Investigator Session Log: Phase 3 From Phase 4a Audit

Date: 2026-05-24 UTC  
Role: Phase 3 regression investigator  
Trigger: Phase 4a regression audit committed in `d1d6abb` recommends Phase 3 cascade  
Ticket written: `phase3_selection/review/regression/REGRESSION_TICKET_PHASE3_FROM_PHASE4A_AUDIT.md`

## Process Notes

- Used `/sandbox/work/jfc/src/agents/investigator.md` as the role definition and prompt template basis.
- Process limitation: repository instructions require subagents to use
  `model: "opus"`, but this tool invocation exposes no model override. I
  proceeded with the inherited model and recorded the limitation in the ticket
  and regression log.
- No analysis code or analysis output artifacts were edited. The only writes
  are the Phase 3 regression ticket, this session log, and the appended
  analysis-level regression-log entry.
- `rg` and `jq` are unavailable in this environment, so targeted shell reads
  and `pixi run py` structured parsing were used.

## Inputs Reviewed

- Agent definition: `/sandbox/work/jfc/src/agents/investigator.md`
- Phase 3 instructions: `phase3_selection/CLAUDE.md`
- Trigger ticket: `phase4_inference/4a_expected/review/regression/REGRESSION_TICKET_PHASE3_FROM_PHASE4A_AUDIT.md`
- Phase 4a/4b regression context:
  `phase4_inference/4a_expected/review/regression/REGRESSION_TICKET_PHASE4A_FROM_4B_V2.md`,
  `phase4_inference/4b_partial/review/arbiter/phase4b_arbiter_v2_20260523T.md`,
  `phase4_inference/4a_expected/outputs/results/thrust_regression_audit_from_4b.json`,
  and `phase4_inference/4a_expected/outputs/results/thrust_response_diagnostics.json`
- Phase 3 artifacts and code:
  `phase3_selection/outputs/SELECTION.md`,
  `phase3_selection/outputs/SELECTION_CORRECTED_SCOPE.md`,
  `phase3_selection/outputs/thrust_branch_validation_corrected_scope.json`,
  `phase3_selection/outputs/variable_quality.json`,
  `phase3_selection/outputs/hadronic_yields_corrected_scope.json`,
  `phase3_selection/outputs/hadronic_histograms.npz`,
  `phase3_selection/src/corrected_scope_processing.py`,
  `phase3_selection/src/hadronic_diagnostics.py`,
  `phase3_selection/src/plot_hadronic_diagnostics.py`,
  and `phase3_selection/src/write_selection_corrected_scope.py`
- Logs: `experiment_log.md` and `regression_log.md`

## Diagnosis

The scoped origin hypothesis is Phase 3 selected detector-level thrust and
selection-input modeling. The Phase 4b v2 D19 scope fix did not clear the
validation alarm: `peak` corrected thrust still has p =
4.7657858758371144e-05 and `1994_near_peak` has p =
1.642807796952022e-05. The Phase 4a audit shows the same tail deficit at
detector level before correction, with `peak` ratios 0.9344491250464941 in
tau 0.16-0.20 and 0.9615299114614473 in tau 0.20-0.30.

Phase 3 already records selected detector-level `Thrust` as poor diagnostic
modeling with chi2/ndf = 6.571503312047378, plus large discrepancies in
`nParticle`, scalar visible momentum, charged multiplicity, missing momentum,
and aplanarity. The corrected-scope Phase 3 handoff validates branch mechanics
on limited slices and prepares `t -> tgen`, but it does not resolve selected
detector-level thrust modeling, `passesAll` versus component-flag behavior, or
year/file/energy composition matching.

## Scoped Fix Requirements

The Phase 3 fixer should audit selected `t` branch semantics, `passesAll` and
component flags including `passesNeuNch`, year/file/energy composition,
detector-level thrust tail modeling in Phase 4a/4b tau bins, and selected
event-shape/input-variable diagnostics. The fixer must end with an explicit D19
support/downscope status and must not tune choices to improve the 10 percent
p-value.

Downstream cascade: re-run and re-review Phase 3, rebuild and re-review Phase
4a, then rerun Phase 4b with the same fixed 10 percent split and full review.
Phase 4c remains blocked.
