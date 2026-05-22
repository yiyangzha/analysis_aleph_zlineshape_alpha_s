# Phase 3 Plot Validation

Validator: Plot Validator
Phase: Phase 3 selection / processing
Artifact: `phase3_selection/outputs/SELECTION.md`
Figures: `phase3_selection/outputs/figures/*.png`

## Verdict

FAIL: VIOLATION (Category A) issues are present in rendered figures.

No RED FLAG automatic Category A issue was found: every inspected PNG has an ALEPH open-data experiment label, and no spurious "Axis 0" text was visible. The blocking issues are visual layout/readability violations in rendered figures.

## Inputs Read

- Role definition: `agents/plot_validator.md`
- Local instructions: `AGENTS.md`
- Phase instructions: `phase3_selection/CLAUDE.md`
- Plotting methodology: `methodology/appendix-plotting.md`
- Tool heuristics: `methodology/appendix-heuristics.md`
- Artifact: `phase3_selection/outputs/SELECTION.md`
- Captions/metadata: `phase3_selection/outputs/figure_captions.json`
- Plotting-relevant Phase 3 source:
  - `phase3_selection/src/plot_hadronic_diagnostics.py`
  - `phase3_selection/src/hadronic_diagnostics.py`
  - `phase3_selection/src/recovery_checks.py`
  - `phase3_selection/src/write_selection.py`

Note: this Codex runtime does not expose a separate `Read` tool. I used full-file `nl -ba` reads and grep/search commands, and did not use chunked `cat`, `sed`, `head`, or `tail` reads.

## Commands And Outcomes

- `pixi run lint-plots`
  - Outcome: PASS, exit 0.
  - Output: `No plotting violations found in 9 file(s).`
- `pixi run py - <<'PY' ... PIL Image.open ...`
  - Outcome: PASS, exit 0.
  - Confirmed all 11 PNG files are readable rendered images.
- `pixi run py - <<'PY' ... parse SELECTION.md and figure_captions.json ...`
  - Outcome: PASS, exit 0.
  - Confirmed all 11 figure references in `SELECTION.md` exist, and every caption entry has both existing PDF and PNG outputs.
- Manual grep/search of `phase3_selection/src`:
  - Confirmed positive required patterns and absence of several forbidden patterns; details below.

## Mechanical Code Checks

PASS with one visual-failure caveat.

Evidence:

- CMS style is applied at `phase3_selection/src/plot_hadronic_diagnostics.py:405`.
- Single-panel figures use `figsize=(10, 10)` at `phase3_selection/src/plot_hadronic_diagnostics.py:260` and `phase3_selection/src/plot_hadronic_diagnostics.py:288`.
- Ratio figures use `figsize=(10, 10)`, `sharex=True`, and `fig.subplots_adjust(hspace=0)` at `phase3_selection/src/plot_hadronic_diagnostics.py:175-182`.
- No `ax.set_title()` hits were found in Phase 3 plotting-relevant source.
- Axis labels are set at `phase3_selection/src/plot_hadronic_diagnostics.py:215`, `:232`, `:233`, `:264`, `:265`, `:315`, and `:316`; GeV variables include `[GeV]` in the visible x/y labels.
- Save format is PDF plus PNG with `bbox_inches="tight"`, `dpi=200`, and `transparent=True` at `phase3_selection/src/plot_hadronic_diagnostics.py:97-98`.
- Figures are closed with `plt.close(fig)` at `phase3_selection/src/plot_hadronic_diagnostics.py:99`.
- Experiment label uses `mh.label.exp_label(exp="ALEPH", data=True, llabel="Open Data", ...)` at `phase3_selection/src/plot_hadronic_diagnostics.py:85-93`.
- Ratio-panel experiment labeling is main-panel only: `add_open_data_label(ax)` is called before ratio plotting at `phase3_selection/src/plot_hadronic_diagnostics.py:219`, with no `exp_label` call on `rax`.
- Legends use relative `fontsize="x-small"` at `phase3_selection/src/plot_hadronic_diagnostics.py:218`, `:270`, and `:318`.
- `mh.mpl_magic(ax, soft_fail=True)` is called for legend scaling at `phase3_selection/src/plot_hadronic_diagnostics.py:220`, `:272`, and `:320`.
- No forbidden `plt.colorbar`, `fig.colorbar(..., ax=...)`, `data=False` with `llabel`, `.view()[:] =`, `.view()[:] +=`, `tight_layout`, `constrained_layout`, `ax.text`, `ax.annotate`, `ax.step`, `ax.bar`, or `fill_between` hits were found in Phase 3 plotting source.
- Derived quantities use explicit uncertainties rather than mplhep automatic sqrt(content): density errors are computed at `phase3_selection/src/plot_hadronic_diagnostics.py:103-111`, ratio errors at `:122-137`, and `yerr=` is passed to plotted points at `:188`, `:198`, `:226`, `:261-262`, and `:308-309`.

