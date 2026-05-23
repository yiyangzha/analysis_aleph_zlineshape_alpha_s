# Phase 4a Corrected-Scope Fixer Plan

Session: `fixer_phase4a_corrected_scope_20260523T`

## Compatibility Limitation

The analysis instructions require spawned analysis subagents to use
`model: "opus"`, but this tool environment exposes no `opus` selector. This
fixer plan proceeds under the inherited available model and records that
limitation here before any fix execution.

## Role And Boundary

Role definition used: `/sandbox/work/jfc/src/agents/fixer.md`.

This is a review-iteration fix, not a regression fix. The work will address
all Category A and Category B findings from
`phase4_inference/4a_expected/review/arbiter/phase4a_arbiter_corrected_scope_20260523T.md`
with minimum effective changes. No analysis code, output JSON, figure, or AN
file has been edited during this plan step.

## Versioning Decision

The repository already has `ANALYSIS_NOTE_4a_v1.*` and
`ANALYSIS_NOTE_4a_v2.*`, and `methodology/analysis-note.md` requires
review/fix cycles to increment phase-local AN versions rather than overwrite
old versions. I will create `ANALYSIS_NOTE_4a_v3.{md,tex,pdf,log}` for this
fix iteration. I will leave v2 intact as the reviewed failing artifact.

`INFERENCE_EXPECTED.md` is the phase gate artifact name, so I will update it
in place from regenerated JSONs and record the change in the session log and
`experiment_log.md`.

## Expected Code Files To Modify

- `phase4_inference/src/p4a_expected_thrust.py`
  - Add full-reduced-covariance stress-test chi2 for each stress amplitude.
  - Keep diagonal stress chi2 only as an explicitly labelled diagnostic.
  - Add stress pull RMS, expected pull-RMS interpretation, overcoverage source
    diagnostics, and resolving-power limitation fields.
  - Add NNLS method comparison using a covariance independent of the
    correction-method outer product, most likely the reduced statistical
    covariance already serialized as `stat_covariance_density`.
  - Preserve the total-covariance NNLS comparison only as a budget diagnostic.

- `phase4_inference/src/plot_p4a_expected.py`
  - Fix the seven Phase 4a thrust top-label collisions by changing the label
    placement/contents so `ALEPH Open Simulation` and the phase/energy label do
    not collide.
  - Move the `thrust_stress_tests` legend away from the dashed threshold line
    or adjust the threshold/legend placement with verified headroom.
  - Make the truth-tree semantic zero impact visibly non-misleading in
    `thrust_systematic_impacts` through label/caption wording, and if needed a
    plotted note that the zero shift is a measured binned diagnostic but still
    a semantic blocker for final alpha_s.

- `phase2_exploration/src/plot_exploration.py`
  - Fix Phase 2-sourced figures copied into the Phase 4a output set:
    `aplanarity`, `charged_multiplicity`, and `particle_multiplicity`.
  - For poor data/MC agreement figures, explicitly quarantine them at figure
    and caption level as blocker/diagnostic evidence rather than validation.
  - Improve `particle_multiplicity` ratio-panel range/outlier handling so the
    central region is visually evaluable.

- `phase3_selection/src/plot_hadronic_diagnostics.py`
  - Fix Phase 3-sourced figures copied into Phase 4a:
    `archive_cutflow`, `nminus1_charged_multiplicity`,
    `nminus1_visible_momentum`, `selected_charged_multiplicity`.
  - Replace visible code-style `passesAll` tick text with publication-quality
    wording.
  - Reduce ratio-panel y-label crowding/collisions while preserving
    `sharex=True` and `hspace=0`.
  - Move/restyle the visible-momentum loose-threshold line so it does not
    collide with the experiment label.

- `phase4_inference/src/write_inference_expected_corrected_scope.py`
  - Update validation tables to show stress full-covariance chi2 as primary
    and diagonal chi2 as diagnostic.
  - Update NNLS rows to use the non-circular statistic for pass/fail.
  - Add overcoverage/resolving-power text and D1-D21 commitment rows.
  - Add published/reference thrust overlay or failed-recovery documentation.

