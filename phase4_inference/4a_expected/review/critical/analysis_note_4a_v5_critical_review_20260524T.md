# Phase 4a v5 Critical Review

Date: 2026-05-24 UTC

Role: critical reviewer

Target artifacts:

- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v5.pdf`
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v5.md`
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v5.tex`
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v5.log`
- `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED_SCOPE_REOPEN_20260524T.md`
- `phase4_inference/4a_expected/outputs/results/phase4a_scope_reopen_status_20260524T.json`

Verdict: **PASS for the Phase 4a v5 scope-reopen status extension only**.

This PASS does not authorize a Phase 4b human gate, Phase 4c, full unblinding, final hadronic lineshape parameters, local lepton quantities, local `R_l`, local `Gamma_l`, local `N_nu`, alpha-s, D19 revival, or a replacement event-shape measurement.

## Process Limitations

The local orchestration spec requires subagents to use `model: "opus"`, but this interface exposes no opus/model override. I proceeded with the inherited available model and record that limitation here and in the session log.

The requested dedicated Read tool is not available in this environment. I used full-file shell/Pixi-backed inspection and targeted line-number extraction as the safe fallback. `rg` is also unavailable, so text searches used `grep` or Pixi-managed Python.

The compiled PDF exists and was included in the review target, but this environment has no `pdftotext`, `pdfinfo`, `pypdf`, `PyPDF2`, `pdfminer`, or `pdfplumber`; ImageMagick PDF conversion is blocked by local security policy. I therefore checked the PDF file header/size, TeX source, and LaTeX log rather than extracted PDF text. The review is not markdown-only: the PDF artifact exists as PDF 1.5, size 723754 bytes, and the compile log reports output generation.

## Scope And Authorization

No unauthorized final result is quoted or authorized in the v5 status package. The AN abstract explicitly states that no observed-data result, final Z-lineshape parameter, local `R_l`, local `Gamma_l`, local `N_nu`, local `R_l`-based alpha-s, count-derived luminosity, local lepton yield, human-gate package, Phase 4c authorization, full unblinding, D19 revival, or replacement event-shape measurement is presented (`ANALYSIS_NOTE_4a_v5.md:11`). The change log repeats that all hadronic lineshape blockers remain non-passing and no final/local result branch is authorized (`ANALYSIS_NOTE_4a_v5.md:15-18`).

The machine-readable guard agrees. `phase4a_scope_reopen_status_20260524T.json` sets `final_results_authorized=false`, `full_unblinding_performed=false`, `human_gate_package_ready=false`, `phase4b_human_gate_authorized=false`, and `phase4c_authorized=false` (`:9-15`). Its global guards set `quotes_alpha_s=false`, `quotes_final_mz_gamma_sigma0_had=false`, `quotes_local_gamma_l=false`, `quotes_local_leptonic_results=false`, `quotes_local_n_nu=false`, `quotes_local_r_l=false`, `d19_thrust_revived=false`, `derives_luminosity_from_counts=false`, and `uses_table21_for_luminosity_efficiency_correction_or_fit=false` (`:54-65`).

My focused forbidden-pattern scan found zero assignment-style quotes for `M_Z`, `Gamma_Z`, `sigma0_had`, `R_l`, `Gamma_l`, `N_nu`, or alpha-s in the v5 AN and scope-reopen artifact, and zero `authorized true` matches.

## Hadronic Blockers

All six hadronic blockers remain blocked. The v5 AN lists the exact six blockers and marks each Phase 4a v5 status as `blocked`: exact local period/luminosity-denominator mapping, correction/background applicability, full generated-to-selected efficiency, off-peak acceptance or detector MC, full fit covariance, and ISR-convoluted fit implementation (`ANALYSIS_NOTE_4a_v5.md:453-464`).

The JSON contains the same six blocker IDs. Each row has `passes_human_gate=false`, `phase4c_authorized=false`, and `status_for_phase4a_scope_reopen="blocked"` (`phase4a_scope_reopen_status_20260524T.json:67-158`). Specific evidence remains blocker evidence, not replacement evidence:

- Period/luminosity mapping: 2,889,543 events are excluded from final denominator use; official run-boundary mapping is not recovered; luminosity is not derived from counts; Table 21 is not used for mapping or correction (`phase4a_scope_reopen_status_20260524T.json:69-88`; `hadronic_period_luminosity_map.json:1-26`, `:879-882`).
- Generated-to-selected efficiency: the generated-before candidate is 731006 / 973769 = 0.7506975473649294, but `candidate_supports_scan_wide_final_efficiency=false`, `derive_efficiency_from_counts=false`, `derive_efficiency_from_table21=false`, and `scan_wide_applicability="blocked_single_energy_mc_only"` (`phase4a_scope_reopen_status_20260524T.json:102-120`; `hadronic_generated_to_selected_efficiency.json:23-34`, `:673-690`).
- Full covariance and ISR fit remain explicit blockers; the JSON failure consequences say no final `M_Z`, `Gamma_Z`, `sigma0_had`, or human-gate package may quote the fit, and resonance-parameter fits remain diagnostics only (`phase4a_scope_reopen_status_20260524T.json:133-157`).

