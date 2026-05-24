# Arbiter: Phase 4a Hadronic Period-Mapping Diagnostic

Scope: targeted adjudication of commit `6f8889a feat(phase4): add hadronic
period mapping diagnostics` for
`phase4_inference/4a_expected/outputs/HADRONIC_PERIOD_MAPPING.md` and its
supporting JSON/CSV/figure outputs.

Verdict: **PASS for this diagnostic only**.

This PASS does **not** approve Phase 4b, Phase 4c, human-gate presentation,
final `M_Z`, `Gamma_Z`, `sigma0_had`, local lepton-channel quantities, local
`R_l`, local `N_nu`, local `R_l` alpha_s, or D19 thrust paths.

## Process Limitations

- Repository instructions require analysis subagents to use `model: "opus"`;
  this execution interface exposes no opus override. I proceeded under the
  inherited model and recorded this limitation in the arbiter session log.
- No dedicated Read tool is exposed here. I used local complete-file and
  focused shell reads, pixi-backed structured JSON checks, and image viewing
  for the rendered PNG.
- `rg` is not installed in this environment, so discovery/search used
  `find`, `grep`, and focused shell reads.

## Structured Adjudication Table

| # | Finding | Source | Their Cat | Final Cat | Rationale |
|---|---------|--------|-----------|-----------|-----------|
| 1 | Diagnostic correctly concludes the local archive lacks branch-level ALEPH period, luminosity, prescale, or subsampling semantics | Physics, Critical, Constructive | PASS / no issue | No issue | The artifact states that local files contain `RunNo`, `EventNo`, `year`, and `Energy`, but no branch proving ALEPH-publication period labels, luminosity denominators, prescale corrections, or archive fractions (`HADRONIC_PERIOD_MAPPING.md`:12-17, 36-40). This supports the diagnostic conclusion without promoting a final correction. |
| 2 | No final `M_Z`, `Gamma_Z`, `sigma0_had`, local lepton, local `R_l`, local `N_nu`, or local `R_l` alpha_s result is quoted | Physics, Critical, Constructive | PASS / no issue | No issue | The artifact explicitly excludes these results (`HADRONIC_PERIOD_MAPPING.md`:5-10). The JSON has `fit_quoted = false` and `physics_results = {"M_Z": null, "Gamma_Z": null, "sigma0_had": null}`. My `pixi run p4a-check` passed. |
| 3 | Table 21 cross sections are used only as an external-reference diagnostic, not a correction or calibration | Physics, Critical, Constructive, Source validation | PASS / no issue | No issue | The artifact defines `N_selected / (L_Table4 * sigma_Table21)` as a diagnostic archive fraction and states it is not a correction, calibration, or fit input (`HADRONIC_PERIOD_MAPPING.md`:73-78). The JSON anti-tautology guard reports `archive_fraction_used_as_correction = false`, `calibration_from_table21 = false`, and `published_cross_sections_use = external_reference_for_diagnostic_archive_fraction_only`. |
| 4 | Local-to-published mapping is nearest-energy diagnostic metadata, not official run-period boundaries or covariance | Physics, Critical, Constructive | PASS / no issue | No issue | The artifact says local counts are assigned to published periods but luminosity is not derived from counts (`HADRONIC_PERIOD_MAPPING.md`:44-47), and that many-to-one assignments do not supply reviewed run-period boundaries or covariance (`HADRONIC_PERIOD_MAPPING.md`:64-69). |
| 5 | Diagnostic archive-fraction spread is represented honestly, including the 1995 peak fraction above unity | Physics, Constructive, Critical | PASS / no issue | No issue | The artifact reports the 1995 peak diagnostic fraction as `1.3200` and keeps it as a diagnostic row (`HADRONIC_PERIOD_MAPPING.md`:90). The global independent-row coefficient of variation is reported as `0.20441694505644586` (`HADRONIC_PERIOD_MAPPING.md`:95-97), and the conclusion remains source-validation-required. |
| 6 | Low/high scan group stability hypotheses are cautiously scoped | Physics, Constructive | PASS / no issue | No issue | The low- and high-scan hypotheses are explicitly labelled `requires_source_validation_not_a_correction` (`HADRONIC_PERIOD_MAPPING.md`:99-100). The JSON shows two rows per group and small coefficients of variation, but they are not used as a correction. |
| 7 | Remaining blockers are preserved | Physics, Critical, Constructive | PASS / no issue | No issue | The artifact lists missing source-specific backgrounds, full efficiency/acceptance, off-peak acceptance, active beam-energy/luminosity/correction/statistical covariance, ISR-convoluted fit, archive-fraction source validation, reviewed run-period boundaries, and local correction applicability (`HADRONIC_PERIOD_MAPPING.md`:117-132). |
| 8 | Plot validation found no red flags | Plot validator | PASS / no issue | No issue | The plot validator reported no A/B/C findings and verified CMS style, `figsize=(10, 10)`, no title, axis labels, experiment label, PDF+PNG output, explicit `yerr`, and no plotting-lint violations. My independent `pixi run lint-plots` also passed with no plotting violations in 33 files, and the viewed PNG is non-empty and legible. |
| 9 | Source validation found no citation or source-trail blocker | Source validation | PASS / no issue | No issue | Source validation verified that ALEPH Table 4/Table 21 inputs trace to the existing local transcription of ALEPH CERN-EP-99-104 and existing `ALEPHZedometry1999` bibliography metadata. The reviewed diagnostic adds no unresolved citation keys. |
| 10 | Non-`t` tree metadata is not serialized; broadest prose could be narrowed | Critical | C | C carry-forward | Valid clarity suggestion. The artifact is mostly precise that it enumerates scalar `t` tree branches (`HADRONIC_PERIOD_MAPPING.md`:21-24), while the summary uses broader "local files" wording. The critical reviewer independently inspected other data trees and found no luminosity/prescale/period branch. This does not affect the diagnostic physics conclusion; future revisions should serialize or explicitly scope non-`t` metadata. |
| 11 | Diagnostic-only Table 21 rows could be visually distinguished in the plot | Critical | C | C carry-forward | Valid presentation suggestion. The markdown tables mark 1994 `peak-no-sical` and 1995 `peak-pre-scan` as diagnostic-only (`HADRONIC_PERIOD_MAPPING.md`:58, 62, 89, 93), but the plot legend encodes scan group rather than validation category. This is non-blocking because the caption and prose state all fractions are diagnostic-only and not corrections (`HADRONIC_PERIOD_MAPPING.md`:108). |
| 12 | Add an explicit next-action block for RunNo-to-official-period source recovery | Constructive | C | C carry-forward | Valid handoff suggestion. The current blocker list already requires reviewed run-period boundaries and archive-fraction source validation (`HADRONIC_PERIOD_MAPPING.md`:127-130), so this does not block accepting the diagnostic. The next executor should recover or construct an independent RunNo-to-ALEPH-period map and reaggregate by official boundaries. |
| 13 | Define or soften `independent_absolute_validation` | Physics, Constructive | C | C carry-forward | Valid wording suggestion. The category string is stronger than the conclusion, but surrounding prose and JSON guards prevent a blocking overclaim: Table 21 is external-reference-only and not a correction/calibration/fit input (`HADRONIC_PERIOD_MAPPING.md`:73-78, 108). A future artifact should rename this to `external_reference_diagnostic` or define it explicitly. |
| 14 | Point to nested JSON paths for no-local-coverage and denominator summaries | Physics, Constructive | C | C carry-forward | Valid usability suggestion. The markdown says the no-coverage lists are in the JSON under their names (`HADRONIC_PERIOD_MAPPING.md`:64-65); the actual paths are nested under `published_mapping`, and denominator rows/summaries are under `denominator_semantics`. The lists are present and reviewable, so this is not a physics blocker. |

