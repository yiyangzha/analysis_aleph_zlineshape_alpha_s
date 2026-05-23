# Phase 4b Plan: 10% Hadronic/Thrust Data Validation

Executor role, plan-first only. This plan is for the corrected hadronic-only archived-data scope. It does not authorize full-data unblinding, local lepton-channel fabrication, local `R_l`, local `N_nu`, local `R_l`-based alpha_s, count-derived luminosity, or Phase 4c observed results.

## Scope And Guards

- Use only a fixed-seed 10% archived-data subsample for Phase 4b diagnostics.
- Keep Phase 4a MC-only thrust correction, covariance, stress-test, and hadronic-lineshape readiness outputs as the expected reference.
- Run no full-data thrust correction, no full-data lineshape fit, and no full-data alpha_s extraction.
- Treat published-input `R_l`, `N_nu`, and width quantities as external references only. They may appear in status/provenance tables, never as local 10% data measurements.
- Keep hadronic lineshape work at readiness/diagnostic level unless exact local period mapping, backgrounds, off-peak acceptance, ISR model, and active covariance are complete. Phase 4b will not fill those gaps by back-substitution.

## Fixed-Seed 10% Data Method

Planned seed: `PARTIAL_DATA_SEED = 2026052304`.

The planned selector is deterministic and batch-order independent:

1. Stream only data ROOT files from `phase2_exploration/outputs/sample_inventory.json` with `sample_type == "data"`, `root_status == "ok"`, and a `t` tree.
2. Read only the branches needed for Phase 4b diagnostics: `RunNo`, `EventNo`, `Energy`, `Thrust`, `passesAll`, `nParticle`, and `nChargedHadrons`, using `uproot` batches and awkward/numpy arrays.
3. For every entry, build a stable key from `file`, global entry index within that file, `RunNo`, `EventNo`, and the fixed seed.
4. Hash the key with a deterministic standard-library hash (`hashlib.blake2b` or SHA-256), convert the leading integer to a uniform value in `[0,1)`, and keep events with hash fraction `< 0.10`.
5. Apply the existing hadronic selected-event mask from Phase 3: stored `passesAll` plus finite `Energy`, `Thrust`, `nParticle`, and `nChargedHadrons`.
6. Persist the split manifest so reruns can prove the same selected entries are used.

This avoids generator-state dependence on file order and avoids creating a full-data corrected distribution. The implementation may count total entries scanned and selected-subsample yields for audit, but must not serialize full-data histograms, full-data corrected thrust spectra, full-data fit results, or Phase 4c-style observed results.

## Planned Code Changes After Approval

Add:

- `phase4_inference/src/p4b_partial_data.py`
  - Reads Phase 4a expected JSONs, Phase 3 corrected-scope handoffs, and data ROOT files.
  - Builds the fixed-seed 10% split.
  - Produces hadronic selected-yield diagnostics by file, year, local scan group, and selected ALEPH Table 4 nearest-assignment group where available.
  - Builds detector-level 10% thrust histograms and applies Phase 4a bin-by-bin correction factors only to the 10% subsample.
  - Computes 10% data statistical covariance for the normalized thrust density, combines it with the Phase 4a correction/systematic covariance for diagnostic comparisons, and uses reduced full-covariance chi2 because of the unit-area constraint.
  - Compares the 10% corrected thrust distribution to Phase 4a expected validation truth/pseudo-data diagnostics. Reports pulls, full-covariance chi2/ndf, and p-value as validation diagnostics, not final observed results.
  - Normalizes MC/control expectations to the 10% selected data normalization for detector-level shape overlays only. No count-derived luminosity or absolute cross section is formed.

- `phase4_inference/src/plot_p4b_partial.py`
  - Reads only Phase 4b machine-readable outputs plus Phase 4a expected JSONs.
  - Produces PDF and PNG figures in CMS/mplhep style with ALEPH Open Data or Open Simulation labels.
  - Keeps plotting separate from analysis; no ROOT file reads in the plotting script.

- `phase4_inference/src/write_inference_partial_corrected_scope.py`
  - Writes `phase4_inference/4b_partial/outputs/INFERENCE_PARTIAL.md`.
  - Explicitly labels every 10% quantity as a partial-unblinding diagnostic.
  - Carries the corrected-scope blocker table forward: local four-channel `R_l`, local `N_nu`, local `R_l` alpha_s, and full observed results remain absent.

- `phase4_inference/src/check_partial_artifact.py`
  - Verifies required Phase 4b outputs exist and parse.
  - Checks split fraction, seed, blinding flags, finite JSON values, covariance PSD/rank diagnostics, reduced-covariance chi2 presence, and figure file pairs.
  - Fails if outputs contain full-data result keys such as `INFERENCE_OBSERVED`, `full_data_result`, `observed_full`, `local_R_l_result`, `local_N_nu_result`, `R_l_alpha_s_result`, or count-derived luminosity fields.