This is consistent with upstream authority. The Phase 1 scope-reopen addendum says final local `M_Z`, `Gamma_Z`, and `sigma0_had` remain blocked until all blocker criteria are satisfied and reviewed (`STRATEGY_SCOPE_REOPEN_20260524T.md:80-83`). The Phase 3 handoff also marks the same six blockers blocked and states that it does not authorize a human gate, Phase 4c, full unblinding, final lineshape parameters, event-shape measurements, or alpha-s (`HADRONIC_BLOCKER_HANDOFF_SCOPE_REOPEN_20260524T.md:1-16`).

## Table 21 And Anti-Tautology

Table 21 remains validation-only. The primary scope-reopen artifact states that Table 21 is not used to tune, calibrate, map luminosity, derive efficiency, choose corrections, or fit, and that luminosity is not derived from selected counts (`INFERENCE_EXPECTED_SCOPE_REOPEN_20260524T.md:40-42`). The AN repeats that Table 21 is only an external reference and not a correction/calibration/covariance/fit input (`ANALYSIS_NOTE_4a_v5.md:497-500`, `:555-564`).

The JSON guard is explicit: `table21_used_for_calibration=false`, `luminosity_derived_from_counts=false`, and `uses_table21_for_luminosity_efficiency_correction_or_fit=false` (`phase4a_scope_reopen_status_20260524T.json:25-34`, `:54-65`). The upstream period-map and efficiency JSONs also set the Table 21 and count-derived efficiency/luminosity guards false (`hadronic_period_luminosity_map.json:1-7`, `:879-882`; `hadronic_generated_to_selected_efficiency.json:1-6`, `:689-690`).

## D19, D22, And Local Branches

D19 remains unsupported and is not revived. The v5 AN states the D19 path is `unsupported_downscope_required` and the failure summary is diagnostic blocker evidence only (`ANALYSIS_NOTE_4a_v5.md:466-468`). The JSON sets `d19_current_path.status="unsupported_downscope_required"` and `approved_for_phase4a=false` (`phase4a_scope_reopen_status_20260524T.json:36-41`).

D22 remains support-only. The v5 AN records `approved_for_phase4a=false`, `event_shape_measurement_approved=false`, and `alpha_s_authorized=false`, requiring a future fully specified Phase 1 addendum and review (`ANALYSIS_NOTE_4a_v5.md:466-468`). The JSON matches (`phase4a_scope_reopen_status_20260524T.json:42-53`).

The local lepton branches remain blocked. The JSON marks local electron, muon, tau, `R_l`, `Gamma_l`, `N_nu`, and local `R_l_alpha_s` as `blocked` (`phase4a_scope_reopen_status_20260524T.json:16-24`). The v5 AN repeats the same guard and says no published final cross-section agreement is used as calibration (`ANALYSIS_NOTE_4a_v5.md:468`).

## Provenance And Commitments

The exact allowed provenance labels are enforced: `measured_from_archived_data`, `measured_from_MC`, `published_external_input`, and `theory_input` (`phase4a_scope_reopen_status_20260524T.json:1-7`). The labels seen are a subset of those labels, and `provenance_labels_valid=true` (`:169-174`). This satisfies the Phase 1 exact-label requirement (`STRATEGY_SCOPE_REOPEN_20260524T.md:100-115`) for the v5 status extension.

The D1-D22 commitment surface is visible and not silently replaced. The AN includes D1-D22 with resolved, blocked, downscoped, or not-applicable status labels (`ANALYSIS_NOTE_4a_v5.md:676-707`). The root tracker keeps D8 active-but-blocked for final fit values, D16 exact provenance labels enforced, D21 anti-tautology active, D19 unsupported, and D22 support-only with no replacement measurement authorization (`COMMITMENTS.md:139-163`).

## Code And Task Wiring

The new scripts use `logging` plus `RichHandler`, and a direct grep found no bare `print()` calls in `phase4_inference/src/p4a_scope_reopen_status.py` or `phase4_inference/src/check_p4a_scope_reopen_status.py`. The generator writes false authorization flags and global guards (`p4a_scope_reopen_status.py:199-278`), builds the six ordered blockers (`:95-161`), and rejects invalid provenance labels (`:190-195`). The checker enforces false authorization/global guard fields (`check_p4a_scope_reopen_status.py:72-114`), the exact six blocker IDs and blocked status (`:116-137`), D19/D22 false authorization (`:138-150`), all blocked local branches (`:152-156`), and forbidden result patterns in the markdown artifact (`:159-190`).

