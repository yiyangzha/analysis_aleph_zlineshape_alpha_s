# Phase 4a Critical Re-Review

Role: critical reviewer  
Target: Phase 4a expected-results re-review after fixes, HEAD `e756310274316ee84f47c3d53e2dd7af88aa276a`  
Recommendation: **PASS**

## Scope and Inputs Read

I read the critical reviewer definition, the Phase 4 instructions, review methodology, Phase 4a phase requirements, plotting requirements, AN requirements, extraction conventions, the prompt, Phase 1-3 artifacts, current Phase 4a artifacts, support JSON, the compiled PDF, bibliography, prior arbiter finding, experiment log, and retrieval log. This runtime has no separate Read tool, so I used complete-file shell reads/parsers and project pixi tools rather than chunked `head`/`tail` reads. RAG corpus tools were not available in this session; I used the on-disk retrieval artifacts and cited-source records already produced by the analysis.

The repository requires subagents to use model `opus`; this platform exposed only the available frontier model. I record that compatibility limitation in the session log.

## Prior A/B Finding Resolution

1. **ALEPH luminosity/beam-energy source recovery and downscope evidence: resolved.** The previous arbiter required transcription and mapping tests before carrying the luminosity/beam-energy blocker. The current `INFERENCE_EXPECTED.md` states that ALEPH CERN-EP-99-104 Table 2, Table 4, Tables 5-7, Table 21, and the Ref. 41 pointer were handled (`INFERENCE_EXPECTED.md:51-59`). The blocker row is no longer "missing"; it is `published_pdf_inputs_transcribed_mapping_partial` with exact remaining requirements (`INFERENCE_EXPECTED.md:80`). The mapping table assigns all local entries to same-year Table 4 rows: 551,474/551,474 for 1992, 538,601/538,601 for 1993, 433,947/433,947, 447,844/447,844, and 483,649/483,649 for 1994 P1-P3, and 595,095/595,095 for 1995 (`INFERENCE_EXPECTED.md:63-70`; AN `:70-79`). The JSON agrees: `expected_diagnostics.json` reports `assigned_entries = 3050610`, `assigned_fraction = 1.0`, and `max_residual_gev = 0.48999699999998825`. The residual limitation is explicitly preserved rather than hidden (`INFERENCE_EXPECTED.md:72`; AN `:577`).

2. **Sparse ratio readability and figure packaging: resolved for critical-review purposes.** `pixi run lint-plots` passed with "No plotting violations found in 12 file(s)." The Phase 2 figure metadata records display masking: for example `n_charged` displays 40 of 48 valid ratio bins, `n_particle` 54 of 63, `miss_p` 42 of 77, `miss_pt` 39 of 66, and `visible_p` 44 of 61. The AN captions now disclose the display-only sparse-bin mask and say omitted bins remain in quantitative diagnostics for the affected Phase 2 figures (e.g. AN `:113`, `:115`, `:636-646`). I visually inspected representative regenerated ratio plots; the previous extreme tail compression is gone. `particle_multiplicity` still has a high low-multiplicity ratio, but those bins are physically relevant to the lepton-recoverability diagnostic and the plot is explicitly labelled poor diagnostic modelling, not a precision control plot.

3. **Bibliography metadata: resolved.** `references.bib` now gives `ALEPHZedometry1999` title "Measurement of the Z Resonance Parameters at LEP", EPJ C 14, pages 1--50, DOI `10.1007/s100520000319` (`references.bib:1-8`). OPAL and L3 now include journal, volume, pages, and DOI metadata: OPAL EPJ C 19, 587--651, DOI `10.1007/s100520100627`; L3 EPJ C 16, 1--40, DOI `10.1007/s100520050001` (`references.bib:26-46`). I found no LaTeX math in BibTeX titles.

4. **Figure packaging/grouping: resolved.** The AN has 20 figure references, all output-local `figures/...` paths, no missing referenced figure files, 4 `COMPOSE:` annotations, and 4 `FLAGSHIP:` annotations. The relevant annotations appear before the Phase 2 variable survey (`ANALYSIS_NOTE_4a_v1.md:91-92`), Phase 3 N-1 group (`:144`), Phase 3 selected-variable diagnostics (`:421`), and appendix event-shape/momentum diagnostics (`:635`).

## Numerical Self-Consistency

