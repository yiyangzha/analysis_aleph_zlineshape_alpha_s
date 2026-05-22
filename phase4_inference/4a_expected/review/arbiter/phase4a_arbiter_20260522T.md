# Phase 4a Arbiter Adjudication

Role: Phase 4a arbiter  
Artifact set: `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v1.{md,tex,pdf}`, `INFERENCE_EXPECTED.md`, support JSON, and all Phase 4a reviews  
Verdict: **ITERATE**

## Evidence Base

- The compiled PDF exists and `pixi exec --spec poppler pdfinfo phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v1.pdf` reports 38 pages and 559439 bytes.
- `pixi run p4a-check` passed: the forbidden-result consistency check passed.
- `pixi run lint-plots` passed: no mechanical plotting violations in 11 files.
- `expected_diagnostics.json` has `can_quote.M_Z_Gamma_Z_sigma0_had = false`, `can_quote.R_l_N_nu_alpha_s = false`, empty `closure_tests`, empty `systematics_propagated`, and null values for `M_Z`, `Gamma_Z`, `sigma0_had`, `R_l`, `N_nu`, and `alpha_s_M_Z`.
- The AN states the luminosity/beam-energy table was not recovered at `ANALYSIS_NOTE_4a_v1.md:46`, `:236`, `:246`, `:535`, and `:547`; `INFERENCE_EXPECTED.md:51` marks the input as `missing`; `COMMITMENTS.md:16` and `:22` carry D8 and D14 through the same blocked/missing framing.
- The AN contains 20 figure references, 0 `COMPOSE:` comments, 0 `FLAGSHIP` comments, 0 output-local `figures/...` references, 9 Phase 2 figure references, and 11 Phase 3 figure references.
- `references.bib` currently gives `ALEPHZedometry1999` the title `Precise determination of the Z resonance parameters at LEP: Zedometry`, has no ALEPH DOI, and omits DOI/journal/volume/pages metadata for OPAL and L3.

## Structured Adjudication Table

| # | Finding | Source | Their Cat | Final Cat | Rationale |
|---|---------|--------|-----------|-----------|-----------|
| 1 | Published ALEPH luminosity/beam-energy inputs were not transcribed or mapping-tested before the Phase 4a blocker was treated as unrecovered. | Critical, Constructive | A, B | A | The reviews disagree on severity, but the critical Category A is correct. The artifacts repeatedly state that the table was not recovered because no machine-readable final table was found (`INFERENCE_EXPECTED.md:51`; AN `:236`, `:246`, `:535`, `:547`; `retrieval_log.md:39`, `:44`). The critical review cites the already-used ALEPH paper as containing Table 4 luminosity-weighted energies/luminosities, Table 2 energy covariance, Tables 5-7 luminosity systematics/correlations, and Table 21 cross sections; the constructive review agrees that Table 4 is extractable and estimates the recovery task as under about 2 hours. Under `methodology/12-downscoping.md`, downscoping without attempting a feasible stronger method is Category A, and under `methodology/06-review.md` section 6.5.1 this cannot be dismissed as future/out-of-scope work. |
| 2 | Phase 2 ratio-panel figures referenced in the Phase 4a AN still include sparse-bin ratio tails that compress the readable data/MC comparison. | Plot validation | A | A | The plot validator classified this as a VIOLATION, Category A. Plot-validator Category A visual violations are not downgraded. Evidence includes `charged_multiplicity.png` ratio range -0.740 to 12.8, `particle_multiplicity.png` -4.23 to 86.2, `visible_momentum.png` -0.790 to 13.9, and `missing_momentum.png` with 35 sparse valid bins and 13 bins above 100% relative uncertainty (`phase4a_plot_validation_20260522T.md:100-138`). These figures are included in the AN at lines 75, 77, and 591-601. |
| 3 | `ALEPHZedometry1999` BibTeX title does not match the official record. | BibTeX validation | A | A | The validator reports that the BibTeX key/URL identify CERN-EP-99-104 but the official CDS/DOI title is `Measurement of the Z Resonance Parameters at LEP`; the current title duplicates the OPAL Zedometry title (`phase4a_bibtex_validation_20260522T.md:51`, `:66-72`; `references.bib:1-8`). This is an automatic metadata mismatch Category A under the BibTeX validator rules. |
| 4 | `OPALZedometry2000` omits published DOI and journal metadata. | BibTeX validation | B | B | The arXiv record is valid, but the validator found DOI `10.1007/s100520100627`, EPJ C 19, pages 587-651, issued 2001, while `references.bib` has no DOI, journal, volume, or pages for this entry (`phase4a_bibtex_validation_20260522T.md:53`, `:74-80`; `references.bib:23-30`). Must fix before PASS. |
| 5 | `L3ZPole2000` omits published DOI and journal metadata. | BibTeX validation | B | B | The arXiv record is valid, but the validator found DOI `10.1007/s100520050001`, EPJ C 16, pages 1-40, issued 2000, while `references.bib` has no DOI, journal, volume, or pages for this entry (`phase4a_bibtex_validation_20260522T.md:54`, `:82-88`; `references.bib:32-39`). Must fix before PASS. |
| 6 | AN figure grouping and output-local figure packaging are not ready for carry-forward. | Constructive | B | B | The constructive review found all 20 figure paths resolve, but no `COMPOSE:`/`FLAGSHIP` comments and no output-local figure directory references (`phase4a_constructive_review_20260522T.md:38-44`). My independent check confirms 20 figure refs, 0 `COMPOSE:`, 0 `FLAGSHIP`, 0 output-local refs, 9 Phase 2 refs, and 11 Phase 3 refs. This is not a rendering failure, but it is a fix-before-PASS documentation/process issue for an AN that will carry into 4b/4c/5. |
| 7 | Add a feasibility-flow diagram. | Constructive | C | C | This would improve the blocked-method narrative (`phase4a_constructive_review_20260522T.md:59`), but it is not required for Phase 4a PASS once A/B items are resolved. |

