# Experiment Log

## 2026-05-25 UTC - Phase 4c reference-input hadronic executor plan

- Started the human-approved Phase 4c executor pass for the corresponding
  full-data reference-input hadronic check.
- Scope is limited to full archived-data selected-yield accounting at the
  three scan aggregates plus the published-reference ISR/Breit-Wigner
  model-plumbing closure. Strict independent ALEPH reproduction, v6 row-level
  mapping revival, D19 thrust, local lepton channels, local `R_l`,
  local `Gamma_l`, local `N_nu`, local alpha-s, and final physics-result
  claims remain blocked.
- Process limitation recorded: this API does not expose opus subagent
  spawning/model control or a dedicated Read tool; `rg` is unavailable. The
  executor proceeds directly with non-mutating shell reads and Pixi-managed
  commands, without lowering the review or scope standards.
- Wrote `phase4_inference/4c_observed/plan.md` and opened
  `phase4_inference/logs/executor_4c_reference_input_20260525T.md` before
  code edits.

## 2026-05-25 UTC - Ref. 41 covariance package boundary re-review

- Ran a fresh critical re-review of the post-ITERATE fix for Ref. 41
  covariance package recovery finding B1.
- Process limitation recorded: repository instructions require subagents and
  reviewers to use `model: "opus"`, but this API does not expose opus to the
  orchestrator/reviewer surface. This review cannot claim opus compliance, and
  standards were not softened.
- Tool limitation recorded: no dedicated Read tool is exposed in this
  interface, and `rg` is unavailable. Required context was read with
  non-mutating full-file shell fallbacks and pixi-managed structured JSON
  checks.
- Verified the six banned full extracted text/page derivatives are no longer
  git-tracked under
  `phase4_inference/input_recovery/outputs/ref41_covariance_package_20260525T`;
  fixed `derived_file_paths` contains 12 existing compact outputs and zero
  banned paths; the compact cache manifest points to `/tmp` cache paths and
  does not embed full extracted text/page JSON.
- Re-review verdict: PASS for the corrected Ref. 41 recovery evidence only.
  This does not authorize Phase 4b execution, 10 percent validation, AN/PDF
  update, human gate, Phase 4c, full unblinding, final fits, cross sections,
  event-shape/thrust path, local lepton results, local `R_l`, local
  `Gamma_l`, local `N_nu`, local alpha-s, alpha-s, or final alpha-s.

## 2026-05-25 UTC - Ref. 41 covariance package boundary fixer

- Used the fixer role definition from `/sandbox/work/jfc/src/agents/fixer.md`
  for review finding B1 on the Ref. 41 covariance-package recovery artifact.
- Model limitation: repository instructions require subagents to use
  `model: "opus"`, but this API does not expose opus to the orchestrator/fixer
  surface. This limitation is recorded explicitly here, in the fixer session
  log, and in the updated artifacts; standards were not softened because of it.
- Removed the six full extracted text/page derivative files from git tracking
  under `phase4_inference/input_recovery/outputs/ref41_covariance_package_20260525T/`.
  Added a compact non-repo cache manifest with `/tmp` cache paths, sizes, and
  checksums only, without embedding full extracted text or page JSON.
- Updated the recovery markdown, recovery JSON, and source manifest so repo
  outputs are limited to compact derived tables, inventories, manifests, and
  summaries. The conservative blocker status remains
  `ref41_published_fit_and_input_correlation_package_recovered_local_covariance_not_constructable`
  with `current_passes=false`; all authorization guards remain false.
- No Phase 4b execution, 10 percent validation, AN/PDF update, human gate,
  Phase 4c, full unblinding, final fit, cross-section derivation, local lepton
  result, local `R_l`, local `Gamma_l`, local `N_nu`, local alpha_s, alpha_s,
  or final alpha_s result was authorized or produced.
- Verification passed: `git ls-files` for the Ref. 41 package output no longer
  lists the six full extraction derivatives, the pixi-managed JSON guard
  passed the blocker/authorization/provenance/cache-boundary checks, and
  `git diff --check` passed.

## 2026-05-25 UTC - ISR activation build/benchmark continuation

- Continued the targeted Phase 4b input-recovery executor extension for the
  `isr_convoluted_fit_implementation` blocker.
- Process limitation recorded: repository instructions require subagents to
  use `model: "opus"`, but this API exposes no opus option or subagent model
  control. This execution cannot claim opus compliance and did not lower the
  evidence standard.
- Wrote
  `phase4_inference/input_recovery/plan_isr_activation_build_benchmark_20260525T.md`
  and maintained
  `phase4_inference/input_recovery/logs/executor_isr_activation_build_benchmark_20260525T.md`.
- License/access boundary check allowed temporary local non-redistributed
  unpack/build attempts under `/tmp` only. No third-party source or executable
  was committed or unpacked into the repository.
- Added a maintained pixi-managed Fortran compiler dependency with
  `pixi add fortran-compiler` and ran `pixi install`. `pixi.toml` now has
  `fortran-compiler = ">=1.11.0,<2"`; `pixi.lock` was resolved/updated on disk
  but is ignored by git in this repository.
- DIZET v6.45 built under pixi and its three shipped package self-tests passed
  exact diff against shipped outputs. ZFITTER v6.42 built under a conservative
  modern-gfortran retry, but exact diff against `original.log` failed with 15
  removed and 15 added lines, so it is build evidence only. TOPAZ0 v4.0 did
  not build; unresolved external routines remain after the skip-header retry.
- Wrote
  `phase4_inference/input_recovery/outputs/isr_activation_build_benchmark_20260525T.md`
  and matching JSON with status
  `partial_builds_dizet_selftest_pass_zfitter_diff_fail_topaz0_unbuilt` and
  `current_passes=false`.
- No local ALEPH data or Table 21 was used. No Phase 4b execution, 10 percent
  validation, AN/PDF update, local fit, cross-section result, human gate,
  Phase 4c, full unblinding, final hadronic lineshape result, event-shape path,
  local lepton result, local `R_l`/`Gamma_l`/`N_nu`, local alpha-s, or alpha-s
  result was produced or authorized.

## 2026-05-25 UTC - Phase 4b input-recovery readiness rollup refresh

- Executed a compact Phase 4b readiness/status aggregation refresh using the
  already reviewed 2026-05-25 off-peak acceptance and full-fit covariance
  blocker audits.
- Process limitation recorded: repository instructions require subagents to use
  `model: "opus"`, but this API exposes no opus option. This execution cannot
  claim opus compliance.
- Wrote
  `phase4_inference/4b_partial/plan_input_recovery_readiness_rollup_20260525T.md`
  before execution, then wrote
  `phase4_inference/4b_partial/outputs/PHASE4B_INPUT_RECOVERY_READINESS_ROLLUP_20260525T001341Z.md`
  and matching JSON under
  `phase4_inference/4b_partial/outputs/results/`.
- Updated `offpeak_acceptance_or_detector_mc` and `full_fit_covariance` to
  cite their 2026-05-25 reviewed artifacts/reviews. All six hadronic lineshape
  blockers remain non-passing, with statuses
  `blocked_exact_mapping_not_recovered`, `candidate_only_not_activated`,
  `still_blocked_near_peak_candidate_only`, `STILL BLOCKED`,
  `row_level_candidate_covariance_not_final_fit_covariance`, and
  `activation_plan_ready_not_implemented`.
- No Phase 4b 10 percent validation, AN/PDF update, local fit, cross-section
  derivation, human gate, Phase 4c, full unblinding, final hadronic lineshape
  result, event-shape path, local `R_l`, local `N_nu`, or alpha-s result was
  produced or authorized.

## 2026-05-24 UTC - Full-fit covariance source-recovery extension

- Executed a targeted Phase 4b executor extension for the
  `full_fit_covariance` blocker.
- Process limitation recorded: repository instructions require subagents to use
  `model: "opus"`, but this API exposes no opus option. This execution cannot
  claim opus compliance.
- Tool limitation recorded: no dedicated Read tool is exposed in this
  interface and `rg` is unavailable; required context was read with
  non-mutating full-file shell fallbacks.
- Wrote
  `phase4_inference/input_recovery/plan_full_covariance_extension_20260525T.md`
  before the audit, then wrote
  `phase4_inference/input_recovery/outputs/full_covariance_extension_20260525T000000Z.md`
  and matching JSON.
- Incorporated the orchestrator web triage as supporting negative/source
  existence evidence only: EP-99-104 and the LAPP activity report support the
  existence of ALEPH 99-086 / PHYSIC 99-033, but the actual covariance package
  or equivalent official covariance was not recovered.
- Read the newly present
  `phase4_inference/input_recovery/outputs/offpeak_acceptance_extension_20260525T000000Z.md`
  before validation; it keeps off-peak acceptance `STILL BLOCKED`.
- Verdict remains
  `row_level_candidate_covariance_not_final_fit_covariance` with
  `full_fit_covariance.current_passes=false`. EP-99-104 Tables 2/4/5/7/9
  remain preparation or candidate evidence only; Table 2 beam-energy convention,
  exact row mapping, correction/background/off-peak applicability, and final
  full covariance semantics remain unproven.
- No Phase 4b 10 percent validation, AN/PDF update, local fit, cross-section
  derivation, human gate, Phase 4c, full unblinding, final hadronic lineshape
  result, local `R_l`, local `N_nu`, or alpha-s result was produced or
  authorized.

## 2026-05-25 session label - Off-peak acceptance/detector-MC extension

- Executed a targeted Phase 4b input-recovery extension for the
  `offpeak_acceptance_or_detector_mc` blocker.
- Process limitation recorded: repository instructions require subagents to
  use `model: "opus"`, but this API exposes no opus option. This execution
  cannot claim opus compliance.
- Wrote
  `phase4_inference/input_recovery/plan_offpeak_acceptance_extension_20260525T.md`
  before evidence evaluation.
- Evaluated the required local artifacts, prior reviews, the Phase 4b
  readiness rollup, local `/sandbox/work/data` and `/sandbox/work/mc`
  inventories, and the orchestrator's public-web triage. No schema-matched
  off-peak compact detector-MC package or acceptance-vs-energy correction with
  uncertainty/covariance and selection-equivalence was recovered.
- Wrote
  `phase4_inference/input_recovery/outputs/offpeak_acceptance_extension_20260525T000000Z.md`
  and matching JSON. The blocker verdict remains `STILL BLOCKED` with
  `offpeak_acceptance_or_detector_mc.current_passes=false`.
- No Table 21 or selected-count residual inference was used. No Phase 4b 10
  percent validation, AN/PDF update, local fit, cross-section derivation,
  human gate, Phase 4c, full unblinding, final hadronic lineshape result,
  local `R_l`, local `N_nu`, or alpha-s result was produced or authorized.

## 2026-05-24 UTC - Phase 4a v5 provenance-label fixer start

- Started from `/sandbox/work/jfc/src/agents/fixer.md` for Phase 4a v5
  physics review Category A A1.
- Process limitation: repository instructions require subagents with
  `model: "opus"`, but this execution interface exposes no opus/model
  override. This fixer uses the inherited available model, as requested by the
  user.
- Tooling limitation: this interface exposes no dedicated Read tool, and `rg`
  is not installed locally. Required context was read with non-mutating
  full-file shell fallbacks.
- Restated finding: the machine-readable status JSON already uses the exact
  Phase 1 scope-reopen provenance labels, but the v5 analysis-note markdown,
  TeX, and PDF still carried stale prose labels in provenance ledgers.
- Minimum fix scope: update only the v5 analysis-note provenance ledger/table
  labels and adjacent provenance-policy prose, then rebuild the v5 TeX/PDF
  package without changing physics conclusions or numerical results.

## 2026-05-24 UTC - Phase 4a v5 provenance-label fixer verification

- Updated `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v5.md` so
  the data inventory, input-provenance contract, scan-group provenance table,
  published-input reference rows, and adjacent provenance-policy prose use only
  `measured_from_archived_data`, `measured_from_MC`,
  `published_external_input`, or `theory_input`.
- Rebuilt `ANALYSIS_NOTE_4a_v5.tex` and `ANALYSIS_NOTE_4a_v5.pdf` from the
  fixed markdown through the Phase 4a pandoc/postprocess/tectonic path,
  preserving the v5 filenames.
- No physics numbers, conclusions, status JSON values, or authorization guards
  were changed.
- Verification passed: provenance label check for markdown and normalized TeX,
  `pixi run p4a-scope-reopen-check`, `pixi run p4a-check`,
  `pixi run lint-plots`, TeX log check for unresolved refs/citations, literal
  `??`, overfull hboxes, and fatal errors, PDF header check, `git diff
  --check`, and `git diff --cached --check`.

## 2026-05-24 UTC - Phase 4a scope-reopen status extension start

- Executor role started from `/sandbox/work/jfc/src/agents/executor.md` for a
  revised Phase 4a expected-results/status extension after the reviewed Phase 1
  scope-reopen and reviewed Phase 3 scope-reopen handoff.
- Process limitation: repository instructions require subagents with
  `model: "opus"`, but this execution interface exposes no opus/model
  override. This pass proceeds with the inherited available model, as requested
  by the user.
- Tooling limitation: no dedicated Read tool is exposed in this interface;
  required context was read with non-mutating full-file shell fallbacks, and
  `rg` is unavailable locally.
- Wrote
  `phase4_inference/4a_expected/plan_scope_reopen_20260524T.md` before
  implementation edits.
- Scope guard: the Phase 3 handoff already shows the hadronic lineshape
  blocker path remains unresolved, so this pass will produce a rigorous
  Phase 4a status/update package rather than attempting or authorizing a
  final fit. Human gate, Phase 4c, full unblinding, final hadronic lineshape
  parameters, local lepton/`R_l`/`Gamma_l`/`N_nu`, alpha-s, D19 thrust, and
  replacement event-shape results remain unauthorized.

## 2026-05-24 UTC - Phase 4a scope-reopen status extension implementation

- Added the scoped Phase 4a status generator and checker:
  `phase4_inference/src/p4a_scope_reopen_status.py` and
  `phase4_inference/src/check_p4a_scope_reopen_status.py`.
- Generated a non-destructive primary artifact,
  `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED_SCOPE_REOPEN_20260524T.md`,
  plus machine-readable status,
  `phase4_inference/4a_expected/outputs/results/phase4a_scope_reopen_status_20260524T.json`.
- The generated status package keeps
  `human_gate_package_ready=false`, `phase4c_authorized=false`,
  `final_results_authorized=false`, and `full_unblinding_performed=false`.
- The package records all six hadronic lineshape blockers as non-passing,
  preserves D19 as `unsupported_downscope_required`, keeps D22 support-only
  with `approved_for_phase4a=false`, and records Table 21 as validation-only.
- Updated `pixi.toml` with a scoped `p4a-scope-reopen` chain and appended a
  non-destructive Phase 4a scope-reopen note to `COMMITMENTS.md` without
  marking any active blocker resolved.

## 2026-05-24 UTC - Phase 4a scope-reopen status extension verification

- Verification passed: `pixi run p4a-scope-reopen`, `pixi run p4a-check`,
  `pixi run lint-plots`, Pixi-managed `py_compile` for the two new scripts,
  Pixi-managed JSON validation for
  `phase4a_scope_reopen_status_20260524T.json`, and `git diff --check`.
- No figures were added. The status-extension package is intentionally
  machine-readable blocker/status evidence only.
- Final status before commit remains blocked: human gate is not ready,
  Phase 4c is not authorized, full unblinding has not been performed, final
  results are not authorized, D19 remains `unsupported_downscope_required`,
  and D22 remains support-only with `approved_for_phase4a=false`.

## 2026-05-24T17:54:53Z - Phase 4b v6 review-iteration fixer start

- Started from `/sandbox/work/jfc/src/agents/fixer.md` for the Phase 4b v6
  review findings A1, B1, and B2.
- Process limitation: repository instructions require subagents to run with
  `model: "opus"`, but this tool exposes no opus model override. This fixer
  uses the inherited model and records the limitation in
  `phase4_inference/logs/fixer_4b_v6_iterate_20260524T.md`.
- Tooling limitation: this interface exposes no dedicated Read tool. Required
  context was read with Pixi-managed complete-file reads as the fallback,
  avoiding chunked `cat`, `sed`, `head`, and `tail` reads.
- Scope guard: this iteration is limited to plot presentation, stale
  status-source wording/fields, citations, regenerated v6 artifacts, and
  checks. It does not promote any diagnostic to a result, authorize the human
  gate, authorize Phase 4c, or revive D19.

## 2026-05-24T18:05:00Z - Phase 4b v6 review-iteration fixer verification

- Resolved A1 by mapping blocker criteria to explicit display labels and
  moving the blocker-matrix legend outside the heatmap data region. Regenerated
  `hadronic_lineshape_v6_blocker_matrix.{pdf,png}` through the v6 plot task and
  visually inspected the PNG.
- Resolved B1 by adding versioned
  `phase4_inference/4b_partial/outputs/results/partial_commitment_status_v6.json`
  and checker coverage. D8 now distinguishes the reduced non-final toy-fit
  diagnostic from a final hadronic lineshape fit, while the v6 note now names
  only `hadronic_lineshape_gate_v6_status.json` as the v6 blocker authority.
- Resolved B2 by adding direct citations using existing bibliography keys only.
  No exact separate BibTeX key for ALEPH Ref. 41 is present, so the note cites
  the ALEPH zedometry source and upstream covariance artifact trail instead of
  fabricating a source.
- Rebuilt `ANALYSIS_NOTE_4b_v6.{tex,pdf,log}` with Pixi-managed pandoc,
  postprocess, deterministic TeX table repairs, and Tectonic. Final log grep
  found no undefined-reference, citation, warning, error, or overfull/underfull
  diagnostics.
- Verification passed: `pixi run p4b-hadronic-lineshape-gate-v6`, `pixi run
  p4b-hadronic-lineshape-plots-v6`, `pixi run p4b-check`, `pixi run
  p4a-check`, `pixi run lint-plots`, citation-key sanity, PDF/PNG smoke check,
  and final log diagnostics.
- Human gate remains blocked and Phase 4c remains unauthorized.

## 2026-05-24T16:49:46Z - Phase 4b v6 hadronic-lineshape gate plan

- Started the next Phase 4b executor pass as a v6 hadronic-lineshape gate
  continuation, not Phase 4c.
- Process limitation: repository instructions require all analysis subagents
  to run with `model: "opus"`, but this tool exposes no opus/model override.
  This pass uses the inherited model available in the current interface and
  records the limitation in
  `phase4_inference/logs/executor_4b_v6_hadronic_gate_20260524T.md`.
- Tooling limitation: no dedicated Read tool is exposed in this interface.
  Required context was read with non-mutating full-file shell fallbacks and
  Pixi-managed structured JSON inspection; `rg` is unavailable locally.
- Wrote the plan artifact
  `phase4_inference/4b_partial/hadronic_lineshape_v6_plan.md` before any
  analysis code, results, figures, AN updates, or commits.
- Planned route: add row-level twelve-point diagnostics, generated-before
  denominator semantics audit, row-level candidate covariance, and a reduced
  non-final fit/downscope decision package. Human gate remains blocked and
  Phase 4c remains unauthorized unless a later reviewed v6 package explicitly
  clears all blockers.

## 2026-05-24 UTC - Phase 4b v5 covariance plot fixer start

- Fixer role started from `agents/fixer.md` for the Phase 4b v5 critical and
  plot-validation Category A findings on
  `candidate_hadronic_covariance_correlation.{pdf,png}`.
- Process limitation: repository instructions require subagents to run with
  `model: "opus"`, but this interface exposes no opus/model override. This
  fixer proceeds under the inherited model and records the limitation in
  `phase4_inference/logs/fixer_phase4b_v5_plot_fix_20260524T.md`.
- Tooling limitation: no dedicated Read tool is exposed in this interface, so
  full-file shell reads were used as the available fallback. `rg` is
  unavailable locally, so scoped searches used `grep`.
- Planned minimum effective fix: change only the covariance plotting function
  to render publication-quality scan-group labels, scan-group aggregate axis
  labels, and an approved mplhep colorbar helper; regenerate the affected
  figure and re-run the requested Phase 4b/4a/plot checks.

## 2026-05-24 UTC - Phase 4b v5 covariance plot fixer completion

- Resolved the blocking covariance-plot findings by changing
  `phase4_inference/src/plot_p4b_hadronic_lineshape_gate.py` only in the
  covariance plotting function: raw scan identifiers now render as `Low scan`,
  `Peak`, and `High scan`; both axes now say `Scan-group aggregate`; and the
  colorbar uses `mh.utils.make_square_add_cbar(ax)`.
- Regenerated
  `phase4_inference/4b_partial/outputs/figures/candidate_hadronic_covariance_correlation.{pdf,png}`
  with `pixi run p4b-hadronic-lineshape-plots`. Non-target PDF rewrites from
  the whole-script plot task were restored to keep the fix scoped.
- Recompiled
  `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v5.pdf` with
  Pixi-managed Tectonic so the embedded figure is current.
- Propagation: not applicable. The fix changed only figure rendering; no
  machine-readable numerical result, caption text, or AN prose number changed.
- Verification passed: `pixi run p4b-check`, `pixi run p4a-check`,
  `pixi run lint-plots`, and `git diff --check`.
- Human gate remains blocked and Phase 4c remains unauthorized.

## 2026-05-24T15:14:40Z - Phase 4b hadronic-lineshape gate executor start

- Executor role started from `/sandbox/work/jfc/src/agents/executor.md` for a
  Phase 4b hadronic-lineshape continuation beyond the previous status-only
  package.
- Process limitation: repository instructions require all analysis subagents
  to run with `model: "opus"`, but this spawn interface exposes no opus/model
  override. This pass proceeds under the inherited model and records the
  limitation in
  `phase4_inference/logs/executor_phase4b_hadronic_lineshape_gate_20260524T.md`.
- Tooling limitation: no dedicated Read tool is exposed in this interface and
  `rg` is unavailable locally; complete-file shell reads and Pixi-managed
  Python inspection are used as fallbacks.
- Wrote the required plan artifact
  `phase4_inference/4b_partial/hadronic_lineshape_plan.md` before
  implementation edits.
- Scope guard: this pass may produce candidate 10 percent hadronic
  cross-section inputs, covariance diagnostics, and a non-final fit
  diagnostic. It will not fabricate local leptonic channels, local `R_l`,
  local `N_nu`, local alpha-s, revive D19 thrust, derive luminosity from
  counts, tune to ALEPH Table 21, produce Phase 4c full-data outputs, or quote
  final local `M_Z`, `Gamma_Z`, or `sigma0_had`.

## 2026-05-24T15:29:45Z - Phase 4b hadronic-lineshape gate executor completion

- Implemented the Phase 4b hadronic-lineshape gate attempt with row-level
  fixed-seed 10 percent candidate cross-section inputs for the 12
  archived-data-assigned ALEPH Table 4 rows.
