# Phase 3 Critical Re-Review

Reviewer: fresh critical re-reviewer
Phase: Phase 3 selection / processing
Artifact: `phase3_selection/outputs/SELECTION.md`
Timestamp: 2026-05-22T21:56:57Z

## Verdict

**PASS.** I find no remaining Category A or Category B issue in the current Phase 3 selection/processing artifact. The previous critical findings are resolved, and the revised artifact is appropriately scoped as recovery plus hadronic diagnostics, not as a full Z-lineshape, `N_nu`, or `alpha_s(M_Z)` measurement.

Note on reading method: this Codex runtime does not expose a separate Read tool. I used complete-file `pixi run py` reads and targeted full-file parsing, avoiding `cat`, `sed`, `head`, and `tail`. I did not modify Phase 3 source or output artifacts.

## Prior Findings

| Prior finding | Re-review status | Evidence |
|---|---|---|
| Category A archive accounting inconsistency | Resolved | `SELECTION.md:57` reports Archive `passesAll` selected counts of data `2,889,543` and MC `731,006`; `SELECTION.md:65-79` explicitly defines the archive cutflow as final-mask accounting and ends with `stored passesAll + finite diagnostics` at the same data `2,889,543` and MC `731,006` values. A `pixi run py` JSON check reported `archive selected cutflow data/mc: 2889543 731006`, `archive comparison data/mc: 2889543 731006`, and monotonic final rows for both data and MC. |
| Category B recovery energy range truncation | Resolved | `SELECTION.md:32` reports data energy range `89.37799835205078` to `93.04399871826172` GeV and MC energy range `91.19999694824219` to `91.19999694824219` GeV. `phase3_selection/outputs/recovery_status.json` parsed by `pixi run py` gives `data_energy_status.min_energy = 89.37799835205078`, `max_energy = 93.04399871826172`, and `unique_energy_values = 301`, confirming the full scalar extrema are used. |
| Category B external recovery auditability | Resolved | `retrieval_log.md:33` begins a Phase 3 public-source recovery audit. Parsed `recovery_status.json` has three `external_search_status` entries, each with `phase3_audit_record = retrieval_log.md: 2026-05-22 21:18 UTC Phase 3 public-source recovery audit`, and statuses `not_available_in_executor`, `not_recovered_machine_readable`, and `not_recovered`. `SELECTION.md:24`, `:31`, and `:34` point the recovery conclusion to this Phase 3 audit and state that no machine-readable final ALEPH luminosity/beam-energy table or compact-`pid` mapping was recovered. |
| Category C lowercase `[gev]` captions | Resolved in current outputs | A `pixi run py` search over current Phase 3 outputs/source/captions found zero current lowercase unit hits in `SELECTION.md`, `figure_captions.json`, and plotting source. The only remaining `[gev]` strings are historical mentions in the previous review and fixer logs, not stale current captions. Current figure captions at `SELECTION.md:126`, `:128`, `:130`, and axis labels use `[GeV]`. |

## Normal Phase 3 Sweep

### Scope and Overclaiming

PASS. The revised scope is enforced. `SELECTION.md:5` states the original measurement can resume from current inputs: **no**. `SELECTION.md:7` says Phase 3 does not quote or prepare claimed independent archive-only `R_l`, `N_nu`, or `alpha_s(M_Z)` measurements and does not quote absolute `M_Z`, `Gamma_Z`, or `sigma0_had`. `strategy_blockers.json` parsed by `pixi run py` reports `full_measurement_status = blocked`, `can_quote_R_l_N_nu_alpha_s = False`, and `can_quote_M_Z_Gamma_Z_sigma0_had = False`.

### Approach Comparison

PASS. Methodology Phase 3 requires at least two selection approaches unless exempted. `SELECTION.md:46` states that three hadronic diagnostic approaches were evaluated on the same samples. `SELECTION.md:55-59` gives quantitative comparison values:

