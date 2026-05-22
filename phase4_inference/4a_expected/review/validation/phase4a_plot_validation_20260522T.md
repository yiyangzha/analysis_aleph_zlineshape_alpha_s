# Phase 4a Plot/PDF Figure Validation

Validator: Plot Validator  
Session: `phase4a_plot_validation_20260522T`  
Date: 2026-05-22  
Phase: Phase 4a expected results  
Artifact: `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v1.pdf`

## Verdict

FAIL.

One repeated Category A visual/layout issue blocks PASS: the Phase 2 exploratory ratio-panel figures referenced by the Phase 4a analysis note still include unmasked sparse-bin ratio tails. These tails set very large ratio-panel y-ranges and compress the useful central data/MC comparison. This is a VIOLATION, Category A, because the figures are rendered in the AN and the ratio panels are not readable at note size.

No RED FLAG findings were found for missing figures, missing ALEPH/Open Data labels, lowercase `[gev]`, unresolved TeX references, missing PDF/PNG pairs, ratio-panel gaps, duplicate referenced PNGs, or missing figure files.

## Inputs Read

- Role definition: `agents/plot_validator.md`
- Plotting standards: `methodology/appendix-plotting.md`
- Tool heuristics: `methodology/appendix-heuristics.md`
- Prior plot revalidation: `phase3_selection/review/validation/phase3_plot_validation_rereview_20260522T.md`
- AN markdown: `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v1.md`
- AN TeX: `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v1.tex`
- AN PDF/log: `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v1.pdf` and `.log`
- Plotting scripts:
  - `phase2_exploration/src/plot_exploration.py`
  - `phase3_selection/src/plot_hadronic_diagnostics.py`
- Referenced rendered PNGs under:
  - `phase2_exploration/outputs/figures`
  - `phase3_selection/outputs/figures`

Note: this runtime does not expose a separate `Read` tool. I used full-file non-mutating shell/Pixi reads and did not use `cat`, `sed`, `head`, or `tail` to read file chunks.

## Commands And Outcomes

- `pixi run lint-plots`
  - PASS, exit 0.
  - Output: `No plotting violations found in 11 file(s).`
- `pixi run py - <<'PY' ... parse ANALYSIS_NOTE_4a_v1.md/.tex, check figure files, PNG dimensions, duplicate hashes, TeX log ...`
  - PASS for file/reference existence.
  - Found 20 markdown figure references and 20 TeX `includegraphics` entries.
  - All 20 referenced PDFs exist and all 20 corresponding PNGs exist.
  - All referenced PNGs are readable RGBA images.
  - No byte-identical duplicate PNG groups among referenced figures.
  - The LaTeX log has 0 reference warnings, 0 undefined-reference hits, 0 overfull boxes, 0 missing-figure hits, and 0 LaTeX error hits. The only `not found`/`Error` string hits were package informational lines, not compile failures.
- Visual inspection with `view_image(..., detail="original")`
  - Opened and inspected all 20 referenced PNGs.
  - Phase 3 figures remain consistent with the prior PASS in `phase3_plot_validation_rereview_20260522T.md`.
  - Phase 2 ratio panels show the Category A sparse-bin ratio issue detailed below.

PDF tooling note: `pdfinfo` and `pdftotext` are not installed, `pypdf`/`PyPDF2`/`fitz` are absent in the Pixi Python environment, and ImageMagick PDF rasterization is blocked by local security policy. PDF layout inspection therefore used the compiled TeX, the LaTeX build log, and visual inspection of the exact PNGs corresponding to every included figure.

## Mechanical Code Checks

PASS.

Evidence:

- CMS style is applied at `phase2_exploration/src/plot_exploration.py:281` and `phase3_selection/src/plot_hadronic_diagnostics.py:445`.
- Ratio figures use `figsize=(10, 10)`, `sharex=True`, and `fig.subplots_adjust(hspace=0)` at `phase2_exploration/src/plot_exploration.py:147-154` and `phase3_selection/src/plot_hadronic_diagnostics.py:203-207`.
- Figure saving uses PDF plus PNG with `bbox_inches="tight"`, `dpi=200`, and `transparent=True` at `phase2_exploration/src/plot_exploration.py:202-204`, `:223-225`, and `phase3_selection/src/plot_hadronic_diagnostics.py:103-105`.
- Open-data labels use `exp="ALEPH", data=True, llabel="Open Data"` at `phase2_exploration/src/plot_exploration.py:75-80` and `phase3_selection/src/plot_hadronic_diagnostics.py:92-97`.
- No forbidden `set_title`, numeric `fontsize=`, `tight_layout`, `constrained_layout`, `plt.colorbar`, `fig.colorbar(..., ax=...)`, `data=False` with `llabel`, `.view()[:]` assignment, `ax.text`, `ax.annotate`, `ax.step`, `ax.bar`, or `fill_between` patterns were found in either plotting script.
- Phase 3 sparse-ratio masking is present at `phase3_selection/src/plot_hadronic_diagnostics.py:157-172` and is applied to ratio plotting and ratio y-limits at `phase3_selection/src/plot_hadronic_diagnostics.py:247-260`.

