# Physics Review: Hadronic Correction/Background and Off-Peak Contracts

Reviewer: physics reviewer  
Scope: targeted Phase 4a preparation contracts for hadronic correction/background applicability and off-peak acceptance coverage  
Artifacts reviewed:

- `phase4_inference/4a_expected/outputs/HADRONIC_CORRECTION_CONTRACT.md`
- `phase4_inference/4a_expected/outputs/hadronic_correction_contract.json`
- `phase4_inference/4a_expected/outputs/HADRONIC_OFFPEAK_ACCEPTANCE.md`
- `phase4_inference/4a_expected/outputs/hadronic_offpeak_acceptance.json`

Context checked:

- `prompt.md`
- `phase4_inference/CLAUDE.md`
- `phase4_inference/4a_expected/outputs/HADRONIC_CONTINUATION.md`
- `phase4_inference/4a_expected/outputs/HADRONIC_APPLICABILITY.md`
- `phase4_inference/4a_expected/outputs/HADRONIC_COVARIANCE_CONTRACT.md`
- branch-status JSON files for D19, hadronic lineshape, and corrected scope

## Verdict

PASS for these non-final preparation contracts.

This review does not approve final corrected hadronic cross sections, a final hadronic lineshape fit, `M_Z`, `Gamma_Z`, `sigma0_had`, local lepton-channel results, local `R_l`, local `N_nu`, or any alpha_s result.

## A Findings

None.

## B Findings

None.

## C Findings

C1. For audit convenience, mirror the downstream branch guards directly in the targeted correction/off-peak contract outputs.

The downstream context correctly keeps D19 thrust, local e/mu/tau, local `R_l`, local `Gamma_l`, local `N_nu`, and local `R_l` alpha_s blocked. The targeted correction and off-peak contracts do not revive those paths, but they mostly focus on hadronic correction/off-peak applicability. A future maintenance pass could add a compact "downstream guards unaffected" field to both machine-readable contract files so this remains locally obvious without consulting branch-status sidecars. This is a documentation suggestion, not a blocker.

## Physics Assessment

The contracts are physically honest. The published ALEPH correction/background quantities from CERN-EP-99-104 are treated as source-traced candidates only, not as active local corrections. The charged-track and calorimeter efficiencies, trigger efficiency, tau/two-photon/Bhabha/muon background statements, and combined systematic/correlation information are not applied to the compact aftercut archive because the local generated-to-selected denominator, official selection equivalence, period/luminosity denominator, and source-specific background labels remain unproven.

The off-peak acceptance contract is also appropriately conservative. Local data span off-peak scan energies, while the local detector-level MC has reconstructed energy metadata only at the peak. The artifact correctly treats EP-99-104 off-peak detector-simulation and weighted peak-MC evidence as official-analysis context, not as an activated local compact-archive correction. The contract requires schema-matched off-peak detector MC or a validated acceptance-versus-energy model with uncertainties and correlations before activation.

The anti-circularity guard is adequate. The reviewed artifacts do not derive luminosity, efficiency, archive fraction, or acceptance corrections from Table 21 agreement or selected-rate ratios. The applicability diagnostic reports large incompatibilities for simple candidate corrections and explicitly keeps those comparisons diagnostic-only. This is the right physics behavior: the observed selected-rate resemblance or disagreement cannot be converted into a correction without denominator and sampling semantics.

Final corrected cross sections and lineshape parameters remain blocked. The correction contract records `quote_final_corrected_cross_sections: false`, `fit_mz_gamma_z_sigma0_had: false`, and no active correction/background component. The off-peak contract records `offpeak_correction_activated: false`, `blocked_for_final_cross_sections: true`, and no final lineshape parameters. The covariance contract confirms that correction/background covariance, the ALEPH Ref. 41 package or equivalent, and the final corrected cross-section covariance remain missing.

The D19/local lepton/R_l/N_nu/alpha_s paths remain blocked in the checked branch context. `d19_thrust_status.json` keeps D19 as `unsupported_downscope_required` and blocks thrust alpha_s, observed thrust, D19-based Phase 4b approval, and Phase 4c thrust. `corrected_scope_branch_status.json` keeps local e/mu/tau, local `R_l`, local `Gamma_l`, local `N_nu`, and local `R_l` alpha_s blocked, with published-input-derived `R_l`, `N_nu`, and alpha_s allowed only as external/reference context. The targeted correction/off-peak contracts do not contradict or reopen those paths.

## Figure Inspection

The targeted correction/background and off-peak contract artifacts contain no embedded figures. The hadronic applicability figure was read as context only; its text explicitly labels the comparison diagnostic and non-final, with no final correction inferred from the plot.

## Process Notes

Repository instructions request subagents with `model: "opus"`, but this spawn interface exposes no model override. I recorded this limitation here and in the session log.

No files outside the requested review/log write scope were modified.
