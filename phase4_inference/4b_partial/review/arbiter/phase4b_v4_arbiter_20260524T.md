# Phase 4b v4 Arbiter Adjudication

Artifact set:
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v4.pdf`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v4.md`
- `phase4_inference/4b_partial/outputs/INFERENCE_PARTIAL.md`
- `phase4_inference/4b_partial/outputs/results/hadronic_phase4b_scope_status.json`

Date: 2026-05-24 UTC

## Verdict

**PASS for Phase 4b v4 status-only documentation.**

No Category A or Category B findings remain unresolved. This PASS is narrowly scoped to the blocked/status-only Phase 4b v4 package. It does **not** authorize the Phase 4b human gate, Phase 4c, full unblinding, final hadronic lineshape parameters, D19 thrust continuation, local lepton channels, local `R_l`, local `N_nu`, local `R_l` alpha-s, thrust alpha-s, or any final alpha-s result.

The package is not laundering a failed approval package. The note, executor artifact, and guard JSON all state that `human_gate_package_ready = false`, `phase4c_authorized = false`, `final_results_authorized = false`, and `full_unblinding_performed = false`. The two positive 10 percent checks are explicitly limited to deterministic split/yield mechanics, not cross sections or a lineshape fit.

## Structured Adjudication Table

| # | Finding | Source | Their Cat | Final Cat | Rationale |
|---|---|---|---|---|---|
| 1 | Phase 4b v4 is status-only, not human-gate approval or Phase 4c authorization | Physics, Critical, Constructive, Plot validation | PASS | PASS | Accepted. `ANALYSIS_NOTE_4b_v4.md` states the package is status-only and not human-gate ready; the guard JSON sets `human_gate_package_ready=false`, `phase4c_authorized=false`, `final_results_authorized=false`, and `full_unblinding_performed=false`. |
| 2 | No forbidden final results are quoted: final local `M_Z`, `Gamma_Z`, `sigma0_had`, local leptons, local `R_l`, local `N_nu`, D19 thrust, or alpha-s | Physics, Critical, Constructive | PASS | PASS | Accepted. The note lists these outputs as absent or blocked, and the guard JSON sets `quotes_final_mz_gamma_sigma0_had=false`, `quotes_local_leptonic_results=false`, `quotes_local_r_l=false`, `quotes_local_n_nu=false`, and `quotes_alpha_s=false`. |
| 3 | Fixed-seed 10 percent hadronic validation is only split/yield mechanics | Physics, Critical, Constructive | PASS | PASS | Accepted. The note and guard JSON label the validation type `split_and_selected_yield_mechanics_only`, with `not_a_cross_section_or_fit=true`; the largest split/yield pull is 1.683. |
| 4 | D19 thrust remains unsupported/downscoped and legacy audit only | Physics, Critical, Constructive | PASS | PASS | Accepted. The branch status is `unsupported_downscope_required`; the note forbids D19 use for the Phase 4b gate, Phase 4c, observed thrust, or thrust alpha-s absent a separate reviewed scope change. |
| 5 | Remaining hadronic blockers must stay blocking: period/luminosity denominator mapping, correction/background applicability, off-peak acceptance or detector MC, full covariance, and ISR-convoluted fit | Physics, Critical, Constructive | PASS | PASS | Accepted. The blocker table marks every row as needed before the human gate. No blocker is presented as resolved in v4. |
| 6 | Number consistency for split inventory and scan-group selected yields | Critical | PASS | PASS | Accepted. The critical review spot-checked entries scanned, partial entries, selected count, split fraction, selected split pull, max pull, and scan-group rows against JSON sources; I found the same values in the note and guard. |
| 7 | Two referenced mechanics figures are present, readable, and not misleading | Physics, Critical, Plot validation, Constructive | PASS | PASS | Accepted. Both referenced figure PDFs exist; plot validation inspected the PNG companions and found no red flags. `pixi run lint-plots` passed. |
| 8 | Broader figure inventory has no plotted-content red flags | Plot validation | PASS | PASS | Accepted for plotted content. The validator inspected the 41-PNG inventory and found no missing labels, unreadable text, overlaps, raw labels, ratio-panel gaps, blank canvases, or severe visual physics red flags. |
| 9 | BibTeX/citation integrity passes despite no v4 bibliography citations | BibTeX validation | PASS with C warnings | PASS | Accepted. There are no cited bibliography keys in the v4 markdown, so no missing cited keys exist. The 12 entries parse, have no duplicate keys, and have citeproc-safe titles. |
| 10 | Add explicit acceptance criteria to remaining blockers in a future status update | Constructive | C | C, nonblocking | Accepted as useful future hardening. It does not affect the current physics conclusion because the v4 blocker table already says every row is unresolved and required before a human-gate package. Cost estimate if done later: <0.5 agent-hours. |
| 11 | Put blocked status in the PDF title if another status-only PDF is produced | Constructive | C | C, nonblocking | Accepted as future communication hardening. It does not affect the current decision because the abstract and first scope tables already state the package is not human-gate ready. Cost estimate if done later: <0.25 agent-hours. |
| 12 | All 12 bibliography entries are orphaned in v4 | BibTeX validation | C | C, nonblocking | Accepted as warning-only. Since the note has no bibliography citations and is a short status artifact, orphaned but valid entries do not affect the physics conclusion or compilation. Cost estimate to prune or cite later: <0.5 agent-hours. |
| 13 | v4 markdown contains no bracketed bibliography citations | BibTeX validation | C | C, nonblocking | Accepted as content-warning only. The status note is built from local artifacts and guard JSON rather than literature exposition; the lack of citations is not a citation-integrity failure for this status package. Future approval material must restore normal citation coverage. |
| 14 | `RivetMCLeadJetUEInfo` uses a release-branch URL rather than a commit-pinned URL | BibTeX validation | C | C, nonblocking | Accepted as reproducibility hardening. The URL resolves and the entry is orphaned in v4; commit pinning should be addressed if retained in a future approval or final note. Cost estimate: <0.25 agent-hours. |
| 15 | `Farhi1977Thrust` DOI publisher landing page returned HTTP 403 to validator user agent | BibTeX validation | C | C, nonblocking | Accepted as nonblocking. Crossref validates the DOI metadata, and the entry is orphaned in v4. No citation-integrity issue remains for the current status note. |

