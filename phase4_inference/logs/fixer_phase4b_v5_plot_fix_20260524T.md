# Phase 4b v5 Plot Fix Session Log

## Start

- Role: fixer for Phase 4b v5 hadronic-only plot review findings.
- Process limitation: repository instructions require analysis subagents to run with `model: "opus"`, but this interface exposes no opus/model override. This fixer proceeds under the inherited model.
- Tooling limitation: repository instructions request the Claude Read tool for full-file reads, but this interface exposes no such tool. Full-file shell reads were used as the available fallback. `rg` is also unavailable locally, so searches use `grep`.

## Findings

- Critical A1 / plot validation A1: `candidate_hadronic_covariance_correlation` exposed raw `low_scan` and `high_scan` tick labels and labelled scan-group aggregates as `ALEPH Table 4 row`.
- Plot validation A2: the same covariance plot used manual `fig.add_axes` for the colorbar instead of an approved mplhep helper pattern.

## Fix

- Located the issue in `phase4_inference/src/plot_p4b_hadronic_lineshape_gate.py`, function `plot_covariance`.
- Replaced raw scan identifiers with display labels `Low scan`, `Peak`, and `High scan`.
- Replaced both axis labels with `Scan-group aggregate`.
- Replaced manual `fig.add_axes` colorbar placement with `mh.utils.make_square_add_cbar(ax)` followed by `fig.colorbar(im, cax=cax)`.

## Propagation

- No numerical result changed. Caption JSON already described a scan-aggregate candidate covariance, so no caption edit was required.

## Neighborhood Check

- Checked related colorbar and label patterns in `plot_p4b_hadronic_lineshape_gate.py` and `plot_p4b_partial.py`. The other Phase 4b covariance plot already uses `mh.utils.make_square_add_cbar(ax)`, and no matching manual colorbar pattern was found in the neighboring Phase 4b plotting script.

## Verification

- `pixi run p4b-hadronic-lineshape-plots`: PASS. Regenerated the candidate plot set; non-target PDF rewrites caused by metadata-only regeneration were restored to keep the commit scoped to the covariance figure.
- `/sandbox/fake_home/.pixi/bin/pixi run tectonic --keep-logs ANALYSIS_NOTE_4b_v5.tex`: PASS from `phase4_inference/4b_partial/outputs/`. The first plain `pixi` attempt from that subdirectory failed because `pixi` was not on `PATH`; the absolute Pixi binary was used, matching the existing typesetter log pattern.
- `pixi run p4b-check`: PASS.
- `pixi run p4a-check`: PASS.
- `pixi run lint-plots`: PASS.
- `git diff --check`: PASS.
- Source verification: the old `fig.add_axes`, `ALEPH Table 4 row`, and direct `set_*ticklabels(labels)` patterns are absent from the fixed covariance plotting function; `Low scan`, `Peak`, `High scan`, `Scan-group aggregate`, and `mh.utils.make_square_add_cbar(ax)` are present.

## Completion

- RESOLVED critical A1 / plot-validation A1: the covariance plot now renders human-facing scan-group labels and scan-group aggregate axes.
- RESOLVED plot-validation A2: the covariance plot now uses the approved mplhep square colorbar helper.
- No numerical propagation was required because the fix is plot-only and did not change machine-readable results.
- Human gate remains blocked; no Phase 4c authorization was added or implied.