- Added candidate raw, published charged-track, published calorimeter, and
  local aftercut-retention correction scenarios. All non-raw corrections
  remain candidate-only; no Table 21 agreement, archive fraction, or
  count-derived luminosity is used.
- Built candidate covariance with selected-count statistics, published
  luminosity statistical errors where available, and candidate
  correction/background terms. The final fit covariance remains incomplete.
- Added a toy Lorentzian diagnostic fit for plumbing only. It is explicitly
  not a ZFITTER-equivalent ISR-convoluted Breit-Wigner and does not authorize
  final local `M_Z`, `Gamma_Z`, or `sigma0_had`.
- Produced `HADRONIC_LINESHAPE_GATE.md`, new JSON/CSV outputs under
  `phase4_inference/4b_partial/outputs/results/`, and three PDF/PNG figures
  under `phase4_inference/4b_partial/outputs/figures/`.
- Updated `INFERENCE_PARTIAL.md`, `pixi.toml`, and `p4b-check` so the new
  gate attempt is reproducible and guarded.
- Human gate remains blocked. Remaining blockers are exact period/luminosity
  denominator mapping, correction/background applicability, full
  generated-to-selected efficiency semantics, off-peak acceptance or detector
  MC, full fit covariance, and ISR-convoluted final fit implementation.
- Verification passed: `pixi run p4b-hadronic-lineshape-gate`, `pixi run
  p4b-hadronic-lineshape-plots`, `pixi run p4b`, `pixi run p4b-check`,
  `pixi run p4a-check`, `pixi run lint-plots`, and `git diff --check`.

## 2026-05-24T14:44Z - Phase 4b v4 status note writer

- Started from `/sandbox/work/jfc/src/agents/note_writer.md` and wrote the
  required plan in
  `phase4_inference/logs/note_writer_4b_v4_status_20260524T.md` before
  drafting note text.
- Process limitation: repository instructions require `model: "opus"` for
  analysis subagents, but this spawn interface exposes no model override.
  This limitation is recorded in the session log.
- Wrote
  `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v4.md` as a
  status-only Phase 4b note after the Phase 4a v4 preparation PASS and the
  Phase 4b hadronic status guard. It is not a human-gate approval package and
  does not authorize Phase 4c or full unblinding.
- The note quotes the fixed-seed 10 percent hadronic split/yield check only as
  mechanics validation, preserves D19 as `unsupported_downscope_required`
  legacy audit history, and quotes no final local `M_Z`, `Gamma_Z`,
  `sigma0_had`, local lepton, local `R_l`, local `N_nu`, or alpha-s result.
- Verification passed: figure-reference existence check, `pixi run
  p4b-check`, and `git diff --check`.

## 2026-05-24T14:29:17Z - Phase 4b hadronic-scope executor start

- Executor role started from `/sandbox/work/jfc/src/agents/executor.md` for
  Phase 4b after the Phase 4a v4 PASS boundary.
- Process limitation: repository instructions require all analysis subagents
  to run with `model: "opus"`, but this spawn interface exposes no opus/model
  override. This executor proceeds under the inherited model and records the
  limitation in
  `phase4_inference/logs/executor_phase4b_hadronic_scope_20260524T.md`.
- Tooling limitation: no dedicated Read tool is exposed in this interface;
  complete-file shell reads were used as the available fallback, and all
  analysis execution will use pixi.
- Wrote the required updated plan artifact
  `phase4_inference/4b_partial/plan.md` before implementation edits.
- Current scope guard: the valid Phase 4b output can only be a hadronic
  preparation/status package using the fixed-seed 10 percent split/yield
  diagnostics. D19 thrust remains `unsupported_downscope_required`; final
  local `M_Z`, `Gamma_Z`, `sigma0_had`, local lepton quantities, local
  `R_l`, local `N_nu`, local alpha_s, Phase 4c, and full unblinding remain
  unauthorized.

## 2026-05-24T14:37:20Z - Phase 4b hadronic-scope executor completion

- Added `phase4_inference/src/p4b_hadronic_scope_status.py`,
  `phase4_inference/4b_partial/outputs/results/hadronic_phase4b_scope_status.json`,
  and the `p4b-hadronic-status` pixi task.
- Updated `phase4_inference/4b_partial/outputs/INFERENCE_PARTIAL.md` to be a
  current-scope blocked/status-only hadronic-preparation artifact. It records
  the fixed-seed 10 percent selected-yield validation as valid mechanics only
  and does not ask for human-gate approval.
- Updated `phase4_inference/src/check_partial_artifact.py` so `pixi run
  p4b-check` enforces the hadronic status guard, false human-gate/Phase
  4c/final-result booleans, D19 downscope, and blocked local lepton/`R_l`/
  `N_nu`/alpha_s branches.
- Verification passed: `pixi run p4b-hadronic-status`, `pixi run p4b`,
  `pixi run p4b-check`, `pixi run p4a-check`, `pixi run lint-plots`, and
  `git diff --check`.

## 2026-05-24 UTC - Phase 4a v4 plot re-validation fixer iteration 2

- Fixer role started from `/sandbox/work/jfc/src/agents/fixer.md` for the
  three Category A plot-quality findings in
  `phase4_inference/4a_expected/review/validation/analysis_note_4a_v4_plot_rereview_20260524T.md`.
- Process limitation: repository instructions require subagents to run as
  `model: "opus"`, but this spawn interface exposes no opus/model override.
  This fixer proceeded under the inherited model and records the limitation in
  `phase4_inference/logs/fixer_4a_v4_plot_iteration2_20260524T.md`.
- Tooling limitation: no dedicated Read tool is exposed and `rg` is
  unavailable; complete-file shell fallbacks were used for required context,
  and all analysis execution will use pixi.
- Planned minimum effective fix: replace raw visible legend labels in the
  detector-cascade and response-semantics diagnostic plots, make the
  covariance-source threshold legend readable, regenerate the affected Phase
  4a expected figures, and run the required plot/artifact checks.
- Scope guard: no final `M_Z`, `Gamma_Z`, `sigma0_had`, local
  lepton-channel results, local `R_l`, local `N_nu`, unsupported `alpha_s`,
  or D19 observed/full-result paths are changed or revived.
- Completed the targeted display fixes in
  `phase4_inference/src/plot_p4a_expected.py`: detector-cascade partition
  identifiers now render as publication labels, response-semantics branch
  labels now render as reader-facing descriptions, and the covariance-source
  threshold legend now has an opaque frame.
- Regenerated plots with `pixi run p4a-plots`; restored non-target figure
  changes from the whole-script regeneration so the retained figure changes
  are limited to the three requested figure pairs.
- Verification passed: `pixi run lint-plots`, `pixi run p4a-check`, visual
  inspection of the three affected PNGs, and `git diff --check`.

## 2026-05-24 UTC - Hadronic correction/off-peak phase-transition guard fixer

- Fixer role started from `/sandbox/work/jfc/src/agents/fixer.md` for the
  Category B finding in
  `phase4_inference/4a_expected/review/constructive/hadronic_correction_offpeak_constructive_review_20260524T.md`.
- Process limitation: repository instructions request subagents with
  `model: "opus"`, but this spawn interface exposes no opus override. This
  fixer proceeded under the inherited model and records the limitation in
  `phase4_inference/logs/fixer_hadronic_correction_offpeak_guards_20260524T.md`.
- Planned minimum effective fix: add matching `phase_transition_guards`
  booleans to the generated correction/background and off-peak contracts,
  render explicit markdown guard language, and enforce both in `p4a-check`.
- Implemented the guard in both generators and regenerated
  `HADRONIC_CORRECTION_CONTRACT.md`,
  `hadronic_correction_contract.json`, `HADRONIC_OFFPEAK_ACCEPTANCE.md`, and
  `hadronic_offpeak_acceptance.json`. The guard preserves the blocked status:
  source preparation only is true; Phase 4b, Phase 4c, human-gate package,
  unblinding, and final results are all false/not authorized.
- Updated `p4a-check` to require the exact JSON guard object and corresponding
  markdown phrases for both contracts.
- Neighborhood check: existing no-final-result, inactive-correction,
  anti-tautology, and forbidden-result scans for both contracts remain active
  in `p4a-check`.
- Verification passed: `pixi run py -m py_compile
  phase4_inference/src/p4a_hadronic_correction_contract.py
  phase4_inference/src/p4a_hadronic_offpeak_acceptance.py
  phase4_inference/src/check_expected_artifact.py`, `pixi run
  p4a-hadronic-correction-contract`, `pixi run
  p4a-hadronic-offpeak-acceptance`, JSON validation for both generated
  payloads, `pixi run p4a-check`, `pixi run p4b-check`, and
  `git diff --check`.

## 2026-05-24 UTC - Hadronic correction/off-peak contract integration fixer

- Fixer role started from `/sandbox/work/jfc/src/agents/fixer.md` to integrate
  the newly committed Phase 4a hadronic correction/background and off-peak
  acceptance contracts into the reproducibility chain and expected-artifact
  checker.
- Process limitation: repository instructions request analysis subagents with
  `model: "opus"`, but this spawn interface exposes no opus model override.
  This fixer proceeded under the inherited model and records the limitation in
  `phase4_inference/logs/fixer_hadronic_correction_offpeak_integration_20260524T.md`.
- Added named pixi tasks `p4a-hadronic-correction-contract` and
  `p4a-hadronic-offpeak-acceptance`; wired both into `p4a` and `all` after the
  existing hadronic ISR/covariance diagnostics and before
  `write_hadronic_continuation.py`/`check_expected_artifact.py`.
- Updated `phase4_inference/src/check_expected_artifact.py` to require both
  markdown and JSON contract artifacts, verify the correction contract remains
  candidate-only/non-final/blocked, verify the off-peak contract remains
  peak-only or missing schema-matched off-peak MC/non-final/blocked, enforce
  anti-tautology guards against Table 21/archive-fraction/luminosity
  derivations, scan both markdown files for forbidden final result claims, and
  require blocked-status markdown phrases.
- Verification passed: `pixi run py -m py_compile
  phase4_inference/src/check_expected_artifact.py`, `pixi run
  p4a-hadronic-correction-contract`, `pixi run
  p4a-hadronic-offpeak-acceptance`, `pixi run p4a-check`, `pixi run
  p4b-check`, and `git diff --check`. Regeneration changed only JSON
  `created_utc` fields, which were restored to keep the fix in the requested
  write scope.

## 2026-05-24 UTC - Phase 4a hadronic covariance-contract executor start

- Started a targeted executor pass for the hadronic-only lineshape covariance
  contract/preparation branch. The goal is to reduce the active
  beam-energy, luminosity, correction, and statistical covariance blocker only
  as far as recovered sources allow, without producing final fit covariance or
  final physics results.
- Process limitation: repository instructions require subagents to run as
  `model: "opus"`, but this spawn interface exposes no opus override. This
  pass proceeds under the inherited model and records the limitation in
  `phase4_inference/4a_expected/plan_hadronic_covariance.md`,
  `phase4_inference/logs/executor_hadronic_covariance_20260524T.md`, this
  experiment log, and the final response.
- Tooling limitation: no dedicated Read tool is exposed in this session, and
  `rg` is unavailable. Local inspection uses available shell fallbacks and
  `pixi run py ...` for script execution.
- Wrote the required plan artifact
  `phase4_inference/4a_expected/plan_hadronic_covariance.md` before code or
  final covariance-contract artifacts.
- Added `phase4_inference/src/p4a_hadronic_covariance_contract.py` and the
  pixi task `p4a-hadronic-covariance-contract`. The task is included in the
  active `p4a` and `all` chains.
- Produced
  `phase4_inference/4a_expected/outputs/hadronic_covariance_contract.json` and
  `phase4_inference/4a_expected/outputs/HADRONIC_COVARIANCE_CONTRACT.md`.
  Contract status is `partial_covariance_contract_recovered_not_fit_ready`;
  selected-count statistics, Table 4 luminosity statistics, and Table 5/7
  luminosity systematic period covariance are active for preparation only.
  Beam-energy covariance remains inactive because the Table 2 convention is
  ambiguous, and correction/background covariance plus Ref. 41 remain missing
  for final fitting.
- Verification passed: `pixi run p4a-hadronic-covariance-contract`,
  `pixi run py -m json.tool
  phase4_inference/4a_expected/outputs/hadronic_covariance_contract.json`,
  `pixi run p4a-check`, `pixi run p4b-check`, and `git diff --check`.

## 2026-05-24 UTC - Run-period public source-recovery executor

- Started a focused executor-style source-recovery pass for the ALEPH
  hadronic lineshape blocker: official period/run mapping, luminosity
  denominators, prescale/subsample/archive semantics, and hadronic correction
  applicability.
- Process limitation: repository instructions require subagents to run with
  `model: "opus"`, but this execution interface exposes no opus model
  override. This pass proceeds under the inherited model and records the
  limitation in
  `phase4_inference/logs/executor_run_period_sources_20260524T.md`.
- Tooling limitation: no dedicated Read tool is exposed and `rg` is
  unavailable, so local file reads/searches use shell fallbacks.
- Wrote the required plan artifact
  `phase4_inference/input_recovery/plan_run_period_sources.md` before primary
  source-recovery artifact content.
- Recovered partial public source context from the 2024 ALEPH-to-EDM4hep
  DPHEP slide deck: limited 1995 low/peak/high run ranges and CLAS 16
  hadronic-cut context. Classified as partial context only because it does not
  define full Table 4 mapping, local archive denominator semantics, sampling
  fractions, or covariance.
- Rechecked ALEPH Ref. 41 URL variants for ALEPH 99-086 / PHYSIC 99-033; the
  targets still redirect to `aleph.web.cern.ch` and return HTTP 403. The
  complementary covariance/source package remains unrecovered.
- Wrote
  `phase4_inference/input_recovery/outputs/run_period_source_recovery.md` and
  `phase4_inference/input_recovery/outputs/run_period_source_recovery.json`.
  Executive status is `partial_source_found`; no source unblocks final
  hadronic cross sections or lineshape parameters.
- Verification passed: JSON validation with `pixi run py -m json.tool
  phase4_inference/input_recovery/outputs/run_period_source_recovery.json` and
  `git diff --check`. No scripts or figures were added.

## 2026-05-24 UTC - Phase 4a hadronic period-mapping executor

- Started a targeted Phase 4a executor pass for the corrected-scope ALEPH
  hadronic lineshape branch, focused on local period mapping and denominator
  semantics.
- Repository instructions require analysis subagents to run as
  `model: "opus"`, but this execution interface exposes no opus model
  override. The executor proceeded under the inherited model and recorded the
  limitation in
  `phase4_inference/logs/executor_hadronic_period_mapping_20260524T.md`.
- No dedicated Read tool is exposed in this session. Complete-file local shell
  reads were used as the available fallback; `rg` is unavailable, so
  `find`/`grep` fallbacks were used for local discovery/search.
- Wrote the required plan artifact
  `phase4_inference/4a_expected/hadronic_period_mapping_plan.md` before source
  edits.
- Added `phase4_inference/src/p4a_hadronic_period_mapping.py` and
  `phase4_inference/src/plot_p4a_hadronic_period_mapping.py`, plus the pixi
  task `p4a-hadronic-period-mapping`. The task now participates in the active
  `p4a` and `all` chains, and `p4a-check` guards
  `HADRONIC_PERIOD_MAPPING.md`.
- Produced
  `phase4_inference/4a_expected/outputs/hadronic_period_mapping_diagnostics.json`,
  `.csv`, `HADRONIC_PERIOD_MAPPING.md`, and
  `figures/hadronic_period_mapping_archive_fraction.{pdf,png}`.
- Diagnostic conclusion:
  `possible_groupwise_archive_fraction_hypothesis_requires_source_validation`.
  The local files contain `RunNo` and `EventNo`, but no branch proving an
  ALEPH Table 4 period label, luminosity denominator, prescale correction, or
  archive subsampling fraction. Independent-row implied archive fractions have
  global mean 0.8282 and coefficient of variation 0.2044; low-scan and
  high-scan groups are more stable but remain diagnostic hypotheses requiring
  source validation, not corrections or fit inputs.
- Verification passed: `pixi run p4a-hadronic-period-mapping`,
  `pixi run p4a-check`, `pixi run p4b-check`, `pixi run lint-plots`, and
  `git diff --check`. `pixi run d19-thrust-downstream-gate` failed as expected
  with `D19 unsupported_downscope_required`.

## 2026-05-24 UTC - Phase 4a hadronic applicability executor start

- Started a targeted Phase 4a executor pass for the corrected-scope ALEPH
  hadronic lineshape branch.
- Repository instructions require subagents to run as `model: "opus"`, but
  this execution interface exposes no opus model override. The executor
  proceeds under the inherited model and records the limitation in
  `phase4_inference/logs/executor_hadronic_applicability_20260524T.md`.
- No dedicated Read tool is exposed in this session. Complete-file local reads
  were used as fallback without chunk-limited `cat`/`sed`/`head`/`tail`
  inspection patterns.
- Wrote the plan artifact
  `phase4_inference/4a_expected/hadronic_applicability_plan.md` before source
  edits. Scope is diagnostic only: no final `M_Z`, `Gamma_Z`, `sigma0_had`,
  local lepton-channel quantities, local `R_l`, local `N_nu`, local
  `R_l` alpha_s, or D19 thrust continuation will be quoted.

## 2026-05-24 UTC - Phase 4a hadronic applicability diagnostic

- Added a non-final local applicability diagnostic for hadronic cross-section
  inputs. Outputs are
  `phase4_inference/4a_expected/outputs/hadronic_applicability_diagnostics.json`,
  `.csv`, `HADRONIC_APPLICABILITY.md`, and
  `figures/hadronic_applicability_cross_sections.{pdf,png}`.
- The diagnostic uses ALEPH Table 21 only as an external validation/reference
  target. No luminosity, efficiency, background, or scale factor is calibrated
  from the published cross sections.
- Result: `no_local_candidate_clears_semantic_review`. The
  generated-before-to-selected MC candidate is closest by mean ratio to Table
  21 (1.1032) but fails the diagonal pull diagnostic, so no blocker is
  removed.
- Published ALEPH Table 9 charged-track/calorimeter correction candidates were
  not applied to the local rate because the compact aftercut archive
  denominator is not proven to match ALEPH's official generated-to-selected
  denominator.
- Verification passed: `pixi run p4a-hadronic-applicability`,
  `pixi run p4a-check`, `pixi run p4b-check`, `pixi run lint-plots`, and
  `git diff --check`. The intentional D19 gate still fails with
  `unsupported_downscope_required`.

## 2026-05-24 UTC - Hadronic correction-candidate provenance fixer

- Fixer role started from `agents/fixer.md` for the targeted Phase 4a
  Category B review finding in
  `phase4_inference/4a_expected/review/critical/hadronic_corrections_critical_review_20260524T.md`.
- Process limitation: repository instructions require analysis subagents to
  run as `model: "opus"`, but this execution tool exposes no opus selector.
  This fixer proceeded under the inherited model and records the limitation in
  `phase4_inference/logs/fixer_hadronic_corrections_provenance_20260524T.md`.
- Changed only the row-level `acceptance` provenance emitted by
  `phase4_inference/src/p4a_hadronic_continuation.py` from
  `measured_from_MC` to `published_external_input`, matching the ALEPH
  published off-peak evidence contract while preserving the
  `published_offpeak_evidence_available_not_local_correction` blocker.
- Regenerated the hadronic continuation outputs with `pixi run
  p4a-hadronic-continuation` and `pixi run p4a-hadronic-artifact`.
  Verification passed: structured provenance/status check, `pixi run
  p4a-check`, `pixi run p4b-check`, and `git diff --check`. The D19
  downstream gate still intentionally fails with `D19
  unsupported_downscope_required`.

## 2026-05-24 UTC - Hadronic continuation plot/provenance fixer

- Fixer role started from `/sandbox/work/jfc/src/agents/fixer.md` for the
  corrected-scope Phase 4 hadronic continuation review iteration.
- Process limitation: repository instructions require subagents to run as
  `model: "opus"`, but this execution tool exposes no opus selector. This
  fixer proceeds under the inherited model and records the limitation in
  `phase4_inference/logs/fixer_hadronic_continuation_plots_20260524T.md`.
- Tooling limitation: no dedicated Read tool is exposed in this session, so
  complete-file local reads were used as fallback. One discovery command used
  `head` while locating `theory_input` occurrences; no analysis content was
  edited from that truncated output.
- Approved scope: repair two plot-layout issues and mirror the `theory_input`
  provenance class in the hadronic continuation prose table. No physics
  methods, numerical event counts, branch status logic, D19 status,
  full-data/unblinding status, local lepton quantities, count-derived
  luminosities, or final hadronic fit results will be changed.
- Completed the targeted source fixes: Phase 4a hadronic readiness now places
  the ALEPH label above the axes; Phase 4b whitened-residual plots no longer
  draw the redundant legend in the mplhep label band; the generated hadronic
  continuation addendum includes the `theory_input` provenance row.
- Regenerated the affected artifacts with `pixi run p4a-plots`,
  `pixi run p4b-plots`, and `pixi run p4a-hadronic-artifact`.
  Verification passed: `pixi run p4a-check`, `pixi run p4b-check`,
  `pixi run lint-plots`, and `git diff --check`. The intentional D19 gate
  still exits nonzero with `D19 unsupported_downscope_required: downstream
  Phase 4 rerun is blocked by the Phase 3 gate`.

## 2026-05-24 UTC - Phase 4a hadronic continuation executor

- Executor role started from `/sandbox/work/jfc/src/agents/executor.md` for a
  corrected-scope Phase 4 continuation. Repository instructions require
  `model: "opus"` for analysis subagents, but this execution interface exposes
  no opus override; this executor proceeded under the inherited model and
  recorded the limitation in
  `phase4_inference/logs/executor_hadronic_continuation_20260524T.md`.
- No dedicated Read tool is exposed in this session. Complete-file local reads
  and complete-file structured parsing were used instead; chunk-limited
  `cat`/`sed`/`head`/`tail` inspection patterns were not used. `rg` is also
  unavailable, so `find`/`grep` fallbacks were used.
- Wrote `phase4_inference/4a_expected/hadronic_continuation_plan.md` before
  code edits.
- Checked visible environment variables, common CLI entry points, and local
  `/sandbox/work/jfc` file names for LEP corpus/RAG/MCP interfaces. No usable
  interface was exposed, so the continuation relies on already recovered
  authoritative ALEPH/LEP sources and does not invent source values.
- Implemented the hadronic continuation branch split: D19 now blocks only the
  current thrust alpha_s, observed thrust, D19-based Phase 4b gate, and Phase
  4c thrust paths. Hadronic lineshape input-table preparation remains active
  but does not quote `M_Z`, `Gamma_Z`, `sigma0_had`, cross sections, local
  `R_l`, local `N_nu`, or full-data results.