Caveat:

- `archive_cutflow` calls `mh.mpl_magic(ax, soft_fail=True)` and then resets the y-axis immediately afterward at `phase3_selection/src/plot_hadronic_diagnostics.py:272-273`. The rendered output shows the experiment label overlapping data/MC points, so the call does not protect that figure.

## Figure Reference Checks

PASS.

- `SELECTION.md` lines 119, 121, 123, 125, 127, 129, 131, 133, 135, 137, and 139 reference 11 figure PDFs.
- All 11 referenced PDFs exist under `phase3_selection/outputs/figures/`.
- `figure_captions.json` has 11 entries; each entry points to an existing PDF and PNG.
- Figures directory contains matching PDF and PNG outputs for all 11 base names.
- No duplicate figure filenames were found.

## Visual Inspection

Each rendered PNG was opened and inspected.

| Figure | Status | Evidence |
|---|---|---|
| `archive_cutflow.png` | VIOLATION (Category A) | The `ALEPH Open Data` experiment label overlaps the plotted retention points/line near y = 1.0. This violates the rendered-label/content overlap rule. |
| `nminus1_charged_multiplicity.png` | VIOLATION (Category A) | The ratio panel is dominated by sparse-tail bins with very large error bars and a y-range extending to roughly 12, compressing the useful Data/MC comparison near 1. |
| `nminus1_missing_momentum.png` | VIOLATION (Category A) | The ratio panel includes sparse high-tail bins with multi-unit error bars, forcing a broad y-range and reducing readability of the main ratio trend. |
| `nminus1_missing_transverse_momentum.png` | PASS | Labels are readable, experiment label is present, legend is clear, no content overlap observed, ratio panel is attached with no visible gap, and ratio range is interpretable. |
| `nminus1_visible_momentum.png` | VIOLATION (Category A) | The ratio panel is dominated by low-statistics bins with large uncertainties and a y-range near 0-12; the central ratio structure is compressed. |
| `selected_charged_multiplicity.png` | VIOLATION (Category A) | Same sparse-tail ratio-panel failure as the N-1 charged multiplicity figure; very large high-multiplicity ratio uncertainties dominate the lower panel scale. |
| `selected_missing_momentum.png` | PASS | Rendered text and labels are readable, the ratio panel is interpretable, and no legend/data/text collisions were observed. |
| `selected_sphericity.png` | VIOLATION (Category A) | The ratio panel includes sparse high-sphericity bins with large uncertainties, stretching the lower-panel scale to roughly 5 and compressing the primary comparison near 1. |
| `selected_thrust.png` | WARNING (Category B) | Low-thrust sparse bins have large ratio uncertainties, but the ratio panel remains more interpretable than the Category A cases. Consider applying the same low-statistics-bin display policy. |
| `selected_visible_momentum.png` | VIOLATION (Category A) | The ratio panel is dominated by low-statistics low-visible-momentum bins with very large uncertainties and a y-range near 0-10, compressing the primary comparison. |
| `selection_approach_comparison.png` | PASS | Text is readable, no visible overlap was observed, all three approach markers are visible, and the legend is in an empty region. |

## Findings

### A1. Cutflow Experiment Label Overlaps Plotted Data

Classification: VIOLATION (Category A)

Evidence:

- Figure: `phase3_selection/outputs/figures/archive_cutflow.png`
- Source: `phase3_selection/src/plot_hadronic_diagnostics.py:270-273`
- `mh.mpl_magic(ax, soft_fail=True)` is called at line 272, but line 273 resets the y-axis to the pre-magic range. The rendered image shows the y = 1 retention points/line crossing the `ALEPH Open Data` label.

Specific check failed:

- Visual overlap: annotations/labels must not collide with plotted content.
- Experiment-label readability: the label is present but not in an empty region.