- `phase4_inference/src/p4a_expected_status.py`
  - Extend `commitment_status_phase4a.json` from the current D-subset to all
    D1-D21 with status, evidence path, and resolution class.
  - If a published/reference thrust recovery attempt is documented in JSON, add
    the source-recovery record here or in a narrow helper structure.

- `pixi.toml` only if needed
  - Prefer existing tasks. If v3 AN rendering needs a reusable task, add a
    narrowly named task rather than changing unrelated workflow.

## Result JSONs To Regenerate Or Add

- Regenerate `phase4_inference/4a_expected/outputs/results/thrust_expected_result.json`
  if covariance component metadata or semantic labels change.

- Regenerate `phase4_inference/4a_expected/outputs/results/thrust_validation.json`
  with:
  - Stress-test `full_covariance_chi2` using reduced covariance for each
    amplitude.
  - Stress-test `diagonal_chi2` retained as diagnostic.
  - Per-amplitude pull RMS and max pull.
  - Overcoverage investigation fields identifying why pull RMS values are
    below 0.7 if they remain below threshold.
  - Explicit resolving-power limitation text.
  - NNLS `stat_covariance_chi2` or equivalent independent-covariance check as
    the primary pass/fail metric.
  - NNLS `total_covariance_chi2` labelled as budget-only diagnostic.

- Regenerate `phase4_inference/4a_expected/outputs/results/thrust_systematics.json`
  if figure-level semantic labels or systematic-source statuses need to be
  synchronized with the new validation wording.

- Regenerate `phase4_inference/4a_expected/outputs/results/commitment_status_phase4a.json`
  with all D1-D21 rows, each carrying:
  - `status_label`
  - `resolution_class` (`resolved`, `blocked`, `not_applicable`,
    `carry_forward`, or similar)
  - `evidence_path`
  - one concise explanation.

- Add or regenerate a published thrust reference recovery record, likely under
  `phase4_inference/4a_expected/outputs/results/` as either a new JSON
  (`published_thrust_reference_recovery.json`) or a new block in an existing
  result JSON, depending on the smallest clean integration.

## Figures To Regenerate

Regenerate both PDF and PNG for all arbiter-listed plot failures:

- Phase 2-sourced:
  - `aplanarity`
  - `charged_multiplicity`
  - `particle_multiplicity`

- Phase 3-sourced:
  - `archive_cutflow`
  - `nminus1_charged_multiplicity`
  - `nminus1_visible_momentum`
  - `selected_charged_multiplicity`

- Phase 4a thrust:
  - `thrust_closure_pulls`
  - `thrust_correction_factors`
  - `thrust_covariance_correlation`
  - `thrust_expected_distribution`
  - `thrust_response_matrix`
  - `thrust_stress_tests`
  - `thrust_systematic_impacts`

Because the Phase 4a output figure directory contains local copies of Phase
2/3 figures, after regenerating upstream Phase 2/3 plots I will verify how
those copies are populated. If they are not automatically copied by an existing
task, I will add the minimum deterministic copy step to the appropriate Phase
4a plotting/artifact script and update `pixi.toml` only if needed.

## AN And Artifact Versions To Write

- Update in place:
  - `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED.md`

- Preserve v2 and create:
  - `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v3.md`
  - `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v3.tex`
  - `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v3.pdf`
  - `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v3.log`

Substantive AN v3 additions will include:

- Corrected stress-test full-covariance diagnostics, pull RMS values,
  overcoverage source discussion, and resolving-power limitation.
- Corrected non-circular NNLS validation.
- Published/reference thrust overlay with chi2, or a documented failed
  recovery attempt listing sources searched, retrieval paths/search terms,
  failure mode, and why same-MC validation truth is not independent.
- Complete D1-D21 appendix table with status, evidence path, and resolution
  class.
- Updated figure captions for quarantined data/MC mismodelling and
  truth-tree semantic zero impact.
- Enough reproducibility and validation detail to compile above the 30-page
  hard threshold without padding.