- Verification passed: `pixi run p3-corrected-scope`,
  `pixi run p3-regression-artifact-from-4a && pixi run
  p3-regression-check-from-4a`, `pixi run p4a-status`,
  `pixi run p4a-hadronic-continuation`, `pixi run p4a-hadronic-artifact`,
  `pixi run p4a-check`, `pixi run p4b-partial`, `pixi run p4b-artifact`,
  `pixi run p4b-check`, `pixi run lint-plots`, `git diff --check`, and
  `pixi run all`.
- Separate D19 gate verified: `pixi run d19-thrust-downstream-gate` exits
  nonzero intentionally with `D19 unsupported_downscope_required: downstream
  Phase 4 rerun is blocked by the Phase 3 gate`.

## 2026-05-24 UTC - Phase 4b v3 arbiter

- Arbiter role started from `/sandbox/work/jfc/src/agents/arbiter.md` for the
  completed Phase 4b v3 review cycle after plot-label rereview.
- Process limitation: repository instructions require analysis subagents to
  run as `model: "opus"`, but this execution tool exposes no opus selector.
  This arbiter proceeded under the inherited model and records the limitation
  in `phase4_inference/logs/arbiter_phase4b_v3_20260524T.md`.
- Tooling limitation: no dedicated Read tool is exposed in this session, so
  complete-file local reads were used without chunk-limited
  `cat`/`sed`/`head`/`tail` inspection patterns.
- Adjudication result: the initial plot-validator Category A label findings
  were resolved by commit `47d9f49` and verified by the plot rereview. Physics,
  critical, constructive, plot rereview, and BibTeX reviews have no open
  Category A or B findings for the limited v3 package.
- Verdict written to
  `phase4_inference/4b_partial/review/arbiter/phase4b_arbiter_v3_20260524T.md`:
  PASS only as a blocked/downscope status package. This is not Phase 4b
  human-gate approval, Phase 4c remains blocked, and no full-data unblinding is
  authorized.
- Verification passed: `pixi run p4b-check`, `pixi run
  p3-regression-check-from-4a`, `pixi run lint-plots`, and `git diff --check`.
  The downstream gate intentionally failed with `D19
  unsupported_downscope_required: downstream Phase 4 rerun is blocked by the
  Phase 3 gate`.

## 2026-05-24 UTC - Phase 4b v3 plot-label fixer

- Fixer role started from `/sandbox/work/jfc/src/agents/fixer.md` for the
  three Category A plot-label findings in
  `phase4_inference/4b_partial/review/validation/phase4b_plot_validation_v3_20260524T.md`.
- Process limitation: repository instructions require analysis subagents to
  run as `model: "opus"`, but this execution tool exposes no opus selector.
  This fixer proceeded under the inherited model and records the limitation in
  `phase4_inference/logs/fixer_phase4b_v3_plot_labels_20260524T073224Z.md`.
- Tooling limitation: no dedicated Read tool is exposed in this session, so
  complete-file shell reads used a non-mutating fallback without `cat`, `sed`,
  `head`, or `tail`.
- Addressed only plot-label display issues in
  `phase3_selection/src/plot_phase3_regression_from_4a.py`: replaced visible
  code/archive categorical labels in the selection, branch, and diagnostic
  observable figures with publication-quality labels, and added categorical
  x-axis labels for `Selection definition`, `Reconstructed thrust branch`, and
  `Diagnostic observable`.
- Regenerated Phase 3 regression figures with `pixi run
  p3-regression-plots-from-4a`. Numerical JSON inputs, analysis methods,
  selection logic, D19 status, Phase 4b note prose, and full-data artifacts
  were not changed.
- Verification passed: `pixi run p3-regression-plots-from-4a`, `pixi run
  p3-regression-check-from-4a`, `pixi run lint-plots`, `pixi run p4b-check`,
  and `git diff --check`.
- Intentional downstream block verified: `pixi run py
  phase3_selection/src/check_phase3_regression_from_4a.py --downstream-gate`
  exited nonzero with `D19 unsupported_downscope_required: downstream Phase 4
  rerun is blocked by the Phase 3 gate`.

## 2026-05-24 UTC - Downstream D19 status propagation

- Fixer role started from `/sandbox/work/jfc/src/agents/fixer.md` for the
  targeted downstream status cleanup after the reviewed Phase 3 D19 regression.
- Process limitation: repository instructions require subagents to run as
  `model: "opus"`, but this execution tool exposes no `opus` selector. This
  fixer proceeded with the inherited model and recorded the limitation in
  `phase4_inference/logs/fixer_downstream_d19_status_20260524T062342Z.md`.
- Updated root and Phase 4 status surfaces so D19 is formally
  `unsupported_downscope_required` for the current local archive, with evidence
  from `phase3_selection/outputs/phase3_regression_d19_status_from_4a.json`.
  The propagated reviewed failures are nominal peak chi2/ndf = 23.2301 with
  p = 4.14e-40 and 1994_near_peak chi2/ndf = 22.4517 with p = 1.22e-38.
- Marked Phase 4a expected thrust and Phase 4b fixed-seed 10 percent thrust
  artifacts as audit history only for thrust alpha_s, observed thrust results,
  Phase 4b human-gate approval, and Phase 4c. Existing AN/PDF files were not
  edited or compiled.
- Updated small status/artifact/caption emitters and checkers so targeted
  future reruns do not restore stale D19 carry-forward wording. No Phase 4a,
  Phase 4b, Phase 4c, full-data, or PDF build task was run.
- Verification passed: pixi-backed `py_compile` on changed Phase 4 scripts,
  pixi-backed `json.tool` on changed JSON status/caption files,
  `pixi run p3-regression-check-from-4a`, `pixi run p4a-check`,
  `pixi run p4b-check`, stale-claim grep, and `git diff --check`.
- Intentional downstream block verified: `pixi run py
  phase3_selection/src/check_phase3_regression_from_4a.py --downstream-gate`
  exited nonzero with `D19 unsupported_downscope_required: downstream Phase 4
  rerun is blocked by the Phase 3 gate`.

## 2026-05-24 UTC - Phase 3 regression plot-validation fixer

- Fixer role started from `/sandbox/work/jfc/src/agents/fixer.md` for the
  Category A findings in
  `phase3_selection/review/validation/phase3_plot_validation_regression_from_4a_20260524T.md`.
- Process limitation: repository instructions require subagents to run as
  `model: "opus"`, but this execution tool exposes no `opus` selector. This
  fixer proceeded with the inherited model and records the limitation in
  `phase3_selection/logs/fixer_phase3_regression_plot_repair_20260524T0528Z.md`.
- Addressed only the plot-validation findings: derived selection, branch, and
  composition tail-ratio plots now pass explicit `yerr=` values from the
  serialized bin-level `data_mc_ratio_uncertainty` arrays in the existing
  Phase 3 regression JSONs. All currently plotted tail-ratio values had finite
  serialized uncertainties; no uncertainty bars were omitted.
- Replaced composition scan-group tick labels in the affected plot with
  publication-quality labels: `high scan`, `low scan`, `near-peak side`, and
  `peak`.
- Regenerated Phase 3 regression plots with `pixi run
  p3-regression-plots-from-4a`. The caption JSON and
  `SELECTION_PHASE3_REGRESSION_FROM_4A.md` artifact content did not change, so
  `pixi run p3-regression-artifact-from-4a` was not rerun. No Phase 4 tasks
  were run.
- Verification before logging: `pixi run p3-regression-check-from-4a`,
  `pixi run lint-plots`, and `git diff --check` passed.

## 2026-05-24 UTC - Phase 3 regression fixer from Phase 4a audit

- Fixer role started from `/sandbox/work/jfc/src/agents/fixer.md` for
  `phase3_selection/review/regression/REGRESSION_TICKET_PHASE3_FROM_PHASE4A_AUDIT.md`.
- Process limitation: repository instructions require subagents to run as
  `model: "opus"`, but this execution tool exposes no `opus` selector. This
  fixer proceeded with the inherited model and recorded the limitation in
  `phase3_selection/logs/fixer_phase3_regression_from_4a_20260524T0359Z.md`.
- Added a non-destructive Phase 3 regression package: focused diagnostics,
  plot generation, artifact writing, and checking scripts for the Phase 4a
  cascade. Existing `SELECTION.md` and `SELECTION_CORRECTED_SCOPE.md` were not
  overwritten.
- New Phase 3 outputs include branch-semantics, selection-flag,
  file/year/energy composition, detector-level tau-ratio, event-shape support,
  D19 status, figure-caption JSONs, five PDF/PNG figure pairs, and
  `phase3_selection/outputs/SELECTION_PHASE3_REGRESSION_FROM_4A.md`.
- Result: D19 status is `unsupported_downscope_required`. The nominal peak
  detector-level `t/Thrust` comparison has chi2/ndf = 23.23012479024515 and p
  = 4.1419635703757814e-40; the 1994 near-peak comparison has chi2/ndf =
  22.45166577685869 and p = 1.2225575164546584e-38. Poor selected support
  inputs include `nParticle`, `nChargedHadrons`, scalar visible momentum,
  missing momentum, sphericity, and aplanarity.
- No-tuning guard preserved: the Phase 4b 10 percent data were used only as
  origin-localization context. Selection, branch choice, binning, correction
  factors, covariance sizes, systematic magnitudes, fit ranges, and method
  choice were not tuned.
- Verification: `pixi run p3-regression`, `pixi run p3-regression-check-from-4a`,
  `pixi run lint-plots`, pixi-backed `py_compile` for the new scripts, and
  `git diff --check` passed. No Phase 4a/4b/4c rerun was attempted.

## 2026-05-24 UTC - Phase 4a regression fixer start

- Fixer role started from `/sandbox/work/jfc/src/agents/fixer.md` for
  `phase4_inference/4a_expected/review/regression/REGRESSION_TICKET_PHASE4A_FROM_4B_V2.md`.
- Process limitation: repository instructions require subagents to run as
  `model: "opus"`, but this execution tool exposes no `opus` selector. This
  fixer proceeds with the inherited model and records the limitation in
  `phase4_inference/logs/fixer_phase4a_regression_20260524T011553Z.md`.
- Approved scope: implement the Phase 4a response/covariance regression audit
  and regenerate Phase 4a code, JSON outputs, figures, checks, and
  `INFERENCE_EXPECTED.md`; do not write a full Phase 4a AN v4/PDF; stop with
  a Phase 3 cascade recommendation if the origin is detector-level.
- No-tuning guard: the Phase 4b 10 percent data may diagnose the origin only.
  Correction factors, covariance sizes, systematic magnitudes, binning, fit
  ranges, and method choice will not be tuned to improve the 10 percent
  p-value.

## 2026-05-24 UTC - Phase 4a regression audit completed

- Added Phase 4a response/covariance regression diagnostics and regenerated
  expected-thrust JSONs, figures, captions, checks, and
  `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED.md`.
- New machine-readable outputs:
  `thrust_response_diagnostics.json`,
  `thrust_covariance_decomposition.json`,
  `thrust_reduced_covariance_diagnostics.json`, and
  `thrust_regression_audit_from_4b.json`.
- No-tuning guard preserved: the 10 percent data were used only to diagnose
  whether the Phase 4b validation failure was visible before correction. No
  correction factors, covariance sizes, systematic magnitudes, binning, fit
  ranges, or method choices were tuned to the 10 percent p-value.
- Audit result: Phase 4a response/covariance checks do not justify absorbing
  the failure in Phase 4a. The detector-level tail deficit is already visible
  in `peak` before correction, and `thrust_regression_audit_from_4b.json` has
  status `phase3_cascade_recommended`.
- Wrote Phase 3 cascade ticket
  `phase4_inference/4a_expected/review/regression/REGRESSION_TICKET_PHASE3_FROM_PHASE4A_AUDIT.md`.
  No Phase 3 files were changed.

## 2026-05-22 16:34 UTC — Phase 1 strategy start

- Phase 1 strategy executor started from `agents/executor.md` and `phase1_strategy/CLAUDE.md`.
- No dedicated Read tool is exposed in this execution environment, so complete-file reads used `pixi run python -c ...` as a fallback. The fallback avoids `cat`, `sed`, `head`, and `tail`.
- `rg` is unavailable; file discovery uses `find`.
- The project asks orchestrated subagents to use `model: "opus"`, but this session only exposes GPT model names. The executor is proceeding under the strongest available provider override and records this as an orchestration limitation.
- Produced `phase1_strategy/plan.md` before code, figures, or strategy prose.

## 2026-05-22 16:45 UTC — Phase 1 data and MC inventory

- Metadata inspection used `pixi run python -c ...` with `uproot`. No event selection or analysis code was written.
- Data inventory: six usable data ROOT files with `t` trees and one `Something.root` file with no `t` tree. Total `t` entries in usable data: 3,050,610.
- Data `Energy` metadata show recoverable scan structure: 1993 ranges from 89.377998 to 93.043999 GeV and 1995 ranges from 89.417999 to 92.985001 GeV; 1992 and 1994 files are near peak with smaller energy ranges.
- MC inventory: 40 usable 1994 ROOT files with `t`, `tgen`, and `tgenBefore` trees. Total reconstructed `t` entries: 771,597. All MC files have `Energy` 91.199997 GeV only.
- Constraint identified [A1]: scan data appear present in data, but MC is single-energy and published per-energy luminosities must be recovered before any cross-section or lineshape fit can be a measurement.
- Constraint identified [A2]: local data/MC metadata do not yet prove that e+e-, mu+mu-, and tau+tau- candidate samples survived the `aftercut` ntuple production. Phase 2 must verify lepton-channel recoverability before `R_l`, `N_nu`, or `alpha_s(M_Z)` can be extracted from archived events.

## 2026-05-22 16:52 UTC — Phase 1 retrieval fallback

- RAG tools requested by the phase instructions are unavailable in this session, so web retrieval was used.
- Retrieved and cited: ALEPH final Z resonance parameter paper, LEP/SLD Electroweak Working Group final combination, OPAL final Zedometry paper, L3 final cross-section/asymmetry paper, PDG live Z-boson listing, PDG QCD review, and Baikov-Chetyrkin-Kuehn/Rittinger QCD O(alpha_s^4) papers.
- DECISION [D1]: the strategy will not use derived luminosity from event counts and theory cross sections. Published or independently measured luminosity per period/energy point is a required input for any absolute cross-section and lineshape result.

## 2026-05-22 17:08 UTC — Phase 1 artifact and pixi status

- Wrote `phase1_strategy/outputs/STRATEGY.md`.
- Added `all = "true"` to `pixi.toml` as the current no-op full-chain placeholder because no persistent Phase 1 analysis scripts were written yet.
- Verified `pixi run all` and `git diff --check` both pass.
- Corrected the ALEPH validation values in `STRATEGY.md` to the five-parameter ZFITTER fit values from the ALEPH paper.

## 2026-05-22 18:05 UTC — Phase 1 fixer iteration 1

- Read `agents/fixer.md`, the Phase 1 arbiter verdict, `STRATEGY.md`, `prompt.md`, `experiment_log.md`, `retrieval_log.md`, `conventions/extraction.md`, and the Phase 1/review methodology context.
- LEP RAG tools were still unavailable, so public web-source checks were used and logged in `retrieval_log.md`.
- Addressed the arbiter Category A validation-target finding by expanding the numerical target table to include $M_Z$, $\Gamma_Z$, $\sigma^0_\mathrm{had}$, $R_\ell$, $N_\nu$, and $\alpha_s(M_Z)$ with cited ALEPH, LEP EWWG, and PDG values. OPAL and L3 were moved to method-context-only status.
- Addressed Category B strategy findings by adding: a source-by-source background/control table; an actionable PYTHIA/HERWIG model-comparison contract with particle-level fallback; a luminosity and beam-energy recovery checklist; a Phase 4 formula contract for widths, $N_\nu$, covariance propagation, and $R_\ell \to \alpha_s(M_Z)$; and concrete downscope evidence requirements.
- Replaced the Phase 2/3 handoff questions with a decision table covering lepton-channel recoverability, label/control purity, MVA input chi2/ndf actions, preselection energy dependence, event weights, selection figure of merit, and luminosity/energy matching.
- Applied Category C cleanup: electron-channel nominal/cross-check boundary, split-sample closure wording, and pixi status prose matching `pixi.toml`.
- Neighborhood check performed on nearby decision labels, convention rows, limitations, handoff gates, and pixi prose to reduce stale contradictions.
- Verification: `pixi run all` passed using the current `all = "true"` placeholder; `git diff --check` passed with no whitespace errors.

## 2026-05-22 17:37 UTC — Phase 1 fixer iteration 2

- Read `agents/fixer.md`, the arbiter re-review, `STRATEGY.md`, `prompt.md`, `experiment_log.md`, `conventions/extraction.md`, and Phase 1 context from `methodology/03-phases.md`.
- Addressed the residual Category B by replacing the undefined "stable high-purity seed selections" phrase in the Phase 2/3 lepton-channel recoverability gate with operational candidate-presence, purity/contamination-source, stability, marginal, and failed-state criteria.
- Neighborhood check: verified the revised row links to the adjacent four-channel migration/control-label closure gate and uses chi2/ndf thresholds consistent with the neighboring handoff gates.
- Verification: `pixi run all` passed using the current `all = "true"` placeholder; `git diff --check` passed with no whitespace errors.

## 2026-05-22 18:20 UTC — Phase 2 inventory validation and repair

- Resumed Phase 2 after the previous executor stalled with uncommitted `inventory_samples.py` and pixi task edits.
- Adopted the existing inventory script structure, but repaired the audit branch policy after validation showed broad substring matches were sweeping in jet-grooming `ZCut` and `GenIneff` arrays rather than only weight, flag, quality, ID, and channel-label candidates.
- Split metadata inventory from value audits so `sample_inventory.json` and `schema_summary.json` remain complete tree/branch inventories while `weight_flag_audit.json` holds value summaries for genuine audit branches.
- Applied the scale-out rule: a serial full audit exceeded the 2 minute threshold, so per-file inventory/audit now uses `ProcessPoolExecutor` with `forkserver` and four workers.
- Validated `pixi run p2-inventory`: 48 files discovered, 47 ROOT files opened successfully, one non-ROOT `Version` file recorded, and no ROOT open failures. Produced `sample_inventory.json`, `schema_summary.json`, and `weight_flag_audit.json`.

## 2026-05-22 19:05 UTC — Phase 2 artifact and PDF toolchain repair

- Read the Phase 2 executor role, phase template, plan, Phase 1 strategy/arbiter, methodology, pixi tasks, logs, and committed JSON outputs with complete-file reads or full-file parsing fallbacks.
- Verified the committed survey outputs already contain the key Phase 2 strategy revision input: the `aftercut` ntuples are compatible with hadronic preselection, strict two-prong data events are absent, and no validated lepton-channel labels are available.
- Ran the required temporary `phase5_documentation/outputs/ANALYSIS_NOTE_5_v1.md` PDF stub test. The first attempt failed because `tectonic` was missing from the pixi environment, so `tectonic >=0.15` was added to `pixi.toml` as a minimal build-task repair.
- Reran `pixi run build-pdf`; the stub compiled successfully after Tectonic initialized its cache. The temporary stub markdown, stub bibliography, generated TeX, and generated PDF were removed after the test.
- Added `phase2_exploration/src/self_review.py`, the `p2-self-review` pixi task, and Phase 2 chain wiring so `p2` and `all` regenerate the artifact, run self-review/PDF stub cleanup, and regenerate the artifact with the latest stub-test status.

## 2026-05-22 19:05 UTC — Phase 2 plot lint fixer

- Resolved the `lint-plots` ratio-label finding in `phase2_exploration/src/plot_exploration.py` by consolidating the ALEPH open-data `exp_label` call into one helper and using it only on the main axes of shared-x ratio figures.
- Regenerated Phase 2 plots with `pixi run p2-plots`.
- Verification: `pixi run lint-plots` passed with no violations; `git diff --check` passed.

## 2026-05-22 19:32 UTC — Phase 2 plot validation fixer

- Addressed the Phase 2 plot-validator RED FLAG findings from `phase2_exploration/review/validation/phase2_plot_validation_20260522T.md`.
- Updated `phase2_exploration/src/plot_exploration.py` so ratio-panel y-limits are derived from the displayed `Data/MC` interval extents (`ratio ± uncertainty`) with margin, preventing clipped central values or error bars.
- Updated unit-area density y-axis labels so GeV-valued normalized distributions use `Unit-area density [GeV^-1]`.
- Regenerated Phase 2 figure PDF/PNG outputs with `pixi run p2-plots`.
- Verification before commit: `pixi run lint-plots` passed and `git diff --check` passed.

## 2026-05-22 19:59 UTC — Phase 1 strategy revision after Phase 2

- Read `agents/fixer.md`, the current `STRATEGY.md` diff, `phase2_exploration/outputs/EXPLORATION.md`, and Phase 1/Phase 2 review methodology.
- Verified the uncommitted Phase 1 strategy revision satisfies the Phase 2 strategy revision gate: it cites `EXPLORATION.md`, records the local `aftercut` lepton-channel recoverability failure, blocks archive-only $R_\ell$, $N_\nu$, and $\alpha_s(M_Z)$ quotations from local files alone, preserves the original objective if required inputs are recovered, lists the recovery inputs, and limits revised Phase 3 work to targeted recovery or hadronic-only feasibility/archival validation.
- No additional `STRATEGY.md` edits were needed beyond the existing uncommitted revision.

## 2026-05-22 20:15 UTC — Phase 3 plan checkpoint

- Phase 3 executor started from `agents/executor.md` and `phase3_selection/CLAUDE.md`.
- Read the revised strategy, Phase 1 strategy-revision critical review, Phase 2 artifact and reviews, required methodology/convention sections, Phase 2 machine-readable outputs, `experiment_log.md`, `retrieval_log.md`, `prompt.md`, and `pixi.toml`.
- The revised strategy scope is active: Phase 3 will run targeted recovery checks and hadronic-only diagnostics, not a claimed four-channel measurement from the local `aftercut` files.
- Produced `phase3_selection/plan.md` before writing Phase 3 scripts.

## 2026-05-22 21:13 UTC — Phase 3 fixer: recovery energy range

- Finding: Category B review finding that Phase 3 recovery energy min/max was computed from truncated top-count `Energy` values, omitting the true scan extrema.
- Files changed: `phase3_selection/src/recovery_checks.py`, `phase3_selection/outputs/recovery_status.json`, `phase3_selection/outputs/strategy_blockers.json`, and `phase3_selection/logs/fixer_phase3_selection_20260522T.md`.
- Verification: `pixi run p3-recovery` passed. `recovery_status.json` now reports data energy range 89.37799835205078 to 93.04399871826172 GeV and MC range 91.19999694824219 to 91.19999694824219 GeV. The energy aggregate now uses full rounded energy counts for uniqueness and raw scalar branch extrema for min/max.

## 2026-05-22 21:18 UTC — Phase 3 fixer: external recovery audit trail

