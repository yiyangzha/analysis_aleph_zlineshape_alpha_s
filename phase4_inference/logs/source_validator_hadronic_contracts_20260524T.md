# Source Validator Session Log: Hadronic Contracts

Date: 2026-05-24 UTC

Scope:

- Validate source/provenance claims and numerical constants in the targeted
  Phase 4a hadronic covariance and ISR model contract artifacts.
- Write only:
  `phase4_inference/4a_expected/review/validation/hadronic_contracts_source_validation_20260524T.md`
  and
  `phase4_inference/logs/source_validator_hadronic_contracts_20260524T.md`.

Process limitation:

- Repository instructions request subagents with `model: "opus"`, but this
  spawn interface exposes no opus override. This validator therefore records
  the limitation rather than claiming opus execution.

Files read:

- `phase4_inference/4a_expected/outputs/HADRONIC_COVARIANCE_CONTRACT.md`
- `phase4_inference/4a_expected/outputs/hadronic_covariance_contract.json`
- `phase4_inference/4a_expected/outputs/HADRONIC_ISR_MODEL_CONTRACT.md`
- `phase4_inference/4a_expected/outputs/hadronic_isr_model_contract.json`
- `phase4_inference/src/aleph_ep_99_104_inputs.py`
- `phase4_inference/4a_expected/outputs/aleph_ep_99_104_inputs.json`
- `phase4_inference/4a_expected/outputs/hadronic_lineshape_input_table.json`
- `phase4_inference/input_recovery/outputs/run_period_source_recovery.md`
- `phase4_inference/input_recovery/outputs/run_period_source_recovery.json`
- `phase4_inference/input_recovery/outputs/run_period_local_metadata.json`
- `phase4_inference/input_recovery/outputs/unblocking_request.json`
- `retrieval_log.md`
- `phase4_inference/src/p4a_hadronic_covariance_contract.py`
- `phase4_inference/src/p4a_hadronic_isr_model_contract.py`

Environment notes:

- `rg` was unavailable (`/bin/bash: rg: command not found`), so file discovery
  and text search used `find`, `sed`, and `grep`.
- Public PDF source check used:
  `https://cds.cern.ch/record/396345/files/ep-99-104.pdf`.
- The PDF was downloaded to `/tmp/aleph_ep_99_104.pdf` and converted with
  `pixi exec --spec poppler pdftotext -layout` for targeted source checks.

Public-source checks:

- CERN CDS record:
  https://cds.cern.ch/record/396345
- CERN EP-99-104 PDF:
  https://cds.cern.ch/record/396345/files/ep-99-104.pdf
- Ref. 41 printed URL variant:
  `http://alephwww.cern.ch/ALPUB/paper/paper%2099.html`
  redirected to `https://aleph.web.cern.ch/ALPUB/paper/paper%2099.html` and
  returned HTTP 403 on 2026-05-24.
- Ref. 41 no-space HTTPS variant:
  `https://aleph.web.cern.ch/ALPUB/paper/paper99.html`
  returned HTTP 403 on 2026-05-24.

Numerical checks performed:

- Recomputed selected-count covariance diagonal from
  `hadronic_lineshape_input_table.json`: 12 rows, diagonal matched selected
  counts exactly; minimum diagonal 60632, maximum diagonal 932875.
- Recomputed Table 4 luminosity statistical covariance: 25 measured rows,
  maximum absolute difference from JSON was 0; inactive rows were
  `1994:peak-no-sical` and `1995:peak-pre-scan`.
- Recomputed Tables 5 and 7 luminosity systematic period relative covariance:
  row labels matched and maximum absolute difference from JSON was 0.
- Confirmed Table 2 beam-energy matrix status is
  `inactive_ambiguous_source_convention`, with units
  `printed_base_numbers_with_unresolved_MeV^2_superscript_square_convention`
  and `psd_applicable: false`.
- Confirmed correction/background and Ref. 41 components are
  `missing_required_source` with no constructed matrix.
- Confirmed ISR contract has `toy_sanity_only: true`,
  `missing_zfitter_equivalent: true`, `missing_full_covariance: true`,
  `blocked_for_final_fit: true`, `fit_performed: false`, and
  `final_results_quoted: false`.
- Confirmed ISR toy numeric inputs are only dimensionless `1.0` mathematical
  identity constants and the sourced Table 4 energy-grid count.

Classification:

- Category A: none.
- Category B: none.
- Category C: one suggestion to add compact validation/checksum output in
  future contract artifacts.

Outcome:

- PASS for the targeted preparation contracts only.
- This does not approve final results, final fit covariance, or a final
  ISR/electroweak implementation.
