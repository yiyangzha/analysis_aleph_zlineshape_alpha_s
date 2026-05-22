# Phase 3 Plot Re-validation

Validator: Plot Validator
Session: `phase3_plot_validation_rereview_20260522T`
Date: 2026-05-22T21:42:50Z
Phase: Phase 3 selection / processing
Artifact: `phase3_selection/outputs/SELECTION.md`
Figures: `phase3_selection/outputs/figures/*.png`

## Verdict

PASS.

No RED FLAG, VIOLATION, WARNING, Category A, Category B, or Category C plot issues remain after the Phase 3 fixer cycle. The previous `archive_cutflow.png` overlap, sparse-bin ratio-panel compression, `selected_thrust` sparse-ratio warning, and lowercase `[gev]` caption issue are verified resolved.

## Inputs Read

- Role definition: `agents/plot_validator.md`
- Plotting methodology: `methodology/appendix-plotting.md`
- Tool heuristics: `methodology/appendix-heuristics.md`
- Artifact: `phase3_selection/outputs/SELECTION.md`
- Figure metadata: `phase3_selection/outputs/figure_captions.json`
- Previous validation: `phase3_selection/review/validation/phase3_plot_validation_20260522T.md`
- Fixer log: `phase3_selection/logs/fixer_phase3_selection_20260522T.md`
- Plotting-relevant Phase 3 source:
  - `phase3_selection/src/plot_hadronic_diagnostics.py`
  - `phase3_selection/src/hadronic_diagnostics.py`
  - `phase3_selection/src/recovery_checks.py`
  - `phase3_selection/src/write_selection.py`
- Fix commits inspected:
  - `9001641 fix(phase3): align archive cutflow and ratio displays`
  - `7e19388 docs(phase3): record fixer verification`

Note: this runtime does not expose a separate `Read` tool. I used line-numbered full-file reads (`nl -ba`) and grep/search commands, and did not use chunked `cat`, `sed`, `head`, or `tail` reads.

## Commands And Outcomes

- `pixi run lint-plots`
  - Outcome: PASS, exit 0.
  - Output: `No plotting violations found in 9 file(s).`
- `grep -RInE "...plotting patterns..." phase3_selection/src`
  - Outcome: PASS for mechanical grep review.
  - Positive required patterns were present, and no forbidden `set_title`, numeric `fontsize=`, `tight_layout`, `constrained_layout`, `plt.colorbar`, `fig.colorbar(..., ax=...)`, `data=False` with `llabel`, `.view()[:]`, `ax.text`, `ax.annotate`, `ax.step`, `ax.bar`, or `fill_between` hits were found.
- `pixi run py - <<'PY' ... parse SELECTION.md, figure_captions.json, and PNGs ...`
  - Outcome: PASS, exit 0.
  - Confirmed 11 figure references in `SELECTION.md`, all referenced PDFs exist, all 11 caption entries point to existing PDF and PNG files, all 11 PNGs are readable RGBA images, no byte-identical duplicate PNG groups exist, and no literal `[gev]` caption hits remain.
- `git show --stat --oneline 9001641`, `git show --patch --find-renames 9001641 -- ...`
  - Outcome: PASS for fixer inspection.
  - Confirmed sparse-bin display policy, caption capitalization, and archive cutflow headroom changes were introduced by the fixer commit.
- `git show --stat --oneline 7e19388`, `git show --patch --find-renames 7e19388 -- ...`
  - Outcome: PASS for verification-log inspection.
  - Confirmed final fixer verification was recorded in `phase3_selection/logs/fixer_phase3_selection_20260522T.md`.
- Visual inspection with `view_image(..., detail="original")`
  - Outcome: PASS.
  - Opened and inspected every PNG listed in `phase3_selection/outputs/figures/`.

## Mechanical Code Checks

PASS.

Evidence:

