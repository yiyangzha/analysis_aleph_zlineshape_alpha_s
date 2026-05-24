# Phase 4a v5 Physics Review

Date: 2026-05-24 UTC

Reviewer role: physics reviewer

Reviewed artifacts:

- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v5.pdf`
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v5.md`
- `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED_SCOPE_REOPEN_20260524T.md`
- `phase4_inference/4a_expected/outputs/results/phase4a_scope_reopen_status_20260524T.json`

Verdict: **ITERATE**

This package is physically honest about the major scope boundaries: it does
not authorize final local `M_Z`, `Gamma_Z`, `sigma0_had`, local lepton
results, local `R_l`, local `Gamma_l`, local `N_nu`, alpha-s, D19 revival,
Phase 4c, full unblinding, or a Phase 4b human gate. However, the analysis
note still has a binding provenance-label drift from the 2026-05-24 Phase 1
scope-reopen strategy, so I cannot PASS the PDF/note/status package without a
note update and rebuild.

## Process Limitations

The local orchestrator spec requires all subagents to be spawned with
`model: "opus"`, but this interface exposes no model override. I proceeded
with the inherited available model and recorded the limitation in the session
log.

The requested Read tool is not exposed in this environment. I used
Pixi-managed Python full-file reads as the safe fallback and did not modify
executor artifacts or code.

The compiled PDF exists and has a valid `%PDF-1.5` header, but this pixi
environment has no `pdftotext`, no `pdfinfo`, no Python PDF reader packages
(`pypdf`, `PyPDF2`, `fitz`, `pdfplumber`), and ImageMagick PDF conversion is
blocked by local security policy. I therefore checked the compiled artifact by
confirming the PDF file, inspecting the corresponding v5 markdown and TeX
source, and visually inspecting all referenced rendered figure PNGs. This is a
tooling limitation, not an executor artifact issue.

## Scope And Physics Checks

The scope guards are correct. The status artifact says this is not a Phase 4b
human-gate package, does not authorize Phase 4c, does not perform full
unblinding, and does not authorize final physics results. The machine-readable
status agrees: `human_gate_package_ready=false`, `phase4c_authorized=false`,
`final_results_authorized=false`, and `full_unblinding_performed=false`.

All six hadronic lineshape blockers remain blocked in the v5 status package:
exact local period and luminosity-denominator mapping,
correction/background applicability, full generated-to-selected efficiency,
off-peak acceptance or detector MC, full fit covariance, and
ISR-convoluted fit implementation. The note frames the hadronic branch as
active blocker-resolution preparation only, not as a fit-ready measurement.

Table 21 remains validation-only. The scope-reopen artifact states that Table
21 is not used to tune, calibrate, map luminosity, derive efficiency, choose
corrections, or fit. The v5 note repeats that Table 21 is validation-only,
luminosity is not derived from selected counts, and no published final
cross-section agreement is used as a calibration.

D19 remains unsupported/downscoped and D22 remains support-only. The note and
status JSON keep `approved_for_phase4a=false` for D19/D22 use, no replacement
event-shape measurement is approved, and any replacement event-shape
measurement requires a future fully specified Phase 1 addendum and review
before Phase 4 use.

The local leptonic branch remains blocked. The note and status JSON keep local
electron, muon, tau, local `R_l`, local `Gamma_l`, local `N_nu`, and local
`R_l` alpha-s blocked. I found no final local leptonic, `R_l`, `Gamma_l`,
`N_nu`, alpha-s, or resonance-parameter value quoted as a result. The only
alpha-s-adjacent numerical row I found is explicitly labelled "alpha-s not
quoted" for a thrust semantic diagnostic with zero density impact.

The inherited data/MC figures show visible mismodelling in several diagnostic
distributions, including selected visible momentum, selected thrust, selected
sphericity, aplanarity, and charged multiplicity. That is a real physics
warning, but the v5 note does not present those plots as validation or as a
calibration basis. It explicitly quarantines them as diagnostic/blocker
evidence, consistent with the v4 review boundary.

## Findings

### A1. Analysis-note provenance ledgers still use stale prose labels instead of the binding exact labels

