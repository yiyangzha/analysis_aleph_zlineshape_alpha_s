# Phase 4b v6 Plot Re-review

Reviewer: focused plot re-reviewer
Date: 2026-05-24T18:11:53Z
Scope: Re-check only the prior blocker-matrix plot findings after fix commit `806ba53`.

## Verdict

PASS.

The prior Category A blocker-matrix plot findings are resolved. The status
key is now outside the heatmap data cells and is visible without clipping in
the inspected PNG. The criterion labels visible in the rendered plot are
publication-quality display strings rather than raw machine-derived tokens,
including the previously flagged off-peak, detector MC, and ISR labels.
`pixi run lint-plots` passes.

This focused re-review does not authorize the Phase 4b human gate and does
not authorize Phase 4c.

## Process Limitations

| Limitation | Handling |
|---|---|
| Repository process requires subagents to use `model: "opus"`, but this tool exposes no opus override. | Used the inherited model and logged the limitation. |
| Dedicated Read tool is not exposed by this tool. | Used full-file shell reads and image inspection as fallback. |
| Independent PDF rasterization was not available in the pixi environment. | `pdfinfo`, `pdftocairo`, Ghostscript, PyMuPDF, and pypdf were unavailable; checked PDF existence/header/MediaBox and relied on the shared `savefig` path that writes the visually inspected PNG and PDF together. |
| No commit requested. | No commit made. |

## Evidence Table

| Prior finding / required check | Status | Evidence |
|---|---:|---|
| Legend/status key no longer overlaps heatmap data cells and is not clipped. | PASS | Rendered PNG inspection of `phase4_inference/4b_partial/outputs/figures/hadronic_lineshape_v6_blocker_matrix.png` shows the key to the right of the axes, outside the red/green data cells, with both swatches and labels visible. Code uses `fig.subplots_adjust(right=0.74)` and an anchored legend at `bbox_to_anchor=(1.02, 0.5)` in `phase4_inference/src/plot_p4b_hadronic_lineshape_gate_v6.py:172` and `:181`. |
| Blocker-matrix labels are publication-quality, not raw/machine-derived. | PASS | `BLOCKER_LABELS` maps criterion IDs to explicit display strings in `phase4_inference/src/plot_p4b_hadronic_lineshape_gate_v6.py:30`. The rendered plot shows `Off-peak acceptance or detector MC` and `ISR-convoluted fit implementation`, not lowercase raw fragments such as `offpeak`, `mc`, or `isr`. |
| Figure remains readable with experiment label and no overlap/clipping. | PASS | Rendered PNG is readable at `3378 x 1824` RGBA. The `ALEPH Open Data` label and right-side energy label are present and not clipped. Axis labels, criterion labels, and the status key are readable with no observed overlap. |
| PDF artifact present and plausibly complete. | PASS | `hadronic_lineshape_v6_blocker_matrix.pdf` exists after commit `806ba53`; byte check found `%PDF-1.4`, `%%EOF`, and `/MediaBox [0 0 1216.00745 655.940625]`. It is written by the same `save_figure` function as the inspected PNG in `phase4_inference/src/plot_p4b_hadronic_lineshape_gate_v6.py:45`. |
| `pixi run lint-plots` passes. | PASS | Command output: `No plotting violations found in 43 file(s).` |

## Focused Findings

### Category A

None.

### Category B

None.

### Category C

None.

## Scope Statement

This re-review is limited to the prior blocker-matrix plot findings, the
current blocker-matrix PNG/PDF artifacts, the relevant plotting script, and
the project plotting appendix. It does not review physics content, does not
approve the human gate, and does not authorize Phase 4c.