No fabricated expected or observed physics values are present. `expected_diagnostics.json` has `can_quote.M_Z_Gamma_Z_sigma0_had = false`, `can_quote.R_l_N_nu_alpha_s = false`, and null values for `Gamma_Z`, `M_Z`, `N_nu`, `R_l`, `alpha_s_M_Z`, and `sigma0_had`. `INFERENCE_EXPECTED.md` repeats all six result fields as `null` (`INFERENCE_EXPECTED.md:153-160`), and the AN states that no local physics output exists and that pulls/comparisons would be misleading (`ANALYSIS_NOTE_4a_v1.md:555-559`, `:563-567`). `pixi run p4a-check` passed the forbidden-result consistency check.

The mapping numbers are internally consistent between JSON, `INFERENCE_EXPECTED.md`, and the AN. For example, the 1995 file has 595,095 assigned entries, p95 residual 0.016998 GeV, and max residual 0.489997 GeV in both `INFERENCE_EXPECTED.md:70` and `ANALYSIS_NOTE_4a_v1.md:77`, matching `aleph_ep_99_104_mapping.json`. The Phase 4a note and inference artifact both state that Table 21 is transcribed for source context only and not used in a fit (`INFERENCE_EXPECTED.md:58`, `ANALYSIS_NOTE_4a_v1.md:56-68`).

The compiled PDF exists and is current enough for review: pixi/poppler `pdfinfo` reports 39 pages and file size 562,595 bytes. PDF text includes the fixer-update statements for Tables 2, 4, 5-7, and 21, the `can_quote` false flags, and the Phase 2 sparse-bin display-mask captions.

## Commitment Traceability

I re-read the strategy labels. The binding decisions D1-D15 are either implemented or formally blocked/downscoped in `COMMITMENTS.md` and `INFERENCE_EXPECTED.md`. Key checks:

- D1 is enforced: no luminosity is derived from event counts (`COMMITMENTS.md:9`; `INFERENCE_EXPECTED.md:61`).
- D2, D3, D7, D8, D12-D14 are formally blocked with evidence, not silently replaced (`COMMITMENTS.md:10-22`; `INFERENCE_EXPECTED.md:88-102`).
- D9 and D10 are enforced: no direct missing-energy `N_nu` and no event-shape `alpha_s` substitute (`COMMITMENTS.md:17-18`; AN `:563-565`).
- D15 is enforced: the analysis preserves the original goal and states Phase 4b should not proceed as 10% validation without a frozen model (`COMMITMENTS.md:23`; AN `:567`).

The extraction convention items that Phase 1 marked "Will implement" are not omitted. They are listed row-by-row with `blocked`, `not_applicable`, or `implemented` dispositions (`INFERENCE_EXPECTED.md:104-131`; AN `:525-549`; `COMMITMENTS.md:27-48`). Given the current blocked-method state, I do not classify absent closure tests, covariance matrices, systematic-impact figures, or GoF toys as Category A; the artifact explicitly states that producing them would require an active measurement model and would be misleading (`INFERENCE_EXPECTED.md:162`).

## Regression Checklist

- Validation test failures without 3 documented remediation attempts: **No.** No active validation test is run or failed; closure is blocked because the model is not constructible (`INFERENCE_EXPECTED.md:127`, `:162`).
- Any single systematic >80% of total uncertainty: **No.** No systematic budget exists.
- GoF toy distribution inconsistent with observed chi2: **No.** No GoF or observed chi2 exists.
- Flat-prior gate excluding >50% of bins: **No.** No flat-prior gate exists.
- Tautological comparison presented as independent validation: **No.** The artifact avoids using Table 21 or local event counts to fit/derive luminosity (`INFERENCE_EXPECTED.md:61`; AN `:68`).
- Visually identical distributions that should be independent: **No evidence.** The regenerated referenced figures are distinct diagnostic plots.
- Result with >30% relative deviation from a well-measured reference: **Not applicable.** All requested result fields are null.
- All binding commitments fulfilled or formally revised: **Yes.** See commitment traceability above.
- Fit chi2 identically zero: **Not applicable.** No fit is performed.

## Findings

No Category A findings.

No Category B findings.

Category C suggestion: the `all` pixi task regenerates Phase 4a support artifacts but not the AN/PDF build (`pixi.toml:75`). This does not block Phase 4a PASS because the compiled PDF exists and was reviewed, but Phase 5 reproducibility would benefit from wiring the document build once the note-rendering path is scriptable.

## Recommendation

**PASS.** The prior A/B findings were resolved, the current artifacts are numerically self-consistent, the strategy commitments are traceable, no fabricated expected/observed physics values are present, and I find no regression trigger. Phase 4b should still not proceed as a 10% validation of the original measurement unless the orchestrator accepts the formal blocked Phase 4a outcome and handles the human/process implications of having no frozen expected model.
