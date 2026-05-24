# Plot Validator Log: Hadronic Applicability Diagnostic

Session: `plot_validator_hadronic_applicability_20260524T`  
Scope: targeted Phase 4a hadronic applicability diagnostic  
Target commit: `bfacd73 feat(phase4): add hadronic applicability diagnostics`

## Model Limitation

Repository instructions require analysis subagents to be spawned with `model: "opus"`. The available execution interface for this validation does not expose an opus/model override. I proceeded as the requested Plot Validator and record this limitation here.

## Inputs Read

- `agents/plot_validator.md`
- `methodology/appendix-plotting.md`
- `phase4_inference/src/plot_p4a_hadronic_applicability.py`
- `phase4_inference/4a_expected/outputs/HADRONIC_APPLICABILITY.md`
- `phase4_inference/4a_expected/outputs/figures/hadronic_applicability_cross_sections.png`

## Commands Run

- `pixi run p4a-hadronic-applicability`
  - Completed successfully.
  - Wrote `HADRONIC_APPLICABILITY.md`, diagnostics JSON/CSV, and the target PDF/PNG figure.
  - mplhep overlap diagnostics ended with `Overlap count: 0`.
- `pixi run lint-plots`
  - Completed successfully.
  - Reported: `No plotting violations found in 31 file(s).`

The reproduction command refreshed generated artifacts outside the validation outputs (`hadronic_applicability_diagnostics.json` timestamp and the generated PDF bytes). Because the user requested no source/artifact modifications outside validation output and log, I restored those generated-output changes after inspection.

## Validation Notes

- Code lint checks from `appendix-plotting.md` passed for the targeted plot script.
- The ratio plot uses `figsize=(10, 10)`, `sharex=True`, and `fig.subplots_adjust(hspace=0)`.
- The experiment label is present on the main panel only and uses `ALEPH Open Data`.
- The plot saves both PDF and PNG with `bbox_inches="tight"`, `dpi=200`, and `transparent=True`, then closes the figure.
- The visual PNG inspection found no legend overlap, label collision, ratio-panel label duplication, spurious `Axis 0` text, unreasonable error bars, or visual implication of a final result.
- One Category C polish suggestion was recorded: make the ratio y-axis label more explicit if the figure is later used outside its current diagnostic context.

## Output

Wrote `phase4_inference/4a_expected/review/validation/hadronic_applicability_plot_validation_20260524T.md`.

Verdict: PASS for this diagnostic only. No Category A or Category B findings.
