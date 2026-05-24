# Arbiter: Phase 4a Hadronic Applicability Diagnostic

Scope: targeted adjudication of commit `bfacd73` plus fix commit `ffdb45c` for
`phase4_inference/4a_expected/outputs/HADRONIC_APPLICABILITY.md` and its
supporting JSON/CSV/figure outputs.

Verdict: **PASS for this diagnostic only**.

This PASS does **not** approve Phase 4b, Phase 4c, human-gate presentation,
full-data unblinding, final `M_Z`, `Gamma_Z`, `sigma0_had`, local lepton
channels, local `R_l`, local `N_nu`, local `R_l` alpha_s, or D19 thrust paths.

## Process Limitations

- Repository instructions require analysis subagents to use `model: "opus"`;
  this execution interface exposes no opus override. I proceeded under the
  inherited model and recorded this limitation in the arbiter session log.
- No dedicated Read tool is exposed here. I used local complete-file and
  focused line-number shell reads plus pixi-backed structured checks.

## Structured Adjudication Table

| # | Finding | Source | Their Cat | Final Cat | Rationale |
|---|---------|--------|-----------|-----------|-----------|
| 1 | Diagnostic uses ALEPH Table 21 as external reference only, not calibration | Physics, Critical, Constructive, Source validation | PASS / no issue | No issue | The artifact states that no luminosity, efficiency, background, or scale factor is derived from Table 21 (`HADRONIC_APPLICABILITY.md`:20-27). The JSON reports `calibration_from_table21 = false` and `published_cross_sections_use = external_validation_reference_only`. |
| 2 | No final `M_Z`, `Gamma_Z`, or `sigma0_had` result is quoted | Physics, Critical, Critical re-review, Constructive | PASS / no issue | No issue | The artifact explicitly says it does not quote final lineshape parameters (`HADRONIC_APPLICABILITY.md`:5-10), and the JSON has `fit_quoted = false` with all three physics results null. `pixi run p4a-check` passed. |
| 3 | B1: `p4a-check` did not scan `HADRONIC_APPLICABILITY.md` for forbidden result quotes | Critical original review | B | Resolved | The original B finding was valid. The fix added reusable forbidden-result scanning and now calls it for both `INFERENCE_EXPECTED.md` and `HADRONIC_APPLICABILITY.md` (`check_expected_artifact.py`:59-66, 180-181), plus required blocked-status phrases for the diagnostic (`check_expected_artifact.py`:199-208). The critical re-review verified this and my `pixi run p4a-check` also passed. |
| 4 | B2: diagnostic pull uncertainties omitted published luminosity uncertainty | Critical original review | B | Resolved | The original B finding was valid. The fix now converts Table 4 `stat_error_per_mil` to a luminosity relative uncertainty and includes it in `local_rate_uncertainty` (`p4a_hadronic_applicability.py`:95-116). Rate rows carry `luminosity_uncertainty_status`; the JSON contains both `included_table4_stat_error_per_mil` and `missing_table4_stat_error_per_mil_diagnostic_only`, and the artifact documents this treatment (`HADRONIC_APPLICABILITY.md`:35-43). |
| 5 | Critical re-review PASS after the two Category B fixes | Critical re-review | PASS | Accepted | The re-review directly adjudicates B1 and B2 as resolved, reports no new A/B/C findings, and verifies `p4a-check`, `p4b-check`, `lint-plots`, and `git diff --check`. My independent structured checks agree on the central guard facts: 60 rate rows, 50 independent row-candidate entries, final physics results null, and all candidate summaries still incompatible. |
| 6 | Plot should more explicitly identify Table 21 as reference-only / ratio label specificity | Critical original C1, Plot validator C1 | C | Resolved / non-blocking | The artifact caption already says Table 21 is an external reference (`HADRONIC_APPLICABILITY.md`:75), and the critical re-review records that the ratio label is now `Candidate / Table 21`. No plot validator red flags or A/B findings remain. |
| 7 | Constructive suggestions: add row-level failure leaderboard, next diagnostic line, and "not a dead end" framing | Constructive review | C | C carry-forward | These are useful handoff improvements but not blockers for this diagnostic. They do not alter the diagnostic conclusion or guard status. They should be considered by the next hadronic-applicability executor before any fit attempt. |
| 8 | Source/citation trace for ALEPH Table 4/Table 9/Table 21 inputs | Source validation | PASS / no issue | No issue | Source validation found no A/B/C issues. It verified that the diagnostic uses the existing ALEPH CERN-EP-99-104 transcription and `ALEPHZedometry1999` metadata, with no new unresolved citation keys. |
| 9 | Published ALEPH Table 9 correction candidates are not locally applied | Physics, Constructive | PASS / no issue | No issue | The artifact correctly treats Table 9 charged-track and calorimeter efficiencies as reference candidates only because local compact-aftercut denominator equivalence is not reviewed (`HADRONIC_APPLICABILITY.md`:60-71). |
| 10 | Candidate comparison conclusion: no local candidate clears semantic review | Physics, Constructive, Critical re-review | PASS / no issue | No issue | The JSON summaries show mean ratios of 0.8742, 1.1032, 0.8742, 0.8742, and 0.8282 with max diagonal pulls of 156.70, 102.05, 156.70, 156.70, and 187.43. All statuses are `incompatible_or_requires_additional_acceptance_semantics`, matching the artifact table (`HADRONIC_APPLICABILITY.md`:48-54). |