Modify after approval:

- `pixi.toml`
  - Add `p4b-partial = "python phase4_inference/src/p4b_partial_data.py"`.
  - Add `p4b-plots = "python phase4_inference/src/plot_p4b_partial.py"`.
  - Add `p4b-artifact = "python phase4_inference/src/write_inference_partial_corrected_scope.py"`.
  - Add `p4b-check = "python phase4_inference/src/check_partial_artifact.py"`.
  - Add `p4b = "python phase4_inference/src/p4b_partial_data.py && python phase4_inference/src/plot_p4b_partial.py && python phase4_inference/src/write_inference_partial_corrected_scope.py && python phase4_inference/src/check_partial_artifact.py"`.
  - Update `all` to run Phase 4b after the existing Phase 4a chain, while still excluding any Phase 4c/full-data observed task.

No existing Phase 4a outputs will be overwritten. Phase 4b will read them as immutable upstream inputs.

## Output Artifact Structure

Create after approval:

```text
phase4_inference/4b_partial/
  outputs/
    INFERENCE_PARTIAL.md
    references.bib
    figure_captions.json
    results/
      partial_split_manifest.json
      partial_hadronic_yields.json
      partial_thrust_data_result.json
      partial_validation_comparisons.json
      partial_covariance_diagnostics.json
      partial_input_provenance.json
      partial_commitment_status.json
      blinding_guard.json
    arrays/
      partial_thrust_arrays.npz
    figures/
      partial_split_fraction_by_file.{pdf,png}
      partial_hadronic_yields_by_scan_group.{pdf,png}
      partial_detector_thrust_data_mc_ratio.{pdf,png}
      partial_corrected_thrust_vs_expected.{pdf,png}
      partial_corrected_thrust_pulls.{pdf,png}
      partial_covariance_correlation.{pdf,png}
      partial_lineshape_readiness.{pdf,png}
```

Expected JSON contents:

- `partial_split_manifest.json`: fixed seed, hash method, file list, entries scanned, selected subsample counts, selected hadronic counts, per-file split fractions, branch list, and explicit `full_unblinding_performed: false`.
- `partial_hadronic_yields.json`: 10% selected and unselected counts by file/year/local scan group, binomial split uncertainties, comparison to Phase 3 full-scope selected-yield expectations scaled by 0.10, and anti-tautology guard.
- `partial_thrust_data_result.json`: 10% detector-level tau counts, corrected 10% normalized density, data statistical covariance, correction-factor covariance contribution, total diagnostic covariance, and no alpha_s value.
- `partial_validation_comparisons.json`: comparisons of the 10% corrected thrust diagnostic to Phase 4a expected distributions, with full-covariance chi2/ndf and p-value, diagonal chi2 as diagnostic only, per-bin pulls, and any >2 sigma deviations flagged for review.
- `partial_covariance_diagnostics.json`: eigenvalues, rank, condition number, PSD status, reduced covariance status, and normalization-constraint handling.
- `partial_input_provenance.json`: provenance for archived data, MC corrections, Phase 4a expected inputs, and published external references.
- `partial_commitment_status.json`: D1-D21 carry-forward focused on Phase 4b, especially D1, D5-D8, D10-D11, D15-D21.
- `blinding_guard.json`: seed, fraction, forbidden-output checks, list of produced outputs, and `phase4c_approval_required: true`.

## Validation Comparisons Against Phase 4a

Hadronic/readiness comparisons:

- Compare 10% split selected yields by file and scan group to `0.10 * phase3_selection/outputs/hadronic_yields_corrected_scope.json`.
- Report binomial expectations for the split itself, not physics cross sections.
- Reuse `phase4_inference/4a_expected/outputs/results/hadronic_lineshape_status.json` and keep requirements blocked/partial unless Phase 4b observes a data-organization problem that worsens readiness.

Thrust comparisons:

- Use Phase 4a `thrust_expected_result.json`, `thrust_validation.json`, and `thrust_systematics.json` as the expected reference.
- Apply the Phase 4a bin-by-bin correction factors to the 10% detector-level data distribution.
- Compare only normalized tau shapes over the same binning `[0.0, 0.02, 0.04, 0.06, 0.08, 0.10, 0.12, 0.16, 0.20, 0.30, 0.50]`.
- Use the reduced covariance with the final bin dropped for chi2, matching the Phase 4a normalization-constraint treatment.
- Flag but do not tune any disagreement. If a discrepancy exceeds the predeclared diagnostic threshold, record it as a Phase 4b validation issue for review or regression rather than changing correction factors.

Primary diagnostic thresholds:

- Split fraction by major file should be compatible with 10% within binomial fluctuations.
- Full-covariance chi2/ndf should not be pathologically low (`< 0.1`) or high (`> 3`) without documented investigation.
- Any individual thrust pull above 3 sigma is a Phase 4b validation warning; above 5 sigma is a blocker.
- Any covariance matrix used for a reported chi2 must be PSD within documented tolerance and have a reduced invertible form.