Pixi wiring is present: `p4a-scope-reopen-status`, `p4a-scope-reopen-check`, and `p4a-scope-reopen` are defined at `pixi.toml:93-95`; `p4a` includes the scope-reopen generator/checker before the expected-artifact check (`pixi.toml:100`); `all` includes the same Phase 4a scope-reopen steps (`pixi.toml:114`).

I did not run `pixi run p4a-scope-reopen` because it rewrites the reviewed artifacts, conflicting with the review-only instruction. I ran the read-only checker instead.

## Checks Run

| Check | Result |
|---|---|
| `pixi run p4a-scope-reopen-check` | PASS: Phase 4a scope-reopen status checks passed. |
| `pixi run p4a-check` | PASS: Phase 4a forbidden-result consistency check passed. |
| `pixi run lint-plots` | PASS: no plotting violations found in 48 files. |
| `git diff --check` | PASS: no whitespace errors reported. |
| PDF smoke check | PASS: `ANALYSIS_NOTE_4a_v5.pdf` exists, PDF 1.5, 723754 bytes. |
| LaTeX log grep | PASS: no fatal errors, undefined references/citations, overfull/underfull boxes, or rerun warnings found in checked patterns; log reports `Output written on ANALYSIS_NOTE_4a_v5.xdv (42 pages, 882572 bytes)`. |
| Forbidden-result regex scan | PASS: zero assignment-style quotes for final local results or alpha-s and zero `authorized true` matches in the v5 AN and scope-reopen artifact. |

## Regression Checklist

| Required check | Assessment |
|---|---|
| Any validation test failures without 3 documented remediation attempts? | No approval-path validation failure is accepted. D19 failures are preserved as `unsupported_downscope_required`; v5 is status-only and all final-result paths remain blocked. |
| Any single systematic greater than 80 percent of total uncertainty? | No active final systematic budget is quoted by this v5 status extension. Existing thrust products are audit history only and not used for final alpha-s or observed event-shape results. |
| Any GoF toy distribution inconsistent with observed chi2? | Not applicable to v5. No final hadronic fit or GoF toy ensemble is quoted; ISR/final fit remains blocked. |
| Any flat-prior gate excluding more than 50 percent of bins? | Not applicable. I found no flat-prior or analogous bin-exclusion gate in the v5 status extension. |
| Any tautological comparison presented as independent validation? | No. Table 21 is validation-only, luminosity is not count-derived, and published-input `R_l` rows are labelled external reference context (`ANALYSIS_NOTE_4a_v5.md:515-536`). |
| Any visually identical distributions that should be independent? | No new figures are added by v5; `pixi run lint-plots` passes. PDF visual inspection could not be performed because local PDF raster/text tools are unavailable or blocked. |
| Any result with more than 30 percent relative deviation from a well-measured reference? | No final local result is quoted. The AN states any pull against published `M_Z`, `Gamma_Z`, or `sigma0_had` would be fabricated because local fit fields are null (`ANALYSIS_NOTE_4a_v5.md:515`). |
| All binding D1-D22 commitments fulfilled or explicitly blocked/downscoped for this Phase 4a scope? | Yes for v5 scope. D1/D16/D21 are enforced; D8 and the six hadronic gates remain blocked; D19 is downscoped; D22 remains support-only (`ANALYSIS_NOTE_4a_v5.md:676-707`; `COMMITMENTS.md:139-163`). |
| Fit chi2 identically zero or algebraically circular? | No final fit is quoted. The v5 JSON sets `final_fit_values_authorized=false`; the AN says `M_Z`, `Gamma_Z`, and `sigma0_had` are null and `fit_quoted=false` (`ANALYSIS_NOTE_4a_v5.md:399`; `phase4a_scope_reopen_status_20260524T.json:159-167`). |

No regression ticket is required from this review.

## Findings

Category A findings: **none**.

Category B findings: **none**.

Residual process limitation: the compiled PDF could not be text-extracted or rasterized in this environment. This did not reveal an artifact defect, but a rendering reviewer with PDF tooling should still inspect the final rendered pages visually if this package advances to arbiter review.

## Final Verdict

**PASS** for the Phase 4a v5 scope-reopen status extension as a blocker/readiness update.

The orchestrator may use this as status evidence only. It must not treat this PASS as a human-gate package, Phase 4c authorization, unblinding approval, final hadronic lineshape result, local lepton/`R_l`/`Gamma_l`/`N_nu` result, alpha-s result, D19 revival, or replacement event-shape measurement approval.