- Finding: Category B review finding that the Phase 3 external recovery status was not auditable as a Phase 3 search.
- Files changed: `retrieval_log.md`, `phase3_selection/src/recovery_checks.py`, `phase3_selection/src/write_selection.py`, `phase3_selection/outputs/recovery_status.json`, `phase3_selection/outputs/SELECTION.md`, and `phase3_selection/logs/fixer_phase3_selection_20260522T.md`.
- Verification: `pixi run p3-recovery` and `pixi run p3-artifact` passed. `retrieval_log.md` now records the Phase 3 public-source recovery audit with queries, URLs, dates, and outcomes; `recovery_status.json` external status entries cite that audit record; `SELECTION.md` points the public-search conclusion to `retrieval_log.md`.

## 2026-05-22 21:24 UTC — Phase 3 fixer: archive accounting and plot readability

- Finding: Category A critical-review finding that archive selection accounting was internally inconsistent, plus plot-validation Category A/B findings for `archive_cutflow.png` label overlap and sparse-bin ratio-panel domination.
- Files changed: `phase3_selection/src/hadronic_diagnostics.py`, `phase3_selection/src/plot_hadronic_diagnostics.py`, `phase3_selection/src/write_selection.py`, Phase 3 JSON/NPZ outputs, regenerated Phase 3 figures, `phase3_selection/outputs/figure_captions.json`, `phase3_selection/outputs/SELECTION.md`, and `phase3_selection/logs/fixer_phase3_selection_20260522T.md`.
- Verification: `pixi run p3-diagnostics`, `pixi run p3-plots`, `pixi run p3-artifact`, and `pixi run lint-plots` passed. The final archive cutflow row is now `stored passesAll + finite diagnostics` with 2,889,543 data and 731,006 MC events, matching the archive approach-comparison selected counts. Sparse-bin ratio-panel display policy is documented in captions and artifact text, and visual inspection found the regenerated affected ratio panels readable.
- Category C cleanup: regenerated captions no longer contain `[gev]`; unit strings remain `[GeV]`.

## 2026-05-22 UTC — Phase 4a expected-results plan

- Phase 4a executor started from `agents/executor.md` and `phase4_inference/CLAUDE.md`.
- Read the required methodology, convention, strategy, exploration, selection, review, experiment-log, retrieval-log, and pixi context. This runtime has no separate Read tool, so complete-file reads and full-file parsers were used as fallback without chunked `cat`, `sed`, `head`, or `tail` reads.
- Confirmed `COMMITMENTS.md` is absent at Phase 4a start. Phase 4a will create it from Phase 1 [D] labels and relevant extraction-convention commitments, marking blocked/downscoped items with evidence.
- Produced `phase4_inference/4a_expected/plan.md` before implementing Phase 4a code or artifacts.
- Planned deliverable is a rigorous blocked-method expected-results artifact, not a fabricated Asimov fit: the local inputs still lack lepton samples/channel labels, independent luminosity and beam-energy tables, and off-peak detector-level MC or validated acceptance corrections.

## 2026-05-22 UTC — Phase 4a expected-results artifact

- Implemented `phase4_inference/src/write_expected_feasibility.py`, a deterministic writer that consumes Phase 3 blocker/recovery JSON plus prior artifacts and emits the Phase 4a blocked-method deliverable.
- Created root-level `COMMITMENTS.md` because it was missing at Phase 4a start. The file tracks Phase 1 [D] decisions and extraction-convention commitments with `[x]` resolved/enforced or `[D]` formally blocked/downscoped statuses.
- Wrote `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED.md`, `blocker_matrix.json`, `commitment_status.json`, and `expected_diagnostics.json`.
- Added `phase4_inference/src/check_expected_artifact.py` and pixi tasks `p4a-expected`, `p4a-check`, and `p4a`; updated `all` to include Phase 4a.
- Verification: `pixi run p4a-expected`, `pixi run p4a-check`, `pixi run p4a`, `pixi run lint-plots`, and `git diff --check` passed.
- Scientific status remains blocked. No expected $M_Z$, $\Gamma_Z$, $\sigma^0_{had}$, $R_l$, $N_\nu$, or $\alpha_s(M_Z)$ values were quoted from local files, and no circular luminosity or event-shape-alpha_s substitute was introduced.

## 2026-05-22 UTC — Phase 4a fixer: ALEPH PDF source recovery

- Finding: the Phase 4a arbiter classified the previous luminosity/beam-energy downscope evidence as Category A because ALEPH CERN-EP-99-104 contains extractable luminosity, energy, systematic, correlation, and cross-section tables.
- Change: added a machine-readable transcription in `phase4_inference/4a_expected/outputs/aleph_ep_99_104_inputs.json` covering Table 2, Table 4, Tables 5-7, and local-year Table 21 rows. The transcribed numbers are source inputs only; no fit or luminosity derivation was performed.
- Change: added `phase4_inference/4a_expected/outputs/aleph_ep_99_104_mapping.json`, which nearest-assigns each local `Energy` metadata value to a same-year Table 4 centre-of-mass energy and records residuals. All 3,050,610 local entries receive a nearest same-year assignment; the maximum residual is 0.48999699999998825 GeV in the merged 1995 file.
- Remaining blocker: exact period mapping and full covariance are incomplete. Ref. 41 complementary material was attempted but not recovered; local files remain merged at coarser period granularity; lepton-channel inputs and off-peak detector modelling remain blocked.
- Verification: `pixi run p4a-expected` and `pixi run p4a-check` passed after the source-recovery update.

## 2026-05-23 UTC — Phase 4a fixer: Phase 2 sparse-ratio display policy

- Finding: Phase 2 ratio-panel figures used in the Phase 4a AN still displayed sparse, high-uncertainty tail bins that compressed readable data/MC comparisons.
- Change: `phase2_exploration/src/plot_exploration.py` now applies the Phase 3 display-only ratio mask to Phase 2 ratio panels: bins must have finite positive ratios, at least 25 raw data and MC events, and relative ratio uncertainty no more than 100%.
- Display-policy semantics: the mask only controls ratio-panel rendering and y-axis scaling. The normalized spectra and all bins used in Phase 2 quantitative diagnostics remain included in `phase2_exploration/outputs/variable_survey.json`.
- Verification: `pixi run p2-plots` passed and regenerated the Phase 2 figure PDFs/PNGs and `figure_captions.json`, which now records the display policy and ratio-bin accounting for all Phase 2 ratio figures.

## 2026-05-23 UTC — Phase 4a fixer: bibliography metadata repair

- Finding: Phase 4a BibTeX validation flagged the ALEPH title as an official-record mismatch and OPAL/L3 as missing published DOI and journal metadata.
- Change: `phase4_inference/4a_expected/outputs/references.bib` now gives `ALEPHZedometry1999` the official title "Measurement of the Z Resonance Parameters at LEP", European Physical Journal C 14, pages 1-50, issued 2000, DOI `10.1007/s100520000319`.
- Change: `OPALZedometry2000` now includes DOI `10.1007/s100520100627`, European Physical Journal C 19, pages 587-651, issued 2001; `L3ZPole2000` now includes DOI `10.1007/s100520050001`, European Physical Journal C 16, pages 1-40, issued 2000.

## 2026-05-23 UTC — Phase 4a external source recovery pass

- Started targeted EXECUTOR-style source recovery from
  `agents/executor.md` and the requested Phase 4a recovery context. The
  repository requests `model: "opus"`, but this execution tool exposes no opus
  selector; this compatibility limitation is recorded in
  `phase4_inference/logs/executor_input_recovery_sources_20260523T.md`.
- Produced the required plan artifact before research:
  `phase4_inference/input_recovery/source_recovery_plan.md`.
- No LEP RAG/corpus/MCP interface was exposed. Public authoritative fallback
  sources were used and logged in `retrieval_log.md`.
- Recovered stronger source context but no full unblock: ALEPH Ref. 41
  complementary covariance remains unrecovered; the 2024 ALEPH-to-EDM4hep
  DPHEP slides document the MIT-format subset as hadronic events with at least
  five charged particles; no compact local `pid` mapping or inclusive/leptonic
  local sample was recovered.
- Wrote
  `phase4_inference/input_recovery/outputs/source_recovery.md` and
  `phase4_inference/input_recovery/outputs/source_recovery.json`. All blocker
  statuses are PARTIAL; no physics result was produced and Phase 4b was not
  advanced.

## 2026-05-23 UTC — Phase 4a local archive input recovery pass

- Started targeted EXECUTOR-style local archive recovery from
  `agents/executor.md` and the requested Phase 4a recovery context. The
  repository requires `model: "opus"`, but this execution tool exposes no opus
  selector; this compatibility limitation is recorded in
  `phase4_inference/logs/executor_input_recovery_local_20260523T.md`.
- Wrote `phase4_inference/input_recovery/local_archive_plan.md` before code or
  scanning, then added reproducible task `p4-input-recovery`.
- Ran `pixi run p4-input-recovery` across all ROOT files under
  `/sandbox/work/data` and `/sandbox/work/mc`. The final scan opened 47 ROOT
  files successfully, including `Something.root` as a non-event `TH1F` file.
- Final evidence: data `t` entries = 3,050,610; MC `t` entries = 771,597;
  data Energy metadata span 89.37799835205078 to 93.04399871826172 GeV; MC
  Energy metadata are fixed at 91.19999694824219 GeV; data
  `nChargedHadrons <= 2` total is 0; reconstructed data `pid` is the
  placeholder/compact value 999; `process` remains -1.
- No archive-side auxiliary documentation outside `/sandbox/work/jfc` supplied
  compact PID, channel labels, luminosity/energy period mapping, or MC
  composition details. Wrote
  `phase4_inference/input_recovery/outputs/local_archive_inventory.json` and
  `phase4_inference/input_recovery/outputs/local_recoverability.md`.
- Phase 4b remains blocked. No physics result was produced.

## 2026-05-23 UTC — Phase 4a fixer: input recovery reproducibility

- Finding: the local archive recovery script reported an informational
  analysis-repo candidate count that changed when generated analysis docs/logs
  contained recovery search terms.
- Change: `phase4_inference/input_recovery/src/local_archive_scan.py` now
  excludes `/sandbox/work/jfc` before auxiliary text term matching. The
  archive-side search remains rooted at `/sandbox/work` but considers only
  files outside the JFC framework/analysis tree, and the markdown output no
  longer reports the unstable generated-artifact count.
- Updated `pixi.toml` so `all` runs `p4-input-recovery` after Phase 4a expected
  generation and `p4a-check`.
- Compatibility limitation: repository instructions require `model: "opus"`,
  but this tool exposes no opus selector. This is also recorded in
  `phase4_inference/logs/fixer_input_recovery_repro_20260523T.md`.
- Verification: `pixi run p4-input-recovery`, `pixi run p4a-check`,
  `pixi run lint-plots`, and `git diff --check` passed.
- Scientific status remains unchanged. Phase 4b was not advanced and no
  physics result was produced.

## 2026-05-23 UTC — Phase 4a unblocking request and feasibility status

- Produced targeted executor-style documentation artifacts
  `phase4_inference/input_recovery/outputs/UNBLOCKING_REQUEST.md` and
  `phase4_inference/input_recovery/outputs/unblocking_request.json`.
- Compatibility limitation: repository instructions require `model: "opus"`,
  but this execution tool exposes no opus selector; recorded in
  `phase4_inference/logs/executor_unblocking_request_20260523T.md`.
- Preserved the original scope: `M_Z`, `Gamma_Z`, `sigma0_had`, `R_l`,
  `N_nu`, `alpha_s(M_Z)`, four-channel classification, and scan lineshape if
  possible. No physics result was produced and Phase 4b was not advanced.
- No-proceed criterion recorded: Phase 4b remains invalid until at least the
  four-channel event/count input and an active expected model exist.
- Status unchanged: no blocker became RECOVERED; four-channel inputs, compact
  PID/process mapping, ALEPH Ref. 41 covariance/period mapping, off-peak
  detector correction model, and usable `R_l -> alpha_s(M_Z)` contract remain
  blocked or partial.

## 2026-05-23 UTC — Corrected-scope reopening

- User clarified that the prior broad blocked conclusion must be reopened:
  fully independent four-channel ALEPH reproduction remains blocked by the
  hadronic aftercut ntuples, but the analysis must continue on the feasible
  hadronic-only path.
- Updated `prompt.md` with the corrected continuation scope: archived-data
  hadronic selected yields at scan points, published ALEPH luminosities,
  published/documented background fractions, MC-derived hadronic efficiency,
  ISR-convoluted Breit-Wigner hadronic lineshape fit, thrust unfolding,
  thrust-based `alpha_s`, and published-input-derived `N_nu`/`R_l` quantities.
- This is a phase-regression issue because Phase 1 decision [D10],
  `COMMITMENTS.md`, and the Phase 4a artifact explicitly rejected event-shape
  `alpha_s` and treated hadronic-only work as non-success. The origin strategy
  and downstream artifacts must be revised non-destructively with explicit
  provenance categories: archived data, MC, published external input, and
  theory input.

## 2026-05-23 UTC — Phase 1 fixer corrected-scope strategy regression

- Fixer role started from `/sandbox/work/jfc/src/agents/fixer.md` and executed
  `phase1_strategy/REGRESSION_TICKET.md` within the requested ownership scope.
- Compatibility limitation: repository instructions require subagents to run
  as model `opus`, but this tool exposes no `opus` selector. The limitation is
  recorded in `phase1_strategy/logs/fixer_corrected_scope_20260523T061427Z.md`.
- Wrote the required plan-mode log before strategy edits:
  `phase1_strategy/logs/fixer_corrected_scope_20260523T061427Z.md`.
- Revised `phase1_strategy/outputs/STRATEGY.md` non-destructively for the
  corrected scope. The strategy now preserves the evidence that independent
  local e/mu/tau channels, local `R_l`, local `Gamma_l`, and fully independent
  four-channel reproduction are blocked, while making hadronic lineshape,
  thrust unfolding, thrust-based `alpha_s`, and published-input-derived
  `N_nu`/`R_l` active feasible goals.
- Formally revised [D10] and [D15], added provenance and unfolding decisions
  [D16]-[D18], activated `conventions/unfolding.md` for thrust, and separated
  systematic plans for hadronic lineshape and thrust alpha_s. No arbitrary
  variations were introduced.
- Updated `COMMITMENTS.md` so the blocked four-channel path and active
  hadronic/thrust path are tracked separately. The stale statuses that treated
  D10 as implemented by omitting event-shape alpha_s and D15 as implemented by
  rejecting hadronic-only success were removed.
- No Phase 2/3/4 code, plots, inference artifacts, analysis-note files,
  `pixi.toml`, or review artifacts were modified in this pass.

## 2026-05-23 UTC — Phase 1 fixer corrected-scope iteration 2

- Fixer role continued from `/sandbox/work/jfc/src/agents/fixer.md` and the
  arbiter verdict
  `phase1_strategy/review/arbiter/phase1_arbiter_corrected_scope_20260523T.md`.
- Compatibility limitation: repository instructions require subagents to run
  as model `opus`, but this tool exposes no `opus` selector. The limitation is
  also recorded in
  `phase1_strategy/logs/fixer_corrected_scope_iter2_20260523T065753Z.md`.
- Wrote the required plan before edits in
  `phase1_strategy/logs/fixer_corrected_scope_iter2_20260523T065753Z.md`.
- Addressed Category A thrust-scope gaps in `STRATEGY.md`: added binding
  particle-level thrust definition [D19], including stable-particle threshold,
  particle inclusion, neutrino/photon treatment, ISR/FSR convention, full
  phase space, peak-only nominal scope, normalized `1 - Thrust` observable,
  and reconstructed `Thrust` branch to MC truth mapping.
- Addressed Category A event-shape reference extraction: replaced deferred
  event-shape metadata with Phase 1-depth ALEPH/OPAL reference table covering
  observable definitions, correction methods, response construction where
  verified, validation/covariance/systematics, perturbative/hadronization
  treatment, fit policy, and alpha_s or distribution targets. Added local
  method-parity decision [D20].
- Addressed Category B active-scope comparison gaps: added Phase 3 comparison
  plan for hadronic scan grouping, hadronic efficiency/acceptance correction,
  and thrust correction/unfolding, with closure, stress-test, covariance,
  data/MC input quality, fit GoF, and stability metrics.
- Addressed Category B circularity and tautology risks: rewrote `aftercut`
  efficiency language so published cross-section back-substitution is only a
  diagnostic or external-input-calibrated reproduction; added [D21]
  anti-tautology classification for published-input-derived and
  mixed-provenance `R_l`/`N_nu` comparisons.
- Applied low-cost Category C edits: changed `R_l`/`N_nu` validation target
  wording to conditional or mixed-provenance; added active hadronic-background
  priorities and stated the nominal hadronic lineshape path as corrected
  cross-section points followed by a pseudo-observable fit.
- Updated `COMMITMENTS.md` for [D19]-[D21], active Phase 3 comparison
  obligations, the nominal hadronic lineshape path, and completed Phase 1
  unfolding literature/particle-definition commitments.

## 2026-05-23 UTC — Phase 1 fixer corrected-scope stable-particle citation

- Fixer role used `/sandbox/work/jfc/src/agents/fixer.md` to address the
  remaining Category A finding in
  `phase1_strategy/review/critical/phase1_critical_corrected_scope_rereview_20260523T.md`.
- Compatibility limitation: repository instructions require subagents to run
  as model `opus`, but this tool exposes no `opus` selector. The limitation is
  recorded in
  `phase1_strategy/logs/fixer_corrected_scope_citation_20260523T074026Z.md`.
- Added a direct public Rivet reference for the [D19] stable-particle
  threshold `c tau > 10 mm` in `STRATEGY.md` and propagated the traceability
  to `COMMITMENTS.md`. No hadronic/thrust scope, method choices, or downstream
  implementation status were changed.

## 2026-05-23 UTC — Phase 2 corrected-scope addendum start

- Executor role started from `/sandbox/work/jfc/src/agents/executor.md` for a
  targeted Phase 2 addendum after corrected Phase 1 regression PASS.
- Compatibility limitation: repository instructions require subagents to run
  as model `opus`, but this tool exposes no `opus` selector. The limitation is
  recorded in
  `phase2_exploration/logs/executor_phase2_corrected_scope_20260523T.md`.
- Wrote `phase2_exploration/corrected_scope_plan.md` before writing the
  addendum or any code.
- Decision: existing Phase 2 inventory, yields, energy metadata, truth-tree
  inventory, event-shape survey, and lepton-channel blocker evidence are
  sufficient for the corrected hadronic/thrust scope. A narrow pixi-backed
  metadata check of `schema_summary.json` confirmed the needed thrust-like
  branch map in `t`, `tgen`, and `tgenBefore`; no ROOT event scan or figure
  update is currently needed.
- Wrote
  `phase2_exploration/outputs/EXPLORATION_CORRECTED_SCOPE_ADDENDUM.md`.
  The addendum preserves the Phase 2 lepton-channel blocker evidence,
  supersedes only the stale broad-blocked framing, and hands Phase 3 a
  provenance-labelled hadronic lineshape and thrust scope.
- Verification: `git diff --check` passed, and a pixi-backed term check found
  all required corrected-scope handoff terms in the addendum. No code, figures,
  pixi tasks, or Phase 2 JSON outputs were modified.

## 2026-05-23 UTC — Phase 3 corrected-scope re-execution start

- Executor role started from `/sandbox/work/jfc/src/agents/executor.md` for
  corrected-scope Phase 3 re-execution. Repository instructions require
  subagents to run as `model: "opus"`, but this execution tool exposes no opus
  selector; the compatibility limitation is recorded in
  `phase3_selection/logs/executor_phase3_corrected_scope_20260523T.md`.
- No Read tool is exposed in this session. Complete-file shell reads are used
  as fallback, and all Python execution will run through `pixi`.
- Wrote `phase3_selection/corrected_scope_plan.md` before writing corrected
  Phase 3 code or artifacts.
- Plan: non-destructively add corrected-scope Phase 3 processing and artifact
  scripts, producing machine-readable hadronic selected-yield, MC efficiency,
  thrust branch-validation, comparison, and blocked-lepton-evidence handoffs
  while preserving the existing blocked-scope Phase 3 outputs.

## 2026-05-23 UTC — Phase 3 corrected-scope first outputs

- Added corrected-scope Phase 3 scripts:
  `phase3_selection/src/corrected_scope_processing.py` and
  `phase3_selection/src/write_selection_corrected_scope.py`.
- Updated `pixi.toml` with `p3-corrected-scope`,
  `p3-corrected-artifact`, and corrected-scope chaining in `p3` and `all`.
- Ran `pixi run p3-corrected-scope` and wrote
  `hadronic_yields_corrected_scope.json`,
  `hadronic_efficiency_inputs_corrected_scope.json`,
  `thrust_branch_validation_corrected_scope.json`,
  `phase3_comparison_corrected_scope.json`, and
  `blocked_lepton_evidence_corrected_scope.json`.
- Ran `pixi run p3-corrected-artifact` and wrote
  `phase3_selection/outputs/SELECTION_CORRECTED_SCOPE.md`.
- Sanity checks: archived-data hadronic selected count is 2,889,543 of
  3,050,610 reconstructed data events; local MC reconstructed `passesAll`
  retention is 731,006 of 771,597; `t -> tgen` preparation-level tau response
  diagonal fraction is 0.589 with the current binning; detector-level thrust
  recomputation on 1000-event data and MC slices agrees with `t/Thrust` at
  median absolute delta around 1e-5.

## 2026-05-23 UTC — Phase 3 corrected-scope verification

- `pixi run p3` passed with the existing Phase 3 chain followed by
  corrected-scope processing and artifact writing.
- `pixi run all` passed and confirmed the corrected-scope Phase 3 tasks are
  in the full reproducibility chain.
- `pixi run lint-plots` passed after regenerated figures; `git diff --check`
  passed; a `grep` fallback found no bare `print(` calls in Phase 3 scripts
  because `rg` is unavailable in this environment.
- A pixi-backed term check confirmed the corrected-scope JSON outputs and
  `SELECTION_CORRECTED_SCOPE.md` contain the required handoff terms.
- Integration fix: `pixi run all` exposed that the older Phase 4a expected
  writer rewrote `COMMITMENTS.md` back to stale blocked-scope content. Updated
  `phase4_inference/src/write_expected_feasibility.py` so it preserves an
  existing root commitments tracker, restored the corrected commitments file,
  and verified `pixi run p4a` now preserves it.

## 2026-05-23 UTC — Phase 3 fixer: ratio boundary tick labels

- Finding: Category A plot-validation finding A1 reported that all nine Phase 3
  ratio diagnostics had a main-panel lower-bound y tick label crowding the
  lower-panel `Data / MC` label area at the shared ratio boundary.
- Compatibility limitation: repository instructions require subagents to run as
  model `opus`, but this execution tool exposes no `opus` selector. This is also
  recorded in `phase3_selection/logs/fixer_plot_boundary_ticks_20260523T.md`.
