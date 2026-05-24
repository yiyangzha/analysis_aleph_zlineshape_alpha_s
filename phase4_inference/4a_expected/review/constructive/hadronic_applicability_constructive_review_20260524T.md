# Constructive Review: Hadronic Applicability Diagnostic

Reviewer: constructive  
Scope: targeted Phase 4a hadronic applicability diagnostic in commit `bfacd73 feat(phase4): add hadronic applicability diagnostics`  
Artifact under review: `phase4_inference/4a_expected/outputs/HADRONIC_APPLICABILITY.md`

## Verdict

PASS for this hadronic applicability diagnostic only.

This does not approve Phase 4b, Phase 4c, unblinding, a final hadronic lineshape fit, local lepton-channel quantities, local `R_l`, local `N_nu`, D19 thrust, or any alpha_s result.

## Findings

### Category A

None for this diagnostic.

### Category B

None for this diagnostic.

### Category C

1. Add a compact row-level failure leaderboard before the next handoff. The artifact summary correctly reports that no candidate clears semantic review, but the most actionable information is currently easier to see in the JSON than in the prose. For the generated-before candidate, the largest independent-row failures are `1995:peak` with ratio 1.7583 and diagonal pull 132.7, `1992:lcal` with ratio 1.1424 and pull 44.3, `1993:peak-pre-scan` with ratio 1.1094 and pull 25.5, and `1994:peak` with ratio 0.9577 and pull -25.0. This would make the exact period/run mapping and denominator-semantics checks more targeted.

2. Add an explicit "next diagnostic" line to the artifact. The recommended next step is a local applicability closure focused on the generated-before denominator and period mapping: for each local row, verify the `tgenBefore` population, selected-count mapping, and ALEPH Table 4 row assignment against the compact archive bookkeeping before attempting any Table 9 efficiency/background activation or ISR fit. This should precede final covariance work because a covariance model cannot repair a wrong denominator or row mapping.

3. Consider adding a short "not a dead end" framing sentence after the candidate comparison. Several off-peak generated-before rows are close to the Table 21 reference while the worst peak rows fail strongly, so the diagnostic sharpens where the branch is blocked rather than proving that hadronic lineshape preparation is impossible. The current text already avoids declaring the hadronic branch dead, but this explicit framing would help the next executor avoid over-downscoping.

## Constructive Checks

The diagnostic makes the remaining blockers sharper and more actionable. `HADRONIC_APPLICABILITY.md` states that Table 21 is used only as an external validation target, not as a calibration source, and that no luminosity, efficiency, background, or scale factor is derived from Table 21 (`HADRONIC_APPLICABILITY.md`:20-27). The JSON mirrors this anti-tautology guard with `calibration_from_table21: false` and `published_cross_sections_use: external_validation_reference_only`.

The candidate failures are framed honestly. The artifact does not claim a successful cross-section correction, does not quote `M_Z`, `Gamma_Z`, or `sigma0_had`, and concludes `no_local_candidate_clears_semantic_review` (`HADRONIC_APPLICABILITY.md`:5-16). The generated-before candidate is correctly described as numerically closest by mean scale but still failing residual/pull diagnostics (`HADRONIC_APPLICABILITY.md`:42-54). That is the right constructive framing: closest candidate, not accepted candidate.

The diagnostic respects the corrected scope. It keeps published ALEPH Table 9 efficiencies as reference candidates only, because applying them to the local compact aftercut archive would mix denominator semantics without a reviewed selection-equivalence proof (`HADRONIC_APPLICABILITY.md`:56-67). This is consistent with the binding commitments that hadronic lineshape preparation is active, while final hadronic fit values remain blocked pending non-circular background, full efficiency/acceptance, off-peak modelling, ISR fit, and covariance inputs (`COMMITMENTS.md`:60-68).

The remaining blocker list is complete for this diagnostic depth. It includes local applicability of source-specific backgrounds, full generated-to-selected efficiency or reviewed published-correction acceptance, off-peak acceptance, active covariance, and ISR-convoluted Breit-Wigner implementation (`HADRONIC_APPLICABILITY.md`:80-89). It also explicitly keeps local lepton, `R_l`, `N_nu`, D19 thrust, Phase 4b/4c thrust, and alpha_s paths out of scope (`HADRONIC_APPLICABILITY.md`:90-96).

The plot is usable for the targeted diagnostic. It includes the ALEPH open-data label, a visible published-reference comparison, raw and candidate rates, and a ratio panel. The dense peak-region marker overlap is acceptable for a diagnostic because the row-level JSON carries the detailed values, but the next prose handoff should summarize the worst rows as noted above.

## Recommended Next Step

Run a focused local applicability closure before any fit attempt: verify `tgenBefore` semantics and exact local-to-Table-4 row mapping at the worst failing rows, especially `1995:peak`, `1992:lcal`, `1993:peak-pre-scan`, and `1994:peak`. Only after that closure should the analysis decide whether to activate a published ALEPH Table 9 correction candidate, derive a local generated-to-selected correction, or keep the hadronic lineshape fit blocked.

## Regression Checklist

- Validation failures without three documented remediation attempts: no final validation is accepted as a measurement; failures are used to keep blockers active.
- Single systematic over 80 percent of total uncertainty: not applicable; no active systematic model or total uncertainty is quoted.
- GoF toy distribution inconsistent with observed chi2: not applicable; no fit or GoF toy result is quoted.
- Flat-prior gate excluding over 50 percent of bins: not applicable.
- Tautological comparison presented as independent validation: not observed. Table 21 is labelled as external reference only, not calibration.
- Visually identical independent distributions: not applicable; one diagnostic comparison plot is reviewed.
- Result with over 30 percent relative deviation from a well-measured reference: no physics result is quoted. The large diagnostic deviations correctly block candidate activation.
- Binding commitments silently replaced: not observed. D1, D8, D14, D16, and D21 are preserved for this diagnostic.
- Fit chi2 identically zero: not applicable; no fit is run or quoted.

No regression trigger is raised by this constructive review.