- CMS style is applied at `phase3_selection/src/plot_hadronic_diagnostics.py:445`.
- Ratio plots use `figsize=(10, 10)`, `sharex=True`, and `fig.subplots_adjust(hspace=0)` at `phase3_selection/src/plot_hadronic_diagnostics.py:200-207`.
- Single-panel plots use `figsize=(10, 10)` at `phase3_selection/src/plot_hadronic_diagnostics.py:289` and `phase3_selection/src/plot_hadronic_diagnostics.py:317`.
- Axis labels are set at `phase3_selection/src/plot_hadronic_diagnostics.py:240`, `:257`, `:258`, `:293`, `:294`, `:344`, and `:345`; visible momentum and missing-momentum labels use `[GeV]`.
- Save format is PDF plus PNG with `bbox_inches="tight"`, `dpi=200`, and `transparent=True` at `phase3_selection/src/plot_hadronic_diagnostics.py:102-104`.
- Figures are closed with `plt.close(fig)` at `phase3_selection/src/plot_hadronic_diagnostics.py:105`.
- Experiment labels use `mh.label.exp_label(exp="ALEPH", data=True, llabel="Open Data", rlabel="1992-1995 data; 1994 MC", loc=2, ax=ax)` at `phase3_selection/src/plot_hadronic_diagnostics.py:91-99`.
- Ratio-panel experiment labeling is main-panel only: `add_open_data_label(ax)` is called at `phase3_selection/src/plot_hadronic_diagnostics.py:244`, and no `exp_label` call is made on `rax`.
- Legends use relative `fontsize="x-small"` and a defined location at `phase3_selection/src/plot_hadronic_diagnostics.py:243`, `:300`, and `:347`.
- `mh.mpl_magic(ax, soft_fail=True)` is called after legends at `phase3_selection/src/plot_hadronic_diagnostics.py:245`, `:302`, and `:349`.
- Derived unit-area densities and ratios use explicit uncertainties: density errors are calculated at `phase3_selection/src/plot_hadronic_diagnostics.py:109-117`, ratio errors at `:128-143`, and explicit `yerr=` values are passed at `:213`, `:223`, and `:251`.
- Raw count histograms are not rendered as raw-count histograms in this plotting script; the plotted distributions are derived unit-area densities and data/MC ratios with explicit propagated uncertainties.

## Figure Reference Checks

PASS.

- `SELECTION.md` references 11 figure PDFs in the Figures section at `phase3_selection/outputs/SELECTION.md:118-142`.
- All 11 referenced PDFs exist under `phase3_selection/outputs/figures/`.
- `phase3_selection/outputs/figure_captions.json:1-93` has 11 entries, and every entry points to an existing PDF and PNG.
- The figures directory contains matching PDF and PNG files for all 11 base names.
- No duplicate PNG filenames or byte-identical duplicate PNG groups were found.

## Sparse-bin Ratio Policy

PASS.

The sparse-bin policy is documented and display-only.

Evidence:

- Policy constants and wording are defined at `phase3_selection/src/plot_hadronic_diagnostics.py:79-84`.
- The display mask is computed from raw data/MC bin counts and relative ratio uncertainty at `phase3_selection/src/plot_hadronic_diagnostics.py:157-172`.
- The display mask is used only for ratio-panel points and ratio-panel y-limits at `phase3_selection/src/plot_hadronic_diagnostics.py:247-260`.
- The main-panel normalized spectra are still computed and plotted from all bins at `phase3_selection/src/plot_hadronic_diagnostics.py:195-228`.
- Machine-readable histogram arrays are written from the full histogram contents at `phase3_selection/src/hadronic_diagnostics.py:623-633`.
- The normalized chi2/ndf values are computed from the full populated-bin comparison in `phase3_selection/src/hadronic_diagnostics.py:561-587`; the plotting display mask is not referenced there.
- `SELECTION.md` documents the display-only policy at `phase3_selection/outputs/SELECTION.md:120`.
- Captions repeat the policy for every ratio-panel figure at `phase3_selection/outputs/SELECTION.md:124-140`.
- `figure_captions.json` records displayed and masked ratio-bin counts at `phase3_selection/outputs/figure_captions.json:11-86`.

Verified ratio-display metadata:

