# Phase 4a v5 Constructive Review

Date: 2026-05-24 UTC  
Role: constructive reviewer  
Review target: `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v5.{md,pdf}`  
Primary artifact: `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED_SCOPE_REOPEN_20260524T.md`  
Machine JSON: `phase4_inference/4a_expected/outputs/results/phase4a_scope_reopen_status_20260524T.json`  
Verdict: **PASS**

This PASS is only for the Phase 4a v5 status/readiness package. It does not
authorize a Phase 4b human gate, Phase 4c, full unblinding, final hadronic
lineshape parameters, local leptonic results, local `R_l`, local `Gamma_l`,
local `N_nu`, alpha-s, D19 revival, or any replacement event-shape
measurement.

## Process Limitations

The orchestration spec requires subagents to be spawned with `model: "opus"`,
but this review interface exposes no opus/model override. I proceeded with the
available inherited model and record that limitation here and in the session
log.

The user requested a dedicated Read tool for full-file reads, but no such tool
is exposed in this interface. I used Pixi-managed Python full-file reads as the
safe fallback and did not modify executor artifacts or code.

The compiled PDF exists and the TeX log is clean, but this environment does not
provide `pdftotext`, `mutool`, `qpdf`, `gs`, or a Python PDF text extraction
package inside the Pixi environment. I therefore reviewed the rendered package
by checking the PDF artifact/header/TeX build log and reviewed content against
the markdown source and generated TeX/source artifacts.

## Scope And Honesty Checks

The v5 note is appropriately status-only. The abstract states that no
observed-data result, final Z-lineshape parameter, local `R_l`, local
`Gamma_l`, local `N_nu`, local `R_l` alpha-s, count-derived luminosity, human
gate, Phase 4c authorization, full unblinding, D19 revival, or replacement
event-shape measurement is presented
(`ANALYSIS_NOTE_4a_v5.md:11`). The change log repeats the same boundary and
says v5 preserves v4 physics content while adding only a blocker/readiness
update (`ANALYSIS_NOTE_4a_v5.md:15-18`).

The controlling status package is consistent with that framing. The primary
artifact says the extension is not a Phase 4b human-gate package and does not
authorize Phase 4c, full unblinding, or final physics results. The JSON
authorization fields are all false:
`human_gate_package_ready=false`, `phase4b_human_gate_authorized=false`,
`phase4c_authorized=false`, `final_results_authorized=false`, and
`full_unblinding_performed=false`.

The hadronic lineshape branch is not abandoned, but it is not fit-ready. The
note lists the six scope-reopen blockers and keeps every v5 status as
`blocked`: exact period/luminosity-denominator mapping,
correction/background applicability, full generated-to-selected efficiency,
off-peak acceptance or detector MC, full fit covariance, and an ISR-convoluted
fit implementation (`ANALYSIS_NOTE_4a_v5.md:453-464`). This gives reviewers
and humans enough information to understand why human gate and final results
remain blocked.

The note does not revive unauthorized event-shape, leptonic, `R_l`, `N_nu`, or
alpha-s content. D19 is explicitly `unsupported_downscope_required`, D22 has
`approved_for_phase4a=false`, `event_shape_measurement_approved=false`, and
`alpha_s_authorized=false`, and replacement event-shape work is deferred to a
future fully specified Phase 1 addendum and review
(`ANALYSIS_NOTE_4a_v5.md:466-468`). Local lepton branches and local
`R_l`/`Gamma_l`/`N_nu`/`R_l` alpha-s remain blocked.

The tautology guard is also clear. The note states that Table 21 remains
validation-only, luminosity is not derived from counts, and no published final
cross-section agreement is used as calibration
(`ANALYSIS_NOTE_4a_v5.md:468`). The two diagnostic hadronic figures are
captioned as diagnostics only, not calibration or fit inputs
(`ANALYSIS_NOTE_4a_v5.md:497-500`). The published-input `R_l` table is
labelled external reference context and not a local measurement
(`ANALYSIS_NOTE_4a_v5.md:517-536`).

## Constructive Assessment

