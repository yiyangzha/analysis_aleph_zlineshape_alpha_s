2026-05-24T15:35:17Z

Fixer session: Phase 4b hadronic-lineshape generated-before efficiency continuation.

Protocol and limitations:
- Spawn interface does not expose a `model: "opus"` override, despite repository instructions requiring opus for subagents. This limitation is recorded here before execution.
- Governing prompt template: `/sandbox/work/jfc/src/agents/fixer.md`.
- Work with current git state and preserve edits by others.
- Use pixi tasks for analysis execution and verification; no bare python, pip, or conda.
- Read files in full where possible; avoid chunked `cat`, `sed`, `head`, or `tail` reads.
- Implement the generated-before MC efficiency candidate as an explicit candidate-only scenario, add scan-group aggregation, keep Table 21 as validation-only, and preserve honest gate blocking unless all final conditions pass.

Initial plan:
1. Read fixer template, current scripts, gate outputs, status, efficiency input, and task definitions.
2. Add generated-before scenario, scan-group serialization, validation-only Table 21 comparison, and fit triviality guard.
3. Update plots, captions, gate markdown, partial inference note, status, and experiment log.
4. Run requested pixi verification commands and commit with a conventional message.

2026-05-24T15:42Z progress:
- Understood finding: the prior row-level local-aftercut diagnostic used efficiency 0.94739 and produced a scale-alarmed toy chi2; the requested fix is to serialize the Phase 3 generated-before candidate efficiency 0.7506975 and test the three scan-group path without using Table 21 as calibration.
- Located affected code and artifacts: `p4b_hadronic_lineshape_gate.py`, `plot_p4b_hadronic_lineshape_gate.py`, `write_inference_partial_corrected_scope.py`, `check_partial_artifact.py`, `HADRONIC_LINESHAPE_GATE.md`, `INFERENCE_PARTIAL.md`, gate JSON/CSV outputs, figures, and captions.
- Fixed implementation: added the generated-before correction scenario as candidate-only, added `hadronic_lineshape_scan_group_inputs.{json,csv}`, added validation-only Table 21 ratios/pulls with `table21_used_for_calibration=false`, switched the primary diagnostic scenario to generated-before scan groups, and added the `fit_triviality_alarm`.
- Current result from the scan aggregate: low/peak/high generated-before candidates are 10.237 nb, 31.808 nb, and 14.046 nb against luminosity-weighted Table 21 references 9.935 nb, 30.514 nb, and 14.170 nb. This is validation-only and not a calibration.
- Gate remains blocked: generated-before denominator semantics, correction/background applicability, off-peak acceptance, full covariance, and ISR-convoluted fit implementation remain unresolved.

2026-05-24T15:49Z verification:
- `pixi run p4b-hadronic-lineshape-gate`: passed.
- `pixi run p4b-hadronic-lineshape-plots`: passed.
- `pixi run p4b`: passed and regenerated Phase 4b outputs end to end.
- `pixi run p4b-check`: passed.
- `pixi run p4a-check`: passed.
- `pixi run lint-plots`: passed after removing a disallowed `ax.annotate()` use from the scan-group plot.
- `git diff --check`: passed after forcing generated gate CSV files to use LF line endings.