## Figure Reference And Layout Checks

PASS for existence and TeX/PDF structural checks.

Evidence:

- `ANALYSIS_NOTE_4a_v1.md` references 20 figures.
- `ANALYSIS_NOTE_4a_v1.tex` has 20 `includegraphics` entries, all with `height=0.35\textheight,width=\linewidth,keepaspectratio`.
- All 20 `includegraphics` paths resolve to existing PDF files.
- All 20 PDF figure references have matching PNGs at the same base path.
- The compiled PDF exists at `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v1.pdf` with size 559,439 bytes.
- The LaTeX log reports output written with 38 pages and has no missing figure, unresolved reference, overfull box, or LaTeX error findings.
- No lowercase `[gev]` hits were found in the AN markdown or TeX.

## Category A Findings

### A1: Phase 2 Ratio Panels Still Include Sparse-Bin Ratio Tails

Classification: VIOLATION, Category A.

Failed checks:

- Visual validation: ratio panels must be readable at AN rendering size.
- Visual validation: sparse-bin ratio failures must not reappear.
- Error-bar sanity: ratio panels should not be dominated by sparse bins with very large relative uncertainty.

Evidence:

- Phase 2 ratio plotting draws all valid ratio bins at `phase2_exploration/src/plot_exploration.py:187-195`.
- The Phase 2 ratio y-limits are computed from all valid ratio bins at `phase2_exploration/src/plot_exploration.py:122-134` and applied at `phase2_exploration/src/plot_exploration.py:200`.
- Unlike the Phase 3 plotting script, `phase2_exploration/src/plot_exploration.py` has no sparse-bin display mask equivalent to `phase3_selection/src/plot_hadronic_diagnostics.py:157-172`.
- Programmatic ratio diagnostics from `phase2_exploration/outputs/histograms.npz` show sparse valid bins and/or bins with relative ratio uncertainty above 100% in every Phase 2 ratio plot referenced by the AN:

| Figure | Computed ratio y-range | Sparse valid bins | Ratio bins with relative uncertainty > 100% | Visual impact |
|---|---:|---:|---:|---|
| `charged_multiplicity.png` | -0.740 to 12.8 | 8 | 1 | High-multiplicity sparse bins stretch the ratio panel; central comparison near unity is compressed. |
| `particle_multiplicity.png` | -4.23 to 86.2 | 9 | 4 | Low-multiplicity sparse bins dominate the panel; the useful ratio near unity is essentially flattened. |
| `visible_momentum.png` | -0.790 to 13.9 | 17 | 4 | Sparse tails force a large y-range; central visible-momentum comparison is compressed. |
| `missing_momentum.png` | -0.338 to 4.40 | 35 | 13 | High-momentum sparse bins dominate visual dynamic range. |
| `missing_transverse_momentum.png` | -0.542 to 8.64 | 27 | 12 | Sparse high-tail bins set the ratio-panel scale. |
| `thrust.png` | -0.542 to 8.64 | 5 | 1 | Sparse low-thrust bins stretch the ratio panel. |
| `sphericity.png` | -0.516 to 8.10 | 5 | 2 | Sparse high-sphericity bins stretch the ratio panel. |
| `aplanarity.png` | -0.795 to 13.9 | 14 | 3 | Sparse aplanarity bins force a large y-range. |

Suggested fix:

Apply the same display-only sparse-bin policy used in Phase 3 to Phase 2 ratio panels, or remove the Phase 2 ratio panels from the AN figures. The main-panel normalized spectra can retain all bins, but the ratio panel should omit bins with fewer than 25 data or MC events or relative ratio uncertainty above 100%, with the policy documented in captions or figure metadata.

