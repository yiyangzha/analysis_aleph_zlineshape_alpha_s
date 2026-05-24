# Constructive Review: Hadronic Correction-Candidate Addendum

Reviewer: constructive
Scope: targeted Phase 4a hadronic lineshape correction-candidate addendum in commit `e216f4b feat(phase4): add hadronic correction source candidates`
Artifact under review: `phase4_inference/4a_expected/outputs/HADRONIC_CONTINUATION.md`

## Verdict

PASS for this hadronic correction-candidate addendum only.

This review does not approve Phase 4b, does not approve Phase 4c, does not approve unblinding, and does not approve any local lepton, `R_l`, `N_nu`, D19 thrust, or final hadronic lineshape result.

## Findings

### Category A

None for this addendum.

### Category B

None for this addendum.

### Category C

1. Consider adding a compact downstream decision checklist beside the candidate table in `HADRONIC_CONTINUATION.md`: for each candidate group, list the exact evidence needed to activate it locally, such as selection-equivalence closure, period mapping, and covariance availability. The current blockers are already present at `HADRONIC_CONTINUATION.md:115-133`, so this is a usability improvement rather than a blocker.

2. Consider clarifying the row-level `acceptance.provenance` wording in the JSON schema or future prose. The row status is clear that off-peak acceptance is only published ALEPH evidence, not a local correction, but the row-level provenance string is `measured_from_MC` while the source is ALEPH CERN-EP-99-104. A future executor would benefit from an explicit distinction between local MC-derived candidates and published ALEPH MC/acceptance evidence.

3. Consider putting the DOI or source-recovery artifact path directly in the continuation addendum's candidate section. The source-recovery artifact already provides CERN-EP-99-104, EPJ C 14 (2000) 1-50, DOI `10.1007/s100520000319`, and extraction method; mirroring that one-line citation in the addendum would make the handoff more self-contained.

## Constructive Checks

The addendum makes the next unblocking work clearer and reproducible. It separates the D19 thrust block from the still-active hadronic input-table preparation branch at `HADRONIC_CONTINUATION.md:5-23`, records the anti-tautology guard at `HADRONIC_CONTINUATION.md:43-45`, and gives the reproduction commands at `HADRONIC_CONTINUATION.md:145-150`.

The published ALEPH candidates are presented with enough source/context for a future executor to decide applicability. The source-recovery note identifies the paper, DOI, and local non-activation status at `hadronic_correction_candidates_ep_99_104.md:5-10`, then tabulates trigger, charged-track, calorimeter, combined selection, off-peak MC, and fit/model contract candidates with source locations and values at `hadronic_correction_candidates_ep_99_104.md:14-21`. The machine-readable JSON mirrors the status and applicability limitation at `hadronic_correction_candidates_ep_99_104.json:12-13`.

The limitations are honest and actionable. The continuation explicitly states that no `M_Z`, `Gamma_Z`, `sigma0_had`, local `R_l`, local `N_nu`, local `Gamma_l`, local `R_l` alpha_s, or full-data result is quoted at `HADRONIC_CONTINUATION.md:5-11`. It also lists the remaining non-circular inputs required before a final hadronic fit at `HADRONIC_CONTINUATION.md:115-133`.

The machine-readable status is consistent with the prose. A structured check of `hadronic_lineshape_input_table.json` found 27 rows, all with `fit_input_status = blocked_for_final_fit`, all with `cross_section.status = not_quoted`, zero non-null cross-section values, 12 archived-data assignments, and 27 rows with published corrections marked `published_candidates_not_activated_for_local_aftercut_selection`. The status JSON also records `fit_quoted: false`, null `M_Z`/`Gamma_Z`/`sigma0_had`, Phase 4b as requiring reviewed non-circular inputs, and Phase 4c hadronic as not authorized at `hadronic_lineshape_status.json:225-246`.

The addendum respects the corrected scope. `COMMITMENTS.md:60-75` marks the hadronic continuation as active for input-table preparation while keeping final hadronic fit values blocked and separating the D19 thrust block. This matches the user's corrected review scope and avoids requiring local lepton, local `R_l`, or D19 paths.

## Regression Checklist

- Validation failures without three documented remediation attempts: not applicable to this targeted candidate-source addendum; no validation result is being accepted as a measurement.
- Single systematic > 80% of total uncertainty: not applicable; no total uncertainty or systematic model is activated.
- GoF toy inconsistency with observed chi2: not applicable; no fit is quoted.
- Flat-prior gate excluding > 50% of bins: not applicable.
- Tautological comparison presented as independent validation: not observed. The addendum states no luminosity is derived from archived counts and no local absolute cross section or lineshape fit is quoted.
- Visually identical independent distributions: not applicable; no figures are reviewed here.
- Result > 30% from a well-measured reference value: not applicable; no result is quoted.
- Binding strategy commitments silently replaced: not observed for this addendum. D1/D8/D14/D16 and the corrected branch split are preserved in the reviewed surfaces.
- Fit chi2 identically zero: not applicable; no fit is performed.

No regression trigger is raised by this constructive review.
