# Source Validator Session Log

Date: 2026-05-24 UTC

Role: ad-hoc source/provenance validator for targeted Phase 4a hadronic correction/background and off-peak acceptance contract artifacts.

## Process Limitations

- Repository instructions request subagents with `model: "opus"`, but this spawn interface exposes no opus override. This validation was performed in the exposed interface.
- No dedicated Read tool is exposed here. Complete local files were read with shell commands; `rg` was unavailable, so file discovery used `find`.
- Work was restricted to the requested validation output and this session log.

## Files Read

Target artifacts:

- `phase4_inference/4a_expected/outputs/HADRONIC_CORRECTION_CONTRACT.md`
- `phase4_inference/4a_expected/outputs/hadronic_correction_contract.json`
- `phase4_inference/4a_expected/outputs/HADRONIC_OFFPEAK_ACCEPTANCE.md`
- `phase4_inference/4a_expected/outputs/hadronic_offpeak_acceptance.json`

Required context:

- `phase4_inference/src/aleph_ep_99_104_inputs.py`
- `phase4_inference/4a_expected/outputs/aleph_ep_99_104_inputs.json`
- `phase4_inference/input_recovery/outputs/hadronic_correction_candidates_ep_99_104.md`
- `phase4_inference/input_recovery/outputs/hadronic_correction_candidates_ep_99_104.json`
- `phase4_inference/input_recovery/outputs/run_period_source_recovery.md`
- `retrieval_log.md`

Additional provenance context used for local metadata checks:

- `phase4_inference/src/p4a_hadronic_correction_contract.py`
- `phase4_inference/src/p4a_hadronic_offpeak_acceptance.py`
- `phase4_inference/input_recovery/outputs/run_period_local_metadata.json`
- `phase4_inference/input_recovery/outputs/local_recoverability.json`
- `phase4_inference/4a_expected/outputs/hadronic_period_mapping_diagnostics.json`

## Public Source Checks

- Checked the ALEPH CERN-EP-99-104 public PDF at `https://cds.cern.ch/record/396345/files/ep-99-104.pdf` with `curl` piped into `pixi exec --spec poppler pdftotext -layout`.
- Confirmed public PDF support for:
  - trigger efficiency claims;
  - Section 6.2 hadronic MC generation and sample-size context;
  - Section 8.1 off-peak efficiency statement;
  - Table 9 charged-track/calorimeter efficiency, background, and systematic values;
  - Section 8.3 combined-selection correlations;
  - Table 4 energies/luminosities and indicative luminosity rows;
  - Section 13/13.1 fit-tool and energy-spread contract values.
- Checked `https://aleph.web.cern.ch/ALPUB/paper/paper99.html`; target returned HTTP 403 on 2026-05-24, consistent with Ref. 41 remaining unrecovered.
- Reviewed existing recovery links for HEPData and DPHEP context; neither supplies the missing local compact archive denominator/covariance/off-peak acceptance package.

## Local Consistency Checks

Used `pixi run py -` to compare JSON contract values against the source transcription and local metadata artifacts.

Confirmed:

- all correction candidates have `activated_for_local_correction = false`;
- off-peak correction is not activated;
- Table 21/archive-fraction diagnostics are not used for correction or luminosity derivation;
- local off-peak rows remain blocked by `missing_local_offpeak_mc`;
- local MC coverage is peak-only in reconstructed energy metadata;
- source-specific background labels and local generated-to-selected denominator equivalence remain absent.

## Outcome

Wrote:

- `phase4_inference/4a_expected/review/validation/hadronic_correction_offpeak_source_validation_20260524T.md`
- `phase4_inference/logs/source_validator_hadronic_correction_offpeak_20260524T.md`

Verdict: PASS for the targeted preparation-contract source/provenance validation only. No Category A or Category B blockers were found.

