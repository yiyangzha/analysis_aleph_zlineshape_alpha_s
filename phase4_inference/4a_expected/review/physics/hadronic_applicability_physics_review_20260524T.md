# Physics Review: Hadronic Applicability Diagnostic

Reviewer role: Physics Reviewer  
Commit reviewed: `bfacd73 feat(phase4): add hadronic applicability diagnostics`  
Artifact: `phase4_inference/4a_expected/outputs/HADRONIC_APPLICABILITY.md`  
Supporting outputs reviewed:
`hadronic_applicability_diagnostics.json`, `hadronic_applicability_diagnostics.csv`,
and `figures/hadronic_applicability_cross_sections.{png,pdf}`.

## Verdict

PASS for this targeted Phase 4a hadronic applicability diagnostic only.

This pass does not approve Phase 4b, Phase 4c, unblinding, a final hadronic
lineshape fit, local lepton-channel results, local `R_l`, local `Gamma_l`,
local `N_nu`, local `R_l` alpha_s, or D19 thrust. Those paths remain blocked
as stated in the artifact.

## Findings

No Category A findings.

No Category B findings.

No Category C findings.

## Physics Assessment

The diagnostic uses ALEPH Table 21 honestly as an external reference, not as a
calibration target. The artifact states that no luminosity, efficiency,
background, or scale factor is derived from Table 21. The JSON explicitly
records `calibration_from_table21: false`, `fit_quoted: false`, null values for
`M_Z`, `Gamma_Z`, and `sigma0_had`, and `external_reference_only_not_calibration`
for all 60 candidate-rate rows. I found no evidence in the reviewed artifact or
supporting outputs that Table 21 is used to tune a correction.

The rates are clearly non-final. They are labelled as raw selected rates or
local-MC candidate-corrected rates, with diagonal uncertainties only. The
artifact does not call the pulls a final chi2 and explicitly lists the missing
covariance, correction applicability, local period mapping, and ISR-convoluted
fit implementation as unresolved blockers.

The conclusion `no_local_candidate_clears_semantic_review` is physically
justified by the numbers. The generated-before candidate is the closest by mean
scale, with mean ratio 1.1032, but its RMS relative deviation is about 0.248
and its maximum absolute diagonal pull is 132.66. The archive-retention,
paired-`tgen`, ISR-selected, and raw selected-rate options are also incompatible,
with mean ratios around 0.874 or 0.828 and maximum pulls up to 193.07. These are
not small covariance-level tensions; they are large row-dependent failures
consistent with unresolved denominator, acceptance, local-period, or selection
semantics.

Rows affected by luminosity tautology risk are treated appropriately. The 1994
`peak-no-sical` and 1995 `peak-pre-scan` rows are marked diagnostic-only because
Table 21 uses ratio-only information or Table 4 luminosity is indicative from
selected hadrons. They are excluded from the independent absolute-validation
summary, which is the correct anti-tautology treatment.

The published ALEPH Table 9 hadronic efficiency/background candidates are also
handled correctly for this scope. They are retained as reference candidates and
not applied locally, because applying official generated-to-selected ALEPH
selection factors to a compact aftercut archive would mix denominator
definitions without a reviewed local selection-equivalence proof.

## Figure Inspection

The figure communicates the problem without implying that a fit was performed.
It shows points with uncertainties for the ALEPH Table 21 reference and three
local rate candidates, plus a ratio panel. There is no fitted curve, no
Breit-Wigner overlay, and no extracted parameter displayed. The large
disagreements are visible by eye, especially near the peak and for the
generated-before candidate in 1995. The caption and y-axis use diagnostic
language (`candidate`) and the artifact text states that Table 21 is an external
reference only.

This is not a standard MC-vs-data closure plot, and it should not be read as
one. It is acceptable here because the plotted question is narrower: whether
simple candidate denominator choices can reproduce the published hadronic
cross-section scale without calibration. The answer shown is no.

## Scope Boundary

I would accept this artifact as Phase 4a readiness evidence for the negative
claim that no current local hadronic candidate is ready for a final lineshape
fit. I would not accept it as evidence to proceed to Phase 4b/4c or to quote
any final physics result. The proper next state remains blocked pending local
applicability review of efficiencies/backgrounds, exact period mapping,
covariance construction, off-peak acceptance treatment, and the ISR-convoluted
Breit-Wigner model.
