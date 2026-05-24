# Phase 4b v4 Constructive Review

Reviewer role: constructive reviewer  
Artifact scope: Phase 4b v4 status-only ALEPH hadronic-preparation package  
Date: 2026-05-24 UTC

## Verdict

**PASS for status-only communication.**

This is not a human-gate approval review. Within the requested scope, the package clearly communicates that Phase 4b v4 is blocked/status-only, that the 10 percent hadronic validation is mechanics-only, that no final hadronic lineshape or alpha-s result is quoted, that D19 thrust is legacy audit history only, and that Phase 4c remains unauthorized.

Category A findings: **0**  
Category B findings: **0**  
Category C suggestions: **2**

## Evidence Checked

| Check | Evidence | Assessment |
|---|---|---|
| Status-only framing | `ANALYSIS_NOTE_4b_v4.md:11-24` says the note is status-only, not a human-gate approval package, does not authorize Phase 4c, and quotes no final local `M_Z`, `Gamma_Z`, `sigma0_had`, lepton, `R_l`, `N_nu`, or alpha-s result. | PASS |
| Guard consistency | `hadronic_phase4b_scope_status.json.global_guards` has `human_gate_package_ready=false`, `phase4c_authorized=false`, `final_results_authorized=false`, `quotes_alpha_s=false`, and `quotes_final_mz_gamma_sigma0_had=false`. The same values appear in the note guard table. | PASS |
| 10 percent validation scope | `INFERENCE_PARTIAL.md` reports seed `2026052304`, fraction `0.1`, digest `835d24b1caca6aa95fc5ad0ad5caa19c`, 3,050,610 scanned entries, 305,413 partial entries, 289,131 selected events, and max split/yield pull 1.683. The note repeats these numbers and labels the check `split_and_selected_yield_mechanics_only`. | PASS |
| D19/thrust quarantine | `INFERENCE_PARTIAL.md:9` and `ANALYSIS_NOTE_4b_v4.md:224-246` keep D19 as `unsupported_downscope_required`, forbid Phase 4b gate/Phase 4c thrust use, and do not revive thrust alpha-s. | PASS |
| Remaining inputs | `ANALYSIS_NOTE_4b_v4.md` blocker table lists exact local period/luminosity denominator mapping, correction/background applicability, off-peak acceptance or detector MC, full fit covariance, and ISR-convoluted fit implementation as required before a human gate. This matches `hadronic_phase4b_scope_status.json.remaining_blockers`. | PASS |
| Extraction convention | `conventions/extraction.md` requires genuinely data/MC-sensitive 10 percent diagnostics for an extraction approval package. The v4 note explicitly does not claim to satisfy that future approval requirement; it presents only selected-yield mechanics and remains blocked. | PASS |
| PDF/render smoke | The PDF exists and is a PDF 1.5 file, 97K. The Tectonic log reports `Output written on ANALYSIS_NOTE_4b_v4.xdv (9 pages, 182968 bytes)`, includes both referenced figure PDFs, and grep found no undefined-reference/citation, overfull-box, or error diagnostics beyond package boilerplate. `pdfinfo` and `pdftotext` are not installed in this environment. | PASS with tooling limitation |
| Figures | The two referenced PNG companions were visually inspected. `partial_split_fraction_by_file` has legible labels, the ALEPH label is readable, and all points are compatible with the 10 percent target within the displayed binomial uncertainties. `partial_hadronic_yields_by_scan_group` is legible and shows the partial sample and Phase 3 scaled expectation overlapping in each scan group. | PASS |
| Automated checks | `pixi run p4b-check` passed. `git diff --check` passed. | PASS |

## Constructive Findings

### C1: Add acceptance criteria to the remaining-blockers table in the next status update

The blocker list is complete enough for this status-only package, but the next iteration would be easier to act on if each blocker had an explicit "accepted when" criterion. For example, the period-mapping blocker could say it is accepted when an official run/period/luminosity denominator source is cited and matched to the local archive rows; the off-peak blocker could say it is accepted when a schema-matched acceptance correction or reviewed replacement uncertainty is active.

This is Category C because `ANALYSIS_NOTE_4b_v4.md` already states that every blocker is required before a human-gate package and does not imply any blocker is resolved.

### C2: Put the blocked status in the PDF title string if another status-only PDF is produced

The abstract and body are unambiguous, but the PDF title is "ALEPH Z Lineshape Hadronic Preparation: Phase 4b Status." A future status-only PDF would be slightly safer if the visible title included "Blocked Status" or "Not Human-Gate Ready" so the boundary is clear before the reader reaches the abstract.

This is Category C because the first abstract paragraph already states the package is not a human-gate approval package and does not authorize Phase 4c.

## Constructive Assessment

The package does not claim resolving power for a physics measurement, and that is the correct framing: no local lineshape fit, final hadronic parameters, local lepton quantities, `R_l`, `N_nu`, or alpha-s result is authorized. The only positive validation claim is narrow and numerically supported: fixed-seed 10 percent split/yield mechanics with max pull 1.683.

The note is honest about the missing ingredients for a future measurement. It does not hide the fact that the extraction-convention Phase 4b diagnostics are not yet satisfied for an approval package. The remaining path to a human gate is clear at the level needed for a status artifact: non-circular period/luminosity mapping, correction/background applicability, off-peak acceptance or detector MC, active fit covariance, and ISR-convoluted fit implementation.

## Final Recommendation

**PASS** this Phase 4b v4 package as a status-only review artifact. Do not treat this PASS as human-gate approval, Phase 4c authorization, full unblinding authorization, or approval of any final physics result.
