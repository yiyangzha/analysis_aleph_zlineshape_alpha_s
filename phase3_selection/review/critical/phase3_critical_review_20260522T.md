# Phase 3 Critical Review

Review artifact: `phase3_selection/outputs/SELECTION.md`  
Role: critical reviewer  
Date: 2026-05-22  
Verdict: **ITERATE**. Category A/B findings are present, so I do not issue PASS.

## Scope Read

I read the Critical Reviewer role definition, `agents/README.md`, `phase3_selection/CLAUDE.md`, the revised strategy, Phase 2 exploration artifact, Phase 3 plan and artifact, Phase 3 executor log, `experiment_log.md`, `retrieval_log.md`, `pixi.toml`, `conventions/extraction.md`, and the required methodology files: `methodology/06-review.md`, `methodology/03-phases.md`, `methodology/appendix-plotting.md`, and `methodology/11-coding.md`.

The applicable convention is `conventions/extraction.md`, because the revised Phase 1 strategy keeps the desired full result as an extraction/counting measurement if the missing inputs are recovered.

## Findings

### Category A: Archive selection accounting is internally inconsistent

The artifact says the final diagnostic selection is the stored archive `passesAll` flag at `phase3_selection/outputs/SELECTION.md:46`. The approach-comparison table then reports Archive `passesAll` selected counts of 2,889,543 data events and 731,006 MC events at `phase3_selection/outputs/SELECTION.md:57`.

The cutflow table for the same archive selection reports the final `passesAll` row as 2,876,187 data events and 729,216 MC events at `phase3_selection/outputs/SELECTION.md:78`. These are not the same selected sample: the discrepancy is 13,356 data events and 1,790 MC events.

The code explains why. The final archive approach mask is `bool_array(batch, "passesAll") & finite_mask(values)` at `phase3_selection/src/hadronic_diagnostics.py:291`, but the archive cutflow sequentially inserts `passesNeuNch` before `passesAll` via `ARCHIVE_CUTFLOW_FLAGS` at `phase3_selection/src/hadronic_diagnostics.py:55` and the `passes_neutral_charged` row at `phase3_selection/src/hadronic_diagnostics.py:64`. The cutflow is therefore a cumulative intersection of component flags, not the final sample used in the approach comparison, histograms, and variable-quality table.

This is a Phase 3 blocking issue because the selection artifact cannot simultaneously claim both event counts as the final archive selection. The fix should either make the cutflow reproduce the exact final archive mask, or clearly separate "component-flag cumulative intersection" from "stored `passesAll` selection" and report both with unambiguous labels.

### Category B: Phase 3 recovery energy range is computed from truncated energy counts

The recovery table in `SELECTION.md` reports the data energy range as 89.444 to 93.007004 GeV at `phase3_selection/outputs/SELECTION.md:32`. Upstream Phase 1 records the usable data range as 89.377998 to 93.043999 GeV at `phase1_strategy/outputs/STRATEGY.md:42`, with the 1993 data row showing 89.377998-93.043999 GeV at `phase1_strategy/outputs/STRATEGY.md:48`.

The Phase 3 recovery script computes `energy_counts` using only `counter.most_common(30)` at `phase3_selection/src/recovery_checks.py:281`, then `aggregate_energy_status` builds the min/max from those truncated counts at `phase3_selection/src/recovery_checks.py:296` and `phase3_selection/src/recovery_checks.py:302`. For files with many scan energies, this can drop the true extrema. I independently read `phase2_exploration/outputs/event_summary.json` and found the data range is 89.37799835205078 to 93.04399871826172 GeV, while MC is 91.19999694824219 to 91.19999694824219 GeV.

This does not change the conclusion that off-peak detector-level MC is blocked, but it makes a numeric recovery statement inaccurate. Fix by computing min/max from the full scalar branch range or reusing Phase 2's full range summary, not the top-N frequency table.

### Category B: External recovery status is not auditable as a Phase 3 search

`SELECTION.md` states that the Phase 3 public-search record did not recover a machine-readable final ALEPH per-energy/period table at `phase3_selection/outputs/SELECTION.md:31`, and says HEPData/public web searches did not recover an authoritative PID/lepton-ID mapping at `phase3_selection/outputs/SELECTION.md:34`.

The supporting code hard-codes this status in `EXTERNAL_SEARCH_STATUS` at `phase3_selection/src/recovery_checks.py:71`, including a HEPData status at `phase3_selection/src/recovery_checks.py:95`. But `retrieval_log.md` has only Phase 1 retrieval headings at lines 3, 9, and 24; there is no Phase 3 retrieval/log entry documenting the commands, URLs, dates, or search results. The Phase 3 executor log also only records the plan checkpoint, not the recovery execution.

Given the revised Phase 3 scope is explicitly "targeted recovery checks," the external recovery conclusion needs an audit trail. Either rerun and log the external searches in `retrieval_log.md`/Phase 3 logs, or label these as inherited Phase 1/2 public-source status rather than a Phase 3 public-search record.

### Category C: Caption unit capitalization

Three N-1 figure captions use `[gev]` instead of `[GeV]`: `phase3_selection/outputs/SELECTION.md:123`, `phase3_selection/outputs/SELECTION.md:125`, and `phase3_selection/outputs/SELECTION.md:127`. The corresponding entries are in `phase3_selection/outputs/figure_captions.json:13`, `:18`, and `:23`. This is presentation-only but should be cleaned up before the next review.

