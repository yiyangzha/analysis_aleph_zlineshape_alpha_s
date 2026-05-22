# Plot Validator Log: Phase 3 Selection

Session: `plot_validator_phase3_selection_20260522T`
Role: Plot Validator
Artifact written: `phase3_selection/review/validation/phase3_plot_validation_20260522T.md`

## Log

- Loaded `agents/plot_validator.md` and used its template: code lint plus visual inspection of every rendered PNG.
- Loaded local analysis instructions from `AGENTS.md` and Phase 3 instructions from `phase3_selection/CLAUDE.md`.
- Loaded plotting standards from `methodology/appendix-plotting.md` and tool notes from `methodology/appendix-heuristics.md`.
- Runtime note: no dedicated `Read` tool is exposed in this Codex environment. Used full-file `nl -ba` reads and grep/search commands; did not use chunked `cat`, `sed`, `head`, or `tail` reads.
- Ran `pixi run lint-plots`; it exited 0 with `No plotting violations found in 9 file(s).`
- Inspected Phase 3 plotting-relevant code under `phase3_selection/src/`.
- Confirmed required mechanical plotting patterns in `phase3_selection/src/plot_hadronic_diagnostics.py`: CMS style, locked figure sizes, PDF+PNG saving, tight bounding boxes, figure closure, explicit y-errors, open-data label, ratio `sharex=True`, and `hspace=0`.
- Confirmed no grep hits for forbidden colorbar patterns, `data=False` plus `llabel`, `.view()[:]` derived-quantity trap, numeric hardcoded `fontsize=`, `set_title`, `tight_layout`, `constrained_layout`, raw `ax.text`, `ax.annotate`, `ax.step`, `ax.bar`, or `fill_between`.
- Parsed `phase3_selection/outputs/SELECTION.md` and `phase3_selection/outputs/figure_captions.json` with `pixi run py`; confirmed 11 figure references and matching existing PDF/PNG files.
- Opened and visually inspected every PNG in `phase3_selection/outputs/figures/`.
- Found Category A visual violations:
  - `archive_cutflow.png`: experiment label overlaps plotted content.
  - `nminus1_charged_multiplicity.png`, `nminus1_missing_momentum.png`, `nminus1_visible_momentum.png`, `selected_charged_multiplicity.png`, `selected_sphericity.png`, and `selected_visible_momentum.png`: ratio panels are dominated by sparse-bin outlier error bars and have unreadable/compressed central ratio ranges.
- Found Category B warning:
  - `selected_thrust.png`: low-statistics ratio bins should be handled consistently with the Category A ratio-display fix.
- Found Category C warning:
  - Three captions contain lowercase `[gev]`, caused by lowercasing labels with units.
- Wrote validation artifact only. Did not modify Phase 3 source code or Phase 3 outputs.