- Change: `phase3_selection/src/plot_hadronic_diagnostics.py` now removes the
  main-panel lower-bound y tick after `mh.mpl_magic` finalizes scaling, while
  preserving `sharex=True` and `fig.subplots_adjust(hspace=0)`.
- Regenerated Phase 3 diagnostics with `pixi run p3-plots`. The nine affected
  ratio-plot PNG/PDF pairs changed; the plotting task also rewrote
  `archive_cutflow.pdf` and `selection_approach_comparison.pdf` without changing
  their PNGs.
- Verification: all nine ratio plots passed an in-memory mechanical check with
  `boundary_tick_count=0`, `sharex=True`, and `hspace=0`; visual inspection of
  the regenerated affected PNGs found the boundary tick-label collision gone.
  `pixi run lint-plots` and `git diff --check` passed.

## 2026-05-23 UTC — Phase 3 corrected-scope review closure

- Critical review PASS:
  `phase3_selection/review/critical/phase3_critical_corrected_scope_review_20260523T.md`
  found no Category A or B issues and recorded only Category C carry-forward
  suggestions for Phase 4 response-key serialization and `tgenBefore` cross-checks.
- Initial plot validation ITERATE:
  `phase3_selection/review/validation/phase3_plot_validation_corrected_scope_20260523T.md`
  found Category A boundary tick-label overlap in the nine ratio diagnostics.
- Fix committed as `59b8f0e fix(phase3): suppress ratio boundary tick labels`.
- Fresh plot re-review PASS:
  `phase3_selection/review/validation/phase3_plot_validation_corrected_scope_rereview2_20260523T.md`
  verified the boundary tick collision is gone in all affected PNGs, `sharex=True`
  and `hspace=0` remain intact, `pixi run lint-plots` passed, and no Category A
  or B plot issues remain.
- Orchestrator regression checklist after Phase 3 review: no unresolved
  validation failure; no systematic breakdown exists yet; no GoF toy or
  flat-prior gate exists yet; no tautological validation or visually identical
  independent distributions were accepted; no final result or fit chi2 is quoted;
  D10/D15/D16-D21 are either fulfilled at Phase 3 preparation depth or explicitly
  handed to Phase 4 with provenance and anti-tautology guards. No regression
  trigger is raised.

## 2026-05-23 UTC — Phase 4a corrected-scope expected executor start

- Executor role started from `/sandbox/work/jfc/src/agents/executor.md` for
  corrected-scope Phase 4a expected inference. Repository instructions require
  subagents to run as `model: "opus"`, but this execution tool exposes no opus
  selector; the compatibility limitation is recorded in
  `phase4_inference/logs/executor_phase4a_corrected_scope_20260523T.md`.
- No Read tool is exposed in this session. Complete-file shell reads are used
  as fallback, and all Python execution will run through `pixi`.
- `rg` is unavailable, so `find`/`grep` fallbacks are used for file discovery
  and search.
- Wrote `phase4_inference/4a_expected/corrected_scope_plan.md` before writing
  corrected Phase 4a code or outputs. The plan separates hadronic lineshape
  preparation, MC-only expected thrust correction/validation, conditional
  thrust-based alpha_s, and published-input reference quantities.

## 2026-05-23 Phase 4a Corrected Scope Executor

- Refreshed the corrected-scope Phase 4a plan before touching scripts or
  outputs. Tool limitation: no full-file Read tool is exposed, `rg` is not
  installed, and the spawn interface exposes no `model: "opus"` override.
- Added a corrected Phase 4a executor chain for MC-only thrust expected
  correction, hadronic lineshape readiness, published-input reference status,
  plotting, artifact writing, and consistency checks.
- Decision: hadronic lineshape fitted values remain preparation-only unless
  exact period mapping, active luminosity/beam-energy covariance, background
  inputs, off-peak acceptance, and ISR fit model are complete. Thrust-based
  alpha_s remains unquoted until theory, hadronization corrections, and
  particle-level semantic validation are implemented.
- Execution completed: `pixi run p4a` and `pixi run all` both passed. The
  thrust split closure passed with full-covariance chi2/ndf = 7.18/9
  (p = 0.618), all graded stress tests passed, the NNLS alternative
  correction cross-check passed, `pixi run lint-plots` passed, and
  `git diff --check` passed.
- Two local implementation fixes were required and resolved: `mplhep.plot`
  did not expose `mpl_magic` in this environment, so plotting now uses
  `mh.mpl_magic`; the artifact checker required an explicit
  `input_provenance.json` handoff reference, which was added.

## 2026-05-23 UTC — Phase 4a corrected-scope fixer checkpoint

- Fixer role used `/sandbox/work/jfc/src/agents/fixer.md` for the corrected-scope
  Phase 4a arbiter findings. Repository instructions require `model: "opus"`,
  but this tool exposes no opus selector; the limitation is recorded in
  `phase4_inference/logs/fixer_phase4a_corrected_scope_20260523T.md`.
- Corrected thrust validation serialization: stress tests now report reduced
  full-covariance chi2 as the primary statistic, diagonal chi2 is labelled as
  diagnostic-only, stress pull RMS and overcoverage diagnostics are serialized,
  and the NNLS alternative-method pass/fail uses reduced statistical covariance
  independent of the correction-method outer product. Verification:
  `pixi run p4a-thrust` passed; NNLS primary p-value is 0.1075.
- Refreshed Phase 4a thrust validation figures and captions so top-label
  collisions are removed, stress-test p-values use the full-covariance metric,
  and the zero truth-tree semantic curve is labelled as unresolved rather than
  exculpatory. Verification: `pixi run p4a-plots` and `pixi run lint-plots`
  passed.
- Added D1-D21 structured Phase 4a commitment traceability and a documented
  published-thrust-reference recovery failure record. Verification:
  `pixi run p4a-status`, `pixi run p4a-artifact`, and `pixi run p4a-check`
  passed.

## 2026-05-23 UTC — Phase 4a fixer: Phase 2/3 diagnostic plot fixes

- Addressed the remaining Phase 2/3-sourced plot findings named by the Phase
  4a arbiter. `phase2_exploration/src/plot_exploration.py` now quarantines
  the poor `aplanarity` and `charged_multiplicity` data/MC agreement in
  captions, and displays the `particle_multiplicity` ratio in a central range
  so sparse low-multiplicity outliers do not hide the evaluable bulk.
- `phase3_selection/src/plot_hadronic_diagnostics.py` now replaces visible
  `passesAll` cutflow wording with publication-quality archive-selection text,
  shortens affected charged-multiplicity ratio labels to `Data/MC`, and
  shortens N-1 threshold lines so the visible-momentum threshold no longer runs
  through the experiment-label area.
- `phase4_inference/src/plot_p4a_expected.py` now copies the seven refreshed
  upstream diagnostic PDF/PNG pairs into the Phase 4a output figure directory
  during `p4a-plots`, making the Phase 4a reviewed figure set reproducible.
- Verification: `pixi run p2-plots`, `pixi run p3-plots`,
  `pixi run p4a-plots`, `pixi run lint-plots`, and `git diff --check` passed.
  The first `p2-plots` attempt failed because an overlong diagnostic legend
  title could not be auto-fit by `mplhep`; the legend title was shortened and
  quarantine wording was kept in captions and AN-facing text.

## 2026-05-23 Phase 4a corrected-scope AN v3 typesetting checkpoint

Diagnosed the failed `ANALYSIS_NOTE_4a_v3` build as a path/pipeline issue:
the initial compile did not consistently follow the v2 Phase 4a typesetter
sequence from the output directory, leaving a partial 5-page TeX result with
undefined citation warnings and no acceptable PDF. Rebuilt v3 from
`phase4_inference/4a_expected/outputs` with pandoc, `pandoc-crossref`,
`--citeproc`, the Phase 4a preamble, the existing TeX postprocessor, the
table-caption repair, and Tectonic. The rebuilt log reports 35 pages and
the PDF is present at
`phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v3.pdf`.

Verification for the AN v3 checkpoint passed with `pixi run p4a-check`,
`pixi run lint-plots`, and `git diff --check`.

## 2026-05-23 Phase 4a v3 re-review fixer: legend and overfull cleanup

Started a targeted v3 re-review fix for the remaining Category A/B findings.
The required `opus` subagent model is not selectable in this tool environment,
so this fixer is proceeding with the inherited model and recording the
limitation. The fix is limited to the `thrust_systematic_impacts` legend
collision and severe AN v3 overfull hboxes from long audit/status table text;
no physics numbers or corrected-scope claims are being changed.

Completed the targeted fix. `pixi run p4a-plots` regenerated
`thrust_systematic_impacts.{png,pdf}` through the existing plot task; visual
inspection shows the legend no longer overlaps the ALEPH Open Simulation label
or the plotted peak. `ANALYSIS_NOTE_4a_v3.{tex,pdf,log}` was rebuilt after
shortening/reflowing the affected table status strings. The rebuilt log records
35 pages, no undefined citations/references, and no severe overfull hboxes from
the reviewer-flagged rows. Two small unrelated overfulls remain, 14.13042 pt
and 7.75351 pt. Verification passed with `pixi run p4a-check`,
`pixi run lint-plots`, and `git diff --check`.

## 2026-05-23 Phase 4a v3 second narrow layout fixer

Started the second targeted layout fix for
`thrust_systematic_impacts.png`. The required `opus` subagent model is not
selectable in this tool environment, so this fixer proceeds with the inherited
model and records that limitation. Scope is limited to the remaining
experiment-label/data collision: the orange correction-method peak still
occupied the upper-left experiment-label region after the previous legend fix.
The code change is figure-specific and moves the experiment label above the
axes for `thrust_systematic_impacts` using the existing `mplhep` label API; no
physics values or AN prose are changed.

Completed the second narrow layout fix. `pixi run p4a-plots` regenerated the
figure through the existing task. Visual inspection of
`thrust_systematic_impacts.png` shows the `ALEPH Open Simulation` label above
the axes, the legend in the upper-right whitespace, and the plotted curves
separated from both text blocks. `ANALYSIS_NOTE_4a_v3.pdf` and
`ANALYSIS_NOTE_4a_v3.log` were rebuilt from the existing v3 TeX so the PDF
embeds the updated figure; the TeX source was unchanged because the
markdown/prose and figure include path did not change. The rebuilt log records
35 pages and no undefined citation/reference diagnostics. Required checks
passed: `pixi run p4a-check`, `pixi run lint-plots`, and `git diff --check`.
Residual warnings are the previously accepted small overfull hboxes at
14.13042 pt and 7.75351 pt.

## 2026-05-23 UTC - Phase 4b executor implementation start

- Approved Phase 4b plan-first output and began implementation of the corrected
  hadronic/thrust 10 percent validation scope.
- Added the p4b partial-data, plotting, artifact-writing, and checking scripts
  plus pixi tasks. The split is deterministic BLAKE2b hashing over fixed seed,
  file, entry index, `RunNo`, and `EventNo`; no non-deterministic fallback is
  used.
- Blinding guards in the implementation exclude full-data corrected thrust,
  Phase 4c observed results, local lepton/R_l/N_nu/alpha_s fabrication, and
  count-derived luminosity.
- Initial verification before running data passed: `pixi run py -m py_compile`
  on the new scripts, a no-bare-`print(` check on the new scripts, and
  `git diff --check`.

## 2026-05-23 UTC - Phase 4b executor outputs and verification

- Ran `pixi run p4b-partial`; the fixed-seed split selected 305,413 of
  3,050,610 entries and 289,131 selected hadronic events. The selected-key
  digest is `835d24b1caca6aa95fc5ad0ad5caa19c`.
- Produced Phase 4b result JSONs, `partial_thrust_arrays.npz`, seven PDF/PNG
  figure pairs, `figure_captions.json`, `references.bib`, and
  `phase4_inference/4b_partial/outputs/INFERENCE_PARTIAL.md`.
- Ran `pixi run p4b` successfully after a wording-only checker fix requiring
  the exact phrase "not a final observed result" in the artifact.
- Verification passed: `pixi run p4b-check`, `pixi run p4b`,
  `pixi run lint-plots`, `pixi run p4a-check`, and `git diff --check`.
- `pixi run all` was not run because it regenerates reviewed upstream Phase
  2/3/4a artifacts and would create timestamp churn. The scoped p4b chain plus
  p4a check verifies the current deliverable without changing reviewed
  upstream outputs.
- Validation finding carried to review: the corrected 10 percent thrust shape
  compared with Phase 4a expected truth has full-covariance chi2/ndf =
  34.8006/9 = 3.8667 with p = 6.46e-05. This exceeds the predeclared chi2
  alarm and was not tuned away.

## 2026-05-23 UTC - Phase 4b regression fix delegation

- Committed the Phase 4b regression investigation outputs in
  `94a74f8` (`review(phase4b): add regression ticket`).
- Process limitation: the available subagent spawn tool does not expose the
  required `opus` model override. The fixer will be spawned with the inherited
  model, and this deviation is recorded here for audit.

## 2026-05-23 UTC - Phase 4b regression fixer start

- Fixer role started from `/sandbox/work/jfc/src/agents/fixer.md` for
  `phase4_inference/4b_partial/review/regression/REGRESSION_TICKET.md`.
- Compatibility limitation: repository instructions require subagents to run as
  `model: "opus"`, but this execution tool exposes no `opus` selector. This
  fixer is proceeding with the inherited model and also records the limitation
  in `phase4_inference/logs/fixer_phase4b_regression_20260523T205342Z.md`.
- Approved scope: preserve the fixed-seed 10 percent split exactly; add
  partitioned thrust diagnostics for peak, 1994 near-peak, sideband/scan, and
  all-scan cross-checks; do not retune corrections or uncertainties; do not
  produce full-data or Phase 4c outputs.

## 2026-05-23 UTC - Phase 4b partition diagnostics checkpoint

- Implemented partitioned Phase 4b thrust diagnostics in
  `phase4_inference/src/p4b_partial_data.py` and regenerated JSON/NPZ outputs
  with `pixi run p4b-partial`.
- The fixed-seed 10 percent split was preserved exactly: selected-key digest
  remains `835d24b1caca6aa95fc5ad0ad5caa19c`.
- New primary validation partition is `peak`, matching D19 peak-only nominal
  scope; `all_scan` is retained as a cross-check-only partition. Additional
  serialized partitions are `1994_near_peak`, `near_peak_side`, `low_scan`,
  `high_scan`, and `off_peak_sideband`.
- Diagnostic outcome: `peak` still has chi2/ndf = 35.549/9 = 3.950 with
  p = 4.766e-05 and status `review_required_chi2_alarm`; `1994_near_peak`
  has chi2/ndf = 38.143/9 = 4.238 with p = 1.641e-05. This means the
  regression cannot be cleared by demoting all-scan aggregation alone and must
  be documented for Phase 4a/Phase 3 escalation consideration after artifact
  propagation.
- Verification before checkpoint commit: `pixi run p4b-check` passed and
  `git diff --check` passed.

## 2026-05-23 UTC - Phase 4b plot and artifact propagation

- Committed the partition-diagnostics checkpoint in `35c51d3`
  (`fix(phase4b): add thrust partition diagnostics`).
- Updated Phase 4b plotting so the existing primary thrust figures now render
  the D19-aligned `peak` partition, with `all_scan` rendered as explicitly
  cross-check-only figures. Added the partition chi2 summary and peak/all-scan
  whitened-residual figures.
- Fixed the reviewer-flagged pull-plot issue by moving the pull legend outside
  the axes and away from the +3 diagnostic threshold line.
- Updated `INFERENCE_PARTIAL.md`, figure captions, and the Phase 4b checker to
  require `partial_thrust_partition_diagnostics.json`, D19 scope, all-scan
  cross-check labelling, partition arrays, and the no-tuning metadata.
- Verification passed for this group: `pixi run py -m py_compile` on the
  changed scripts, `pixi run p4b-plots`, `pixi run p4b-artifact`,
  `pixi run p4b-check`, `pixi run lint-plots`, and `git diff --check`.

## 2026-05-23 UTC - Phase 4b v2 note and PDF

- Produced non-destructive `ANALYSIS_NOTE_4b_v2.{md,tex,pdf,log}` from the
  v1 note, with the D19-aligned peak partition as the primary validation and
  `all_scan` labelled cross-check only.
- The v2 note propagates the partition results: peak chi2/ndf =
  35.5490/9 = 3.9499 with p = 4.77e-05, maximum absolute pull 3.018, pull
  RMS 1.618, and status `review_required_chi2_alarm`.
- Built the PDF through pandoc, `postprocess_tex.py`, deterministic table
  caption repair, and Tectonic. The Tectonic log records 45 pages, no
  undefined references/citations, no multiply-defined-reference diagnostics,
  and no fatal errors. Seven non-fatal overfull boxes remain, all from compact
  source-summary table rows after table tightening.
- Final scoped verification passed: `pixi run p4b-check`,
  `pixi run lint-plots`, and `git diff --check`.

## 2026-05-24 UTC - Phase 4a hadronic correction candidate recovery

- Started a targeted Phase 4a executor pass for the corrected hadronic-only
  continuation scope. Recorded the tooling limitations that no subagent
  `model: "opus"` override and no Read tool are exposed in this environment.
- Wrote the plan artifact
  `phase4_inference/4a_expected/hadronic_corrections_plan.md` before analysis
  code edits.
- Re-extracted ALEPH CERN-EP-99-104 with `pixi exec --spec poppler
  pdftotext -layout` and recovered hadronic correction candidates from
  Sections 6.2, 8.1, 8.2, 8.3, 12, and 13.
- Added published ALEPH candidate efficiencies, backgrounds, systematics,
  off-peak MC/acceptance evidence, and fit-contract metadata. These are
  explicitly candidate-only for the local compact aftercut archive.
- No final `M_Z`, `Gamma_Z`, `sigma0_had`, local `R_l`, local `N_nu`, or
  alpha_s result was quoted. No blocker was removed; local applicability,
  covariance, and non-circular correction requirements remain.
- Verification passed for `pixi run p4a-hadronic-continuation`,
  `pixi run p4a-hadronic-artifact`, `pixi run p4a-check`,
  `pixi run p4b-check`, `pixi run lint-plots`, and `git diff --check`.
  `pixi run d19-thrust-downstream-gate` failed as expected with
  `unsupported_downscope_required`.

## 2026-05-24 UTC - Hadronic applicability fixer start

- Fixer role started from `agents/fixer.md` for the targeted Phase 4a hadronic applicability review iteration.
- Process limitation: repository instructions require subagents to run as `model: "opus"`, but this execution tool exposes no opus selector. This fixer proceeds under the inherited model and records the limitation in `phase4_inference/logs/fixer_hadronic_applicability_20260524T.md`.
- Tooling limitation: no dedicated Read tool is exposed and `rg` is unavailable; complete-file shell reads and grep/find fallbacks are used. Analysis scripts will be run only through pixi.
- Finding B1 means the existing forbidden-result guard protects `INFERENCE_EXPECTED.md` but not the new hadronic applicability markdown; fixed means the applicability artifact fails the check if accidental final `M_Z`, `Gamma_Z`, `sigma0_had`, local lepton-channel, local `R_l`, local `N_nu`, or local `R_l` alpha_s result quotes appear while allowing blocked/status/null mentions.
- Finding B2 means the diagnostic rate denominator uses published luminosity but the local pull uncertainty currently omits the published luminosity statistical relative uncertainty; fixed means rows with ALEPH Table 4 `stat_error_per_mil` include that term, and rows without it are explicitly labelled missing/diagnostic rather than treated as zero.
- Scope guard: no final `M_Z`, `Gamma_Z`, `sigma0_had`, local lepton-channel quantity, local `R_l`, local `N_nu`, local `R_l` alpha_s, or D19 continuation will be activated or quoted.

## 2026-05-24 UTC - Hadronic applicability fixer completion

- Resolved B1 by extending `phase4_inference/src/check_expected_artifact.py` so `pixi run p4a-check` scans `HADRONIC_APPLICABILITY.md` for forbidden final/local result quotes and requires explicit blocked-status phrases. Allowed blocked/status mentions remain accepted.
- Resolved B2 by extending `phase4_inference/src/p4a_hadronic_applicability.py` so the diagnostic local rate uncertainty includes ALEPH Table 4 `stat_error_per_mil` as a published luminosity statistical relative uncertainty when available. Rows without that field are explicitly labelled `missing_table4_stat_error_per_mil_diagnostic_only`; no zero luminosity uncertainty is silently substituted.
- Regenerated `hadronic_applicability_diagnostics.json`, `.csv`, `HADRONIC_APPLICABILITY.md`, and `hadronic_applicability_cross_sections.{pdf,png}` with `pixi run p4a-hadronic-applicability`. The ratio-panel y-axis label is now `Candidate / Table 21`.
- Updated diagnostic conclusion: unchanged, `no_local_candidate_clears_semantic_review`. Mean ratios remain unchanged; max diagonal pulls are now 156.70 for archive/ISR/paired candidates, 102.05 for generated-before, and 187.43 for raw selected rate. D19 remains blocked.
- Verification passed: `pixi run p4a-hadronic-applicability`, `pixi run p4a-check`, `pixi run p4b-check`, and `pixi run lint-plots`. `pixi run d19-thrust-downstream-gate` failed as expected with `D19 unsupported_downscope_required`. A first `git diff --check` found only a trailing blank line introduced during logging; cleanup is in progress before final commit.
- Final whitespace and guard verification: synthetic forbidden-result probe was rejected by the new scanner, and `git diff --check` passed after log cleanup.

## 2026-05-24 UTC - Run/period local metadata recovery executor start

- Started a diagnostic local archive metadata recovery pass for the ALEPH
  hadronic lineshape blocker.
- Repository instructions require analysis subagents to run as
  `model: "opus"`, but this execution interface exposes no opus model
  override. The executor proceeds under the inherited model and records the
  limitation in
  `phase4_inference/logs/executor_run_period_local_20260524T.md`.
- Wrote the required plan artifact
  `phase4_inference/input_recovery/plan_run_period_local.md` before diagnostic
  code or source-recovery artifact content.
- Scope guard: this pass will inspect only local metadata and source
  recoverability. It will not derive final cross sections, quote final
  lineshape parameters, use archive fractions as corrections, or revive D19
  thrust.

## 2026-05-24 UTC - Run/period local metadata recovery executor completion

- Added `phase4_inference/src/inspect_run_period_local.py` plus pixi task
  `p4-run-period-local`, and updated the `all` task to include the diagnostic.
- Produced
  `phase4_inference/input_recovery/outputs/run_period_local_metadata.md` and
  `.json`.
- Diagnostic status: `local_metadata_insufficient`. Local `year` and `Energy`
  support nearest-energy candidate grouping to 12 transcribed ALEPH Table 4
  rows, and local `RunNo` ranges can be reported for those candidates. The
  local archive still does not provide official Table 4 run boundaries, period
  labels, luminosity denominators, prescale/subsample semantics, or archive
  sampling fractions.
- Verification passed: `pixi run p4-run-period-local`, `pixi run p4a-check`,
  `pixi run p4b-check`, `pixi run lint-plots`, and `git diff --check`.
  D19 thrust was not used or revived.

