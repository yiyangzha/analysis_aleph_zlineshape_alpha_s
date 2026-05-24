# Arbiter Report: Hadronic Correction-Candidate Addendum

Role: arbiter  
Session: `hadronic_corrections_arbiter_20260524T`  
Date: 2026-05-24  
Addendum commit: `e216f4b feat(phase4): add hadronic correction source candidates`  
Fix commit: `006975e fix(phase4): align hadronic acceptance provenance`  
Artifact: `phase4_inference/4a_expected/outputs/HADRONIC_CONTINUATION.md`

## Compatibility Limitation

Repository instructions require analysis subagents to use `model: "opus"`.
This execution interface exposes no `opus` override. I proceeded under the
available inherited model and record this limitation here and in the session
log.

## Scope Boundary

This adjudication is only for the targeted Phase 4a hadronic lineshape
correction-candidate addendum and its provenance fix. It does not adjudicate
the full Phase 4a AN, Phase 4b, Phase 4c, final `M_Z`/`Gamma_Z`/`sigma0_had`,
local lepton channels, local `R_l`, or the D19 thrust path.

## Verdict

**PASS for this addendum only.**

The original Category B row-level acceptance provenance finding is resolved by
the fix commit and verified by the critical re-review. No Category A or
Category B findings remain open in the targeted addendum scope.

This PASS does not approve Phase 4b or Phase 4c, does not approve final
`M_Z`, `Gamma_Z`, or `sigma0_had`, and does not unblock local lepton/`R_l` or
D19 thrust paths.

## Structured Adjudication Table

| # | Finding | Source | Their Cat | Final Cat | Rationale |
|---:|---|---|---|---|---|
| 1 | Row-level `acceptance.provenance` contradicted the prose/status contract by labelling published ALEPH off-peak evidence as `measured_from_MC`. | Critical original review; constructive noted as future clarification | B, C | None, resolved | The original B was valid: D16 requires explicit provenance and the machine-readable contradiction could mislead downstream agents. The fix commit changes the emitted acceptance provenance to `PROVENANCE_PUBLISHED` while preserving the local `mc_efficiency` provenance as `PROVENANCE_MC` in `phase4_inference/src/p4a_hadronic_continuation.py` lines 257-309. My structured check found 27/27 rows with `acceptance.provenance == published_external_input`, 27/27 with `acceptance.status == published_offpeak_evidence_available_not_local_correction`, and 27/27 with `mc_efficiency.provenance == measured_from_MC`. |
| 2 | Critical re-review PASS for B1 closure. | Critical re-review | PASS | Accepted | The re-review explicitly verifies the source and generated outputs, including 27/27 rows with corrected acceptance provenance and preserved MC-efficiency provenance. It also checks that published correction candidates remain inactive, off-peak acceptance remains a blocker, all cross sections remain unquoted, and all fit inputs remain blocked. I independently reproduced the key structured checks. |
| 3 | Published ALEPH correction candidates might be mistaken for activated local corrections. | Physics, critical, constructive | None blocking | None | The addendum states the candidates are `published_candidates_not_activated_for_local_aftercut_selection` and not final corrections. `HADRONIC_CONTINUATION.md` lines 49-68 state candidate-only status and the local applicability limitation. The input-table rows carry the same non-activation status, and all rows remain `blocked_for_final_fit`. |
| 4 | No final hadronic result should be quoted in this preparation addendum. | Physics, critical, constructive, critical re-review | None | None | `HADRONIC_CONTINUATION.md` lines 5-11 explicitly leave `M_Z`, `Gamma_Z`, `sigma0_had`, local `R_l`, local `N_nu`, local `Gamma_l`, local `R_l` alpha_s, and full-data results unquoted. `hadronic_lineshape_status.json` has `fit_quoted: false` and null `M_Z`, `Gamma_Z`, and `sigma0_had`. My check also found 0 non-null row-level cross sections. |
| 5 | D19 thrust downscope must not incorrectly block hadronic preparation, but must continue blocking D19/thrust downstream use. | Physics, constructive, critical re-review | None | None | `HADRONIC_CONTINUATION.md` lines 5-23 separate active hadronic preparation from blocked D19 thrust. `corrected_scope_branch_status.json` records `phase4c_hadronic_status.blocked_by_d19_thrust_status = false`, while `phase4c_thrust_status.blocked_by_d19_thrust_status = true` with `d19_status = unsupported_downscope_required`. |
| 6 | Local lepton, local `R_l`, local `N_nu`, and local `R_l` alpha_s paths must remain blocked. | Physics, constructive, critical re-review | None | None | `HADRONIC_CONTINUATION.md` lines 25-28 keep local lepton and local archived-data derived quantities blocked. `corrected_scope_branch_status.json` lines 491-518 keep local `Gamma_l`, local `N_nu`, local `R_l`, local `R_l_alpha_s`, and local e/mu/tau channels blocked; published-input-derived quantities are external/reference only. |
| 7 | Source metadata and candidate source locations could be fabricated or mismatched. | Source validator | PASS | None | The source validator checked DOI `10.1007/s100520000319`, CERN CDS, Springer, DOI CSL metadata, PDF availability, and spot-checked the cited trigger, selection, background, off-peak MC, correlation, and fit-contract text. No fabricated DOI, URL, report number, title, journal, year, page metadata, or unresolved citation was found. |
| 8 | Artifact/plot validation for the addendum. | Artifact validator | PASS | None | The addendum produced no new figures, so visual figure inspection is not applicable. `pixi run lint-plots`, `pixi run p4a-hadronic-continuation`, and `pixi run p4a-hadronic-artifact` passed in the validation review; my rerun of `pixi run lint-plots` also passed. No plot-validator RED FLAG exists for this addendum. |
| 9 | Period-mapping residuals should stay visible if rows are promoted later. | Physics | C | C | Accepted as a carry-forward suggestion. It does not block this addendum because no corrected cross section or fit is quoted, and rows with missing or approximate archived assignments remain blocked. |
| 10 | Add a top-level hadronic-candidate object / downstream activation checklist / DOI mirror for usability. | Physics, constructive | C | C | Accepted as non-blocking cleanup. The current row-level serialization and source-recovery artifact are sufficient for this addendum, and the remaining activation prerequisites are listed in `HADRONIC_CONTINUATION.md` lines 115-133. |