## Pixi Tasks To Run After Approval

Initial targeted regeneration:

- `pixi run p4a-thrust`
- `pixi run p4a-status`
- `pixi run p2-plots`
- `pixi run p3-plots`
- `pixi run p4a-plots`
- `pixi run p4a-artifact`
- `pixi run p4a-check`

Integrated checks:

- `pixi run p4a`
- `pixi run lint-plots`
- `pixi run all`
- `git diff --check`

AN v3 rendering will follow the existing typesetter pattern from
`typesetter_phase4a_corrected_scope_20260523T.md`:

- Run pandoc from `phase4_inference/4a_expected/outputs` on
  `ANALYSIS_NOTE_4a_v3.md`.
- Run `phase4_inference/conventions/postprocess_tex.py` through
  `pixi run py`.
- Run `pixi run tectonic --keep-logs ANALYSIS_NOTE_4a_v3.tex`.
- Extract the page count from `ANALYSIS_NOTE_4a_v3.log`.

Per fixer role, during execution after approval I will commit after each
finding or tightly related finding group:

1. Stress validation and NNLS validation.
2. Plot fixes and regenerated figure set.
3. Published thrust reference and D1-D21 commitment traceability.
4. AN v3/artifact propagation and PDF page-count fix.

## Verification By Arbiter Finding

### A1 Stress-test validation

Fixed looks like:

- `thrust_validation.json` has a primary full-reduced-covariance chi2 for
  each stress amplitude.
- Diagonal chi2 remains present only as a diagnostic.
- Stress rows in `INFERENCE_EXPECTED.md` and AN v3 use the full-covariance
  number for pass/fail.
- Pull RMS values are serialized and reported.
- If pull RMS is below 0.7, the AN identifies the source of overcoverage
  rather than silently celebrating it.
- The AN states the resolving-power limitation.

Verification:

- Inspect JSON keys and values after `pixi run p4a-thrust`.
- Confirm every stress table row in `INFERENCE_EXPECTED.md` and AN v3
  reports full-covariance chi2 first.
- Search downstream documents for stale diagonal-only stress pass/fail text.

### A2 NNLS anti-tautology

Fixed looks like:

- NNLS pass/fail is computed with covariance independent of the
  correction-method outer product, likely `stat_covariance_density` reduced by
  dropping the final normalized bin.
- The old total-covariance comparison remains only as a budget diagnostic.
- The AN no longer presents `p = 0.999573` from total covariance as the
  independent validation.

Verification:

- Inspect `thrust_validation.json.alternative_method_cross_check`.
- Confirm `INFERENCE_EXPECTED.md` and AN v3 label the independent covariance
  result as primary.
- Search for the old `0.999573`/`0.9352` total-covariance language and update
  all stale instances.

### A3 Plot-validation Category A failures

Fixed looks like:

- The 15 listed PNG/PDF pairs are regenerated.
- No visible top-label collisions remain in the seven thrust plots.
- `thrust_stress_tests` legend no longer overlaps the dashed threshold.
- Data/MC disagreement figures are not presented as validation; captions and
  figure-level text quarantine them as diagnostic/blocker evidence.
- `passesAll` is not visible as a code-style tick label.
- Ratio panels are readable and not dominated by sparse outliers.

Verification:

- Run `pixi run lint-plots`.
- Programmatically confirm all listed PDF and PNG files exist and changed
  after regeneration.
- Visually inspect the regenerated PNGs at actual size, focusing on the
  exact arbiter-listed collision/overlap modes.

### A4 AN compiled page count

Fixed looks like:

- `ANALYSIS_NOTE_4a_v3.pdf` compiles successfully.
- The TeX log records more than 30 pages.
- Added content is substantive and tied to the review findings.

Verification:

- Parse `ANALYSIS_NOTE_4a_v3.log` for the `Output written ... (N pages, ...)`
  line and record the page count in the session log and `experiment_log.md`.
- Check no unresolved references/citations, no `??`, no overfull hbox warnings
  requiring action.

### B5 Published/reference thrust overlay or failed recovery