## 2026-05-24 UTC - Run/period source recovery fixer

- Started from `agents/fixer.md` for the targeted run-period recovery
  validation and constructive findings. Process limitation: repository
  instructions request subagents with `model: "opus"`, but this spawn
  interface exposes no opus override, so this fixer proceeded under the
  inherited model and recorded the limitation in
  `phase4_inference/logs/fixer_run_period_recovery_20260524T.md`.
- Resolved the Category A DPHEP source finding by removing unsupported 1995
  run-range and event-count claims from
  `run_period_source_recovery.md/json`; no replacement numeric claims were
  introduced.
- Resolved the coupled Category A CLAS 16 wording by limiting the source claim
  to track count, track quality, angular, and total charged-energy context.
- Addressed the Category B namespace issue by stating that DPHEP 1995 context
  is not usable as a local ROOT `RunNo` cross-check unless an explicit
  run-number namespace/conversion or file-provenance mapping is recovered, and
  adding that request to `UNBLOCKING_REQUEST.md`.
- Verification passed: scoped stale-string search for the unsupported DPHEP
  range/count claims and unsupported CLAS 16 thrust wording in source/unblocking
  artifacts, `pixi run py -m json.tool
  phase4_inference/input_recovery/outputs/run_period_source_recovery.json`,
  `pixi run p4a-check`, `pixi run p4b-check`, and `git diff --check`.

## 2026-05-24 UTC - Unblocking JSON cleanup fixer

- Addressed the non-blocking Category C cleanup noted by the run-period
  recovery arbiter: the legacy
  `phase4_inference/input_recovery/outputs/unblocking_request.json` now
  carries the same local ROOT `RunNo` namespace/conversion or file-provenance
  request already present in `UNBLOCKING_REQUEST.md` and
  `run_period_source_recovery.json`.
- Process limitation: repository instructions request subagents with
  `model: "opus"`, but this spawn interface exposes no opus override, so this
  scoped fixer proceeded under the inherited model and recorded the limitation
  in `phase4_inference/logs/fixer_unblocking_json_20260524T.md`.
- No physics conclusions, final results, D19, local lepton, `R_l`, or `N_nu`
  paths were changed or revived.

## 2026-05-24 UTC - Hadronic ISR model contract executor start

- Started the ALEPH hadronic ISR-convoluted Breit-Wigner model contract pass.
- Process limitation: repository instructions request analysis subagents with
  `model: "opus"`, but this spawn interface exposes no opus model override.
  This executor proceeds under the inherited model and records the limitation
  in `phase4_inference/4a_expected/plan_hadronic_isr_model.md`,
  `phase4_inference/logs/executor_hadronic_isr_model_20260524T.md`, this
  experiment log, and the final response.
- Wrote the required plan artifact before any contract artifact or script.
- Public source lookup note: re-opened the CERN CDS ALEPH EP-99-104 record/PDF
  to confirm the citable source target for Section 13 model-contract recovery;
  the contract will rely on local ALEPH transcriptions plus this cited public
  source record, not on LLM memory.
- Scope guard: this pass will not fit local archived yields, published
  Table 21 cross sections, or any final result, and will not quote final
  `M_Z`, `Gamma_Z`, `sigma0_had`, `R_l`, `N_nu`, or `alpha_s`.

## 2026-05-24 UTC - Hadronic ISR model contract executor completion

- Added `phase4_inference/src/p4a_hadronic_isr_model_contract.py`, pixi task
  `p4a-hadronic-isr-model`, and inserted the task into `p4a` and `all`.
- Produced
  `phase4_inference/4a_expected/outputs/HADRONIC_ISR_MODEL_CONTRACT.md` and
  `phase4_inference/4a_expected/outputs/hadronic_isr_model_contract.json`.
- Updated `phase4_inference/src/check_expected_artifact.py` so `pixi run
  p4a-check` requires the new contract files, readiness statuses, anti-fit
  guards, and `toy_not_fit_authorized` provenance checks.
- Executive status: `contract_recovered` and `toy_sanity_only`; final fit
  remains `blocked_for_final_fit` because `missing_zfitter_equivalent` and
  `missing_full_covariance` remain true and local corrected hadronic inputs
  remain non-circularly incomplete.
- Verification passed: py_compile, `pixi run p4a-hadronic-isr-model`, JSON
  validation, `pixi run p4a-check`, `pixi run p4b-check`, and
  `git diff --check`.

## 2026-05-24 UTC - Hadronic covariance contract check fixer

- Addressed the Category B finding from
  `phase4_inference/4a_expected/review/critical/hadronic_contracts_critical_review_20260524T.md`:
  `p4a-check` now requires and sanity-checks both
  `phase4_inference/4a_expected/outputs/HADRONIC_COVARIANCE_CONTRACT.md` and
  `phase4_inference/4a_expected/outputs/hadronic_covariance_contract.json`.
- Added JSON checks for the covariance contract executive status, final-result
  guards, active preparation-only selected-count covariance with 12x12
  dimensions, active preparation-only Table 4 luminosity statistical
  covariance with measured-row dimensions, inactive/ambiguous beam-energy
  status, and missing/blocking correction/background, Ref. 41, and final
  corrected cross-section covariance statuses.
- Neighborhood check: the covariance markdown is now included in the existing
  forbidden-result scan and required blocked-status phrase checks.
- Process limitation: repository instructions request subagents with
  `model: "opus"`, but this spawn interface exposes no opus override, so this
  fixer proceeded under the inherited model and recorded the limitation in
  `phase4_inference/logs/fixer_hadronic_contracts_check_20260524T.md`.
- Verification passed: `pixi run py -m py_compile
  phase4_inference/src/check_expected_artifact.py`, `pixi run p4a-check`,
  `pixi run p4b-check`, and `git diff --check`.
## 2026-05-24 UTC - Hadronic correction applicability executor start

- Started executor pass for the hadronic correction/background applicability
  contract.
- Wrote plan artifact
  `phase4_inference/4a_expected/plan_hadronic_corrections.md` before code or
  final contract content.
- Opened session log
  `phase4_inference/logs/executor_hadronic_corrections_20260524T.md`.
- Process limitation: repository instructions request subagents with
  `model: "opus"`, but this spawn interface exposes no model override.
- Tooling limitation: no dedicated Read tool is exposed in this interface, and
  `rg` is unavailable locally; repository discovery used `find` and shell
  reads.
- Initial guard: do not activate final corrections, derive correction factors
  from Table 21 agreement, or quote final corrected cross sections or fitted
  `M_Z`, `Gamma_Z`, `sigma0_had`.

## 2026-05-24 UTC - Hadronic correction applicability script

- Added `phase4_inference/src/p4a_hadronic_correction_contract.py` to generate
  the non-final correction/background applicability contract from existing
  source-recovery JSON and the transcribed ALEPH EP-99-104 inputs.
- The generator explicitly separates official ALEPH correction candidates from
  local compact archive applicability and preserves the anti-circularity guard:
  no Table 21 agreement, implied archive fraction, or local selected-rate
  comparison is used to derive a correction.

## 2026-05-24 UTC - Hadronic correction applicability contract output

- Generated
  `phase4_inference/4a_expected/outputs/HADRONIC_CORRECTION_CONTRACT.md` and
  `phase4_inference/4a_expected/outputs/hadronic_correction_contract.json`.
- Contract status: `nonfinal_applicability_contract_source_traced`.
- All official ALEPH hadronic trigger, charged-track, calorimeter, combined
  selection, off-peak acceptance, and fit-contract items remain
  candidate-only or source-evidence-only for the local compact archive.
- No correction/background component became active for final corrected cross
  sections because local denominator equivalence, source-specific background
  channel applicability, off-peak detector closure, and correction/background
  covariance remain unrecovered.
- Verification passed: py_compile, generator execution, JSON validation,
  `pixi run p4a-check`, `pixi run p4b-check`, and `git diff --check`.
## 2026-05-24T12:14:15Z — executor_hadronic_offpeak plan

- Started scoped executor pass for the Phase 4a hadronic off-peak acceptance/detector-MC coverage blocker.
- Required context was read from the executor definition, `prompt.md`, `AGENTS.md`, `phase4_inference/CLAUDE.md`, current hadronic Phase 4a artifacts, input recovery summaries, EP-99-104 source transcription, `COMMITMENTS.md`, and `phase1_strategy/outputs/STRATEGY.md`.
- Process limitation: repository instructions request subagents with `model: "opus"`, but this spawn interface exposes no opus model override.
- Tooling limitation: repository instructions ask subagents to use a dedicated Read tool, but this interface exposes no such tool; required context was read with non-mutating shell commands.
- Wrote `phase4_inference/4a_expected/plan_hadronic_offpeak.md` before final contract artifact content or code.

## 2026-05-24T12:19:38Z — executor_hadronic_offpeak contract generation

- Added `phase4_inference/src/p4a_hadronic_offpeak_acceptance.py` within the allowed write scope to deterministically assemble a non-final off-peak acceptance coverage contract from existing source-recovery and local-metadata JSON artifacts.
- Public-source lookup found EP-99-104 official-analysis off-peak MC and energy-dependent efficiency context but no public source proving local compact-aftercut schema equivalence, matched off-peak detector-level MC, or an acceptance-vs-energy correction with uncertainties/covariance for the local archive.
- Wrote `phase4_inference/4a_expected/outputs/HADRONIC_OFFPEAK_ACCEPTANCE.md` and `phase4_inference/4a_expected/outputs/hadronic_offpeak_acceptance.json`.
- The contract deliberately keeps `offpeak_correction_activated=false`, `table21_or_archive_fraction_used_for_correction=false`, and `blocked_for_final_cross_sections=true`.

## 2026-05-24T13:04:43Z — Phase 4a note writer v4 planning

- Started `ANALYSIS_NOTE_4a_v4.md` note-writing pass to integrate reviewed hadronic-only preparation contracts after v3.
- Recorded process limitation: repository instructions require `model: "opus"` for subagents, but this spawn interface exposes no model override.
- Scope guard retained: local four-channel/leptonic quantities and D19 thrust remain blocked/downscoped; hadronic lineshape preparation remains active and non-final.

## 2026-05-24 UTC - Phase 4a v4 typesetting

- Generated `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v4.tex` from the v4 markdown with pandoc, pandoc-crossref, citeproc, and the standard Phase 4 inference preamble.
- Applied repository postprocessing and TeX-only layout fixes for converted table captions and long machine-readable identifiers.
- Compiled `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v4.pdf` with tectonic through Pixi; log checks found no unresolved references/citations and no overfull hboxes.
- Process limitation recorded: repository instructions request `model: "opus"` for subagents, but this spawn interface exposes no model override.

## 2026-05-24 UTC - Phase 4a v4 review-iteration fixer

- Fixer role started from `/sandbox/work/jfc/src/agents/fixer.md` for the Phase 4a v4 plot-validation and critical-review blocking findings. Process limitation: repository instructions request subagents with `model: "opus"`, but this spawn interface exposes no opus/model override; the limitation is recorded in `phase4_inference/logs/fixer_4a_v4_review_iteration_20260524T.md`.
- Resolved the plot-validation Category A finding by moving the `thrust_response_matrix` experiment label to the reserved top label band (`loc=0`) and regenerating `thrust_response_matrix.{pdf,png}`. Visual inspection confirms `ALEPH Open Simulation` is readable on the white margin, not over the dark colormap.
- Resolved the critical-review readiness-table Category B finding by aligning `@tbl:lineshape-readiness` in `ANALYSIS_NOTE_4a_v4.md` with `hadronic_lineshape_status.json.requirements`, including the active archived selected-yield row, exact JSON status strings, and the correct off-peak detector-modelling evidence.
- Resolved the efficiency-options provenance Category B finding by replacing the nonexistent `hadronic_lineshape_status.json.phase3_efficiency_options` source text with `phase3_selection/outputs/hadronic_efficiency_inputs_corrected_scope.json` and the row-level `mc_efficiency` blocks in `phase4_inference/4a_expected/outputs/hadronic_lineshape_input_table.json`.
- Rebuilt `ANALYSIS_NOTE_4a_v4.{tex,pdf,log}` through Pixi-managed pandoc, postprocess, deterministic table-layout repair, and tectonic. Verification passed: `pixi run p4a-check`, `pixi run lint-plots`, no remaining `phase3_efficiency_options` references in the v4 note markdown or generated TeX, no overfull/undefined-reference/citation diagnostics in the final log, and `git diff --check`.

## 2026-05-24T14:21Z — Phase 4a v4 arbiter adjudication

- Recorded spawn limitation: this interface exposes no `model: "opus"` override, despite repository instructions requiring it for subagents.
- Adjudicated Phase 4a v4 reviews, including the original critical BLOCKED findings, critical re-review PASS, original plot FAIL, plot re-review FAIL, plot re-review iteration 2 PASS, physics PASS, constructive PASS, BibTeX PASS, and fix records.
- Final arbiter verdict: PASS for Phase 4a v4 preparation only, with zero unresolved Category A/B findings. This does not authorize Phase 4b execution, Phase 4c, human gate, unblinding, final local Z-lineshape/lepton/`R_l`/`N_nu`/alpha-s results, or D19 thrust continuation.
- Verification passed: `pixi run p4a-check`, `pixi run lint-plots`, `git diff --check`, `pdfinfo` smoke check, `pdftotext` readiness/provenance smoke check, and `ANALYSIS_NOTE_4a_v4.log` warning smoke check.

## 2026-05-24 UTC - Phase 4b v4 status-only typesetting

- Recorded spawn limitation: repository instructions require `model: "opus"` for subagents, but this interface exposes no model override.
- Generated `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v4.tex` from the v4 status-only markdown with pixi-managed pandoc, pandoc-crossref, citeproc, and the Phase 4 inference preamble.
- Applied repository postprocessing and a TeX-only table-caption layout repair matching the established Phase 4b v3 pattern; no physics content, numbers, conclusions, scope, or bibliography entries were changed.
- Compiled `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v4.pdf` with pixi-managed Tectonic. The log reports 9 pages, no unresolved refs/citations, and no overfull hboxes.
- Verification passed: `pixi run p4b-check`, `pixi run lint-plots`, formatting/log checks, figure path existence checks, and `git diff --check`.

## 2026-05-24 Phase 4b v4 Arbiter

- Adjudicated the Phase 4b v4 status-only package after physics, critical, constructive, plot-validation, and BibTeX reviews.
- Verdict: PASS for status-only documentation only; unresolved Category A = 0 and Category B = 0.
- Explicit boundary: this PASS does not authorize the human gate, Phase 4c, full unblinding, final hadronic lineshape parameters, D19 thrust, local lepton channels, local `R_l`, local `N_nu`, or alpha-s.
- Checks run: `pixi run p4b-check`, `pixi run p4a-check`, `pixi run lint-plots`, `git diff --check`, figure-reference smoke check, guard/status grep, TeX log smoke check, and PDF file smoke check.
- Process limitation recorded: this spawn interface exposes no `model: "opus"` override and no dedicated Read tool.

## 2026-05-24T15:42Z - Phase 4b hadronic-lineshape generated-before fixer

- Recorded spawn limitation in `phase4_inference/logs/fixer_phase4b_hadronic_lineshape_generated_before_20260524T.md`: this interface exposes no `model: "opus"` override despite repository instructions requiring it.
- Added the Phase 3 `generated_before_to_reconstructed_selected_efficiency_candidate` as an explicit candidate-only correction scenario in the Phase 4b hadronic-lineshape gate. The `tgenBefore` denominator limitation remains active and is not promoted to final.
- Added three scan-group aggregation for `low_scan`, `peak`, and `high_scan`: summed fixed-seed 10 percent selected yields, summed scaled ALEPH Table 4 luminosities, luminosity-weighted `sqrt(s)`, candidate cross sections for every correction scenario, and `hadronic_lineshape_scan_group_inputs.{json,csv}`.
- Added Table 21 comparison as validation-only overlay with ratios and diagonal pulls; `table21_used_for_calibration=false` is serialized and Table 21 is not used to tune or choose the efficiency.
- Switched the primary toy diagnostic scenario to the generated-before scan aggregate and added `fit_triviality_alarm=true` because three scan points with three toy parameters are algebraically underconstrained. No final local `M_Z`, `Gamma_Z`, or `sigma0_had` is authorized.
- Current generated-before scan aggregate candidates are 10.237 nb (`low_scan`), 31.808 nb (`peak`), and 14.046 nb (`high_scan`) versus luminosity-weighted Table 21 references 9.935 nb, 30.514 nb, and 14.170 nb. This validates scale plausibility only; the human gate remains blocked by denominator semantics, correction/background applicability, off-peak acceptance, full covariance, and ISR-convoluted fit implementation.
- Verification passed: `pixi run p4b-hadronic-lineshape-gate`, `pixi run p4b-hadronic-lineshape-plots`, `pixi run p4b`, `pixi run p4b-check`, `pixi run p4a-check`, `pixi run lint-plots`, and `git diff --check`.

## 2026-05-24 UTC - Phase 4b v5 status/diagnostic note writer

- Started from `/sandbox/work/jfc/src/agents/note_writer.md` and wrote the required plan in `phase4_inference/logs/note_writer_4b_v5_hadronic_gate_20260524T.md` before drafting the note.
- Process limitation recorded: repository instructions require `model: "opus"` for subagents, but this spawn interface exposes no model override. The session proceeded under the inherited model.
- Wrote `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v5.md` as a status/diagnostic update, not a human-gate approval package. The note incorporates the generated-before scan aggregate from commits `5d12f0e` and `d7deb40`, preserves all no-final-result guards, states Table 21 is validation-only with `table21_used_for_calibration=false`, and marks the three-scan-group toy fit as underconstrained with `fit_triviality_alarm=true`.
- Verification passed: referenced figure PDFs exist, `pixi run p4b-check`, and `git diff --check`.

## 2026-05-24 UTC - Phase 4b v5 status/diagnostic typesetting

- Recorded spawn limitation in `phase4_inference/logs/typesetter_4b_v5_hadronic_gate_20260524T.md`: repository instructions require `model: "opus"` for subagents, but this spawn interface exposes no model override.
- Generated `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v5.tex` from the v5 status/diagnostic markdown with pixi-managed pandoc, pandoc-crossref, citeproc, and the Phase 4 inference preamble.
- Applied repository postprocessing plus TeX-only table-caption and wide-table layout repairs. Physics content, numbers, conclusions, scope, figures, and bibliography entries were not changed.
- Compiled `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v5.pdf` with pixi-managed Tectonic. The log reports 10 pages, no unresolved refs/citations, and no overfull hboxes.
- Verification passed: formatting/log checks, referenced figure existence checks, `pixi run p4b-check`, `pixi run lint-plots`, and `git diff --check`.

## 2026-05-24T17:10:00Z - Phase 4b v6 hadronic-lineshape gate implementation start

- Orchestrator approved the v6 executor plan with Phase 4b-only constraints:
  no AN update, no Phase 4c authorization, no final local resonance/lepton/
  `R_l`/`N_nu`/alpha-s/D19 thrust results, and no Table 21 calibration.
- Process limitation remains recorded: repository instructions require
  `model: "opus"` for subagents, but this interface exposes no model
  override; this pass uses the inherited model.
- Tooling limitation remains recorded: this interface exposes no dedicated
  Read tool; implementation inspection used Pixi-backed full-file reads and
  non-mutating shell discovery fallbacks.
- Implementation scope is versioned/non-destructive v6 hadronic-lineshape
  outputs, figures, checks, and Pixi tasks under the existing Phase 4b
  executor boundary.

## 2026-05-24T17:20:00Z - Phase 4b v6 hadronic-lineshape gate implementation verification

- Generated `HADRONIC_LINESHAPE_GATE_v6.md`, row-level v6 JSON/CSV outputs,
  the v6 unblockability matrix, and five v6 figure pairs under
  `phase4_inference/4b_partial/outputs/`.
- The v6 reduced diagnostic uses 12 row-level candidate inputs, excludes
  non-independent/indicative luminosity rows from the reduced fit, uses the
  row-level candidate covariance, and clears only the triviality alarm
  (`ndf=9`, `fit_triviality_alarm=false`). It remains a non-final toy
  diagnostic, not a local resonance-parameter result.
- Human-gate readiness remains false. The explicit remaining blockers are
  exact local period/luminosity denominator mapping, correction/background
  applicability, full generated-to-selected efficiency semantics, off-peak
  acceptance or detector MC, full fit covariance, and ISR-convoluted
  ZFITTER-equivalent fit implementation.
- Verification passed: `pixi run p4b-hadronic-lineshape-gate-v6`, `pixi run
  p4b-hadronic-lineshape-plots-v6`, `pixi run p4b-check`, `pixi run
  p4a-check`, `pixi run lint-plots`, `git diff --check`, Pixi-managed
  `py_compile`, and Pixi-managed JSON validation for the key v6 payloads.
- Final v6 status before commit: `human_gate_package_ready=false`,
  `phase4c_authorized=false`, `final_results_authorized=false`, and
  `downscope_recommendation=formal_review_required`.

## 2026-05-24 UTC - Phase 1 scope-reopen strategy/commitment revision

- Executed the approved non-destructive Phase 1 scope-reopen edit responding
  to `phase1_strategy/review/regression/REGRESSION_TICKET_SCOPE_REOPEN_20260524T.md`.
- Process limitation: repository instructions require subagents with
  `model: "opus"`, but this execution interface exposes no model override;
  the scope-reopen executor used the inherited model and logged the
  limitation.
- Tooling limitation: this interface exposes no dedicated Read tool, so
  required context was read with `pixi run py` full-file reads.
- Added controlling addendum
  `phase1_strategy/outputs/STRATEGY_SCOPE_REOPEN_20260524T.md` without
  overwriting `phase1_strategy/outputs/STRATEGY.md`.
- Appended a dated scope correction to `prompt.md` preserving the blocked
  independent local e/mu/tau, local `R_l`, local `Gamma_l`, local `N_nu`, and
  local `R_l` alpha-s branches.
- Updated `COMMITMENTS.md` so the current D19 implementation remains
  `unsupported_downscope_required`, while a replacement thrust support path is
  active only pending predeclared Phase 3 evidence and review.
- Preserved the hadronic lineshape branch as active only through the six v6
  blockers and explicitly retained no-human-gate, no-Phase-4c,
  no-full-unblinding, and no-final-result guards.

## 2026-05-24 UTC - Phase 1 scope-reopen critical-review fixer

- Process limitation: repository instructions require fix agents to run with
  `model: "opus"`, but this execution interface exposes no opus/model
  override. The fixer used the inherited model.
- Addressed critical-review A1 by tightening D22: event-shape reopening is a
  Phase 3 support question only. No replacement thrust, moment, restricted,
  calibrated, or different event-shape measurement is approved by the
  scope-reopen addendum; any measurement needs a new fully specified Phase 1
  addendum/review before Phase 3 promotion or Phase 4 use.
