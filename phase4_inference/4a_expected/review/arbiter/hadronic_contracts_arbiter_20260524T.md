# Arbiter: Phase 4a Hadronic Covariance and ISR Contracts

Scope: targeted adjudication of the Phase 4a hadronic covariance and ISR
model preparation contracts after fix `7a92f7b fix(phase4a): validate
hadronic covariance contract`.

Verdict: **PASS for non-final preparation contracts only**.

This PASS does not approve or unblock final hadronic cross sections,
`M_Z`, `Gamma_Z`, `sigma0_had`, Phase 4b, Phase 4c, local lepton-channel
results, local `R_l`, local `N_nu`, local `R_l` alpha_s, or D19 thrust.

## Process Limitations

- Repository instructions request subagents with `model: "opus"`, but this
  spawn interface exposes no opus override. I proceeded under the inherited
  model and recorded this limitation in the arbiter session log.
- No dedicated Read tool is exposed here. I used complete-file and focused
  shell fallbacks plus pixi-backed structured checks.
- The fresh critical re-review file was not present at first check. I waited
  until `phase4_inference/4a_expected/review/critical/hadronic_contracts_rereview_critical_20260524T.md`
  appeared before adjudicating.

## Structured Adjudication Table

| # | Finding | Source | Their Cat | Final Cat | Rationale |
|---|---------|--------|-----------|-----------|-----------|
| 1 | Contract content is non-final and blocker-preserving | Physics, Constructive, Source validation, Critical re-review | PASS / no issue | No issue | The covariance contract status is `partial_covariance_contract_recovered_not_fit_ready` and states it does not quote or fit final lineshape parameters or construct final fit covariance (`HADRONIC_COVARIANCE_CONTRACT.md`:5-7). The ISR contract keeps `blocked_for_final_fit`, `missing_zfitter_equivalent`, `missing_full_covariance`, `fit_performed = False`, and `final_results_quoted = False` (`HADRONIC_ISR_MODEL_CONTRACT.md`:12-20). |
| 2 | Covariance preparation components are correctly limited | Physics, Source validation, Critical re-review | PASS / no issue | No issue | The active matrices are selected-count statistics, Table 4 luminosity statistics, and Table 5/7 luminosity systematic period relative covariance. The beam-energy matrix is inactive, and correction/background covariance, Ref. 41, and final corrected cross-section covariance remain missing blockers (`HADRONIC_COVARIANCE_CONTRACT.md`:20-43, 59-65). My structured check reproduced the statuses and matrix shapes: 12x12, 25x25, 7x7, and inactive 7x7 beam-energy source. |
| 3 | ISR model contract does not substitute the toy harness for a final model | Physics, Source validation, Critical re-review | PASS / no issue | No issue | The ISR artifact requires ALEPH/LEP ISR convolution, s-dependent-width Breit-Wigner, gamma/Z interference, electroweak corrections, beam-energy treatment, and full covariance for future final use (`HADRONIC_ISR_MODEL_CONTRACT.md`:43-83). The toy harness is explicitly not authorized for parameter extraction and uses no archived yields, local/published cross sections, or final lineshape parameters (`HADRONIC_ISR_MODEL_CONTRACT.md`:85-104). |
| 4 | Original B1: `p4a-check` did not require or sanity-check the covariance contract | Critical | B | Resolved | The fix adds `HADRONIC_COVARIANCE_JSON` and `HADRONIC_COVARIANCE` definitions (`check_expected_artifact.py`:44-45), requires both files (`check_expected_artifact.py`:232-235), loads the JSON (`check_expected_artifact.py`:258-259), calls `require_covariance_contract` (`check_expected_artifact.py`:336), and scans the markdown for forbidden result claims plus required blocker phrases (`check_expected_artifact.py`:355-359, 406-416). Fresh critical re-review explicitly PASSed this item. |
| 5 | Covariance checker coverage is sufficient for this targeted contract | Critical re-review, arbiter check | PASS / no issue | No issue | `require_covariance_contract` checks executive status, final-fit guards, final-result flags, complete component inventory, selected-count units/12x12 shape, Table 4 measured-row dimensions, inactive beam-energy treatment, missing correction/background and Ref. 41 matrices, final corrected covariance missing status, and readiness/summary consistency (`check_expected_artifact.py`:103-205). |
| 6 | Source traceability is adequate for preparation scope | Source validation, Physics | PASS / no issue | No issue | Source validation confirmed EP-99-104 support for Section 13 model-contract claims, Tables 2/4/5/7/9 covariance/correction inventory, and the Ref. 41 missing-source status. No reviewer found an unsupported final-fit covariance or fake ZFITTER-equivalent implementation. |
| 7 | Constructive C1: add explicit phase-transition booleans to both JSON payloads | Constructive | C | C carry-forward | Valid hardening suggestion, not blocking. Existing fields already prevent misuse: covariance JSON has `final_fit_unblocked = false` and false `no_final_results` guards; ISR JSON has `blocked_for_final_fit = true`, `fit_performed = false`, and `final_results_quoted = false`. Future revisions can add `phase4b_authorized`, `phase4c_authorized`, and `continue_preparation_only` for automation clarity. |
| 8 | Constructive C2: add "accepted when" tests for external requests | Constructive | C | C carry-forward | Valid handoff improvement. Current requests identify concrete missing objects: Ref. 41/full covariance, run-period mapping, local denominator semantics, correction applicability, Table 2 convention, and ZFITTER/TOPAZ0-equivalent machinery (`HADRONIC_COVARIANCE_CONTRACT.md`:76-82; `HADRONIC_ISR_MODEL_CONTRACT.md`:106-118). Acceptance tests would help future recovery but do not affect this non-final PASS. |
| 9 | Constructive C3: mirror the preparation/final-fit boundary in a compact decision table | Constructive | C | C carry-forward | Valid readability suggestion. The boundary is already explicit in the covariance readiness/final-fit statement (`HADRONIC_COVARIANCE_CONTRACT.md`:20-32, 84-86) and ISR status/future-implementation tables (`HADRONIC_ISR_MODEL_CONTRACT.md`:12-20, 66-83), so no Category A/B issue remains. |
| 10 | Physics C1: nested blocker history in covariance JSON could be easier to read | Physics | C | C carry-forward | Valid JSON hygiene suggestion. The top-level status remains `missing_required_source` for Ref. 41 and the checker enforces missing-source status. The nested history does not activate a final covariance or alter the physics conclusion. |
| 11 | No plot/BibTeX blocker applies to this targeted contract pass | Critical, Source validation, arbiter | N/A | No issue | These targeted contracts produce no figures and do not modify the analysis-note bibliography. The relevant validation role here was source validation, which PASSed. |