Fixed looks like:

- Prefer a numerical published/reference thrust overlay with chi2 if binned
  values can be recovered from ALEPH/OPAL/Rivet/HEPData in this environment.
- If not recoverable, write a documented failed-recovery attempt with sources
  searched, retrieval paths/search terms, failure mode, and explanation that
  same-MC truth is not an independent physics comparison.

Verification:

- If overlay succeeds, check figure PDF/PNG, JSON values, chi2 calculation,
  citation keys, and AN comparison section.
- If recovery fails, check the recovery record is present in JSON/artifact/AN
  and contains the required searched-source evidence.

### B6 D1-D21 commitment traceability

Fixed looks like:

- `commitment_status_phase4a.json` covers D1 through D21.
- `INFERENCE_EXPECTED.md` and AN v3 appendix include all D1-D21 rows.
- Each row has status, evidence path, and resolution class.

Verification:

- Programmatic key check for exactly D1-D21 coverage.
- Manual check against `phase1_strategy/outputs/STRATEGY.md` and
  `COMMITMENTS.md` labels.
- Confirm no silent replacement of a binding decision.

### B7 Truth-tree semantic zero impact

Fixed looks like:

- `thrust_systematic_impacts` and its caption make clear that zero measured
  binned impact is not proof of resolved truth semantics.
- Artifact and AN keep final thrust alpha_s blocked until branch semantics are
  documented.

Verification:

- Inspect regenerated plot/caption and `figure_captions.json`.
- Search artifact/AN for truth-semantics statements and confirm no text says
  or implies the semantic source is resolved solely because the curve is zero.

## Blockers Or Clarifying Questions

- No approval blocker for the plan itself.
- The only likely execution uncertainty is whether a machine-readable
  published thrust distribution can be recovered quickly enough from
  ALEPH/OPAL/Rivet/HEPData. The arbiter allows a documented failed recovery
  attempt if it cannot be recovered in this environment.

## Execution Progress Checkpoint

Redirect received before AN v3/typesetting work. This section records only
what has actually changed so far.

### Completed Or Partially Completed Changes

- Modified `phase4_inference/src/p4a_expected_thrust.py`.
  - Added reduced full-covariance stress-test chi2 serialization for each
    stress amplitude.
  - Kept diagonal stress chi2 as `diagonal_chi2` with
    `diagonal_chi2_role = diagnostic_only`.
  - Added per-stress pull RMS and overcoverage diagnostics, including dominant
    variance component and resolving-power interpretation.
  - Changed NNLS alternative-method primary pass/fail to use reduced
    statistical covariance independent of the correction-method outer product.
  - Retained the total-covariance NNLS comparison as
    `total_covariance_chi2_budget_diagnostic`.

- Ran `pixi run p4a-thrust` successfully once after the code change.
  - Regenerated `thrust_expected_result.json`, `thrust_validation.json`, and
    `thrust_systematics.json`.
  - Observed NNLS primary statistic: chi2 = 14.4399 for 9 dof, p = 0.1075.
  - Observed stress full-covariance p-values: 0.9522, 0.9493, 0.9430, 0.9212
    for 5%, 10%, 20%, and 50% stress amplitudes.
  - Observed stress pull RMS values: 0.5936, 0.5963, 0.6018, 0.6152.
  - Dominant stress variance component in all four cases:
    `correction_factor_uncertainty`.

- Modified `phase4_inference/src/plot_p4a_expected.py`.
  - Moved ALEPH labels to avoid top-label collisions in Phase 4a thrust plots.
  - Changed `thrust_stress_tests` to use full-covariance p-values in the plot.
  - Moved the stress-test legend away from the dashed threshold line.
  - Changed the truth-tree semantics legend/caption wording so the zero shift
    is visibly labelled as unresolved, not exculpatory.
  - At this checkpoint, `p4a-plots` still needs to be rerun and verified.

