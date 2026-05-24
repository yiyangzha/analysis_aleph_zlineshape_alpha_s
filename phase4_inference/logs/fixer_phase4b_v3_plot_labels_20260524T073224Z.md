# Fixer Session: Phase 4b v3 Plot Labels

Date: 2026-05-24T07:32:24Z
Role: fixer
Scope: resolve only the three Category A plot-label findings from the Phase 4b
v3 plot validation.

## Process Limitations

- The analysis process requires analysis subagents to run with `model: "opus"`,
  but the available execution interface exposes no opus override. I proceeded
  under the inherited model, as instructed.
- The requested dedicated Read tool is not exposed in this session. I read the
  required files using complete-file, non-mutating shell reads without
  `cat`, `sed`, `head`, or `tail`.

## Inputs Read

- `/sandbox/work/jfc/src/agents/fixer.md`
- `AGENTS.md`
- `phase3_selection/CLAUDE.md`
- `phase4_inference/CLAUDE.md`
- `/sandbox/work/jfc/src/methodology/appendix-plotting.md`
- `phase4_inference/4b_partial/review/validation/phase4b_plot_validation_v3_20260524T.md`
- `experiment_log.md`
- `phase3_selection/src/plot_phase3_regression_from_4a.py`
- `pixi.toml`

## Findings

### A1: selection tail-ratio labels

Understand: the rendered `phase3_regression_selection_tail_ratios` plot exposed
archive/code terms such as `NeuNch` and lacked a categorical x-axis label. A
fixed plot needs human-readable selection definitions and an x-axis label.

Locate: `SELECTION_LABELS` and `plot_selection_tail_ratios()` in
`phase3_selection/src/plot_phase3_regression_from_4a.py`.

Fix: replaced the visible selection labels with publication-quality text,
including `Excluding neutral-multiplicity requirement` and `Including
neutral-multiplicity requirement`, and added `Selection definition` as the
x-axis label.

Verify: regenerated the figure with `pixi run p3-regression-plots-from-4a` and
visually inspected the PNG. The visible labels no longer contain `NeuNch` and
the x-axis is labeled.

Status: RESOLVED.

### A2: branch tail-ratio labels

Understand: the rendered `phase3_regression_branch_tail_ratios` plot exposed
branch/code tokens such as `ThrustCorr`, `ThrustCorrInv`, `WithMissP`, and
`nCh > 0.4T`, and lacked a categorical x-axis label. A fixed plot needs
physics-readable branch descriptions and an x-axis label.

Locate: `BRANCH_LABELS` and `plot_branch_tail_ratios()` in
`phase3_selection/src/plot_phase3_regression_from_4a.py`.

Fix: replaced visible branch labels with publication-quality text such as
`Corrected thrust`, `Inverse-corrected thrust`, `Thrust with missing momentum`,
and `Charged multiplicity threshold`, and added `Reconstructed thrust branch`
as the x-axis label.

Verify: regenerated the figure with `pixi run p3-regression-plots-from-4a` and
visually inspected the PNG. The listed code/archive labels are no longer
visible and the x-axis is labeled.

Status: RESOLVED.

### A3: diagnostic observable labels

Understand: the rendered `phase3_regression_variable_quality` plot exposed
observable/code labels such as `ThrustCorr`, `ThrustCorrInv`, `ThrustMissP`,
and `nCh > 0.4T`, and lacked a categorical x-axis label. A fixed plot needs
publication-quality observable names and an x-axis label.

Locate: `short_labels` and `plot_variable_quality()` in
`phase3_selection/src/plot_phase3_regression_from_4a.py`.

Fix: replaced the diagnostic short labels with publication-quality observable
names, including adjacent momentum and multiplicity labels in the same mapping,
and added `Diagnostic observable` as the x-axis label.

Verify: regenerated the figure with `pixi run p3-regression-plots-from-4a` and
visually inspected the PNG. The listed code/archive labels are no longer
visible and the x-axis is labeled.

Status: RESOLVED.

## Neighborhood Check

Checked all display-label mappings in `plot_phase3_regression_from_4a.py` that
feed the regenerated regression figures. The same label dictionaries now avoid
raw branch identifiers, archive tokens, and compressed variable names in the
affected selection, branch, and diagnostic observable plots. The scan-group
labels were already publication-quality from the prior fixer pass.

## Verification

- `pixi run p3-regression-plots-from-4a`: PASS.
- `pixi run p3-regression-check-from-4a`: PASS.
- `pixi run lint-plots`: PASS, `No plotting violations found in 27 file(s).`
- `pixi run p4b-check`: PASS.
- `git diff --check`: PASS.
- `pixi run py phase3_selection/src/check_phase3_regression_from_4a.py --downstream-gate`:
  intentionally exited nonzero with `D19 unsupported_downscope_required:
  downstream Phase 4 rerun is blocked by the Phase 3 gate`.

## Scope Guard

No analysis methods, selection logic, numerical result JSON inputs, D19 status,
Phase 4b note prose, unblinding artifacts, or full-data artifacts were changed.