No reviewer finding is dismissed as out of scope. The original Category B was
accepted, fixed, and re-reviewed; the remaining Category C items are genuine
carry-forward suggestions that do not affect the current physics conclusion
because this addendum quotes no local corrected cross section, fit result, or
downstream approval.

## Independent Regression Checklist

| Check | Status | Evidence and assessment |
|---|---|---|
| Validation test failures without 3 documented remediation attempts? | No trigger for this addendum | The known D19 validation failures remain explicitly blocked/downscoped, not accepted for thrust use. This addendum has no new validation test claiming measurement readiness. |
| Any single systematic >80% of total uncertainty? | Not applicable | No active hadronic systematic budget or total uncertainty is quoted. The recovered ALEPH systematics are candidate inputs only and not activated for a local compact-aftercut correction. |
| Any GoF toy distribution inconsistent with observed chi2? | Not applicable | No hadronic fit, observed chi2, or GoF toy distribution is produced in this addendum. |
| Any flat-prior gate excluding >50% of bins? | Not applicable | No flat-prior gate or bin-exclusion procedure is used. |
| Any tautological comparison presented as independent validation? | No trigger | The artifact preserves the anti-tautology guard: no luminosity is derived from archived counts, and no local absolute cross section or lineshape fit is formed. |
| Any visually identical distributions that should be independent? | Not applicable | This addendum produces no new figures and presents no distribution comparison. |
| Any result with >30% relative deviation from a well-measured reference value? | Not applicable | No local physics result is quoted. `fit_quoted` is false and `M_Z`, `Gamma_Z`, and `sigma0_had` are null. |
| Phase 1 D1 fulfilled? | Yes for this addendum | D1 forbids count-derived luminosity. `HADRONIC_CONTINUATION.md` lines 43-45 state no luminosity is derived from archived counts; published ALEPH luminosities/energies are external inputs. |
| Phase 1 D8 fulfilled or blocked? | Blocked for final fit, active only for preparation | D8 requires scan points, independent luminosities/beam energies, backgrounds, efficiency/acceptance, and covariance before fitting. The addendum has scan rows and candidate inputs, but keeps background applicability, full efficiency/acceptance, off-peak modelling, ISR model, and covariance listed as unresolved blockers. |
| Phase 1 D11 fulfilled? | Yes for this addendum | No arbitrary systematic variation is activated. The numerical candidate values come from ALEPH CERN-EP-99-104 source recovery, and the addendum does not inflate or apply them as local systematics. |
| Phase 1 D14 fulfilled or blocked? | Blocked before final result | D14 requires reviewed machine-readable luminosity/beam-energy/covariance before absolute cross sections or lineshape parameters. The addendum keeps all cross sections `not_quoted` and every row `blocked_for_final_fit`; full fit covariance remains blocked. |
| Phase 1 D16 fulfilled? | Yes after fix | The original D16 provenance inconsistency is resolved. Current rows separate archived data, MC efficiency, published ALEPH candidates, published off-peak evidence, and theory-model provenance. |
| Fit chi2 identically zero? | Not applicable | No fit is run or quoted. There is no hadronic lineshape chi2 in this addendum. |

No phase-regression trigger is raised by this targeted addendum review.

## Verification

Independent checks run from the analysis root:

| Command/check | Result |
|---|---|
| `pixi run p4a-check` | PASS: Phase 4a forbidden-result consistency check passed. |
| `pixi run p4b-check` | PASS mechanically; this does not approve Phase 4b. |
| `pixi run lint-plots` | PASS: no plotting violations found. |
| `git diff --check` | PASS. |
| Structured JSON check | PASS: 27/27 acceptance rows use published provenance; 27/27 acceptance rows remain non-activated evidence; 27/27 MC-efficiency rows remain MC provenance; 27/27 fit inputs remain blocked; no cross sections are quoted. |

## Final Status

**PASS for the hadronic correction-candidate addendum only.**

This PASS does not approve Phase 4b or Phase 4c, does not approve final
`M_Z`, `Gamma_Z`, or `sigma0_had`, and does not unblock local lepton/`R_l` or
D19 thrust paths.