- Modified `phase4_inference/src/write_inference_expected_corrected_scope.py`.
  - Updated validation table generation to use NNLS `primary_chi2` and stress
    `full_covariance_chi2`.
  - Added stress pull-RMS/diagnostic table and overcoverage/resolving-power
    prose.
  - At this checkpoint, the artifact writer has not yet been rerun after this
    edit.

- Modified `phase4_inference/src/p4a_expected_status.py`.
  - Replaced the D-subset commitment tracker with D1-D21 structured entries
    containing `status_label`, `resolution_class`, `evidence_path`, and
    `summary`.
  - Added `published_thrust_reference_recovery.json` writer documenting the
    failed recovery path for a numerical published thrust overlay.

- Ran `pixi run p4a-status` successfully once after the code change.
  - Regenerated status/provenance/reference JSONs.
  - Wrote the new `published_thrust_reference_recovery.json`.

### Not Yet Completed

- `pixi run p4a-plots` has not yet been rerun after the plot code change.
- `pixi run p4a-artifact` and `pixi run p4a-check` have not yet been rerun
  after the writer/status-schema changes.
- AN v3 markdown, TeX, PDF, and page-count work has not started.
- No commits have been made yet in this fixer execution.

### Redirected Narrow Check Attempt

- Ran:
  `pixi run p4a-thrust && pixi run p4a-status && pixi run p4a-plots && pixi run p4a-artifact && pixi run p4a-check`.
- `p4a-thrust` passed and regenerated thrust result JSON.
- `p4a-status` passed and regenerated status/provenance/reference JSON.
- `p4a-plots` passed and regenerated Phase 4a thrust/readiness figures plus
  `figure_captions.json`.
- `p4a-artifact` failed before writing the artifact because
  `write_inference_expected_corrected_scope.py` still expected commitment
  values to be strings after `commitment_status_phase4a.json` became
  structured D1-D21 records. The exact failure was:
  `TypeError: sequence item 1: expected str instance, dict found`.
- Fix applied after the failure: update the artifact writer to render the
  structured D1-D21 rows as `Commitment`, `Class`, `Status`, and `Evidence`,
  and add a short published-thrust recovery section from
  `published_thrust_reference_recovery.json`.

### Narrow Checks Completed After Schema Fix

- Ran `pixi run p4a-artifact && pixi run p4a-check && pixi run lint-plots && git diff --check`.
- `p4a-artifact` passed and rewrote `INFERENCE_EXPECTED.md`.
- `p4a-check` passed the forbidden-result consistency check.
- `lint-plots` passed with no plotting violations in 19 files.
- `git diff --check` passed.
- A pixi-backed JSON check confirmed `commitment_status_phase4a.json` covers
  D1-D21 with no missing D labels.

### Remaining Work After Checkpoint

- Phase 2/3-sourced plot failures from the arbiter are not fixed in this
  checkpoint; only the Phase 4a thrust/readiness plot script and figures were
  regenerated.
- AN v3/typesetting/page-count work remains not started, per redirect.

## Execution Progress: Phase 2/3-Sourced Plot Fixes

- Modified `phase2_exploration/src/plot_exploration.py`.
  - Added a central-display ratio policy for `particle_multiplicity` so sparse
    low-multiplicity outliers do not dominate the ratio-panel range.
  - Updated captions for `aplanarity`, `charged_multiplicity`, and
    `particle_multiplicity` to quarantine poor data/MC agreement as diagnostic
    or blocker evidence rather than MC validation.
  - Used `mh.mpl_magic(..., soft_fail=True)` consistently, matching the Phase 3
    plotting pattern and avoiding hard failures from tight legends.

- Modified `phase3_selection/src/plot_hadronic_diagnostics.py`.
  - Replaced visible `passesAll` wording in archive-cutflow tick labels with
    publication-quality archive-selection wording.
  - Shortened ratio-panel label text to `Data/MC` with additional label padding
    for the affected charged-multiplicity ratio panels.
  - Shortened the N-1 threshold line so it no longer runs through the top
    experiment-label region.

- Modified `phase4_inference/src/plot_p4a_expected.py`.
  - Added a deterministic copy step for the seven Phase 2/3 diagnostic figures
    reviewed under the Phase 4a output directory. This ensures `pixi run
    p4a-plots` refreshes the Phase 4a copies after upstream plot tasks run.

