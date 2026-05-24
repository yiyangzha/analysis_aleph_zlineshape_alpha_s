# Physics Review: Hadronic Covariance and ISR Model Contracts

Session: 2026-05-24T11:54Z  
Reviewer: physics reviewer  
Scope: targeted Phase 4a preparation contracts only

## Verdict

PASS for the targeted preparation contracts.

This review does not approve final hadronic cross sections, final
`M_Z`, `Gamma_Z`, `sigma0_had`, local lepton-channel quantities, local
`R_l`, local `N_nu`, local `R_l` alpha_s, D19 thrust, Phase 4b unblinding,
or Phase 4c execution. It only checks whether the covariance and ISR model
contracts honestly reduce blockers to preparation-level artifacts without
opening a final-result path.

## Files Reviewed

- `phase4_inference/4a_expected/outputs/HADRONIC_COVARIANCE_CONTRACT.md`
- `phase4_inference/4a_expected/outputs/hadronic_covariance_contract.json`
- `phase4_inference/4a_expected/outputs/HADRONIC_ISR_MODEL_CONTRACT.md`
- `phase4_inference/4a_expected/outputs/hadronic_isr_model_contract.json`
- `prompt.md`
- `phase4_inference/CLAUDE.md`
- `phase4_inference/4a_expected/outputs/HADRONIC_CONTINUATION.md`
- `phase4_inference/4a_expected/outputs/HADRONIC_PERIOD_MAPPING.md`
- `phase4_inference/input_recovery/outputs/run_period_source_recovery.md`

The targeted contract artifacts contain no figures or PDFs. I inspected the
context diagnostic image
`phase4_inference/4a_expected/outputs/figures/hadronic_period_mapping_archive_fraction.png`;
it supports the written statement that archive-fraction behavior is a
diagnostic hypothesis with large row-to-row spread, not a correction.

## Findings

No Category A or Category B findings.

### C1. Keep the nested blocker history from looking like live activation

The covariance JSON embeds a large historical blocker/recovery payload inside
the `aleph_ref41_full_covariance_package` component. Its current status is
still correctly `missing_required_source`, and the top-level guards are clear,
so this is not a blocker. For readability, a future cleanup could keep the
historical blocker matrix as a referenced provenance artifact rather than a
large nested object in the contract JSON.

## Physics Assessment

The covariance contract is appropriately non-final. It activates only
preparation-level components: selected-count Poisson covariance for archived
hadronic rows, Table 4 luminosity statistical covariance for measured
published-luminosity rows, and Tables 5/7 luminosity systematic period-group
relative covariance. It explicitly keeps the Table 2 beam-energy matrix
inactive because the printed convention is unresolved, keeps Table 9
correction/background covariance missing because local aftercut applicability
is not established, and keeps ALEPH Ref. 41 missing. The JSON top-level flags
`final_fit_unblocked: false` and `no_final_results` are consistent with the
markdown.

No covariance component is improperly promoted to final-fit readiness. The
selected-count covariance is stated to be in selected-event-count units, not a
corrected cross-section covariance. The luminosity matrices are source-level
preparation inputs, not propagated final scan-row covariance. Indicative
luminosity rows remain inactive for final fitting. The final corrected
cross-section covariance remains absent.

The ISR contract is also correctly non-final. It recovers the ALEPH model
requirements: ISR radiator convolution, s-dependent-width Breit-Wigner,
gamma/Z interference and electroweak corrections through ZFITTER 6.10 or a
reviewed equivalent, beam-energy spread treatment, and the full input error
matrix. The contract does not substitute the toy harness for this model. The
toy payload is explicitly `toy_not_fit_authorized`, uses no archived selected
yields, no Table 21 cross sections, no final lineshape parameters, and no
physics-valued cross-section normalization. It is not tuned to data.

Source provenance is adequate for preparation. The artifacts separate
published external inputs from local archived-data counts and from missing
source packages. EP-99-104 is used as the primary source for Table 4,
luminosity/correction candidates, and the Section 13 model contract. Ref. 41,
official run-period mapping, local archive denominator/sampling semantics,
correction applicability, off-peak acceptance, and a maintained
ZFITTER-equivalent implementation all remain explicitly requested.

I found no accidental unblocking of final `M_Z`, `Gamma_Z`, `sigma0_had`,
local lepton channels, local `R_l`, local `N_nu`, local `R_l` alpha_s, or the
D19 path. The context artifacts preserve the corrected scope: D19 thrust is
`unsupported_downscope_required`, four-channel local reproduction remains
blocked by the hadronic-aftercut archive, and published-input-derived
quantities are external/reference-derived only.

## Required Follow-Up Before Any Final Fit

The preparation contracts correctly leave these as blocking requirements:

- ALEPH Ref. 41 or equivalent full covariance/source package.
- Official run-period mapping and local archive denominator/sampling
  semantics.
- Reviewed applicability or replacement of Table 9 correction/background
  inputs for the compact aftercut archive.
- Active beam-energy covariance after resolving the Table 2 convention.
- Off-peak detector correction or acceptance covariance matched to the local
  archive.
- A reviewed ZFITTER/TOPAZ0-equivalent ISR and electroweak implementation.

## Process Notes

Repository instructions request subagents with `model: "opus"`, but this
spawn interface exposes no opus override. That limitation is recorded here
and in the session log. No files outside the requested write scope were
modified.