## Blinding And Non-Fabrication Checks

- Do not run or add a Phase 4c task.
- Do not compute a full-data corrected thrust distribution.
- Do not compute or serialize full-data hadronic cross sections.
- Do not derive luminosity from selected counts.
- Do not create local lepton channels or local `R_l`/`N_nu` rows.
- Do not quote alpha_s from the 10% thrust diagnostic; Phase 4b can only say whether the thrust chain is data-ready.
- Do not adjust correction factors, bins, thresholds, or uncertainties after seeing the 10% comparison. Any proposed change becomes a documented validation finding for review.

## Checks To Run After Approval

Planned command sequence:

```bash
pixi run p4b-partial
pixi run p4b-plots
pixi run p4b-artifact
pixi run p4b-check
pixi run p4b
pixi run lint-plots
pixi run all
git diff --check
```

Additional mechanical checks:

- Search planned Phase 4b code for bare `print(` and replace with logging.
- Search plotting code for forbidden plotting patterns: `ax.set_title`, absolute `fontsize=`, raw-count `ax.step`/`ax.bar`, `tight_layout()`, derived-quantity `mh.histplot(... histtype="errorbar")` without `yerr=`, and missing `hspace=0` for ratio plots.
- Verify every figure has both PDF and PNG outputs and a two-or-more sentence caption in `figure_captions.json`.
- Verify the `all` task still excludes Phase 4c/full-data observed computation.

## `INFERENCE_PARTIAL.md` Structure

Planned sections:

1. Executive summary: Phase 4b is a 10% validation only.
2. Inputs and upstream artifacts: Phase 4a expected outputs, Phase 3 corrected-scope outputs, and data files used for the fixed-seed split.
3. Blinding protocol: seed, hash method, fraction, and explicit non-unblinding guard.
4. Hadronic selected-yield diagnostics: 10% counts and split checks, not cross sections.
5. Thrust 10% data diagnostic: detector-level shape, corrected normalized shape, covariance, chi2/pulls against Phase 4a expected.
6. Hadronic lineshape readiness update: still readiness-only unless input blockers are genuinely resolved.
7. Blocked and external-reference quantities: local four-channel `R_l`, local `N_nu`, local `R_l` alpha_s, and published-input references.
8. Systematics and covariance carry-forward: Phase 4a correction/covariance plus 10% data statistics.
9. Review checklist and unblinding gate status.
10. Machine-readable outputs and reproducibility commands.

The artifact will use wording such as "10% data diagnostic", "partial-unblinding validation", and "not a final observed result" wherever numbers from the data subsample are reported.

## Handoff To Note Writer

The note writer should start from `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v3.md` and produce `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v1.md`.

Needed inputs for the note writer:

- `phase4_inference/4b_partial/outputs/INFERENCE_PARTIAL.md`.
- All Phase 4b result JSONs and `partial_thrust_arrays.npz`.
- All Phase 4b figures and `figure_captions.json`.
- Phase 4a v3 note, PDF, log, and references.
- Phase 4a expected JSONs for unchanged MC-only methodology.
- Phase 4a final arbiter PASS record.

Expected note updates:

- Add a Change Log entry for Phase 4b 10% data validation.
- Keep all Phase 4a methodology and expected-result detail, then add clearly labelled 10% data diagnostics.
- Replace no expected numbers with full observed numbers.
- Add composition annotations for related Phase 4b figures, especially data/MC and corrected-vs-expected/pulls pairs.
- Add or copy `references.bib` without changing citation keys unless required.
- Include the human-gate checklist and state that Phase 4c/full data remains blocked pending approval.

## Risks And Blockers

- Data volume is large: six usable data ROOT files are about 23 GB. The implementation must stream branches in batches and should avoid materializing full event tables.
- The 10% hash split may produce sparse off-peak bins. If individual local-energy bins are too sparse, the artifact should aggregate to scan groups for diagnostics rather than fitting or smoothing.
- `RunNo`/`EventNo` may not be globally unique after merging, so the stable hash key must include file name and global entry index.
- Local MC is single-energy 1994 near-peak MC. Phase 4b detector-level data/MC thrust comparisons are most defensible near the peak; off-peak lineshape acceptance remains blocked without additional MC or cited acceptance-versus-energy corrections.
- The archived aftercut ntuples still block independent lepton channels. Any attempt to recover e, mu, tau channels from current local files would violate the corrected scope unless new validated inputs are provided.
- If the archive organization prevents a clean fixed-seed split using event keys, fallback is deterministic global entry-index hashing by file plus branch-free entry number. If even that is not reproducible across uproot reads, stop and escalate rather than using a non-deterministic RNG stream.
- If the 10% data diagnostic shows a significant thrust discrepancy, do not tune corrections. Document the discrepancy and let review decide whether Phase 3/4a regression is needed.
