# Phase 4a Critical Review

Reviewer: critical reviewer
Phase: 4a expected results
Date: 2026-05-22

## Verdict

ITERATE.

I found one Category A issue. The blocked-method conclusion is largely honest, and the artifacts correctly avoid fake local expected values, fake likelihoods, fake closure tests, and circular luminosity. However, one central blocker is not supported by the documented recovery evidence: the independent luminosity and beam-energy input is treated as missing even though the cited ALEPH final Zedometry paper contains published energy/luminosity tables and energy covariance material that were not transcribed or mapping-tested.

## Category A Findings

### A1. Published luminosity/beam-energy input was not attempted before downscoping

`INFERENCE_EXPECTED.md:51` marks "independent luminosity and beam-energy table with uncertainties/correlations" as missing because the Phase 3 public-source audit did not recover a machine-readable final ALEPH table. The AN repeats this as a hard blocker at `ANALYSIS_NOTE_4a_v1.md:46`, `:236`, `:535`, and `:547`. `COMMITMENTS.md:16` marks D8 blocked by absent independent luminosity/beam-energy inputs, and `COMMITMENTS.md:22` marks D14 enforced only by refusing to quote absolute results.

That is not enough for methodology/12 downscoping. The primary ALEPH source already cited by the strategy, `https://cds.cern.ch/record/396345/files/ep-99-104.pdf`, contains a published table of luminosity-weighted average center-of-mass energies and measured integrated luminosities for the relevant 1992-1995 periods (Table 4), an energy covariance table for scan points (Table 2), luminosity systematic/correlation tables (Tables 5-7), and measured cross-section tables (Table 21). For example, Table 4 lists 1993 scan points near 89.432, 91.187, and 93.015 GeV and 1995 scan points near 89.440, 91.282, and 92.968 GeV with integrated luminosities. These are not machine-readable, but they are published inputs that can be manually transcribed and then tested against the local `Energy` metadata.

The retrieval log does not document that attempt. `retrieval_log.md:37` says the audit checked HEPData, LEP EWWG records, and CERN CDS and did not recover a machine-readable final table matching the local files. It does not say the ALEPH paper tables were transcribed, that Ref. 41 from that paper was pursued for full correlations, or that a concrete mapping from Table 4 periods to the local files failed. Methodology/12 permits downscoping only after the stronger approach is attempted and fails, or is demonstrably infeasible. "Not machine-readable" is not a demonstration of infeasibility for a small published table.

Impact: this does not automatically make the full measurement viable, because lepton-channel inputs and off-peak detector modelling remain separate blockers. It does mean the blocker matrix and AN currently overstate the luminosity/beam-energy situation. The correct next iteration is to transcribe the relevant ALEPH luminosity/energy/correlation inputs into a machine-readable local artifact, attempt a documented mapping to the local data periods/energy metadata, and then update `blocker_matrix.json`, `commitment_status.json`, `COMMITMENTS.md`, `INFERENCE_EXPECTED.md`, and the AN. If the mapping fails, the artifacts must say exactly why and quantify the remaining impact.

This is Category A because Phase 4a explicitly reviews Phase 1 traceability and downscope evidence, and methodology/12 says downscoping without evidence of attempting the stronger available method is Category A.

## Verified Checks

- Required commands: `pixi run p4a-check` passed with "Phase 4a forbidden-result consistency check passed"; `pixi run lint-plots` passed with no plotting violations in 11 files; `git diff --check` exited 0.
- Forbidden local expected values: `expected_diagnostics.json.physics_results` has `Gamma_Z`, `M_Z`, `N_nu`, `R_l`, `alpha_s_M_Z`, and `sigma0_had` all set to null, and `can_quote` is false for both absolute lineshape and `R_l`/`N_nu`/`alpha_s`.
- Phase 1 decision traceability: the strategy contains D1-D15, and `commitment_status.json.strategy_decisions` contains exactly D1-D15. Each label also appears in `COMMITMENTS.md` and the AN limitation/traceability material.
- Systematic/convention coverage: `commitment_status.json` lists 22 extraction commitments and 9 reference-systematic rows. The AN reproduces the blocked status in the systematic subsections and the summary table, rather than assigning zero or arbitrary uncertainties.
- Figure references: the AN contains 20 figure references; all referenced PDFs and companion PNGs exist and the PNGs are readable. Caption check found zero captions under two sentences and no `[gev]` unit style.
- Figure physics check: the rendered PNGs show the expected large data/MC shape disagreements in several diagnostic plots, but the AN does not present them as validation passes. The text rejects poor variables as precision inputs in `ANALYSIS_NOTE_4a_v1.md:112-125`, and captions quote the high diagnostic chi2/ndf values.
- PDF/rendering: `ANALYSIS_NOTE_4a_v1.pdf` exists (559439 bytes). The TeX log reports 38 pages and no overfull hbox or undefined-reference warnings. Under 50 pages is acceptable for the current blocked artifact because the note is a feasibility/blocked-method AN, not a completed measurement note.
- Prior ALEPH/LEP values: the AN uses ALEPH/LEP/PDG sources as method and validation context only. I did not find local-result phrasing or local expected values for the requested outputs.

## Regression Checklist

- Validation test failures without 3 documented remediation attempts? No. No active extraction validation was run; `expected_diagnostics.json.closure_tests` is empty, and the AN states that closure/fit objects are blocked rather than failed.
- Any single systematic > 80% of total uncertainty? Not applicable. `expected_diagnostics.json.systematics_propagated` is empty and no total uncertainty exists.
- Any GoF toy distribution inconsistent with observed chi2? Not applicable. No GoF toys or observed chi2 exist.
- Any flat-prior gate excluding > 50% of bins? Not applicable. No flat-prior gate is used.
- Any tautological comparison presented as independent validation? No. The artifacts explicitly avoid circular luminosity and do not claim hadronic diagnostics as closure.
- Any visually identical distributions that should be independent? No. The inspected diagnostic figures show different data/MC shapes where expected; no duplicated independent distributions were apparent.
- Any result with > 30% relative deviation from a well-measured reference value? Not applicable. All requested physics results are null.
- All binding Phase 1 commitments fulfilled? No. D14/D8 are not properly fulfilled or downscoped because the cited ALEPH paper contains published luminosity/energy inputs that were not extracted or mapping-tested before declaring the input missing.
- Is the fit chi2 identically zero? Not applicable. No fit is performed.

## Competing-Group Check

A competing group would at minimum transcribe the published ALEPH energy/luminosity/correlation tables, try to map them to the local periods and energy metadata, and document whether that mapping supports any absolute-rate or lineshape cross-check. This analysis has not done that yet, so the current Phase 4a blocker record is incomplete.