- Addressed A2 by adding machine-readable hadronic blocker acceptance gates
  with passing status names, required artifacts, citation/source requirements,
  quantitative checks, and failure consequences. Covariance and ISR fit gates
  now require PSD/condition/full-covariance and reference-reproduction checks.
- Addressed A3 by expanding extraction and unfolding convention enumeration
  into row-by-row branch/status/acceptance/artifact tables.
- Addressed B1 by adding a D1-D22 superseded decision map to the addendum and
  aligning `COMMITMENTS.md` with the support-only D22 rule.
- Verification passed: pixi-managed scope-reopen text checks and
  `git diff --check`.
- Human gate remains blocked. Phase 4c, full unblinding, final hadronic
  lineshape results, final event-shape results, local lepton results, local
  `R_l`, local `N_nu`, and alpha-s results remain unauthorized.

## 2026-05-24T19:44:17Z - Phase 3 scope-reopen extension

- Process limitation: repository instructions require subagents with
  `model: "opus"`, but this execution interface exposes no opus/model
  override. The Phase 3 scope-reopen executor used the inherited model.
- Implemented the passed Phase 1 scope-reopen addendum as a non-destructive
  Phase 3 extension. Prior Phase 3 artifacts were not overwritten by the new
  scripts.
- Added hadronic blocker handoff outputs for the six v6 blocker gates:
  period/luminosity mapping remains `period_lumi_mapping_blocked`, generated
  to selected efficiency remains `generated_to_selected_efficiency_blocked`,
  and the remaining correction/background, off-peak acceptance, covariance,
  and ISR-fit blockers remain Phase 4-owned or blocked.
- Added D22 `replacement_event_shape_support.json` and markdown as
  support-only. It sets `approved_for_phase4a=false`,
  `phase4c_authorized=false`, and `final_results_authorized=false`; it does
  not approve any replacement event-shape measurement.
- Preserved D19 failure numbers exactly from the reviewed Phase 3 regression:
  nominal peak chi2/ndf = 23.23012479024515 with p =
  4.1419635703757814e-40; 1994 near peak chi2/ndf = 22.45166577685869 with
  p = 1.2225575164546584e-38.
- No revised Phase 4b residuals, Table 21 ratios, or reduced-fit residuals
  were used to tune Phase 3 choices. Luminosity is not derived from counts,
  and Table 21 is not used for mapping, correction, or calibration.
- Verification passed: `pixi run p3-scope-reopen-hadronic`,
  `pixi run p3-scope-reopen-eventshape`, `pixi run p3-scope-reopen-check`,
  `pixi run p3-scope-reopen`, Pixi-managed `py_compile`,
  `pixi run lint-plots`, and `git diff --check`. Full `pixi run p3` was not
  run because the existing p3 chain rewrites prior Phase 3 artifacts with
  refreshed timestamps, which conflicts with this non-destructive extension.
- 2026-05-24T21:02:45Z: Began tightly scoped Phase 4b scope-reopen readiness/planning step. Recorded executor limitation that the API does not expose `model: "opus"` spawning and will proceed with the inherited model as instructed. Recorded no dedicated Read tool availability and `rg` absence; using full-file shell fallbacks. Authorization remains limited to readiness scoping only: no 10% validation, no human-gate package, no Phase 4c, no full unblinding, and no final/full-data results.
- 2026-05-24T21:05:00Z: Wrote `phase4_inference/4b_partial/plan_scope_reopen_readiness_20260524T.md` before implementation. The plan is limited to readiness/acceptance-criteria aggregation and explicitly blocks Phase 4b execution or human-gate validation until all six hadronic lineshape blockers are resolved by reviewed evidence.
- 2026-05-24T21:10:00Z: Produced the Phase 4b scope-reopen readiness artifact and JSON status. All six hadronic lineshape blockers remain non-passing, Table 21 remains validation-only, D19 remains `unsupported_downscope_required`, D22 remains support-only with `approved_for_phase4a=false`, and the readiness flags keep Phase 4b execution, human gate, Phase 4c, full unblinding, and final results unauthorized.
- 2026-05-24T21:08:22Z: Verification passed for the readiness package: `pixi run p4b-scope-reopen-readiness-check`, `pixi run p4a-scope-reopen-check`, `pixi run p4a-check`, `pixi run lint-plots`, Pixi-managed `py_compile` for the new checker, `git diff --check`, and `git diff --cached --check`.

## 2026-05-24 UTC - Phase 3 D22 support scan

- Process limitation: repository instructions require subagents with
  `model: "opus"`, but this execution interface exposes no subagent spawn API
  or model override. The Phase 3 D22 support-scan executor-equivalent pass used
  the inherited model as instructed.
- Tooling limitation: this API exposes no dedicated Read tool for full-file
  reads, and `rg` is not installed. Required context was read with scoped shell
  fallbacks.
- Wrote the plan artifact
  `phase3_selection/outputs/PHASE3_D22_SUPPORT_SCAN_PLAN_20260524T.md` before
  implementation.
- Non-destructive decision: this scan will not overwrite
  `phase3_selection/outputs/replacement_event_shape_support.json`; it will
  produce new versioned support-scan outputs under the `20260524T` label.
- Ran D22 support scan and wrote `/sandbox/work/jfc/analyses/aleph_zlineshape_alpha_s/phase3_selection/outputs/replacement_event_shape_support_scan_20260524T.json` plus `/sandbox/work/jfc/analyses/aleph_zlineshape_alpha_s/phase3_selection/outputs/REPLACEMENT_EVENT_SHAPE_SUPPORT_SCAN_20260524T.md`. Detector support gate passing branches: none. All candidates remain support-only with `approved_for_phase4a=false`.
- Ran D22 support scan and wrote `/sandbox/work/jfc/analyses/aleph_zlineshape_alpha_s/phase3_selection/outputs/replacement_event_shape_support_scan_20260524T.json` plus `/sandbox/work/jfc/analyses/aleph_zlineshape_alpha_s/phase3_selection/outputs/REPLACEMENT_EVENT_SHAPE_SUPPORT_SCAN_20260524T.md`. Detector support gate passing branches: none. All candidates remain support-only with `approved_for_phase4a=false`.
- Ran D22 support scan and wrote `/sandbox/work/jfc/analyses/aleph_zlineshape_alpha_s/phase3_selection/outputs/replacement_event_shape_support_scan_20260524T.json` plus `/sandbox/work/jfc/analyses/aleph_zlineshape_alpha_s/phase3_selection/outputs/REPLACEMENT_EVENT_SHAPE_SUPPORT_SCAN_20260524T.md`. Detector support gate passing branches: none. All candidates remain support-only with `approved_for_phase4a=false`.
- Verification passed for the D22 support scan: `pixi run p3-d22-support-scan`,
  `pixi run p3-d22-support-scan-check`, Pixi-managed `py_compile` for the new
  scripts, `pixi run lint-plots`, and `git diff --check`. The scan evaluated
  7 shared detector-level branches; no branch passed the detector support gate
  in both required partitions. Existing
  `phase3_selection/outputs/replacement_event_shape_support.json` was not
  modified.
## 2026-05-24 — Phase 4b D22 readiness extension

Added a narrow Phase 4b readiness/status extension incorporating the reviewed
D22 replacement event-shape support scan. The reviewed D22 scan found no
event-shape candidate passing the predeclared detector-support gates in both
required partitions (`peak` and `1994_near_peak`), so no replacement
event-shape measurement path is open downstream. D19 remains
`unsupported_downscope_required`; D22 remains support-only; Phase 4b execution
remains blocked by the existing six hadronic lineshape blockers. No Phase 4b
10 percent validation, human-gate package, Phase 4c authorization, full
unblinding, final lineshape result, event-shape result, local lepton result,
local `R_l`, local `Gamma_l`, local `N_nu`, or alpha-s result was produced or
authorized.

Process limitation: the repository instructions require subagents to be
spawned with `model: "opus"`, but the available spawn API for this session
does not expose an opus model option, so this execution cannot claim opus
compliance.

## 2026-05-24 UTC - Ref. 41 period/covariance recovery extension

- Executed a tightly scoped Phase 4b input-recovery extension for ALEPH Ref.
  41 / ALEPH 99-086 / PHYSIC 99-033 and exact run-period/covariance source
  recovery.
- Process limitation: repository instructions require subagents with
  `model: "opus"`, but this session's API exposes no opus model selector. This
  pass cannot claim opus compliance.
- Tooling limitation: no dedicated Read tool is exposed in this interface, and
  `rg` is unavailable. Required context was inspected with non-mutating
  full-file shell fallbacks.
- Public probes checked old ALEPH ALPUB URL variants, the LAPP activity-report
  evidence, CERN CDS identifier searches, INSPIRE, and HEPData/public indexed
  searches. The LAPP report strengthens bibliographic/source-existence evidence
  for ALEPH 99-086 / PHYSIC 99-033, but the actual Ref. 41 covariance package
  or an equivalent official covariance/run-period package was not recovered.
- Per the approved constraint, bibliographic evidence is not treated as
  blocker-resolving. The exact local period/luminosity mapping and full fit
  covariance blockers remain non-passing, and no final values, activated
  corrections, fit covariance matrices, Phase 4b execution package, 10 percent
  validation, human-gate package, Phase 4c output, full unblinding, local
  lepton result, local `R_l`, local `Gamma_l`, local `N_nu`, event-shape
  result, or alpha-s result was produced.

## 2026-05-24 UTC - ZFITTER-equivalent source/toolchain recovery extension

- Executed the approved scoped source/toolchain recovery pass for the
  `isr_convoluted_fit_implementation` blocker.
- Process limitation: repository instructions require subagents with
  `model: "opus"`, but this session's API exposes no opus model selector. This
  pass cannot claim opus compliance.
- Tooling limitation: no dedicated Read tool is exposed in this interface, and
  `rg` is unavailable. Required context was inspected with non-mutating
  full-file shell fallbacks.
- Public metadata/header probes found official or recoverable source candidates:
  DESY identifies ZFITTER v6.42 via CPC and v6.43/v6.44 by maintainer request;
  Elsevier/Digital Commons Data mirrors ZFITTER v6.42 under DOI
  `10.17632/3s638dgjgh.1` with CPC licence metadata; DIZET v6.45 has an
  arXiv/CPC/Code Ocean trail; TOPAZ0 4.0 has Mendeley/CPC metadata under DOI
  `10.17632/k5mzn97gnk.1`.
- No external Fortran code was integrated, no code payload was downloaded
  beyond metadata/header probes, no pixi build was attempted, and no benchmark
  was run.
- Wrote
  `phase4_inference/input_recovery/outputs/zfitter_equivalent_source_recovery_20260524T.md`
  and
  `phase4_inference/input_recovery/outputs/zfitter_equivalent_source_recovery_20260524T.json`.
- The `isr_convoluted_fit_implementation` blocker remains non-passing:
  `source_candidate_found=true`, `implementation_activated=false`, and
  `blocker_passes=false`. Phase 4b execution, 10 percent validation,
  human-gate package, Phase 4c, full unblinding, final hadronic lineshape
  values, event-shape results, local lepton results, local `R_l`, local
  `Gamma_l`, local `N_nu`, and alpha-s remain unauthorized.

## 2026-05-24 UTC - Phase 4b input-recovery readiness aggregation

- Executed the approved scoped Phase 4b readiness/status aggregation
  incorporating the reviewed Ref. 41 recovery status and reviewed
  ZFITTER-equivalent source-recovery status.
- Process limitation: repository instructions require subagents with
  `model: "opus"`, but this session's API exposes no opus model selector. This
  pass cannot claim opus compliance.
- Tooling limitation: no dedicated Read tool is exposed in this interface, and
  `rg` is unavailable. Required context was inspected with non-mutating
  full-file shell fallbacks.
- Wrote
  `phase4_inference/4b_partial/outputs/PHASE4B_INPUT_RECOVERY_READINESS_EXTENSION_20260524T221920Z.md`
  and
  `phase4_inference/4b_partial/outputs/results/phase4b_input_recovery_readiness_extension_20260524T221920Z.json`.
- The D22 event-shape path remains closed. Ref. 41 package recovery booleans
  remain false. The ISR blocker status is updated to
  `source_candidates_found_not_activated`, but `current_passes` and
  `blocker_passes` remain false.
- All six hadronic lineshape blockers remain non-passing. No Phase 4b
  execution, 10 percent validation, analysis-note/PDF update, human gate,
  Phase 4c, full unblinding, final hadronic lineshape result, event-shape
  result, local lepton result, local `R_l`, local `Gamma_l`, local `N_nu`, or
  alpha-s result was produced or authorized.

## 2026-05-24 UTC - Phase 4b selected-yield readiness status

- Executed the approved scoped Phase 4b selected-yield readiness/status
  aggregation using existing Phase 3 selected-yield evidence only. No full data
  rescan, broad phase task, script, figure, cross-section calculation, fit,
  analysis-note update, PDF update, or human-gate package was produced.
- Process limitation: repository instructions require subagents with
  `model: "opus"`, but this session's API exposes no opus model selector. This
  pass cannot claim opus compliance.
- Tooling limitation: no dedicated Read tool is exposed in this interface.
  Required context was inspected with non-mutating full-file shell fallbacks.
- Wrote
  `phase4_inference/4b_partial/outputs/PHASE4B_SELECTED_YIELD_READINESS_STATUS_20260524T223648Z.md`
  and
  `phase4_inference/4b_partial/outputs/results/phase4b_selected_yield_readiness_status_20260524T223648Z.json`.
- Promoted the existing archived-data selected yields by local scan group
  using exact provenance label `measured_from_archived_data`: `low_scan`
  123613 selected events, `peak` 2444238, `high_scan` 190301, and
  `near_peak_side` 131391. The fixed-seed 10 percent provenance label is
  contrast-only and is not used for full-yield rows.
- Selected-yield availability remains narrower than cross-section or final-fit
  readiness. All six hadronic lineshape blockers remain `current_passes=false`,
  and Phase 4b execution, 10 percent validation, human gate, Phase 4c, full
  unblinding, final hadronic lineshape results, event-shape results, local
  lepton results, local `R_l`, local `Gamma_l`, local `N_nu`, and alpha-s
  remain unauthorized.

## 2026-05-24 UTC - Period/luminosity mapping source extension

- Executed a targeted Phase 4b input-recovery extension for the
  `exact_local_period_and_luminosity_denominator_mapping` blocker. Process
  limitation recorded: repository instructions require `model: "opus"`, but
  this API exposes no opus option.
- Added the 2nd FCC Italy & France Workshop ALEPH-to-EDM4hep deck as useful
  subset-level source context. The deck supports specific 1995 run ranges,
  CLAS 16 selected-count and luminosity examples, Mini-DST file examples, a
  partial-ROOT-file caveat, and FCCAnalysis-vs-ALPHA validation counts, but it
  does not map the local compact ROOT archive to EP-99-104 Table 4 rows or
  luminosity denominators.
- A local metadata-only `pixi run py` check found overlap between FCC-named
  runs and local `LEP1Data1995_recons_aftercut-MERGED.root` `RunNo` values,
  but the counts do not establish a global namespace conversion, archive
  completeness, or sampling semantics.
- Wrote
  `phase4_inference/input_recovery/outputs/period_luminosity_mapping_source_extension_20260524T224955Z.md`
  and matching JSON. The blocker verdict remains
  `blocked_exact_mapping_not_recovered` with `current_passes=false`. No Phase
  4b 10 percent validation, AN/PDF update, human gate, Phase 4c, full
  unblinding, final hadronic lineshape result, local lepton result, local
  `R_l`, local `N_nu`, or alpha-s result was produced or authorized.

## 2026-05-24 UTC - ISR activation-feasibility extension

- Executed a targeted Phase 4b executor extension for the
  `isr_convoluted_fit_implementation` blocker. Process limitation recorded:
  repository instructions require `model: "opus"`, but this API exposes no
  opus option.
- Wrote
  `phase4_inference/input_recovery/plan_isr_activation_feasibility_20260524T.md`
  before candidate triage.
- Public payload acquisition succeeded into
  `/tmp/isr_activation_feasibility_20260524T230152Z/payloads` for ZFITTER
  v6.42 DOI `10.17632/3s638dgjgh.1`, DIZET v6.45 DOI
  `10.17632/2fr58v92xc.1`, and TOPAZ0 DOI `10.17632/k5mzn97gnk.1`, under
  visible CPC or GPLv3 metadata. SHA256 checksums and zip-level inventories
  were recorded; no payload was committed, unpacked into the repository,
  built, benchmarked, reviewed, or integrated.
- Wrote
  `phase4_inference/input_recovery/outputs/isr_activation_feasibility_20260524T230152Z.md`
  and matching JSON. The status is
  `activation_plan_ready_not_implemented`, while
  `isr_convoluted_fit_implementation.current_passes=false`.
- No Phase 4b 10 percent validation, AN/PDF update, local fit, human gate,
  Phase 4c, full unblinding, final hadronic lineshape result, local `R_l`,
  local `N_nu`, or alpha-s result was produced or authorized.

## 2026-05-24 UTC - Generated efficiency semantics extension

- Executed a targeted Phase 4b input-recovery extension for the
  `full_generated_to_selected_efficiency` blocker. Process limitation
  recorded: repository instructions require `model: "opus"`, but this API
  exposes no opus option.
- Wrote
  `phase4_inference/input_recovery/plan_generated_efficiency_semantics_extension_20260524T.md`
  before the audit.
- Pixi-managed `uproot` audit of 40 local MC files confirmed `tgen` is
  entry-paired to `t` and `tgenBefore` is larger than `t`, with both `t` and
  `tgenBefore` at local MC energy 91.199997 GeV only.
- Wrote
  `phase4_inference/input_recovery/outputs/generated_efficiency_semantics_extension_20260524T232113Z.md`
  and matching JSON. The blocker verdict remains
  `still_blocked_near_peak_candidate_only` with
  `full_generated_to_selected_efficiency.current_passes=false`.
- No Table 21 or selected-count residual efficiency was used. No Phase 4b 10
  percent validation, AN/PDF update, local fit, human gate, Phase 4c, full
  unblinding, final hadronic lineshape result, local `R_l`, local `N_nu`, or
  alpha-s result was produced or authorized.

## 2026-05-24 UTC - Correction/background applicability extension

- Executed a targeted Phase 4b executor extension for the
  `correction_background_applicability` blocker. Process limitation recorded:
  repository instructions require `model: "opus"`, but this API exposes no
  opus option.
- Wrote
  `phase4_inference/input_recovery/plan_correction_background_applicability_extension_20260524T.md`
  before source/local-semantics assessment.
- Evaluated EP-99-104 Table 9 candidates, the existing correction contract,
  local compact metadata and flags, DPHEP/FCC CLAS 16 validation context, and
  the Phase 4b input-recovery readiness extension. None proved denominator
  equivalence or source-specific background applicability for the local compact
  aftercut archive.
- Wrote
  `phase4_inference/input_recovery/outputs/correction_background_applicability_extension_20260524T231945Z.md`
  and matching JSON. The blocker verdict remains
  `candidate_only_not_activated` with `current_passes=false`.
- No Phase 4b 10 percent validation, AN/PDF update, local fit, human gate,
  Phase 4c, full unblinding, final hadronic lineshape result, local `R_l`,
  local `N_nu`, or alpha-s result was produced or authorized.

## 2026-05-24 UTC - Phase 4b input-recovery readiness rollup

- Executed a compact Phase 4b input-recovery readiness aggregation from the
  newly reviewed period/luminosity mapping, ISR activation feasibility,
  correction/background applicability, generated-efficiency semantics, and
  selected-yield readiness artifacts.
- Process limitation recorded: repository instructions require subagents to use
  `model: "opus"`, but this API exposes no opus option. This execution cannot
  claim opus compliance.
- Tooling limitation recorded: no dedicated Read tool is exposed in this
  interface, and `rg` is unavailable. Required context was read with
  non-mutating full-file shell fallbacks.
- Wrote
  `phase4_inference/4b_partial/plan_input_recovery_readiness_rollup_20260524T.md`
  before execution, then wrote
  `phase4_inference/4b_partial/outputs/PHASE4B_INPUT_RECOVERY_READINESS_ROLLUP_20260524T233406Z.md`
  and matching JSON under
  `phase4_inference/4b_partial/outputs/results/`.
- All six hadronic lineshape blockers remain non-passing:
  `blocked_exact_mapping_not_recovered`, `candidate_only_not_activated`,
  `still_blocked_near_peak_candidate_only`, `STILL BLOCKED`,
  `row_level_candidate_covariance_not_final_fit_covariance`, and
  `activation_plan_ready_not_implemented`.
- No Phase 4b 10 percent validation, AN/PDF update, local fit, cross-section
  derivation, human gate, Phase 4c, full unblinding, final hadronic lineshape
  result, event-shape result, local `R_l`, local `N_nu`, or alpha-s result was
  produced or authorized.

## 2026-05-25 UTC - Ref. 41 covariance package recovery extension

- Executed a targeted Phase 4b input-recovery executor extension for the
  `full_fit_covariance` blocker, following the executor role definition and
  writing the plan before retrieval/extraction.
- Process limitation recorded: repository instructions require subagents to use
  `model: "opus"`, but this API exposes no opus option. This execution cannot
  claim opus compliance, and standards were not softened because of that.
- Tooling limitation recorded: no dedicated Read tool is exposed in this
  interface, and `rg` is unavailable. Required context was inspected with
  non-mutating full-file shell fallbacks and pixi-managed Python checks.
- Retrieved CDS record 647436 and attached Ref. 41 files
  `ewnote.ps.gz`, `ewnote1.ps.gz`, `ewnote.txt`, and `ewnote1.txt` into
  `/tmp/ref41_covariance_package_20260525T`. Retrieved auxiliary
  `xafits.ps.gz` from CDS record 647419 for cross-check context only.
  Raw third-party files were not added to the repository.
- Wrote source checksums, extracted text, recovered table/matrix inventory,
  compact ZFITTER 6.23 fit-result/correlation CSV transcriptions, derived
  published-fit covariance CSVs, and source manifest under
  `phase4_inference/input_recovery/outputs/ref41_covariance_package_20260525T/`.
- Wrote
  `phase4_inference/input_recovery/outputs/ref41_covariance_package_recovery_20260525T.md`
  and matching JSON. The blocker status improves to
  `ref41_published_fit_and_input_correlation_package_recovered_local_covariance_not_constructable`
  with `current_passes=false`.
- EP-99-104 Table 21 remains validation-only and was not used for tuning,
  calibration, luminosity mapping, efficiency/correction choice, covariance
  construction, or fit input.
- No Phase 4b 10 percent validation, AN/PDF update, local fit, cross-section
  derivation, final fit, human gate, Phase 4c, full unblinding, final hadronic
  lineshape result, event-shape/thrust result, local lepton result, local
  `R_l`, local `Gamma_l`, local `N_nu`, local alpha_s, or final alpha_s result
  was produced or authorized.

