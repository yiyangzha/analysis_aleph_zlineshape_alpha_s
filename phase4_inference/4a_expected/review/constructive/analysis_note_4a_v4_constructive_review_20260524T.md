# Constructive Review: Phase 4a v4 Analysis Note

Role basis: `/sandbox/work/jfc/src/agents/constructive_reviewer.md`  
Artifact: `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v4.{md,pdf}`  
Date: 2026-05-24 UTC

## Process Limitations

- Repository instructions request subagents with `model: "opus"`, but this spawn interface exposes no opus override. This review proceeded under the inherited model.
- No dedicated Read tool is exposed in this interface, and `rg` is unavailable in the environment. I used non-mutating shell fallbacks, `find`/`grep`, and Pixi-backed PDF text extraction.
- No RAG/corpus MCP interface is exposed here. I did not introduce new source claims; this review relies on the reviewed local artifacts, source-validation/arbiter records, and the compiled v4 PDF.

## Verdict

**PASS for the Phase 4a v4 preparation artifact.**

I find no Category A or Category B issues in `ANALYSIS_NOTE_4a_v4.pdf` or its markdown source for the requested review scope. The v4 note honestly separates the active hadronic-only preparation branch from blocked or downscoped branches, makes the external-source requests concrete enough for the next recovery pass, and states clearly that Phase 4b, Phase 4c, human-gate presentation, unblinding, final `M_Z`, `Gamma_Z`, `sigma0_had`, local lepton quantities, local `R_l`, local `N_nu`, local `R_l` alpha-s, and D19 thrust results are not authorized.

This PASS does not approve final corrected hadronic cross sections, a lineshape fit, Phase 4b, Phase 4c, local lepton-channel results, local `R_l`, local `N_nu`, local alpha-s, or D19 thrust continuation.

## Findings

| ID | Category | Finding | Evidence | Recommendation |
|---|---|---|---|---|
| C1 | C | The PDF change log renders the bullet lists as inline hyphenated prose. This weakens scanability but does not obscure the physics boundary. | PDF text extraction shows entries such as "Phase 4a v4 ... - Integrates ... - Preserves ..." instead of separate bullets. The body sections later restate the same scope and guards clearly. | Add blank lines before bullet lists or use a table in the change log before the next AN compilation. |
| C2 | C | The external-source request table is actionable, but several rows would be stronger with an explicit "accepted when" criterion. | Table "Exact external-source requests" names the needed packages: Ref. 41/full covariance, official run-period mapping, local archive semantics, correction applicability, combined correction/background package, beam-energy convention, ISR/EW model, and off-peak acceptance. Some rows describe deliverables but not an objective acceptance check. | Add an `accepted_when` or `validation_test` column to the table and corresponding JSON sidecars before any source-recovery executor tries to clear a blocker. |
| C3 | C | The reproduction table includes raw script invocations for two hadronic contract steps even though named Pixi tasks exist. This is a usability issue only. | The table lists `pixi run py phase4_inference/src/p4a_hadronic_correction_contract.py` and `pixi run py phase4_inference/src/p4a_hadronic_offpeak_acceptance.py`; the log and prior fixes indicate named tasks are wired into `p4a` and `all`. | Prefer the named tasks in the AN reproduction table so future readers run the same interface as the phase chain. |

No Category A or Category B findings are raised.

## Strengths

- The corrected hadronic-only path is clear. The note states that selected hadronic yields are active preparation inputs, while final corrected cross sections and fitted Z-pole parameters remain blocked until period mapping, luminosity/beam-energy covariance, correction/background applicability, off-peak acceptance, ISR/EW modelling, and full covariance are complete.
- The D19 boundary is honest. The note keeps MC-only thrust material as audit history and repeatedly states that D19 is `unsupported_downscope_required`, blocking observed thrust, thrust alpha-s, D19 Phase 4b, and Phase 4c thrust.
- The phase-transition guard table is the right hardening. It states `source_preparation_only = true` and all authorization booleans false for correction/background and off-peak contracts, preventing a future agent from treating v4 as a Phase 4b gate.
- The blocked-versus-active framing is strong enough for a physicist to understand the handoff: active hadronic preparation continues, but all final measurement quantities remain unquoted.
- The note avoids tautological validation. Table 21, published `R_l` rows, archive-fraction diagnostics, and same-MC thrust closure are explicitly scoped as references, diagnostics, or audit history rather than independent local measurements.

## Requested-Scope Evaluation

**Corrected hadronic-only path:** Clear and credible. The AN replaces the broad blocked conclusion with an active preparation branch while preserving all non-circular prerequisites.

**External-source requests:** Sufficient for the current Phase 4a preparation artifact. The requests are exact enough to guide recovery, especially for Ref. 41/full covariance, official run-period mapping, local archive semantics, correction applicability, beam-energy covariance convention, ISR/EW implementation, and off-peak acceptance. C2 is a future hardening suggestion, not a blocker.

**Blocked versus active preparation:** Honest. The note does not overclaim preparation products as final measurements and does not revive D19.

**What remains before Phase 4b/final results:** Clear. The note says Phase 4b requires a reviewed non-circular hadronic cross-section input package with luminosity, energy, background, efficiency, off-peak acceptance, model, and covariance inputs. It also states that the current note does not advance to Phase 4b.

## Independent Checks

- `pixi run p4a-check` passed.
- `pixi run p4b-check` passed mechanically; this does not approve Phase 4b.
- `git diff --check` passed.
- `ANALYSIS_NOTE_4a_v4.log` reports `Output written on ANALYSIS_NOTE_4a_v4.xdv (40 pages, 803364 bytes)`.
- Log search found no undefined references/citations and no overfull hbox diagnostics.

## Regression Checklist

| Check | Status | Assessment |
|---|---|---|
| Validation failures without documented remediation? | No open trigger | D19 failures are not accepted as a result; they are the reason for downscope. Hadronic branch remains preparation-only. |
| Single systematic >80% of total uncertainty? | No new trigger | Thrust method dominance is retained as audit history, explained from v3, and no final thrust or alpha-s result is quoted. No active hadronic systematic budget is presented. |
| GoF toy distribution inconsistent with observed chi2? | N/A | No final fit or observed GoF toy is presented. |
| Flat-prior gate excluding >50% of bins? | N/A | No such gate is used. |
| Tautological comparison as independent validation? | No | Published cross sections, archive fractions, and published `R_l` rows are labelled diagnostic/reference-only. |
| Visually identical independent distributions? | No trigger | The `tgen`/`tgenBefore` zero-impact comparison remains a semantic blocker, not proof of correctness. |
| Result >30% from reference? | N/A | No final local physics result is quoted. |
| Binding strategy commitments silently replaced? | No | D1-D21 are rendered with status/evidence, and the active/downscoped branches are separated. |
| Fit chi2 identically zero? | N/A | No hadronic lineshape fit is performed or quoted. |

## Final Classification Summary

| Category | Count |
|---|---:|
| A | 0 |
| B | 0 |
| C | 3 |

PASS