- Ran:
  `pixi run p2-plots && pixi run p3-plots && pixi run p4a-plots && pixi run lint-plots && git diff --check`.
- Result: all commands passed. The first attempt at this group failed in
  `p2-plots` because the longer diagnostic legend title caused
  `mplhep` legend fitting to raise a runtime error; I shortened the title and
  kept the quarantine wording in captions and downstream AN text.

## Typesetting checkpoint diagnosis and AN v3 rebuild

The checkpoint failure was a build-path problem, not a substantive-note
content problem. The first v3 compile was launched outside the existing
Phase 4a typesetter pattern, so the postprocessing and later mechanical
TeX repair steps were applied from an inconsistent working directory. That
left a partial TeX state in which Tectonic reported a 5-page output with
undefined citation warnings and no acceptable `ANALYSIS_NOTE_4a_v3.pdf` in
the Phase 4a output directory.

The corrected rebuild followed the existing v2/typesetter pattern:

- Ran pandoc from `phase4_inference/4a_expected/outputs` on
  `ANALYSIS_NOTE_4a_v3.md`, with `pandoc-crossref`, `--citeproc`, the Phase
  4a preamble, numbering, and table of contents.
- Ran `phase4_inference/conventions/postprocess_tex.py` through
  `pixi run py` with an absolute input path.
- Applied the same table-caption repair required after postprocessing, again
  through `pixi run py` and an absolute `ANALYSIS_NOTE_4a_v3.tex` path so
  `pixi` working-directory behavior could not redirect the edit.
- Ran `pixi run tectonic --keep-logs ANALYSIS_NOTE_4a_v3.tex` from the
  output directory.

The rebuilt log records `Output written on ANALYSIS_NOTE_4a_v3.xdv (35
pages, 661928 bytes)`, and `ANALYSIS_NOTE_4a_v3.pdf` is present in
`phase4_inference/4a_expected/outputs`. A citation/cross-reference warning
search found no undefined citation or undefined reference diagnostics after
the rebuild. Remaining TeX diagnostics are overfull table boxes from wide
audit tables; they do not change the page-count or citation-resolution
status of the v3 fix.

Post-rebuild checks:

- `pixi run p4a-check` passed.
- `pixi run lint-plots` passed with no plotting violations in 19 files.
- `git diff --check` passed.

## Narrow v3 re-review fix: legend overlap and severe overfull hboxes

Compatibility limitation: the analysis instructions require subagents to use
`model: "opus"`, but this tool environment exposes no `opus` model selector.
This narrow fixer is proceeding with the inherited available model and records
the limitation here before the re-review fix execution.

Findings under repair:

- Category A: `thrust_systematic_impacts.png` legend collides with the ALEPH
  Open Simulation label and the plotted peak region. Fixed should mean the
  regenerated PNG/PDF have a readable experiment label, readable legend, and
  no text/data collision.
- Category B: `ANALYSIS_NOTE_4a_v3.log` has severe overfull hboxes from long
  audit/status strings. Fixed should mean the rebuilt log no longer contains
  the 203.98163 pt, 119.26463 pt, or repeated 47.1127 pt overfull entries
  identified by reviewers, while keeping page count above 30 and preserving
  resolved citations/references.

Minimum changes made:

- Shortened the visible `thrust_systematic_impacts` legend entry for the
  truth-tree semantic source while preserving the unresolved semantic blocker
  language in the figure caption and AN text.
- Reworded the affected AN v3 table cells from underscore-delimited machine
  keys into line-breakable table text, preserving the same status information.

Verification results:

- Ran `pixi run p4a-plots`; it regenerated the Phase 4a figures through the
  existing task. Visual inspection of
  `phase4_inference/4a_expected/outputs/figures/thrust_systematic_impacts.png`
  shows the legend in the upper-right whitespace, with no overlap with the
  ALEPH Open Simulation label or the early-bin correction-method peak.