| Approach | Data selected | MC selected | Median chi2/ndf | Decision |
|---|---:|---:|---:|---|
| Archive `passesAll` | 2,889,543 | 731,006 | 10.5 | final diagnostic |
| Explicit loose | 2,855,325 | 724,091 | 7.98 | comparison only |
| Explicit tight | 2,179,204 | 557,772 | 7.82 | comparison only |

The text at `SELECTION.md:61` correctly says these are normalized data/MC shape diagnostics, not physics-model goodness-of-fit values.

### Cutflows and Physical Efficiencies

PASS. A `pixi run py` cutflow check reported all archive, explicit-loose, and explicit-tight cutflows monotonically non-increasing. Exact endpoints were:

- Archive data `3,050,610 -> 2,889,543`; archive MC `771,597 -> 731,006`.
- Explicit loose data `3,050,610 -> 2,855,325`; explicit loose MC `771,597 -> 724,091`.
- Explicit tight data `3,050,610 -> 2,179,204`; explicit tight MC `771,597 -> 557,772`.

These retentions are in `[0, 1]`: `0.9472017071995437`, `0.9359849341607088`, and `0.7143502447051573` for data, and `0.9473935227845625`, `0.9384315905842039`, and `0.7228799489889152` for MC from `selection_comparison.json`.

### Data/MC Diagnostics and Validation Wording

PASS. The high normalized-shape chi2/ndf values are not misrepresented as validation passes. `variable_quality.json` has eight variables with chi2/ndf range `4.202325007947105` to `78.81056998122956`. `SELECTION.md:103-116` rejects the poor variables as precision inputs or labels them diagnostic-only, and `SELECTION.md:146-149` states that full extraction closure is blocked, correction factors are not built, and hadronic diagnostic closure is not claimed.

### Convention Coverage

PASS for the current blocked diagnostic scope. `conventions/extraction.md` requires MC pseudo-data, fixed seeds, per-subperiod granularity, counting/likelihood choice, uncertainty propagation, efficiency binning/calibration, independent closure, parameter sensitivity, operating-point stability, per-subperiod consistency, and 10% diagnostics (`/sandbox/work/jfc/src/conventions/extraction.md:27-148`). `SELECTION.md:153-162` lists the relevant Phase 3 statuses instead of silently omitting them: MC pseudo-data blocked, random seed not used, per-subperiod granularity partially prepared, extraction blocked, efficiency calibration blocked, independent closure not applicable to diagnostic scope, operating-point stability diagnostic only, and per-subperiod consistency diagnostic only.

### JSON/NPZ Integrity

PASS. The integrity command `pixi run py - <<'PY' ... JSON/NPZ check ... PY` reported:

- `nonfinite json values: [] count= 0`
- `npz arrays: 64`
- `npz nonfinite: []`
- `npz negative counts: []`
- `npz bad edges: []`

### Figures

PASS. `pixi run lint-plots` exited 0 with `No plotting violations found in 9 file(s).` A `pixi run py` figure-reference check found 11 figure references in `SELECTION.md`, and each referenced PDF and corresponding PNG exists. PNG dimensions were readable for all 11 outputs, with sizes from `(1748, 1798)` to `(1844, 1799)` except `archive_cutflow.png` at `(1763, 2399)`.

Rendered-image inspection found the previous plot issues resolved: `archive_cutflow.png` has label headroom and no experiment-label/data overlap; the sparse-bin ratio issue is addressed by the display policy in `SELECTION.md:120` and `plot_hadronic_diagnostics.py:79-83`, with per-figure displayed/masked bin counts recorded in `figure_captions.json`. Ratio panels remain interpretable for the previously affected N-1 and selected-variable figures, and the captions state that omitted sparse bins remain included in spectra and chi2/ndf values.

### Coding and Reproducibility Checks

PASS. `pixi task list` shows `p3-recovery`, `p3-diagnostics`, `p3-plots`, `p3-artifact`, `p3`, and `all`. `pixi.toml:67-72` wires the Phase 3 tasks and the `all` chain through Phase 3. A source scan found `logging.basicConfig` plus `RichHandler` in all four Phase 3 scripts, no `print(` hits in `phase3_selection/src/*.py`, and no forbidden `plt.colorbar`, `fig.colorbar`, `set_title`, `tight_layout`, or `constrained_layout` hits in Phase 3 plotting source. `git diff --check` exited 0.