## Independent Checks

- `pixi run p4a-check` passed with the Phase 4a forbidden-result consistency
  check.
- Pixi-backed JSON summary check confirmed:
  - covariance `executive_status = partial_covariance_contract_recovered_not_fit_ready`;
  - `final_fit_unblocked = False`;
  - all `no_final_results` guards are false;
  - covariance component statuses and matrix shapes match the contract;
  - ISR `blocked_for_final_fit`, `toy_sanity_only`,
    `missing_zfitter_equivalent`, and `missing_full_covariance` are true;
  - ISR `fit_performed` and `final_results_quoted` are false;
  - ISR anti-tautology guards and toy-use flags remain false.
- `git show 7a92f7b` confirms the fix changed
  `phase4_inference/src/check_expected_artifact.py`, added the fixer session
  log, and updated `experiment_log.md`.

## Regression Checklist

| Check | Status | Evidence |
|---|---|---|
| Validation failures without three documented remediation attempts? | No | The original targeted validation failure was a review integration failure, not an accepted physics validation failure. It was fixed in `7a92f7b` and re-reviewed by the fresh critical reviewer. |
| Single systematic >80% total uncertainty? | N/A | No final systematic budget or total uncertainty is produced by these contracts. |
| GoF toy distribution inconsistent with observed chi2? | N/A | No final fit, observed chi2, or GoF toy distribution is produced. The ISR toy is a software sanity harness only and not a fit validation. |
| Flat-prior gate excluding >50% bins? | N/A | These contracts define preparation inputs and blockers; no flat-prior gate or bin exclusion is used. |
| Tautological comparison as independent validation? | No | The contracts explicitly forbid Table 21/local cross sections as calibration or fit inputs. ISR toy checks use no local/published cross sections or final lineshape parameters. |
| Visually identical independent distributions? | N/A | No figures or independent distribution comparisons are produced by the targeted contracts. |
| Result >30% from reference? | N/A | No final physics result is quoted. |
| Phase 1 decisions silently replaced? | No | The contracts preserve anti-circularity and no-final-fit commitments: published luminosities and source-traced model/covariance requirements are retained, and missing final-fit inputs remain blockers. |
| Fit chi2 identically zero? | N/A | No fit is performed and no chi2 is quoted. |

## Motivated-Reasoning Check

The executor/fixer narrative is not overclaiming the result of the recovery.
The artifacts convert broad blockers into explicit preparation contracts, but
they keep all final-use requirements active: Ref. 41/full covariance, official
period/denominator semantics, local correction applicability, active
beam-energy convention, off-peak correction/acceptance covariance, and a
reviewed ZFITTER/TOPAZ0-equivalent ISR/electroweak implementation.

The only prior Category B issue was not dismissed; it was fixed and
re-reviewed. Category C suggestions are accepted as carry-forward hardening.

## Final Verdict

**PASS for the targeted Phase 4a hadronic covariance and ISR preparation
contracts only.**

This PASS does not approve or unblock final hadronic cross sections,
`M_Z`, `Gamma_Z`, `sigma0_had`, Phase 4b, Phase 4c, local lepton-channel
results, local `R_l`, local `N_nu`, local `R_l` alpha_s, or D19 thrust.

PASS
