# Phase 4b Arbiter Review

Role: arbiter  
Session: `phase4b_arbiter_20260523T`  
Date: 2026-05-23  
Phase: 4b fixed-seed 10% partial-unblinding validation

## Compatibility Limitation

The analysis instructions require review subagents to use `model: "opus"`, but this execution environment exposes no `opus` model option. I proceeded with the available inherited model as explicitly authorized, and I recorded this limitation in `phase4_inference/logs/arbiter_phase4b_20260523T.md`.

## Inputs Read

- Arbiter role definition: `/sandbox/work/jfc/src/agents/arbiter.md`
- Review methodology: `/sandbox/work/jfc/src/methodology/06-review.md`
- Applicable convention for the active thrust correction branch: `/sandbox/work/jfc/src/conventions/unfolding.md`
- Extraction convention scope check: `/sandbox/work/jfc/src/conventions/extraction.md`
- Phase 1 strategy: `phase1_strategy/outputs/STRATEGY.md`
- Phase 4b artifacts: `phase4_inference/4b_partial/outputs/INFERENCE_PARTIAL.md`, `ANALYSIS_NOTE_4b_v1.md`, `ANALYSIS_NOTE_4b_v1.pdf`
- Phase 4b result JSONs, especially `partial_validation_comparisons.json`, `partial_commitment_status.json`, `partial_covariance_diagnostics.json`, and `blinding_guard.json`
- Phase 4b physics, critical, constructive, plot validation, and BibTeX validation reviews

## Final Verdict

**REGRESS, equivalently ITERATE with regression investigation.**

Phase 4b does not pass. Do not present this PDF for human-gate approval as a clean validation, and do not proceed to Phase 4c/full-data unblinding. The 10% corrected-thrust validation has full-covariance chi2 = 34.800622 for 9 dof, chi2/ndf = 3.866736, p = 6.460568e-05, max pull = 2.959619, and status `review_required_chi2_alarm`. This is a validation failure with p < 0.05 and no documented remediation trail; under methodology section 6.7 it requires a regression investigation.

The corrected scope reminder is accepted. This arbiter does not require fabricated local lepton channels, local `R_l`, local `N_nu`, local `R_l` alpha_s, count-derived luminosity, or Phase 4c full-data results. The active blocker is the 10% hadronic/thrust data-readiness validation.

## Structured Adjudication Table

| # | Finding | Source | Their Cat | Final Cat | Rationale |
|---|---|---|---|---|---|
| 1 | Primary 10% corrected-thrust validation fails. | Physics A1; Critical A1; Constructive A1 | A, A, A | A | Reviewers agree that the primary comparison is not passed. `partial_validation_comparisons.json` records chi2/ndf = 34.800622/9 = 3.866736, p = 6.460568e-05, max pull = 2.959619, and status `review_required_chi2_alarm`; the artifact reports the same at `INFERENCE_PARTIAL.md:9` and the AN at `ANALYSIS_NOTE_4b_v1.md:452-459`. Methodology section 6.7 makes p < 0.05 validation failures regression triggers. |
| 2 | Scan-inclusive 10% thrust validation is not aligned with the peak-response commitment without partition diagnostics. | Physics A2; Constructive C2; Critical A1 diagnostic requirements | A, C, A-context | A | Phase 1 D19 says nominal thrust alpha_s uses peak data only with the local 1994/near-peak detector response unless a validated scan-dependent response is recovered, and scan-inclusive thrust may be only a separately labelled cross-check after energy-dependent response closure passes. The Phase 4b artifact applies the frozen near-peak Phase 4a correction to all fixed-seed selected data spanning the scan groups. This is a binding-commitment and origin-diagnosis issue, not a request for forbidden lepton channels or full data. It must be included in the regression ticket. |
| 3 | `partial_corrected_thrust_pulls.png` legend overlaps the +3 threshold line. | Critical A2; Plot validation A; Constructive B2 | A, A, B | A | The plot validator marks this as Category A, and arbiter instructions prohibit downgrading plot-validator red flags. Direct image inspection confirms the legend text overlaps the red +3 diagnostic threshold line. The figure is central to the validation alarm and must be regenerated before any re-review PASS. |
| 4 | Pull RMS and 2-sigma/3-sigma exceedance counts are omitted from the AN. | Constructive B1 | B | B | The omission does not create the regression trigger, but it weakens the human-gate diagnostic context. The reviewer computed pull RMS = 1.574, 2 of 10 bins with abs(pull) > 2, and 0 of 10 bins with abs(pull) > 3 from the JSON pulls. Add these values and expected exceedance context before PASS. |
| 5 | High-chi2 diagnosis needs mode/bin and covariance-component decomposition. | Constructive C1, C3; Physics A1/A2 required resolution; Critical A1 required action | C, C, A-context | B | As presentation-only suggestions these would be C, but the current p-value failure cannot be interpreted without decomposing whether the alarm is driven by coherent modes, scan composition, detector-level shape, correction method, or covariance undercoverage. This is required for a credible regression ticket and subsequent 4b re-review, but it is subsumed by the Category A validation failure rather than a separate regression trigger. |
| 6 | The non-tuning rule should be made operational in the human-gate checklist. | Constructive C4 | C | C | The AN already states that corrections and systematic covariances must not be tuned after seeing 10% data. Making the allowed/forbidden next actions explicit is useful but not independently blocking once regression is already required. |
| 7 | BibTeX orphaned entries remain in `references.bib`. | BibTeX validation C | C | C | Five orphaned entries are validated real references and warning-only under the role definition. They do not affect the Phase 4b physics verdict. Remove or cite them in a later note cleanup if they remain unused. |
| 8 | `RivetMCLeadJetUEInfo` is branch-pinned rather than commit-pinned. | BibTeX validation C | C | C | The source resolves and supports the cited threshold statement, so this is not blocking. Commit-pinning would improve reproducibility before final documentation. |
| 9 | Plain-text math substitutions in BibTeX titles. | BibTeX validation C/warning | C | No issue | The analysis-note rules require BibTeX titles to avoid LaTeX math commands. This is an acceptable implementation detail, not an action item. It is not included in the final counts. |