## Regression Checklist

| Check | Status | Evidence |
|---|---|---|
| Validation test failures without three documented remediation attempts | Not triggered | This diagnostic does not accept a failed validation as a measurement. It reports unresolved denominator/subsampling hypotheses and leaves source validation as a blocker (`HADRONIC_PERIOD_MAPPING.md`:12-17, 127-130). |
| Any single systematic > 80% of total uncertainty | Not applicable | No active systematic budget or total uncertainty is quoted. The figure uses selected-count statistical error bars only for a diagnostic ratio (`HADRONIC_PERIOD_MAPPING.md`:108). |
| GoF toy distribution inconsistent with observed chi2 | Not applicable | No fit, GoF toy distribution, or observed chi2 is run or quoted. The JSON has `fit_quoted = false`. |
| Flat-prior gate or similar exclusion of > 50% of bins | Not applicable | The diagnostic has no flat-prior gate and no measurement-bin exclusion. It serializes 12 archive-fraction rows and separately lists 15 Table 4 rows with no local coverage as mapping metadata, not as excluded measurement bins. |
| Tautological comparison presented as independent validation | Not observed | Table 21 is labelled external-reference-only in the artifact and CSV. The JSON anti-tautology guard reports no archive-fraction correction and no calibration from Table 21. |
| Visually identical independent distributions | Not applicable | There is one diagnostic scatter figure, not multiple independent distributions that should differ. Plot validation found no red flags. |
| Result with > 30% relative deviation from a well-measured reference | Not triggered for an accepted result | The diagnostic archive fractions include large deviations, including 1995 peak at `1.3200`, but these are not accepted as physics results. They are used as evidence that archive-fraction/source semantics remain unresolved. |
| Binding commitment D1 fulfilled | Passed for this diagnostic | D1 forbids deriving luminosity from the same event counts and theory cross sections (`COMMITMENTS.md`:20). The artifact uses published ALEPH Table 4 luminosities and states no luminosity is derived from counts (`HADRONIC_PERIOD_MAPPING.md`:44-47). |
| Binding commitment D8 fulfilled | Passed for this diagnostic | D8 allows hadronic lineshape fitting only after scan points, independent luminosities/beam energies, backgrounds, efficiency/acceptance, and covariance are recovered and reviewed (`COMMITMENTS.md`:27). This diagnostic quotes no fit and lists exact period mapping/source validation, backgrounds, efficiency/acceptance, off-peak acceptance, covariance, and ISR-fit blockers (`HADRONIC_PERIOD_MAPPING.md`:117-132). |
| Binding commitment D11 fulfilled | Passed for this diagnostic | D11 forbids arbitrary systematic inflations (`COMMITMENTS.md`:30). This diagnostic introduces no systematic variation sizing; its only plotted uncertainty is selected-count statistics for a diagnostic ratio. |
| Binding commitment D14 fulfilled | Passed for this diagnostic | D14 requires reviewed machine-readable luminosity/beam-energy/covariance before quoting absolute cross sections or lineshape parameters (`COMMITMENTS.md`:33). The artifact quotes no final cross sections or lineshape parameters, and active beam-energy/luminosity/correction/statistical covariance remains a blocker (`HADRONIC_PERIOD_MAPPING.md`:124, 127-130). |
| Binding commitment D16 fulfilled | Passed for this diagnostic | D16 requires provenance labels for planned inputs (`COMMITMENTS.md`:35). The artifact distinguishes local archived counts/metadata from published ALEPH Table 4/Table 21 external inputs and labels Table 21 use as external-reference-only (`HADRONIC_PERIOD_MAPPING.md`:44-47, 73-78). Source validation verified the ALEPH source trail. |
| Fit chi2 identically zero | Not applicable | No fit is run or quoted. The JSON has `fit_quoted = false`, and `M_Z`, `Gamma_Z`, and `sigma0_had` are null. |

## Motivated-Reasoning Check

The executor narrative is appropriately blocker-preserving. The artifact does
not turn the low/high scan stability pattern into a correction, does not hide
the 1995 peak fraction above unity, does not derive luminosity from data
counts, and does not use Table 21 as a calibration. The limitations are
reflected in the verdict and blockers, not merely acknowledged in prose.

## Dismissals

No Category A or B reviewer finding is dismissed. All reviewer Category C
suggestions are accepted as carry-forward clarity or handoff improvements.
They do not affect the current diagnostic conclusion because the artifact is
non-final, source-validation-required, and explicitly not a correction,
calibration, or fit input.

## Final Verdict

**PASS for the targeted Phase 4a hadronic period-mapping diagnostic only.**

This confirms only that the diagnostic is guarded, non-final, source-traced,
and blocker-preserving at commit `6f8889a`. It does not approve Phase 4b,
Phase 4c, final `M_Z`/`Gamma_Z`/`sigma0_had`, local lepton-channel results,
local `R_l`, local `N_nu`, local `R_l` alpha_s, or D19 thrust paths.