No reviewer finding is dismissed. The physics review PASS is accepted only as evidence that the blocked-method framing does not fabricate a result; it does not override the A/B findings from the other reviewers.

## Regression and Checklist Review

- Validation test failures without 3 documented remediation attempts: **No**. No active extraction validation exists; `expected_diagnostics.json.closure_tests` is empty and the AN labels closure tests blocked.
- Single systematic above 80% of total uncertainty: **No**. No propagated systematics or total uncertainty exist.
- GoF toy distribution inconsistent with observed chi2: **No**. No toys or observed result-level chi2 exist.
- Flat-prior or similar gate excluding more than 50% of bins: **No**. No such gate is used.
- Tautological comparison presented as independent validation: **No**. The artifacts avoid circular luminosity and `pixi run p4a-check` passes.
- Visually identical distributions that should be independent: **No evidence**. The plot validator found no duplicate referenced PNG groups.
- Result with more than 30% relative deviation from a well-measured reference: **Not applicable**. All requested physics outputs are null.
- All binding commitments fulfilled or formally revised: **No**. D8/D14 are not adequately fulfilled or downscoped until the already-cited ALEPH luminosity/energy tables are transcribed or a documented mapping/correlation recovery attempt fails. This triggers iteration under the AGENTS.md checklist even though no numerical result exists.
- Fit chi2 identically zero: **Not applicable**. No fit is performed.

I do not classify the current panel findings as a full `methodology/06-review.md` section 6.7 physics regression trigger: there is no active physics result, no closure failure, no GoF toy inconsistency, no dominant systematic, and no quoted deviant reference comparison. However, the luminosity/beam-energy finding traces to the Phase 3 recovery audit and Phase 4a downscope record. The fixer must update every downstream consumer of that recovery status, and the orchestrator should route this as Phase 3/4a regression if the transcribed table or mapping test materially changes Phase 3 recovery outputs.

## Motivated-Reasoning Check

The blocked-method narrative is scientifically honest in broad outline: the artifacts do not derive luminosity from event counts, do not rebrand hadronic diagnostics as a four-channel measurement, and do not quote fake expected values. The weak point is narrower but blocking: the narrative treats "not machine-readable" as "unrecovered" for an already-cited ALEPH paper table. That is self-serving because it preserves the blocker without attempting a feasible source-recovery step. Under the dismissal and downscoping rules, that step must be done now, not deferred to Future Directions.

## Required Fixer Tasks

1. **Recover and test ALEPH luminosity/beam-energy inputs before repeating the blocked claim.** Transcribe or otherwise digitize the relevant ALEPH CERN-EP-99-104 luminosity/energy material into a machine-readable Phase 4a artifact: at minimum Table 4 period/scan-point energies and integrated luminosities, Table 2 energy covariance content relevant to the scan points, Tables 5-7 luminosity systematic/correlation information, and Table 21 cross-section material if it is used for consistency checks. Pursue the paper's complementary covariance pointer if reachable. Then run a documented mapping test against the local files and `Energy` metadata by year/period/energy range. Do not fit a lineshape or derive luminosity from local event counts. Update `blocker_matrix.json`, `commitment_status.json`, `expected_diagnostics.json`, `COMMITMENTS.md`, `INFERENCE_EXPECTED.md`, the AN, `experiment_log.md`, and `retrieval_log.md` to say exactly what was recovered, what maps, what does not map, and what blockers remain.
2. **Fix or remove the unreadable Phase 2 ratio panels in the AN.** Apply the Phase 3 display-only sparse-bin policy to Phase 2 ratio panels, or remove Phase 2 ratio-panel figures from the AN figure set. Regenerate the affected Phase 2 figures and the Phase 4a AN/PDF. The captions or metadata must state any display mask policy and confirm omitted bins remain included in quantitative diagnostics if that is true.
3. **Repair bibliography metadata.** Correct `ALEPHZedometry1999` to the official title `Measurement of the Z Resonance Parameters at LEP` and add the verified published DOI/metadata. Add OPAL DOI `10.1007/s100520100627`, EPJ C 19, pages 587-651, issued 2001, and L3 DOI `10.1007/s100520050001`, EPJ C 16, pages 1-40, issued 2000.
4. **Make figure packaging carry-forward ready.** Put the used figure PDFs/PNGs under `phase4_inference/4a_expected/outputs/figures/` or another output-local figure path, update markdown references to `figures/...pdf`, and add `COMPOSE:` annotations for the Phase 2 variable survey, Phase 3 N-1 group, selected-variable diagnostics, and appendix event-shape/momentum diagnostics. Add `FLAGSHIP` comments for the core figures if the local methodology requires them.
5. **Rebuild and re-review.** Re-run the relevant pixi chain, at minimum `pixi run p4a-check`, `pixi run lint-plots`, and the PDF build. Re-review the revised artifact with the affected roles and a fresh reviewer as required for A/B iteration. Do not proceed to Phase 4b until the revised Phase 4a review PASSes.

## Final Verdict

**ITERATE.** Blocking Category A items: luminosity/beam-energy source recovery/downscope evidence, Phase 2 sparse-ratio AN figures, and ALEPH BibTeX title mismatch. Category B items also require repair before PASS: OPAL/L3 published metadata and AN figure grouping/output-local packaging.