## Checks That Passed

- Strategy scope and no-overclaim check: `SELECTION.md` states the original measurement cannot resume from current inputs at `phase3_selection/outputs/SELECTION.md:5`, and does not quote `R_l`, `N_nu`, `alpha_s(M_Z)`, `M_Z`, `Gamma_Z`, or `sigma0_had` as measurements. This satisfies the relevant Phase 1 decisions [D1], [D5]-[D10], [D14], and [D15].
- Selection approach requirement: three approaches are documented with common figures of merit in `selection_comparison.json`: archive flag, explicit loose, and explicit tight. Their data retentions are 0.9472017071995437, 0.9359849341607088, and 0.7143502447051573, respectively.
- Cutflow monotonicity: my JSON check found all six approach/sample cutflows monotonic. Counts checked were archive data `[3050610, 3050610, 3049993, 3049588, 2979778, 2902788, 2889824, 2889543, 2876187, 2876187]`, archive MC `[771597, 771597, 771442, 771383, 753730, 734040, 731029, 731006, 729216, 729216]`, loose data `[3050610, 3050610, 3021668, 2966274, 2869504, 2855325]`, loose MC `[771597, 771597, 766415, 752857, 727611, 724091]`, tight data `[3050610, 3050610, 2796693, 2473330, 2235785, 2179204]`, and tight MC `[771597, 771597, 707816, 632216, 571887, 557772]`.
- Physical efficiencies: reported retentions in `selection_comparison.json` are all in [0, 1]: data 0.7143502447051573 to 0.9472017071995437 and MC 0.7228799489889152 to 0.9473935227845625.
- JSON/NPZ integrity: my check found no non-finite JSON values, no non-finite NPZ arrays, no negative histogram counts, and strictly increasing histogram edges.
- Figure references: all 11 referenced PDF and PNG files exist under `phase3_selection/outputs/figures/`, and all captions have at least two sentences.
- Plot lint: `pixi run lint-plots` reported "No plotting violations found in 9 file(s)."
- Rendered-figure inspection: I visually inspected all 11 PNGs. The data/MC comparisons are normalized-shape diagnostics with ratio panels; visible disagreements are reported in the artifact with chi2/ndf values such as 25.05 for charged multiplicity, 78.81 for scalar visible momentum, 6.62 for missing momentum, 6.57 for thrust, and 4.62 for sphericity. I did not see an unreported bulk normalization offset presented as acceptable MC normalization.

## Convention Coverage

`conventions/extraction.md` requirements are not silently omitted. The artifact lists blocked or not-applicable statuses for MC pseudo-data, random seed, subperiod granularity, counting/likelihood extraction, efficiency binning/calibration, independent closure, operating-point stability, and per-subperiod consistency. This is acceptable for the current diagnostic-only Phase 3 scope, provided the external recovery auditability finding above is fixed.

## Competing-Group Question

A competing group publishing this measurement next month would need inputs this repository still lacks: inclusive/leptonic event samples or published per-channel counts, validated q qbar/e/mu/tau labels or a PID/lepton-ID mapping, independent luminosity and beam-energy tables, and off-peak detector-level MC or a cited acceptance-versus-energy correction. The Phase 3 artifact correctly names these blockers; it must improve the audit trail for the external recovery part.

## Mandatory Regression Checklist

- Validation failures without 3 documented remediation attempts: **N/A for regression.** No closure, stress, flat-prior, or extraction validation test was run or claimed. Poor data/MC diagnostic chi2 values are documented and rejected as precision inputs rather than used as MVA/observable inputs.
- Any single systematic >80% of total uncertainty: **N/A.** No systematics or total uncertainty are evaluated in Phase 3.
- GoF toy distribution inconsistent with observed chi2: **N/A.** No fit or toy GoF is performed.
- Flat-prior gate excluding >50% of bins: **N/A.** No flat-prior gate or binned inference is performed.
- Tautological comparison presented as independent validation: **No.** The artifact explicitly states hadronic diagnostic closure is not claimed, and no luminosity/cross-section self-consistency result is presented as a measurement.
- Visually identical distributions that should be independent: **No regression trigger observed.** Rendered data/MC diagnostic shapes are similar in several regions, but they are not presented as independent distributions whose identity validates a method.
- Result with >30% relative deviation from a well-measured reference: **N/A.** No physics result is extracted.
- Phase 1 binding commitments fulfilled: **Mostly yes for Phase 3 scope.** The artifact preserves the original objective and blocks local-file-only `R_l`, `N_nu`, `alpha_s(M_Z)`, and lineshape claims. The archive selection accounting issue above is a Phase 3 local consistency failure, not a silent replacement of a Phase 1 decision.
- Fit chi2 identically zero: **N/A.** No fit is performed.

## Commands Run

- `pixi run lint-plots`
- `pixi run py -c ...` / `pixi run py - <<'PY' ... PY` for full-file reads and integrity checks
- `git diff --check`
- `git status --short`

I did not run `pixi run p3` or `pixi run all` because those tasks rewrite Phase 3 outputs, and the reviewer constraint says not to modify phase outputs.