Suggested fix:

- Do not reset the y-limits after `mpl_magic`, or explicitly set a y-range with enough headroom for the experiment label.
- Alternatively, move the experiment label to a genuinely empty region and verify the rendered PNG after the change.

### A2. Several Ratio Panels Are Dominated By Sparse-Bin Outlier Error Bars

Classification: VIOLATION (Category A)

Affected figures:

- `phase3_selection/outputs/figures/nminus1_charged_multiplicity.png`
- `phase3_selection/outputs/figures/nminus1_missing_momentum.png`
- `phase3_selection/outputs/figures/nminus1_visible_momentum.png`
- `phase3_selection/outputs/figures/selected_charged_multiplicity.png`
- `phase3_selection/outputs/figures/selected_sphericity.png`
- `phase3_selection/outputs/figures/selected_visible_momentum.png`

Evidence:

- Source ratio uncertainties are explicitly calculated at `phase3_selection/src/plot_hadronic_diagnostics.py:122-137`.
- Ratio points are plotted with `yerr=ratio_err[ratio_mask]` at `phase3_selection/src/plot_hadronic_diagnostics.py:222-230`.
- The displayed ratio y-range is determined from all finite ratio bins at `phase3_selection/src/plot_hadronic_diagnostics.py:140-148`, so sparse tails set the displayed scale.
- Rendered PNGs show ratio panels with y-ranges up to roughly 5-12, where the meaningful ratio band near 1 is visually compressed.

Specific checks failed:

- Error-bar visual sanity for derived quantities.
- Axis range appropriate to the data being interpreted.
- Ratio-panel readability at analysis-note rendering size.

Important note:

- This does not appear to be the mplhep sqrt(content) trap: the code passes explicit propagated `yerr`. The failure is a display-policy issue for sparse bins, not an automatic-error-source bug.

Suggested fix:

- Define and document a low-statistics-bin display policy for ratio panels, for example:
  - omit ratio points where the MC denominator or effective denominator uncertainty is too small,
  - mask bins with relative ratio uncertainty above a fixed threshold,
  - draw clipped out-of-range arrows while keeping a readable central y-range,
  - or split central and tail diagnostics into separate figures.
- Regenerate and visually inspect the affected PNGs after applying the policy.

### B1. Low-Statistics Ratio Bins In `selected_thrust.png`

Classification: WARNING (Category B)

Evidence:

- Figure: `phase3_selection/outputs/figures/selected_thrust.png`
- Source: same ratio construction as A2: `phase3_selection/src/plot_hadronic_diagnostics.py:140-148` and `:222-230`.

Specific check:

- Error-bar visual sanity for derived ratios.

Rationale:

- The ratio axis remains partly interpretable, but the low-thrust edge bins have large uncertainties. This should be handled consistently with the Category A ratio-display fix.

Suggested fix:

- Apply the same low-statistics-bin display policy used to resolve A2.

### C1. Lowercase `gev` In Three Figure Captions

Classification: WARNING (Category C)

Evidence:

- `phase3_selection/outputs/SELECTION.md:123`
- `phase3_selection/outputs/SELECTION.md:125`
- `phase3_selection/outputs/SELECTION.md:127`
- `phase3_selection/outputs/figure_captions.json:13`
- `phase3_selection/outputs/figure_captions.json:18`
- `phase3_selection/outputs/figure_captions.json:23`
- Source cause: `cfg['xlabel'].lower()` in `phase3_selection/src/plot_hadronic_diagnostics.py:396`

Specific check:

- Caption/metadata polish and publication-quality unit formatting.

Suggested fix:

- Avoid lowercasing labels that contain units, or strip units before lowercasing the descriptive phrase. Use `GeV`, not `gev`.

## Regression Checklist Scope

This validation was plot-focused. I did not modify source code or outputs and did not perform physics-regression adjudication. One visual heuristic is relevant to the broader checklist: several distributions are visually very similar where data and MC are plotted together, but the Phase 3 artifact explicitly presents them as data/MC diagnostics and reports poor chi2/ndf values, so I do not classify this as a visually-identical-independent-distribution regression trigger.

## Required Action Before Plot PASS

Resolve Category A findings A1 and A2, regenerate affected figures, rerun `pixi run lint-plots`, and rerun plot validation with a fresh visual inspection of every PNG.