Category: **A**

The Phase 1 scope-reopen strategy makes exact provenance labels binding for
analysis-note input ledgers: "Every future strategy table, input table, JSON
payload, and analysis-note input ledger must use exactly one of these labels"
at `phase1_strategy/outputs/STRATEGY_SCOPE_REOPEN_20260524T.md:102`, and D16
states that provenance labels must be exactly the four labels in the addendum
at `phase1_strategy/outputs/STRATEGY_SCOPE_REOPEN_20260524T.md:139`.

The v5 status JSON satisfies this requirement, but the rendered note source
does not. Examples:

- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v5.md:50` defines a
  provenance column in the data inventory, then uses `archived data` on lines
  52-58 instead of `measured_from_archived_data`.
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v5.md:72` defines
  the input-provenance contract, then uses `archived data`, `MC`, `published
  input`, `published ref`, and `theory input` on lines 74-81 instead of the
  exact labels `measured_from_archived_data`, `measured_from_MC`,
  `published_external_input`, and `theory_input`.
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v5.md:89` defines a
  scan-group provenance column, then uses `archived data` on lines 91-94.
- The TeX generated for the compiled PDF contains `archived data` and does not
  contain `measured_from_archived_data`, so this is not only a markdown-source
  issue.

This is a convention-drift failure, not a cosmetic wording issue. Provenance
labels are the guard that separates local measurements from MC-derived,
published-input, and theory inputs in this corrected-scope analysis. The fix is
straightforward: update every analysis-note provenance ledger and table row to
use the exact labels from the Phase 1 scope-reopen addendum, rebuild the TeX
and PDF, and rerun the note/status checks.

## Category B Findings

None.

## Non-Blocking Observations

The inherited diagnostic figures continue to show large data/MC disagreements.
They are acceptable in this v5 package only because they are visibly and
textually quarantined as diagnostic/blocker evidence. They must not be reused
in a future approval package as validation unless a correction, covariance,
and independent closure program is implemented and reviewed.

The v5 note still contains extensive D19 thrust audit-history material. It is
acceptable for this status package because the conclusions and D19/D22 guards
are explicit, but a future human-gate package should remove or sharply
segregate obsolete thrust material to reduce the risk of accidental revival.

## Checks Run

| Check | Result |
| --- | --- |
| `pixi run p4a-scope-reopen-check` | PASS: scope-reopen status checks passed |
| `pixi run p4a-check` | PASS: forbidden-result consistency check passed |
| `pixi run lint-plots` | PASS: no plotting violations in 48 files |
| PDF existence/header check | PASS: file exists, 723754 bytes, header `%PDF-1.5` |
| Figure inventory | PASS: 35 markdown figure references, 30 unique PNG quick-look renderings, no missing referenced PNG |

## Regression Checklist

| Check | Assessment |
| --- | --- |
| Validation test failures without 3 documented remediation attempts? | No approval-path validation failure is accepted. D19 and hadronic failures remain blockers/status evidence. |
| Any single systematic > 80% of total uncertainty? | No active final systematic budget is quoted in this v5 status extension. |
| GoF toy distribution inconsistent with observed chi2? | No final GoF toy distribution or final observed fit is claimed. |
| Flat-prior gate excluding > 50% of bins? | Not applicable to the v5 status extension. |
| Tautological comparison presented as independent validation? | No. Table 21 is validation-only, luminosity is not derived from counts, and published-input rows are not local measurements. |
| Visually identical distributions that should be independent? | No new v5 figure evidence of this. |
| Result with >30% relative deviation from a well-measured reference? | No final result is quoted. Large discrepancies remain blocker/downscope evidence. |
| Binding commitments D1-D22 fulfilled or formally downscoped? | Not fully: D16 exact provenance labels drift in the analysis note, causing finding A1. |
| Fit chi2 identically zero or algebraically trivial? | No final fit is quoted. |

## Verdict

**ITERATE.** Resolve A1 by rebuilding the analysis note/PDF with exact
provenance labels everywhere the note presents input provenance. I found no
physics objection to the main status boundary once that convention-drift issue
is fixed.