## Visual Inspection By Figure

| Figure | Status | Evidence |
|---|---|---|
| `energy_coverage.png` | PASS | ALEPH Open Data label is present, the right label and legend are readable, axes use `sqrt(s) [GeV]` and `Events`, no data/legend/text overlap is visible, and there is no ratio panel. |
| `charged_multiplicity.png` | VIOLATION, Category A | The ratio panel includes sparse high-multiplicity bins; computed y-range is -0.740 to 12.8 with 8 sparse valid bins and 1 bin above 100% relative uncertainty. |
| `particle_multiplicity.png` | VIOLATION, Category A | The ratio panel is dominated by sparse low-multiplicity bins; computed y-range is -4.23 to 86.2 with 9 sparse valid bins and 4 bins above 100% relative uncertainty. |
| `archive_cutflow.png` | PASS | ALEPH Open Data label is present and separated from plotted points; legend sits in an empty region; tick labels are readable; no overlap from the prior Phase 3 issue is visible. |
| `selection_approach_comparison.png` | PASS | ALEPH Open Data label is present; all three approach markers and the legend are visible; no text/data overlap or raw code labels are visible. |
| `nminus1_charged_multiplicity.png` | PASS | Phase 3 display mask keeps the ratio panel readable; ALEPH Open Data label is present; labels are publication-quality; no visible ratio-panel gap. |
| `nminus1_visible_momentum.png` | PASS | Phase 3 display mask keeps the ratio panel readable; `[GeV]` capitalization is correct; no label/legend/data overlap is visible. |
| `nminus1_missing_momentum.png` | PASS | Ratio panel is attached with no visible gap; sparse-bin display policy keeps the comparison readable; `[GeV]` capitalization is correct. |
| `nminus1_missing_transverse_momentum.png` | PASS | Ratio panel is readable around unity; ALEPH Open Data label is present on the main panel only; `[GeV]` capitalization is correct. |
| `selected_thrust.png` | PASS | Prior sparse-ratio warning remains resolved; the ratio panel is readable, label is main-panel only, and no spurious `Axis 0` text is visible. |
| `selected_sphericity.png` | PASS | Sparse high-sphericity bins are masked in the ratio panel; text is readable and no overlap is visible. |
| `selected_charged_multiplicity.png` | PASS | Phase 3 sparse-bin masking keeps the useful ratio comparison readable; no missing label, gap, or raw code text is visible. |
| `selected_missing_momentum.png` | PASS | Ratio panel is readable with tight y-range around unity; `[GeV]` label is correct; no overlap or missing experiment label is visible. |
| `selected_visible_momentum.png` | PASS | Phase 3 sparse-bin masking keeps the displayed ratio readable; `[GeV]` label is correct; no spurious text is visible. |
| `aplanarity.png` | VIOLATION, Category A | The ratio panel includes sparse bins; computed y-range is -0.795 to 13.9 with 14 sparse valid bins and 3 bins above 100% relative uncertainty. |
| `missing_momentum.png` | VIOLATION, Category A | The ratio panel includes many sparse high-tail bins; computed y-range is -0.338 to 4.40 with 35 sparse valid bins and 13 bins above 100% relative uncertainty. |
| `missing_transverse_momentum.png` | VIOLATION, Category A | The ratio panel includes sparse high-tail bins; computed y-range is -0.542 to 8.64 with 27 sparse valid bins and 12 bins above 100% relative uncertainty. |
| `sphericity.png` | VIOLATION, Category A | The ratio panel includes sparse bins; computed y-range is -0.516 to 8.10 with 5 sparse valid bins and 2 bins above 100% relative uncertainty. |
| `thrust.png` | VIOLATION, Category A | The ratio panel includes sparse low-thrust bins; computed y-range is -0.542 to 8.64 with 5 sparse valid bins and 1 bin above 100% relative uncertainty. |
| `visible_momentum.png` | VIOLATION, Category A | The ratio panel includes sparse visible-momentum tails; computed y-range is -0.790 to 13.9 with 17 sparse valid bins and 4 bins above 100% relative uncertainty. |

## Final Classification

FAIL.

Blocking items:

- A1: Phase 2 ratio panels referenced in the Phase 4a AN still contain sparse-bin ratio failures. Category A.

No RED FLAG findings were observed. No Category B or Category C findings are added beyond the Category A blocking issue above.
