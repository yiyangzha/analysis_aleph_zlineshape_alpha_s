# Phase 3 Fixer Log

Date: 2026-05-22
Role: targeted fixer for Phase 3 review iteration

## Fix Plan

1. Resolve archive selection accounting inconsistency.
   - Keep the revised Phase 3 scope unchanged: the final diagnostic selection remains the stored archive `passesAll` flag with finite diagnostic values.
   - Update archive cutflow accounting or labels so the table no longer implies that the component-flag cumulative intersection is the same quantity as the stored final mask.
   - Regenerate Phase 3 outputs and verify selected-count claims are either equal where claimed or explicitly labeled as different quantities.

2. Resolve recovery energy-range truncation.
   - Change recovery energy min/max computation to use full scalar `Energy` branch extrema, not the top-N frequency table.
   - Preserve top-count summaries as display metadata only.
   - Regenerate recovery outputs and verify the data range matches the Phase 2 full range, approximately 89.37799835205078 to 93.04399871826172 GeV.

3. Resolve external recovery auditability.
   - Add an auditable Phase 3 retrieval record with commands/URLs/dates/results to `retrieval_log.md` and the fixer log.
   - Prefer inherited-public-source wording only if network/source checks are unavailable.

4. Resolve plot validation findings.
   - Fix `archive_cutflow` label/data overlap by preserving mplhep y-axis headroom or manually adding headroom after label placement.
   - Add a documented low-statistics ratio-display policy for all Phase 3 ratio panels, masking bins with unstable ratios or very large relative ratio uncertainty while leaving the histogram inputs unchanged.
   - Apply the same policy to `selected_thrust`.
   - Fix nearby `[gev]` caption capitalization while regenerating captions.

5. Verification and propagation.
   - Run `pixi run p3`, `pixi run lint-plots`, `pixi run all`, `git diff --check`, and a `pixi run py` JSON/NPZ integrity check for finite values and non-negative histograms.
   - Visually inspect the regenerated PNGs relevant to the review findings.
   - Append `experiment_log.md` entries for each A/B finding with finding, files changed, and verification outcome.
   - Commit each resolved finding or tightly coupled finding group with conventional commit messages.

## 2026-05-22 21:13 UTC — Category B energy-range truncation

- Understanding: Phase 3 reported data energy min/max from truncated top-count values, so the extrema omitted low-stat scan energies.
- Located: `phase3_selection/src/recovery_checks.py`, `phase3_selection/outputs/recovery_status.json`, and downstream `SELECTION.md` after artifact regeneration.
- Fix: added a full scalar `Energy` branch scan for raw min/max and full rounded energy-count aggregation. The top-count summary remains for display only.
- Verification: `pixi run p3-recovery` succeeded. `recovery_status.json` now reports data energy range 89.37799835205078 to 93.04399871826172 GeV and MC range 91.19999694824219 to 91.19999694824219 GeV.
- Neighborhood check: verified `unique_energy_values` is no longer derived from per-file top-count truncation; the data aggregate now uses full rounded energy counts.

## 2026-05-22 21:18 UTC — Category B external recovery auditability

- Understanding: the artifact described a Phase 3 public-search record, but the audit trail only showed Phase 1 retrieval entries.
- Located: `retrieval_log.md`, `phase3_selection/src/recovery_checks.py`, and the Targeted Recovery Checks text in `phase3_selection/src/write_selection.py`.
- Fix: added a Phase 3 public-source recovery audit entry with search queries, URLs, date, and outcomes; added `phase3_audit_record` fields to external recovery status; updated `SELECTION.md` wording to point to `retrieval_log.md`.
- Verification: `pixi run p3-recovery` and `pixi run p3-artifact` succeeded. `recovery_status.json` external search entries now cite the 2026-05-22 Phase 3 audit record, and `SELECTION.md` states that the external conclusion comes from the Phase 3 public-source audit.
- Neighborhood check: verified all three external status blocks, including RAG unavailability, luminosity/beam-energy recovery, and PID/lepton-ID mapping recovery, now carry the audit-record pointer.

## 2026-05-22 21:24 UTC — Category A archive accounting and plot readability

- Understanding: the archive approach selected the stored `passesAll` plus finite-diagnostics mask, while the archive cutflow final row was a stricter component-flag intersection including `passesNeuNch`. Separately, `archive_cutflow.png` had label/data overlap, and several ratio panels were dominated by sparse-bin ratio error bars.
- Located: `phase3_selection/src/hadronic_diagnostics.py`, `phase3_selection/src/plot_hadronic_diagnostics.py`, `phase3_selection/src/write_selection.py`, and regenerated Phase 3 outputs/figures.
- Fix: changed the archive cutflow final step to `stored passesAll + finite diagnostics`, excluded `passesNeuNch` from the final-mask cutflow with explicit artifact text, added headroom to the archive cutflow plot, and added a uniform sparse-bin display policy for all ratio panels.
- Verification: `pixi run p3-diagnostics`, `pixi run p3-plots`, `pixi run p3-artifact`, and `pixi run lint-plots` succeeded. The final archive cutflow row now reports 2,889,543 data and 731,006 MC events, matching the approach-comparison counts exactly. Figure captions and `SELECTION.md` document the sparse-bin display policy.
- Visual inspection: `archive_cutflow.png` no longer has experiment-label overlap; the affected charged-multiplicity, missing-momentum, visible-momentum, sphericity, and thrust ratio panels are readable after sparse-bin masking.
- Neighborhood check: verified all ratio-panel captions carry the display policy metadata, `selected_thrust` uses the same policy as the Category A figures, and no `[gev]` caption strings remain.

## 2026-05-22 21:32 UTC — Final verification checkpoint

- `pixi run p3`: passed.
- `pixi run lint-plots`: passed with no plotting violations.
- `pixi run all`: passed. It regenerated Phase 2 timestamp/runtime/PDF noise only, so reviewed `phase2_exploration/` artifacts were restored with `git restore phase2_exploration` per the fixer instructions.
- JSON/NPZ integrity check through `pixi run py`: passed with no non-finite JSON/NPZ values, no negative histogram counts, monotonic histogram edges, and archive accounting data=2,889,543 and MC=731,006.
- Final noise cleanup: restored regenerated Phase 3 timestamp/PDF-metadata-only diffs after verification; `git diff --check` passed.