## Regression Checklist

| Check | Status | Evidence |
|---|---|---|
| Validation test failures without three documented remediation attempts | Not triggered | This artifact is not accepting a failed validation as a measurement. The large candidate disagreements are the diagnostic result and preserve blockers (`HADRONIC_APPLICABILITY.md`:12-16, 84-100). |
| Any single systematic > 80% of total uncertainty | Not applicable | No active systematic model or total uncertainty is quoted. The artifact labels uncertainties as diagonal diagnostics only and states that no full covariance is available (`HADRONIC_APPLICABILITY.md`:35-43). |
| GoF toy distribution inconsistent with observed chi2 | Not applicable | No fit, GoF toy, or observed chi2 is quoted. The JSON reports `fit_quoted = false`. |
| Flat-prior gate excluding > 50% of bins | Not applicable | This diagnostic has no flat-prior gate or measurement-bin exclusion. It excludes ratio-only/indicative-luminosity rows from the independent absolute summary as an anti-tautology guard; structured output shows 50 independent row-candidate entries and 10 diagnostic-only row-candidate entries. |
| Tautological comparison presented as independent validation | Not observed | Table 21 is explicitly external-reference-only, not calibration (`HADRONIC_APPLICABILITY.md`:20-27). Rows with ratio-only or indicative luminosity are retained only as diagnostic rows and excluded from independent absolute compatibility (`HADRONIC_APPLICABILITY.md`:29-33). |
| Visually identical independent distributions | Not applicable | There is one diagnostic comparison figure, not multiple independent distributions expected to differ. Plot validation found no red flags or A/B issues. |
| Result with > 30% relative deviation from reference | Not triggered for an accepted result | Some candidate rows have large deviations from Table 21, but they are not accepted as physics results. They are used to block candidate activation; all candidate summaries remain `incompatible_or_requires_additional_acceptance_semantics`. |
| Binding commitment D1 fulfilled | Passed for this diagnostic | D1 forbids count-derived luminosity. The artifact uses published Table 4 luminosities and states no luminosity is derived from Table 21 (`HADRONIC_APPLICABILITY.md`:20-27). |
| Binding commitment D8 fulfilled | Passed for this diagnostic | D8 allows hadronic fitting only after luminosities/beam energies, backgrounds, efficiency/acceptance, and covariance are recovered and reviewed. The diagnostic quotes no fit and lists exact period mapping, background, efficiency/acceptance, covariance, and ISR-fit blockers (`HADRONIC_APPLICABILITY.md`:84-100). |
| Binding commitment D11 fulfilled | Passed for this diagnostic | The diagnostic uncertainty inputs are count statistics, serialized binomial efficiency uncertainty, published Table 4 luminosity statistical uncertainty, and published Table 21 statistical/experimental systematic terms (`HADRONIC_APPLICABILITY.md`:35-43). I found no arbitrary systematic inflation in this diagnostic. |
| Binding commitment D14 fulfilled | Passed for this diagnostic | D14 requires reviewed machine-readable luminosity/beam-energy/covariance before quoting absolute cross sections or lineshape parameters. No final cross sections or lineshape parameters are quoted, and active covariance remains a listed blocker (`HADRONIC_APPLICABILITY.md`:84-100). |
| Binding commitment D16 fulfilled | Passed for this diagnostic | Source validation confirmed the Table 4/Table 9/Table 21 source trail through the existing ALEPH transcription and bibliography metadata. The diagnostic also labels candidate provenance and local-use status in its tables and JSON. |
| Fit chi2 identically zero | Not applicable | No fit is run or quoted; `fit_quoted = false`, and `M_Z`, `Gamma_Z`, and `sigma0_had` are null in the JSON. |

## Motivated-Reasoning Check

The executor narrative is appropriately blocker-preserving. The closest
generated-before candidate is not promoted despite its mean ratio being closest
to unity; it remains incompatible with max diagonal pull 102.05. The artifact
does not use the large discrepancies to tune a calibration, does not quote
lineshape parameters, and does not revive blocked local lepton, `R_l`, `N_nu`,
alpha_s, Phase 4b/4c, or D19 thrust paths.

## Dismissals

No Category A or B reviewer finding is dismissed. The two original Category B
findings were valid, fixed, and re-reviewed. Category C suggestions are
non-blocking polish or next-handoff guidance; they do not affect the current
negative diagnostic conclusion.

## Final Verdict

**PASS for the targeted Phase 4a hadronic applicability diagnostic only.**

This confirms only that the diagnostic is properly guarded, non-final,
source-traced, and blocker-preserving after commit `ffdb45c`. It does not
authorize Phase 4b/4c, unblinding, final `M_Z`/`Gamma_Z`/`sigma0_had`, local
lepton-channel or local `R_l` results, local `N_nu`, local `R_l` alpha_s, or
D19 thrust continuation.