| Figure | Displayed bins | Masked bins |
|---|---:|---:|
| `nminus1_charged_multiplicity` | 40 | 8 |
| `nminus1_missing_momentum` | 33 | 10 |
| `nminus1_missing_transverse_momentum` | 19 | 0 |
| `nminus1_visible_momentum` | 40 | 9 |
| `selected_charged_multiplicity` | 40 | 7 |
| `selected_missing_momentum` | 20 | 0 |
| `selected_sphericity` | 40 | 6 |
| `selected_thrust` | 39 | 5 |
| `selected_visible_momentum` | 35 | 12 |

## Visual Inspection

Each rendered PNG was opened at original detail and inspected.

| Figure | Status | Evidence |
|---|---|---|
| `archive_cutflow.png` | PASS | ALEPH Open Data label is present and clear of the retention points and lines; the legend is in an empty upper-right region; tick labels are readable and not clipped. |
| `nminus1_charged_multiplicity.png` | PASS | Previous sparse-tail compression is resolved. The ratio panel remains readable around unity, the threshold line does not obscure the legend or label, and no experiment-label or ratio-panel label duplication is visible. |
| `nminus1_missing_momentum.png` | PASS | Previous high-tail ratio compression is resolved. The ratio panel has a readable scale, labels use `[GeV]`, and no data/legend/text overlap is visible. |
| `nminus1_missing_transverse_momentum.png` | PASS | Ratio panel is attached with no visible gap, text is readable, labels use `[GeV]`, and no overlap or spurious `Axis 0` text is visible. |
| `nminus1_visible_momentum.png` | PASS | Previous low-statistics tail compression is resolved. The ratio trend is readable, the threshold line is visible without hiding points, labels use `[GeV]`, and no overlap is visible. |
| `selected_charged_multiplicity.png` | PASS | Previous sparse-bin ratio failure is resolved. The central comparison near unity is readable, error bars are plausible for displayed bins, and no label/legend/data overlap is visible. |
| `selected_missing_momentum.png` | PASS | Ratio panel is readable, labels use `[GeV]`, the legend and experiment label occupy empty regions, and no clipping or duplicate experiment label is visible. |
| `selected_sphericity.png` | PASS | Previous sparse high-sphericity compression is resolved. The ratio panel remains interpretable, and no label/legend/data overlap is visible. |
| `selected_thrust.png` | PASS | Previous Category B sparse-ratio warning is resolved by the same display policy. The low-thrust ratio bins no longer compress the useful comparison, and the ratio panel remains readable. |
| `selected_visible_momentum.png` | PASS | Previous sparse-bin ratio compression is resolved. The ratio panel is readable, labels use `[GeV]`, and no overlap or spurious text artifact is visible. |
| `selection_approach_comparison.png` | PASS | All three approach markers are visible, the legend is in an empty region, the experiment label is present, and no text or data overlap is visible. |

## Previous Findings Verification

- Previous Category A `archive_cutflow.png` experiment-label overlap: RESOLVED. Visual inspection shows the label no longer overlaps plotted retention points or lines, consistent with the code headroom change at `phase3_selection/src/plot_hadronic_diagnostics.py:295-302`.
- Previous Category A sparse-bin ratio compression in `nminus1_charged_multiplicity`, `nminus1_missing_momentum`, `nminus1_visible_momentum`, `selected_charged_multiplicity`, `selected_sphericity`, and `selected_visible_momentum`: RESOLVED. The display mask is applied at `phase3_selection/src/plot_hadronic_diagnostics.py:247-260`, and the rendered ratio panels are readable.
- Previous Category B `selected_thrust` sparse-ratio warning: RESOLVED. `selected_thrust` now carries the same `ratio_display` metadata in `phase3_selection/outputs/figure_captions.json:70-77`, and the rendered ratio panel is readable.
- Previous Category C lowercase `[gev]` captions: RESOLVED. `SELECTION.md` and `figure_captions.json` contain `[GeV]` in affected captions, and the verification command found no literal `[gev]` hits.

## Final Classification

PASS. No RED FLAG, VIOLATION, WARNING, Category A, Category B, or Category C items remain for Phase 3 plots.