I did not run `pixi run p3` or `pixi run all` in this re-review because those tasks rewrite Phase 3 outputs, and the reviewer constraint says not to modify phase outputs. The fixer log records successful `pixi run p3`, `pixi run lint-plots`, and `pixi run all` at `phase3_selection/logs/fixer_phase3_selection_20260522T.md:60-64`.

## Mandatory Regression Checklist

- Validation test failures without 3 documented remediation attempts? **No.** No extraction closure, stress, or correction validation was run because the full measurement is blocked (`SELECTION.md:146-148`). The high data/MC chi2 diagnostics are not presented as validation passes; poor variables are rejected at `SELECTION.md:109-116`.
- Any single systematic > 80% of total uncertainty? **N/A.** Phase 3 does not construct a systematic uncertainty budget or quote a measurement uncertainty.
- GoF toy distribution inconsistent with observed chi2? **N/A.** No fit or GoF toy ensemble is performed in Phase 3.
- Flat-prior gate excluding > 50% of bins? **N/A.** No flat-prior gate or inference bin exclusion exists in Phase 3.
- Tautological comparison presented as independent validation? **No.** `SELECTION.md:148-149` says hadronic diagnostic closure is not claimed and no luminosity/cross-section/lineshape parameter is derived from the same event counts.
- Visually identical distributions that should be independent? **No.** Some data/MC overlays are close in shape, but they are explicitly same-variable diagnostics, and high chi2/ndf values are reported where differences matter. They are not used as independent validation distributions.
- Result with > 30% relative deviation from a well-measured reference value? **N/A.** No physics result is extracted or compared to a reference value in Phase 3.
- All binding commitments [D1]-[D15] from strategy fulfilled? **Yes for Phase 3 scope.** `STRATEGY.md:322-336` requires no circular luminosity derivation, no four-channel selection from local files alone, no local-file `alpha_s` substitution, and no success redefinition around a hadronic-only analysis. `SELECTION.md:5-7`, `:36-40`, and `:144-162` comply by blocking the full measurement and limiting outputs to recovery plus diagnostics.
- Fit chi2 identically zero? **N/A.** No fit is performed.

## Competing-Group Question

A competing group publishing the requested measurement next month would need inputs this repository still lacks: inclusive/leptonic samples or published per-channel counts, validated q qbar/e/mu/tau labels or an authoritative PID/lepton-ID mapping, independent luminosity and beam-energy tables, and off-peak detector-level MC or a validated acceptance-versus-energy correction. Phase 3 correctly names these as blockers at `SELECTION.md:13-18` and `:183-189`; this is an honest limitation, not an unaddressed hidden omission.

## Commands Run

- `find . -maxdepth 3 -type f | sort` - file discovery after `rg` was unavailable.
- `pixi --version` and `pixi run py -c "import sys; print(sys.version)"` - pixi available; Python `3.14.5`.
- `pixi run py - <<'PY' ... Path.read_text() ... PY` - complete-file reads for role definition, methodology/convention files, upstream artifacts, Phase 3 artifact, previous reviews, logs, and machine-readable outputs.
- `git show --stat --oneline bef5c04 6484c8b 9001641 7e19388` and `git show --name-status --oneline ...` - inspected fixer commits and touched files.
- `pixi run lint-plots` - PASS, exit 0, `No plotting violations found in 9 file(s).`
- `pixi run py - <<'PY' ... JSON/NPZ integrity ... PY` - PASS, values quoted above.
- `pixi run py - <<'PY' ... figure reference and lowercase unit search ... PY` - PASS for current outputs; 11 figure references exist; no current lowercase unit captions.
- `pixi task list` - confirmed Phase 3 and `all` tasks are registered.
- `git diff --check` - PASS, exit 0.
- `git status --short` - clean before writing this review/log.