Final consolidated counts:

| Category | Count |
|---|---:|
| A | 3 |
| B | 2 |
| C | 3 |

## Regression Requirement

An Investigator must produce `REGRESSION_TICKET.md` before fixes. Recommended path: `phase4_inference/4b_partial/review/regression/REGRESSION_TICKET.md`.

The ticket must identify the origin phase or phases, determine which downstream artifacts are invalidated, and specify a non-destructive re-run plan. Minimum origin candidates and checks:

1. **Phase 4b sample definition/application.** Verify whether the primary validation incorrectly mixes scan-inclusive partial data with a near-peak response. Produce fixed-seed diagnostics for at least: peak-only, 1994/near-peak-only if distinct from the peak group, near-peak-side, and off-peak/sideband scan groups. Check detector-level thrust data/MC ratios and corrected residuals in each partition using only already-unblinded 10% data.
2. **Phase 4a thrust response/covariance model.** Check whether the frozen near-peak correction factors, response semantics, normalization constraint handling, model covariance, and systematic components under-cover the 10% residuals. Do not retune correction factors or inflate systematics from the 10% data; use the 10% data only to diagnose the failure.
3. **Phase 3 selection/input modelling.** If the detector-level discrepancy appears before correction or is concentrated in selection-sensitive regions, trace the issue back to hadronic selection, energy dependence, and previously known data/MC modelling warnings.
4. **Phase 1 strategy commitment scope.** If the intended primary 4b thrust validation is scan-inclusive despite D19, record the needed formal strategy revision. If the intended primary result is peak-only, the scan-inclusive comparison must be demoted to a labelled cross-check until energy-dependent response closure exists.

The investigator should also require a regenerated pull plot with the legend moved away from the +3 threshold, and an updated AN section that reports pull RMS, threshold exceedance counts, partition diagnostics, and the decision rule for clear/iterate/regress.

## Independent Regression Checklist

| Check | Arbiter status |
|---|---|
| Any validation test failures without 3 documented remediation attempts? | **Yes.** The primary Phase 4b corrected-thrust validation has p = 6.460568e-05 and status `review_required_chi2_alarm`. No three-attempt remediation trail exists. This alone triggers regression investigation. |
| Any single systematic >80% total uncertainty? | No new Phase 4b systematic is introduced. The Phase 4a covariance is carried forward; no new evidence here shows a single Phase 4b systematic exceeding 80% of the total. |
| Any GoF toy distribution inconsistent with observed chi2? | Not applicable in this 4b artifact; no GoF toy distribution is presented for this validation. |
| Any flat-prior gate excluding >50% bins? | No flat-prior or bin-exclusion gate is used. |
| Any tautological comparison presented as validation? | No final physics result is validated tautologically. The 10% comparison is a data-readiness validation against frozen Phase 4a references. Published-input `R_l`/`N_nu` rows remain external context only. |
| Any visually identical distributions that should be independent? | No such issue found in the reviewed Phase 4b records or inspected key figure. |
| Any result with >30% relative deviation from a well-measured reference? | Not applicable because Phase 4b quotes no final physics parameter. The blocker is a validation failure, not a reported parameter deviation. |
| All D1-DN strategy commitments fulfilled or formally revised? | **Not cleared.** The artifact carries many commitments correctly, but D19 requires peak-only nominal thrust use unless scan-dependent response closure exists. The all-scan 10% validation with near-peak response needs partition diagnostics or formal scope revision before this box can be considered fulfilled. |
| Is the fit chi2 identically zero/algebraically circular? | No. No fit result is quoted; the relevant chi2 is high, not zero. |

Because at least one checklist item is checked, Phase 4b cannot PASS.

## Human Gate And Unblinding Status

Human gate may not proceed as an approval gate for Phase 4c. Full-data Phase 4c unblinding may not proceed. The next permitted action is regression investigation, followed by non-destructive fixes to the origin phase(s), regenerated Phase 4b artifacts, and fresh re-review.