- Rebuilt `ANALYSIS_NOTE_4a_v3.{tex,pdf,log}` from
  `ANALYSIS_NOTE_4a_v3.md` using pandoc, the Phase 4a postprocessor, the
  deterministic table-caption repair, and Tectonic. One attempted pandoc call
  using bare `pixi` failed because `pixi` was not on `PATH` in the output
  directory shell; reran successfully with `/sandbox/fake_home/.pixi/bin/pixi`.
- Page count remains above gate: `ANALYSIS_NOTE_4a_v3.log` records
  `Output written on ANALYSIS_NOTE_4a_v3.xdv (35 pages, 661736 bytes)`.
- Severe overfull hboxes from reviewer-flagged rows are gone. The strings
  `candidate_systematic_blocks_final_alpha_s_without_documentation`,
  `validation_only_not_added_to_total_covariance`,
  `correction_factor_uncertainty`, and `propagated_as_outer_product` no longer
  occur in the AN v3 markdown or TeX.
- Residual overfulls are small and unrelated to the reviewed rows:
  14.13042 pt in the compact one-row MC inventory table and 7.75351 pt in the
  conventions table. They do not affect readability of the fixed audit/status
  tables and are far below the previous 203.98163 pt, 119.26463 pt, and
  repeated 47.1127 pt failures.
- Citation/reference check: no undefined citation or undefined-reference
  diagnostics were found in the rebuilt log.
- Required checks passed: `pixi run p4a-check`, `pixi run lint-plots`, and
  `git diff --check`.

Neighborhood check:

- Confirmed the fixed AN strings are absent from both markdown and TeX.
- Confirmed the caption still carries the unresolved truth-tree semantic
  blocker language, so shortening the visible legend did not change the
  physics interpretation.
- No physics numbers changed, so numeric propagation was not applicable.

## Second narrow v3 layout fix: experiment-label/data collision

Compatibility limitation: the analysis instructions require subagents to use
`model: "opus"`, but this tool environment exposes no `opus` model selector.
This second narrow fixer is proceeding with the inherited available model and
records the limitation here before execution.

Finding under repair:

- Category A: in `thrust_systematic_impacts.png`, the orange
  correction-method peak and curve still occupy the same top-left region as
  the `ALEPH Open Simulation` experiment label. The legend placement is not the
  remaining issue; fixed should mean the regenerated image has clear separation
  among the experiment label, legend, and plotted curves.

Minimum change made:

- Updated only `phase4_inference/src/plot_p4a_expected.py`. The shared
  experiment-label helper now accepts the existing `mplhep` location code as an
  optional argument, and `plot_systematics` places the label above the axes
  with `loc=0` for this figure only. The legend wording, plotted values, and
  figure semantics are unchanged.

Verification results:

- Ran `pixi run p4a-plots`; it regenerated the figure set through the existing
  plot task. Visual inspection of the regenerated
  `thrust_systematic_impacts.png` shows `ALEPH Open Simulation` above the axes,
  the legend in the upper-right whitespace, and the plotted curves inside the
  axes with clear separation among label, legend, and data.
- Rebuilt `ANALYSIS_NOTE_4a_v3.pdf` and `ANALYSIS_NOTE_4a_v3.log` from the
  existing v3 TeX with Tectonic so the PDF embeds the updated figure PDF. The
  TeX source was unchanged because the markdown/prose and figure include path
  did not change.
- Page count remains above gate: `ANALYSIS_NOTE_4a_v3.log` records
  `Output written on ANALYSIS_NOTE_4a_v3.xdv (35 pages, 661736 bytes)`.
- Citation/reference check: no undefined citation or undefined-reference
  diagnostics were found in the rebuilt log. The only residual TeX warnings are
  the previously accepted small overfull hboxes, 14.13042 pt and 7.75351 pt.
- Required checks passed: `pixi run p4a-check`, `pixi run lint-plots`, and
  `git diff --check`.

Neighborhood check:

- Confirmed no legend wording, plotted systematic values, captions, or AN
  physics prose were changed. No numerical propagation was applicable.
