# Phase 4b v5 Critical Re-review

Review role: critical reviewer  
Artifact under focused re-review: `phase4_inference/4b_partial/outputs/figures/candidate_hadronic_covariance_correlation.{png,pdf}` and `phase4_inference/src/plot_p4b_hadronic_lineshape_gate.py`  
Verdict: PASS

## Scope

This is a focused re-review of the previously blocking covariance-correlation plot finding only. It is not a full replacement for the earlier full critical review in `phase4_inference/4b_partial/review/critical/phase4b_v5_critical_review_20260524T.md`, and it does not authorize the Phase 4b human gate or Phase 4c.

Process limitations: repository instructions require subagents to be spawned with `model: "opus"`, but this tool interface exposes no opus/model override; this re-review used the inherited model. This interface also exposes no dedicated Read tool, so I used full-file shell reads with line numbers and pixi-run checks as the available fallback.

## Evidence Table

| Prior A item | Prior evidence | Re-review evidence | Status |
|---|---|---|---|
| Raw `low_scan`/`high_scan` tick labels exposed in the rendered covariance plot | Prior critical review reports raw labels at `phase4_inference/4b_partial/review/critical/phase4b_v5_critical_review_20260524T.md:11-13`; prior plot validation reports the same at `phase4_inference/4b_partial/review/validation/phase4b_v5_plot_validation_20260524T.md:61-70`. | Source now maps raw row identifiers to display labels at `phase4_inference/src/plot_p4b_hadronic_lineshape_gate.py:120-127`: `low_scan -> Low scan`, `peak -> Peak`, `high_scan -> High scan`. Visual inspection of `candidate_hadronic_covariance_correlation.png` shows visible tick labels `Low scan`, `Peak`, and `High scan` on both axes, with no underscores. | Resolved |
| Misleading `ALEPH Table 4 row` axis labels on scan-group aggregate covariance | Prior critical review cites `ALEPH Table 4 row` at `phase4b_v5_critical_review_20260524T.md:11-13`; prior plot validation cites the same at `phase4b_v5_plot_validation_20260524T.md:69-70`. | Source now sets both axes to `Scan-group aggregate` at `phase4_inference/src/plot_p4b_hadronic_lineshape_gate.py:128-129`. Command `grep -nE 'low_scan|high_scan|ALEPH Table 4 row|Scan-group aggregate|Low scan|High scan|fig\\.add_axes|make_square_add_cbar|append_axes|fig\\.colorbar|plt\\.colorbar' phase4_inference/src/plot_p4b_hadronic_lineshape_gate.py` returned only lines 120 and 128-131, with no `ALEPH Table 4 row` match. Visual inspection confirms both axes read `Scan-group aggregate`. | Resolved |
| Unsupported manual colorbar axes pattern in the covariance plot | Prior critical review reports manual `fig.add_axes` colorbar at `phase4b_v5_critical_review_20260524T.md:15-17`; prior plot validation reports the same at `phase4b_v5_plot_validation_20260524T.md:72-78`. | Source now uses `cax = mh.utils.make_square_add_cbar(ax)` and `fig.colorbar(im, cax=cax)` at `phase4_inference/src/plot_p4b_hadronic_lineshape_gate.py:130-131`, matching the approved pattern in `methodology/appendix-plotting.md:112-126`. Command `pixi run py - <<'PY' ...` reported `forbidden_fig_add_axes=False`, `forbidden_fig_colorbar_ax=False`, `forbidden_plt_colorbar=False`, and `required_mplhep_cbar=True`. `pixi run lint-plots` reported `No plotting violations found in 41 file(s).` | Resolved |
| Neighborhood check for same plot/script label and colorbar class | Prior finding was localized to the covariance plotting function but required checking the same class of issue nearby. | Command `grep -nE 'imshow|pcolormesh|hist2dplot|fig\\.colorbar|plt\\.colorbar|set_xticklabels|set_yticklabels|set_xlabel|set_ylabel' phase4_inference/src/plot_p4b_hadronic_lineshape_gate.py` shows the only 2D plot/colorbar in this script is the covariance heatmap at lines 123 and 131; the relevant labels in the same script are publication-quality strings at lines 66-67, 93-94, 110-111, and 128-129. The forbidden-pattern grep for `fig.add_axes`, `fig.colorbar(im, ax=`, `plt.colorbar`, `ALEPH Table 4 row`, and direct `set_*ticklabels(labels)` exited with code 1 and no output, i.e. no matches. | Resolved |

Additional artifact check: `pixi run py - <<'PY' ...` reported `candidate_hadronic_covariance_correlation.png exists=True size=126807`, `candidate_hadronic_covariance_correlation.pdf exists=True size=26906`, and `png mode=RGBA size=2086x1936`.

## New Findings

No new Category A, B, or C findings directly related to this covariance-correlation label/colorbar issue were found.

## Non-Authorization Statement

This PASS applies only to the focused re-review of the covariance-correlation plot finding. It does not approve the full Phase 4b package, does not authorize the human gate, and does not authorize Phase 4c.