No reviewer finding was dismissed as out of scope. Category C findings are adjudicated as nonblocking because they cannot alter the current status-only physics conclusion and the package already blocks human-gate use.

## Category A/B Status

Unresolved Category A findings: **0**.

Unresolved Category B findings: **0**.

Category C findings requiring immediate fix before PASS: **0**.

## Mandatory Regression Checklist

| Check | Arbiter assessment | Evidence and rationale |
|---|---|---|
| Validation test failures without 3 documented remediation attempts | No new unresolved trigger for the active status package | The current-scope hadronic check is split/yield mechanics only and passes with max split/yield pull 1.683. Known D19 thrust failures remain explicitly downscoped/audit-only with `unsupported_downscope_required`; the v4 note does not use them to advance. |
| Any single systematic > 80% of total uncertainty | Not applicable to active v4 status result | No final systematic budget, final corrected cross section, or fitted result is quoted. The inactive thrust audit material in `INFERENCE_PARTIAL.md` has a model-only covariance trace fraction of 0.8545, but the note quarantines that material as pre-downscope audit history and does not use it for approval. |
| GoF toy distribution inconsistent with observed chi2 | Not applicable | No final hadronic fit, GoF toy ensemble, or observed fitted parameter is presented. The note explicitly states no lineshape fit validation is performed. |
| Flat-prior gate excluding > 50% of bins | No trigger found | I found no flat-prior gate or wholesale bin exclusion in the v4 status note or guard JSON. |
| Tautological comparison presented as independent validation | No trigger found | The split/yield check is labelled mechanics-only and not a cross-section, luminosity, correction, or fit validation. The anti-tautology guard sets `derives_luminosity_from_counts=false` and `uses_table21_or_archive_fraction_for_correction=false`. |
| Visually identical distributions that should be independent | No trigger found | The two referenced figures show different mechanics quantities; neither is presented as an independent physics-distribution comparison. Plot validation found no visual red flags in the current inventory. |
| Result with > 30% relative deviation from a well-measured reference value | Not applicable | No final local hadronic parameter, lepton result, `R_l`, `N_nu`, thrust observable, or alpha-s result is quoted. |
| Strategy `[D]` commitments fulfilled or formally downscoped | Satisfied for status-only scope | `COMMITMENTS.md` and the v4 commitment table keep D1, D5, D7, D8, D10, D11, D18, D19, and D21 explicit. Active result-bearing commitments remain blocked/downscoped rather than silently replaced. |
| Fit chi2 identically zero / algebraically circular fit alarm | No trigger | No final fit is performed or quoted. The guard keeps `quotes_final_mz_gamma_sigma0_had=false`, `final_results_authorized=false`, and `derives_luminosity_from_counts=false`. |

## Status-Only Framing Check

The status framing is adequate and enforceable:

- The abstract says this is not a Phase 4b human-gate approval package, does not request full unblinding, and does not authorize Phase 4c.
- The current-scope section reproduces the guard booleans and says they are guards, not optional prose.
- The fixed-seed validation section states the check is not a cross-section validation, not a fit validation, and not a final observed result.
- The remaining-blockers table says every blocker is needed before the human gate.
- The handoff states the next valid action is not Phase 4c and that a future approval package must resolve the hadronic blockers and undergo Phase 4b review and human gate.

Therefore the package is **human-gate blocked**, not approval-ready.

## Checks Run by Arbiter

| Check | Result |
|---|---|
| `pixi run p4b-check` | PASS: Phase 4b partial artifact checks passed. |
| `pixi run p4a-check` | PASS: Phase 4a forbidden-result consistency check passed. |
| `pixi run lint-plots` | PASS: no plotting violations found in 39 files. |
| `git diff --check` | PASS. |
| Figure reference smoke check | PASS: both markdown-referenced figure PDFs exist. |
| Guard/status grep | PASS: note, executor artifact, and guard JSON contain the blocking guard language and false authorization booleans. |
| TeX log smoke check | PASS: log reports `Output written on ANALYSIS_NOTE_4b_v4.xdv (9 pages, 182968 bytes)` and no matched undefined-reference, undefined-citation, overfull/underfull hbox, or LaTeX error diagnostics. |
| PDF file smoke check | PASS: `file` identifies `ANALYSIS_NOTE_4b_v4.pdf` as PDF 1.5. |
| PDF text/metadata tools | Limited: `pdfinfo`, `pdftotext`, `pdftoppm`, `gs`, and `mutool` are not installed; pixi Python has no `pypdf`, `PyPDF2`, `pdfminer`, `fitz`, or `pdfplumber`. |

## Process Limitations

The repository instructions require subagents to be spawned with `model: "opus"`, but this spawn interface exposes no model override. This limitation is recorded in the session log. No dedicated Read tool is available in this interface, so I used complete-file shell reads rather than chunked shell reads.

## Final Decision

**PASS.** Phase 4b v4 passes only as a blocked/status-only package.

The next-step status is **human gate blocked**, not approval-ready. The orchestrator must not proceed to Phase 4c or full unblinding from this package. A future approval package must first resolve the remaining hadronic blockers with reviewed, non-circular inputs, then undergo the required Phase 4b review and human gate.
