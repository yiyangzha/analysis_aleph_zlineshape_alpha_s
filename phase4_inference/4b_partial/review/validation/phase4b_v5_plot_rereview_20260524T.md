# Phase 4b v5 Focused Plot Re-review

Validator: plot validator
Date: 2026-05-24
Scope: focused re-review of the previously blocking Category A plot issue for `candidate_hadronic_covariance_correlation` only. This is not a full replacement for the earlier full plot validation, does not authorize the Phase 4b human gate, and does not authorize Phase 4c.

## Verdict

PASS

The prior Category A findings on `candidate_hadronic_covariance_correlation` are resolved in the current code and regenerated figure.

## Process Limitations

- The repository instructions require subagents to be spawned with `model: "opus"`, but this tool interface does not expose a model override. This re-review used the inherited model available in the current interface.
- The repository instructions require the Claude Read tool for full-file reads, but this tool interface does not expose a dedicated Read tool. I used full-file shell reads with line numbers and logged this limitation in the session log.

## Evidence

| Prior A item | Status | Evidence |
|---|---|---|
| 1. No raw `low_scan`/`high_scan` tick labels remain in rendered figure. | Resolved | The regenerated PNG at `phase4_inference/4b_partial/outputs/figures/candidate_hadronic_covariance_correlation.png` shows tick labels `Low scan`, `Peak`, and `High scan`; no underscore/raw scan labels are visible. In code, raw row labels are mapped through `display_labels` before plotting at `phase4_inference/src/plot_p4b_hadronic_lineshape_gate.py:120-127`. |
| 2. Axes describe scan-group aggregates, not ALEPH Table 4 rows. | Resolved | The rendered PNG labels both axes `Scan-group aggregate`. The script sets `ax.set_xlabel("Scan-group aggregate")` and `ax.set_ylabel("Scan-group aggregate")` at `phase4_inference/src/plot_p4b_hadronic_lineshape_gate.py:128-129`. |
| 3. No manual `fig.add_axes` colorbar remains; approved helper pattern is used. | Resolved | Neighborhood grep of the same script found no `fig.add_axes` or `plt.colorbar` use. The covariance plot now uses `cax = mh.utils.make_square_add_cbar(ax)` followed by `fig.colorbar(im, cax=cax)` at `phase4_inference/src/plot_p4b_hadronic_lineshape_gate.py:130-131`, which is an approved pattern in `methodology/appendix-plotting.md:112-126`. |
| 4. Figure remains readable with experiment label and no overlap/clipping. | Resolved | Visual inspection of the original-resolution PNG shows a readable 3-by-3 matrix, full-height colorbar, visible `ALEPH Open Data` experiment label with `sqrt(s) = 89-93 GeV`, and no text overlap or clipping of tick labels, axis labels, or colorbar labels. The PNG and PDF are present: `candidate_hadronic_covariance_correlation.png` and `.pdf`, both timestamped 2026-05-24 16:25. |

## Commands

| Check | Result |
|---|---|
| `pixi run lint-plots` | PASS: `No plotting violations found in 41 file(s).` |
| `grep -nE "low_scan|high_scan|Table 4 row|fig\.add_axes|fig\.colorbar\(|plt\.colorbar|make_square_add_cbar|append_axes|set_xticklabels|set_yticklabels" phase4_inference/src/plot_p4b_hadronic_lineshape_gate.py` | Found only label mapping, tick-label assignment, and the approved `make_square_add_cbar` plus `fig.colorbar(..., cax=cax)` pattern for the covariance plot. |

## New Findings

No new Category A, B, or C findings were identified within this focused re-review scope.

## Scope Boundary

This PASS applies only to the previously blocking plot issue in `candidate_hadronic_covariance_correlation`. It does not supersede the earlier full plot validation except for the resolved blocking findings listed above. It is not physics approval, not Phase 4b human-gate approval, and not Phase 4c authorization.