The package tells the truth about what was measured and what was not. The
strongest feature is that it separates preparation artifacts from approvals:
MC-only thrust closure is retained as audit history, selected hadronic yields
are preparation inputs, and published-input ratios are reference context. This
prevents the common failure mode of turning a blocked analysis into a
plausible-looking result.

The note also gives a usable handoff. The external-source request table and
open issue registry identify the missing ingredients needed before a
non-circular hadronic cross-section package or final ISR-convoluted fit can be
quoted (`ANALYSIS_NOTE_4a_v5.md:597-610`, `:723-735`). That is enough for a
future executor to know what must be recovered, and enough for reviewers to
see why the current status cannot proceed to human gate.

No deeper investigation subagent was needed. The possible failure modes for
this review are scope/framing failures rather than hidden code-path questions,
and the markdown, primary artifact, machine JSON, upstream reviews, and Pixi
checks were sufficient to evaluate them.

## Checks Run

| Check | Result |
|---|---|
| `pixi run p4a-scope-reopen-check` | PASS: Phase 4a scope-reopen status checks passed |
| `pixi run p4a-check` | PASS: forbidden-result consistency check passed |
| PDF smoke check | PASS: `ANALYSIS_NOTE_4a_v5.pdf` exists, size 723754 bytes, header `%PDF-1.5` |
| TeX log smoke check | PASS: 42 pages, no fatal errors, undefined references, citation warnings, overfull/underfull boxes, or actionable rerun warnings found |
| Guard scan | PASS: no final `M_Z =`, `Gamma_Z =`, alpha-s equality quote, or `human_gate_package_ready=true`/`phase4c_authorized=true`/`final_results_authorized=true` table entry found |

## Findings

Category A findings: **none**.

Category B findings: **none**.

Category C suggestions:

1. In a future cleanup, replace stale wording that says "This v4 note does not
   revive D19" with "This v5 note..." at `ANALYSIS_NOTE_4a_v5.md:591`. The
   surrounding text is clear, so this is not blocking.

2. Add an explicit acceptance-criteria crosswalk for the six hadronic blockers:
   current status, required passing status name, required source/artifact, and
   minimum quantitative check. The note already lists blockers and external
   requests, but a one-table crosswalk would make the next executor handoff
   harder to misread.

3. Include `pixi run p4a-scope-reopen-status`,
   `pixi run p4a-scope-reopen-check`, and `pixi run p4a-scope-reopen` in the
   reproduction table. The primary artifact already gives the first two
   commands, so this is handoff polish rather than a blocker.

4. If another v5/v6 status note is prepared, consider moving more D19
   correction-detail material to an appendix or marking the section heading as
   audit history. The current text repeatedly says D19 is unauthorized, so this
   is a readability suggestion only.

## Regression Checklist

| Required check | Assessment |
|---|---|
| Any validation test failures without 3 documented remediation attempts? | No approval-path validation failure is accepted. D19 and hadronic failures are blockers/status evidence only. |
| Any single systematic greater than 80 percent of total uncertainty? | Not applicable to a final result; no final systematic budget is quoted. The MC-only D19 audit identifies method dependence but does not promote it to alpha-s. |
| Any GoF toy distribution inconsistent with observed chi2? | No toy GoF distribution is claimed for an approved result. Poor or incomplete fit status remains a blocker. |
| Any flat-prior gate excluding more than 50 percent of bins? | Not applicable. |
| Any tautological comparison presented as independent validation? | No. Table 21 and published-input `R_l` rows are labelled reference/validation context only; luminosity is not derived from counts. |
| Any visually identical distributions that should be independent? | No evidence in this review scope. |
| Any result with greater than 30 percent relative deviation from a well-measured reference? | No final physics result is quoted. Diagnostic deviations remain blocker evidence. |
| All binding commitments D1-D22 fulfilled or explicitly blocked? | Yes for this status-only package. The commitment table keeps blocked/downscoped branches visible rather than silently replacing them. |
| Is the fit chi2 identically zero or algebraically trivial? | No final fit is quoted. The status package blocks fit use until non-circular inputs, covariance, and ISR implementation are reviewed. |

No regression ticket is required from this constructive review.

## Final Verdict

**PASS** for the Phase 4a v5 status/readiness package only, with no Category A
or Category B findings.