## 2026-05-25 UTC - Phase 4b input-recovery readiness rollup refresh

- Executed targeted readiness rollup refresh session
  `input_recovery_readiness_rollup_20260525T0125Z` using the executor role
  definition and plan-first workflow. Wrote the plan before the refreshed
  artifact.
- Model limitation recorded: repository instructions require subagents to use
  `model: "opus"`, but this API does not expose `opus` to the orchestrator.
  This refresh cannot claim opus-subagent compliance, and standards were not
  softened because of that limitation.
- Incorporated the newly reviewed ISR build/benchmark evidence and the Ref. 41
  covariance package recovery plus boundary-fix re-review. Ref. 41 recovery now
  improves the covariance blocker status to
  `ref41_published_fit_and_input_correlation_package_recovered_local_covariance_not_constructable`,
  and ISR status improves to
  `partial_builds_dizet_selftest_pass_zfitter_diff_fail_topaz0_unbuilt`.
- The readiness verdict remains
  `blocked_no_phase4b_execution_all_six_hadronic_lineshape_blockers_nonpassing`;
  `blockers_currently_passing_count=0`.
- EP-99-104 Table 21 remains validation-only and was not used for tuning,
  calibration, luminosity mapping, efficiency/correction choice, covariance
  construction, benchmark selection, or fit input.
- No Phase 4b execution or 10 percent validation, AN/PDF update, human gate,
  Phase 4c, full unblinding, local or final fits, cross sections, final
  results, event-shape/thrust path, local lepton results, local `R_l`,
  `Gamma_l`, `N_nu`, local alpha_s, or alpha_s result was produced or
  authorized.

## 2026-05-25 UTC - Critical review of refreshed Phase 4b readiness rollup

- Reviewed
  `phase4_inference/4b_partial/outputs/PHASE4B_INPUT_RECOVERY_READINESS_ROLLUP_20260525T0125Z.md`
  and matching JSON as Critical Reviewer.
- Process limitation recorded: repository instructions require reviewers and
  subagents to use `model: "opus"`, but this API does not expose `opus` to the
  orchestrator/reviewer surface. This review cannot claim opus compliance, and
  standards were not softened.
- Wrote
  `phase4_inference/4b_partial/review/critical/phase4b_input_recovery_readiness_rollup_critical_review_20260525T0125Z.md`
  and
  `phase4_inference/4b_partial/logs/critical_reviewer_input_recovery_readiness_rollup_20260525T0125Z.md`.
- Verdict: PASS for scoped readiness bookkeeping only. This does not authorize
  Phase 4b execution, 10 percent validation, AN/PDF updates, human-gate
  presentation, Phase 4c, full unblinding, local or final fits, cross sections,
  final physics results, event-shape/thrust work, local lepton results, local
  `R_l`, local `Gamma_l`, local `N_nu`, local alpha_s, alpha_s, or final
  alpha_s.

## 2026-05-25 UTC - Targeted period/luminosity mapping extension

- Executed targeted Phase 4b input-recovery executor extension session
  `period_luminosity_mapping_extension_20260525T0145Z` for
  `exact_local_period_and_luminosity_denominator_mapping`.
- Process limitation recorded: repository instructions require subagents to use
  `model: "opus"`, but this API exposes no opus/subagent interface. This
  executor session cannot claim opus-subagent compliance, and standards were
  not softened.
- Tooling limitation recorded: no dedicated Read tool is exposed here, and
  `rg` is unavailable. Used non-mutating full-file shell reads and
  Pixi-managed full-file JSON loading/summarization fallbacks.
- Audited CERN CDS/ALEPH notes, ALEPH EP-99-104, ALEPH 93-026, ALEPH 95-105
  SEV User Guide, CERN Indico DPHEP/FCC preservation decks, and targeted LEP
  EWWG/run-luminosity search terms for exact local period/luminosity mapping
  evidence.
- Wrote source manifest with source PDFs cached outside the repository under
  `/tmp/aleph_period_lumi_20260525T0145Z` and small derived diagnostics under
  `phase4_inference/input_recovery/outputs/period_luminosity_mapping_20260525T0145Z/`.
- New evidence: the 2025 FCC Physics Workshop ALEPH2EDM4hep deck gives
  Mini-DST run-record context and repeats source-mentioned 1995 CLASS 16
  subset information. This is preservation context only, not a local compact
  ROOT to EP-99-104 Table 4 denominator map.
- Local diagnostic loaded only `RunNo`, `Energy`, `passesAll`, and `year` from
  `/sandbox/work/data/LEP1Data1995_recons_aftercut-MERGED.root`. Counts were
  used only to show candidate overlap/non-equivalence, not to derive
  luminosity, archive fractions, corrections, cross sections, or fit inputs.
- Result:
  `exact_local_period_and_luminosity_denominator_mapping.current_status =
  "blocked_exact_mapping_not_recovered"` and `current_passes=false`.
- No Phase 4b execution or 10 percent validation, AN/PDF update, human-gate
  package, Phase 4c, full unblinding, local or final fits, cross sections,
  final results, event-shape/thrust path, local lepton results, local `R_l`,
  local `Gamma_l`, local `N_nu`, local alpha_s, alpha_s, or final alpha_s was
  produced or authorized.

## 2026-05-25 UTC - Phase 4c/5 Codex thrust-template and Claude/Codex comparison update

- Reopened the corrected-scope local hadronic thrust-template path without
  reviving the older blocked D19 official-style reproduction branch.
- Added the Phase 4c observed thrust payload, plots, checker, and pixi tasks.
  The active result uses archived peak-partition hadronic thrust data, the
  Phase 4a MC response, four IBU iterations, and a bin-by-bin method
  cross-check.
- Quoted Codex thrust-template alpha_s(M_Z) = 0.12556 +/- 0.00298 from the
  unfolded mean tau. This is labelled as a local template result, not an
  NNLO+NLLA precision event-shape extraction.
- Updated the Phase 5 note and comparison plots so `ref.pdf` results are
  labelled Claude and this study's results are labelled Codex. The final
  ref.pdf result is Claude; staged labels extend as Claude 4a/Codex 4a, etc.
- Rebuilt `ANALYSIS_NOTE_5_v1.pdf`. Checks run: `pixi run p4c-check`,
  `pixi run p4c-observed-thrust-check`, `pixi run lint-plots`, `pixi run
  build-pdf`, `git diff --check`, PDF log warning grep, and a pypdfium2 page
  render smoke test.

## 2026-05-25 UTC - Phase 4c Codex ref-method measurement promotion

- Added `phase4_inference/src/p4c_codex_ref_method_measurement.py` and the
  `p4c-codex-ref-method` pixi task so the Codex method-matched
  `M_Z`, `Gamma_Z`, `sigma0_had`, published-input-derived `N_nu`, and
  published-`R_l` alpha_s values are Phase 4c inference artifacts, not only
  Phase 5 comparison-plot side products.
- Wrote `phase4_inference/4c_observed/outputs/results/codex_ref_method_measurement.json`
  with explicit provenance classes: `measured_from_archived_data`,
  `measured_from_MC`, `published_external_input`, and `theory_input`.
- Updated `INFERENCE_OBSERVED.md`, `ANALYSIS_NOTE_4c_v1.md`, and the Phase 5
  machine-readable ledger so the active state distinguishes Codex results
  from Claude (`ref.pdf`) comparison values.
- Rebuilt the Phase 4c PDF. The only TeX warning was an underfull hbox.

## 2026-05-25 UTC - N4LO R_l alpha-s activation

- Updated the Codex published-input-derived `R_l` alpha_s calculation so the
  nominal row uses the N4LO massless non-singlet QCD coefficients
  `[1.0, 1.4092, -12.7671, -79.9806]` from the cited
  Baikov-Chetyrkin-Kuehn-Rittinger source.
- Kept the previous ref.pdf effective `[1.060, 0.85, -15.0]` formula as an
  explicitly labelled method cross-check instead of the nominal result.
- New nominal Codex `R_l` alpha_s(M_Z) is 0.12592 +/- 0.00615. The ref.pdf
  effective cross-check remains 0.12126 +/- 0.00642.

## 2026-05-25 UTC - Phase 5 ref.pdf-style comparison figures

- Added `phase5_documentation/src/plot_ref_style_comparisons.py` and pixi task
  `p5-ref-style-comparisons`.
- Used the user-supplied `ref.pdf` as the method and comparison-format source,
  while recomputing this work's three corrected cross sections, lineshape fit,
  `N_nu`, and `alpha_s(M_Z)` from the local selected-yield data, local MC
  selection efficiency, and stated published reference inputs.
- Transcribed comparison-context values for `ref.pdf` Figure 36, Figure 34, and
  the Nnu comparison paragraphs into
  `phase5_documentation/outputs/ref_style_comparison_values.json`; these are
  stored as comparison rows, not as this work's result.
- Generated `ref_method_lineshape_fit.{pdf,png}`,
  `ref_style_pull_comparison.{pdf,png}`,
  `ref_style_alpha_s_context.{pdf,png}`, and
  `ref_style_nnu_context.{pdf,png}` in
  `phase5_documentation/outputs/figures/`.
- Updated the Phase 5 AN draft to quote the ref.pdf-method
  local/reference-input values: `M_Z = 91.17942 +/- 0.00290 GeV`,
  `Gamma_Z = 2.47105 +/- 0.00430 GeV`,
  `sigma0_had = 41.4817 +/- 0.0297 nb`,
  `N_nu = 2.994 +/- 0.008`, and
  `alpha_s(M_Z) = 0.1213 +/- 0.0064`. Strict independent reproduction, local
  lepton-channel measurement, and D19/event-shape alpha-s remain blocked.

## 2026-05-25 UTC - Phase 5 Sub-task 3 typesetting

- Ran the Phase 5 typesetter task on
  `phase5_documentation/outputs/ANALYSIS_NOTE_5_v1.md`.
- Produced `ANALYSIS_NOTE_5_v1.tex` and `ANALYSIS_NOTE_5_v1.pdf` using pandoc,
  `conventions/postprocess_tex.py`, and Tectonic through the pixi environment.
- Applied LaTeX-only figure composition for annotated groups while preserving
  all original figure labels and leaving detail-heavy colorbar audit figures
  standalone.
- Fixed LaTeX table-conversion remnants from the postprocessor and wrapped
  long identifiers with breakable `\path{}` formatting.
- Checks passed: unresolved references/citations, overfull hboxes, automated
  typesetter gates, figure-reference existence, figure-label preservation, and
  `git diff --check`.
- Residual issue recorded in `phase5_documentation/outputs/TYPESETTING_ISSUES.md`:
  the compiled PDF is 20 pages, below the Phase 5 under-30-page threshold; this
  requires content expansion or an explicit review waiver, not silent
  typesetting changes.

## Phase 5 Sub-task 2: Final AN Writing, 2026-05-25

- Wrote `phase5_documentation/outputs/ANALYSIS_NOTE_5_PLAN.md` before drafting
  the final note.
- Produced `phase5_documentation/outputs/ANALYSIS_NOTE_5_v1.md` for the
  corrected reference-input hadronic archived-data analysis. The active result
  remains the local selected-yield full-data check plus published-reference
  ISR-convolved Breit-Wigner closure. Strict independent ALEPH reproduction
  remains a documented limitation; the v6 row-level candidate fit is retired;
  D19 thrust remains blocked/audit-only.
- Updated `phase5_documentation/outputs/references.bib` by copying the complete
  relevant existing Phase 4 reference entries. No new references were invented.
- Updated `phase5_documentation/logs/note_writer_5_v1_20260525T.md` with the
  plan, draft, checks, and residual limitation notes.
- Checks run: Phase 5 automated markdown content gates PASS; figure reference
  check PASS with 28 unique figure references and 0 missing files; figure
  caption sentence-count check PASS; `git diff --check` PASS.
- PDF compilation was not run in this sub-task by design; typesetting and PDF
  visual review are deferred to the Phase 5 typesetter sub-task.

## 2026-05-25 - Phase 5 figure aggregation

- Produced the Phase 5 Sub-task 1 plan at
  `phase5_documentation/plan.md`.
- Aggregated existing PDF figures from Phases 2, 3, 4a, 4b, and 4c into
  `phase5_documentation/outputs/figures/` as phase-prefixed symlinks.
  Total: 114 Phase 5 PDF assets, 0 unresolved symlinks.
- Wrote `phase5_documentation/outputs/PHASE5_FIGURE_INVENTORY.md`.
  Recommended main-text assets are the reference-input hadronic Phase 4c
  full-data figures, the Phase 4b reference-input 10 percent closure
  figures, and selected Phase 2/3 data-quality and selection figures.
- Marked strict-independent-reproduction, retired v6 row-level, and blocked
  D19-thrust figures as limitation/audit appendix candidates only, not
  main-result figures.
- Checks passed: inventory asset paths, `pixi run lint-plots`, and
  `git diff --check`. The Phase 5 AN figure-reference check is deferred
  until `ANALYSIS_NOTE_5_v*.md` exists in Sub-task 2.

## 2026-05-25 UTC - Phase 4c reference-input observed check

- Proceeded under the approved reference-input hadronic contract, not the
  strict independent ALEPH reproduction contract. Strict-local blockers remain
  limitations/provenance notes for this path.
- Added the Phase 4c full-data selected-yield check and published-reference
  hadronic closure artifacts under `phase4_inference/4c_observed/outputs/`.
- Full selected archived hadronic yields: low scan 123,613, peak 2,575,629,
  high scan 190,301. The fixed-seed 10 percent split pulls are 0.775, 0.164,
  and 0.121.
- Published-reference closure remains the nominal fit: chi2/ndf = 4.04865/2,
  p = 0.132083. The local generated-before candidate is retained only as a
  cross-check and is not promoted to an independent archived-data cross-section
  validation.
- Compiled `phase4_inference/4c_observed/outputs/ANALYSIS_NOTE_4c_v1.pdf`.
  Fixed the local 4c note table to match the generated JSON and improved the
  local TeX postprocessor so converted short tables place captions outside
  `tabular`.
- Verification passed: `pixi run p4c`, `pixi run p4c-check`,
  `pixi run lint-plots`, `pixi run py -m py_compile ...`, and
  `git diff --check`.

## 2026-05-25 UTC - Phase 4c plot review fix

- Phase 4c plot validation reported local plot-quality blockers in the
  selected-yield figures: the scaled 10 percent uncertainty was propagated
  after scaling instead of from the partial count, the ratio plot displayed
  zero uncertainty for a derived count ratio, and the full-yield plot showed
  raw `1e6` y-axis offset notation.
- Updated `phase4_inference/src/plot_p4c_reference_input_observed.py` to use
  `sqrt(n_partial)/fraction` for the scaled partial-count uncertainty, to add
  binomial split uncertainties on the full/scaled-partial ratio, and to plot
  selected yields in units of `10^6` events.
- Regenerated Phase 4c figures and recompiled
  `phase4_inference/4c_observed/outputs/ANALYSIS_NOTE_4c_v1.pdf`.
- Local checks after the fix passed: `pixi run p4c`, `pixi run p4c-check`,
  `pixi run lint-plots`, `pixi run py -m py_compile
  phase4_inference/src/plot_p4c_reference_input_observed.py`, and
  `git diff --check`.

## 2026-05-25 UTC - Phase 4c review gate PASS

- Phase 4c critical review passed for current `HEAD` `8cf95f5` with no
  Category A, B, or C findings under the corrected reference-input hadronic
  contract.
- Fresh Phase 4c plot re-review passed after the plot-validation fix. The
  original plot-validation failure is preserved in
  `phase4_inference/4c_observed/review/validation/phase4c_reference_input_plot_validation_20260525T.md`;
  the passing re-review is
  `phase4_inference/4c_observed/review/validation/phase4c_reference_input_plot_rereview_20260525T.md`.
- Orchestrator regression checklist: no unresolved validation failure after
  remediation; no dominant systematic claim; no GoF toy inconsistency; no
  flat-prior bin exclusion; no tautological comparison presented as
  independent; no visually identical independent distributions; no >30%
  relative deviation presented as a measured result; binding D-labels remain
  respected for the active scope; primary chi2 is nonzero (`4.04865`).
- Phase 4c remains a published-reference closure and full-data selected-yield
  accounting check, not an official ALEPH reproduction, independent
  archived-data cross-section validation, D19 thrust revival, local lepton
  result, local alpha-s result, or final physics result.

## 2026-05-25 UTC - Phase 4b v7 reference-input review fixes

- Addressed the Phase 4b v7 physics, critical, constructive, plot, and BibTeX
  review findings. The strict independent-reproduction blockers remain in a
  blocked ledger; the corrected reference-input hadronic path is recorded as
  review-ready and human-gate-ready after panel PASS.
- Reframed the nominal three-point fit as a published-reference
  cross-section/model-plumbing closure. It fits the published
  Table-21/reference cross sections with diagonal published-reference
  uncertainties, not a full local covariance, and is not an independent
  archived-data cross-section validation. The local archived-data content is
  the fixed-seed selected-yield accounting plus the failed generated-before
  local-candidate cross-check.
- Added explicit CODATA 2018 provenance for the leading-log radiator constants
  and fixed the Farhi thrust BibTeX title. The reference bibliography source in
  Phase 4a was updated as well because `pixi run p4b` copies it into the 4b
  outputs.
- Regenerated Phase 4b outputs with `pixi run p4b`; `pixi run p4b-check` and
  `pixi run lint-plots` pass. Rebuilt `ANALYSIS_NOTE_4b_v7.pdf` with direct
  pandoc plus Tectonic after the standard postprocessor's known short-table
  issue; the kept Tectonic log has no overfull, undefined-reference, or
  citation warnings.

## 2026-05-25 UTC - Phase 4b reference-input human gate

- The corrected Phase 4b v7 reference-input package passed the focused
  physics, critical, constructive, plot/PDF, BibTeX, and arbiter reviews.
- The user had already instructed that the Phase 4b human gate may proceed
  without asking again if no unsolved problems remain. I therefore record this
  as APPROVE for the corrected reference-input hadronic path.
- Approval is limited to Phase 4c execution of the corresponding full-data
  reference-input hadronic check. Strict independent ALEPH reproduction, local
  lepton channels, local `R_l`, local `Gamma_l`, local `N_nu`, local alpha-s,
  D19 thrust, full unblinding outside the approved reference-input scope, and
  final physics results remain unauthorized.

## 2026-05-25 UTC - Reference-input Phase 4b contract correction

- Human clarified that the previous blockers apply only to strict
  local-independent ALEPH reproduction and must not block the corrected
  reference-input hadronic analysis.
- Closed stalled delegated executor before it wrote files and made a narrow
  orchestrator gate/ledger update because this is a contract correction, not
  statistical execution.
- Wrote `phase4_inference/input_recovery/outputs/reference_input_contract_20260525Trefinput.md`
  and `.json`, plus plan/log files.
- Updated `COMMITMENTS.md` to keep strict-independent blockers for strict
  reproduction while reclassifying them as limitations/provenance notes for the
  active three-energy-point reference-input hadronic Phase 4b path.
- Retired the v6 row-level candidate fit for the active path because its
  row-level period/luminosity mapping is not validated and gives large Table 21
  pulls.
- Authorized preparation of the reference-input Phase 4b 10 percent validation
  package, AN/PDF update, review, and human-gate package. Phase 4c, full
  unblinding, final results, local lepton channels, local `R_l`, local
  `Gamma_l`, local `N_nu`, and local alpha_s remain unauthorized until the
  relevant downstream gate passes.

## 2026-05-25 UTC - Reference-input Phase 4b hadronic validation

- Implemented `reference_input_hadronic_20260525T`, the active
  three-energy-point reference-input hadronic lineshape validation path.
- Added `phase4_inference/src/p4b_reference_input_lineshape.py` and
  `phase4_inference/src/plot_p4b_reference_input_lineshape.py`.
- Reused the fixed-seed 10 percent selected archived hadronic yields and the
  three scan-group inputs from `p4b_hadronic_lineshape_gate.py`.
- Retired the v6 row-level fit from the active `pixi run p4b` and `pixi run
  all` chains; the v6 tasks remain callable manually as audit history.
- Nominal reference-input validation uses published effective
  correction/coverage inputs and a leading-log ISR-convolved Breit-Wigner
  template with published ALEPH `M_Z` and `Gamma_Z` fixed. It gives chi2/ndf =
  4.04865/2 and p = 0.132083. The fitted normalization is an ISR-template
  amplitude, not the deconvolved LEP `sigma0_had` pseudo-observable.
- Local generated-before MC alone gives chi2/ndf = 55.8236/2 and p =
  7.55e-13, so the output explicitly records the required published external
  correction factors instead of claiming the local MC candidate is sufficient.
- Updated `INFERENCE_PARTIAL.md`, the Phase 4b checker, and `pixi.toml` for
  the corrected reference-input contract. `pixi run p4b-check` passes.

## 2026-05-25 UTC - Targeted EDM4hep/Mini-DST schema bridge extension

- Executed targeted Phase 4b input-recovery executor extension session
  `edm4hep_minidst_schema_bridge_20260525T0205Z` for Mini-DST/ALPHA/EDM4hep
  schema-bridge leads affecting `correction_background_applicability`,
  `full_generated_to_selected_efficiency`, and
  `offpeak_acceptance_or_detector_mc`.
- Model limitation recorded: repository instructions require subagents to use
  `model: "opus"`, but this API exposes no opus/subagent interface. This
  executor session cannot claim opus-subagent compliance, and standards were
  not softened.
- Retrieved source leads to `/tmp/aleph_edm4hep_minidst_schema_bridge_20260525T0205Z/`
  only: arXiv 2603.15493, CERN RCS node 3215, Indico 1568843 tutorial,
  CDS 805824, CDS 805894, and EP-99-104. Committed only small derived
  manifests/tables/summaries.
- Local `/eos`, `/eos/experiment/aleph/EDM4HEP`, and `/cvmfs` access was
  absent in this environment.
- Source bridge evidence improves provenance for Mini-DST-to-EDM4hep
  migration, class 16 validation, run-information/class-bitset metadata, 1994
  hadronic MC context, and ALPHA-vs-FCCAnalyses validation limitations. It does
  not prove local compact aftercut denominator, correction/background,
  generated-before, or scan-wide off-peak detector-MC applicability.
- Result: `correction_background_applicability.current_passes=false`,
  `full_generated_to_selected_efficiency.current_passes=false`, and
  `offpeak_acceptance_or_detector_mc.current_passes=false`.
- Pixi-managed JSON guard passed. Table 21 remains validation-only and was not
  used for tuning, calibration, luminosity mapping, efficiency/correction
  choice, covariance construction, benchmark, or fit input.
- No Phase 4b execution or 10 percent validation, AN/PDF update, human-gate
  package, Phase 4c, full unblinding, local or final fits, cross sections,
  final results, event-shape/thrust path, local lepton results, local `R_l`,
  local `Gamma_l`, local `N_nu`, local alpha_s, alpha_s, or final alpha_s was
  produced or authorized.
