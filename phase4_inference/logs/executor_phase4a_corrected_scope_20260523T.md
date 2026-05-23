# Phase 4a Corrected-Scope Executor Session

## 2026-05-23 UTC -- start and context

- Role: Phase 4a executor only, using `/sandbox/work/jfc/src/agents/executor.md`
  as the governing prompt template.
- Compatibility limitation: repository process requires subagents to run with
  `model: "opus"`, but this spawn interface exposes no opus model override. I
  am proceeding with the inherited model and recording this limitation here.
- No Read tool is exposed in this environment. I used complete-file reads via
  `perl -0777 -ne 'print'` as fallback and avoided `cat`, `sed`, `head`, and
  `tail` chunk reads.
- `rg` is unavailable (`command not found`), so search uses `find`/`grep`
  fallbacks and this limitation is recorded here.
- Read required context files before planning, including `prompt.md`,
  `AGENTS.md`, `CLAUDE.md`, `phase4_inference/CLAUDE.md`, `experiment_log.md`,
  corrected Phase 1/2/3 artifacts and JSON handoffs, methodology sections,
  and both unfolding/extraction conventions.

## 2026-05-23 UTC -- plan produced

- Wrote `phase4_inference/4a_expected/corrected_scope_plan.md` before writing
  Phase 4a code or replacing the expected-results artifact.
- Plan decision: hadronic lineshape remains active preparation/readiness
  unless published inputs are sufficient for a non-circular fit; thrust will
  get MC-only expected correction results and validation; thrust alpha_s will
  remain unquoted unless theory/hadronization inputs and validation are
  sufficient.

## 2026-05-23 UTC -- corrected milestone refresh

- Re-read the required corrected-scope context and refreshed the plan before
  touching Phase 4a scripts or output artifacts in this executor pass.
- Confirmed `conventions/unfolding.md` applies to thrust correction and
  covariance; `conventions/extraction.md` applies only as a circularity and
  counting-ratio guard because independent local lepton-channel extraction is
  blocked.
- Added the requested phase visibility list, exact activation evidence for
  downscoped branches, and `INFERENCE_EXPECTED.md` artifact skeleton.

## 2026-05-23 UTC -- corrected scripts written

- Added `p4a_expected_thrust.py`, `p4a_expected_status.py`,
  `plot_p4a_expected.py`, and `write_inference_expected_corrected_scope.py`.
- Updated `check_expected_artifact.py` to validate corrected-scope JSON,
  figure, covariance, and anti-fabrication guards.
- Updated `pixi.toml` so `pixi run p4a` executes the corrected chain and
  the legacy blocked-only writer is no longer on the primary Phase 4a path.

## 2026-05-23 UTC -- execution completed

- Ran `pixi run p4a-thrust`: passed and wrote thrust expected, validation,
  and systematic JSON files under `phase4_inference/4a_expected/outputs/results/`.
- Ran `pixi run p4a-status`: passed and wrote hadronic-lineshape readiness,
  published-reference, provenance, and commitment-status JSON files.
- Ran `pixi run p4a-plots`: first failed because this mplhep version exposes
  `mh.mpl_magic` rather than `mplhep.plot.mpl_magic`; fixed the import/calls
  and reran successfully. Wrote eight Phase 4a figures as PDF and PNG.
- Ran `pixi run p4a-artifact`: passed and wrote
  `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED.md`.
- Ran `pixi run p4a-check`: first failed because the artifact did not name
  `input_provenance.json`; added the explicit handoff reference and reran
  successfully.
- Ran integrated `pixi run p4a`: passed.

Key validation outcomes:

- Split-sample thrust closure full-covariance chi2/ndf = 7.18/9,
  p = 0.618; closure status pass.
- Stress tests at 5%, 10%, 20%, and 50% all pass.
- Alternative NNLS response-matrix cross-check passes.
- Reduced normalized covariance is PSD with condition number about 1.63e3.
- Hadronic lineshape fit remains unquoted; readiness JSON marks exact period
  mapping, backgrounds, off-peak detector modelling, ISR fit model, and full
  fit covariance as blocked.

## 2026-05-23 UTC -- final verification

- Ran `pixi run all`: passed through regenerated Phase 2, Phase 3, corrected
  Phase 4a, and the existing input-recovery scan.
- Ran `pixi run lint-plots`: passed with no plotting violations in 19 files.
- Ran `git diff --check`: passed with no whitespace errors.
- No commit was made.
