# Source Validation: Hadronic Covariance and ISR Contracts

Date: 2026-05-24 UTC

Artifacts validated:

- `phase4_inference/4a_expected/outputs/HADRONIC_COVARIANCE_CONTRACT.md`
- `phase4_inference/4a_expected/outputs/hadronic_covariance_contract.json`
- `phase4_inference/4a_expected/outputs/HADRONIC_ISR_MODEL_CONTRACT.md`
- `phase4_inference/4a_expected/outputs/hadronic_isr_model_contract.json`

## Verdict

PASS for these targeted Phase 4a preparation contracts.

This validation does not approve final results, does not approve a final fit
covariance, and does not approve a final ISR/electroweak model
implementation. It only checks whether the preparation contracts are honest
about source support, missing inputs, and inactive conventions.

## Findings

### Category A

None.

No unsupported final-fit covariance, fake ZFITTER/radiator precision, or
source overclaim was found. The contracts keep the final fit blocked and keep
the ambiguous/missing source items inactive.

### Category B

None.

### Category C

- Consider adding the validation command output or a small checksum record to
  future contract artifacts. The present artifacts are source-traceable without
  it, but a compact audit trail would make revalidation faster.

## Source Checks

The public primary source checked was the ALEPH final Z-resonance paper,
CERN-EP-99-104 / EPJ C 14 (2000) 1-50:
https://cds.cern.ch/record/396345 and
https://cds.cern.ch/record/396345/files/ep-99-104.pdf.

The EP-99-104 PDF supports the fit-contract claims used by the ISR contract:

- Section 13 defines the ISR convolution of the electroweak cross section with
  a radiator function and ties `s_min` to the Monte Carlo acceptance
  generation bound.
- Section 13 gives the improved-Born, s-dependent-width Breit-Wigner
  convention, including photon exchange and gamma/Z interference terms.
- Section 13.1 states the fit used ZFITTER 6.10 and was cross-checked with
  TOPAZ0 4.4 and MIZA.
- Section 13.1 lists the input error matrix components: statistical,
  experimental systematic, luminosity, LEP beam energy, small-angle Bhabha
  theory, and wide-angle Bhabha t-channel theory uncertainties.
- Section 13.1.1 supports the energy-spread constants used in the contract:
  a 0.16% cross-section change at the Z mass and about a 5 MeV decrease in
  the total Z width.

The EP-99-104 PDF supports the covariance/correction source inventory:

- Table 2 is a centre-of-mass-energy covariance matrix, but the local
  transcription preserves the printed superscript-square convention. The
  contract correctly keeps this matrix inactive and does not turn it into an
  active numerical beam-energy covariance.
- Table 4 provides 27 official data-sample rows with luminosity-weighted
  energies, luminosities, and luminosity statistical errors where applicable.
  It also identifies `1994:peak-no-sical` and `1995:peak-pre-scan` as
  indicative luminosity rows estimated from selected hadrons. The contract
  correctly excludes those two rows from the active luminosity-statistical
  covariance.
- Tables 5 and 7 support the luminosity systematic period relative covariance.
  Table 6 is transcribed as context but is not overused as an activated final
  covariance source.
- Table 9 supports the hadronic efficiency, background, systematic, overlap,
  and correlation candidates. The contract correctly labels them as candidates
  only because local compact-aftercut applicability and covariance propagation
  are not established.
- Section 12 states that the full cross-section/asymmetry measurements with
  systematic errors and correlation matrices are available in Ref. 41. Ref. 41
  remains unrecovered locally and publicly in this pass, so the contract
  correctly keeps the full covariance package missing.

Ref. 41 was checked through the printed ALEPH URL variants. On 2026-05-24,
`http://alephwww.cern.ch/ALPUB/paper/paper%2099.html` redirected to
`https://aleph.web.cern.ch/ALPUB/paper/paper%2099.html`, which returned HTTP
403. `https://aleph.web.cern.ch/ALPUB/paper/paper99.html` also returned HTTP
403. This supports the contract status `not_recovered`, not an active source.

## Numerical Provenance Checks

The machine-readable covariance contract was cross-checked against
`aleph_ep_99_104_inputs.json`, `hadronic_lineshape_input_table.json`, and the
local run-period recovery artifacts.

| Component | Check | Result |
| --- | --- | --- |
| `archived_selected_count_statistical_covariance` | Diagonal entries equal selected counts for the 12 local rows with nonzero selected-count assignments. | PASS |
| `table4_luminosity_statistical_covariance` | 25 active measured rows; variances equal `(L * stat_per_mil / 1000)^2`; indicative rows excluded. | PASS |
| `table5_7_luminosity_systematic_period_relative_covariance` | Relative sigmas from Table 5 total errors times `1e-5`; correlations from Table 7; reconstructed matrix matches JSON. | PASS |
| `table2_beam_energy_printed_base_matrix` | Matrix matches printed base numbers, remains `inactive_ambiguous_source_convention`, and PSD is not evaluated as an active covariance. | PASS |
| `hadronic_correction_background_covariance` | Table 9 candidates present, but matrix status is `not_constructed_missing_required_source`. | PASS |
| `aleph_ref41_full_covariance_package` | Ref. 41 pointer retained with `retrieval_status: not_recovered`; no matrix constructed. | PASS |

The ISR contract's toy payload was also checked:

- It uses the Table 4 energy grid only as a sourced grid count.
- The only toy numeric constants are `1.0` dimensionless identity values for a
  constant-function and delta-radiator limiting check.
- It explicitly records no local archived data yields, no published Table 21
  cross sections, and no final lineshape parameters.
- It keeps `missing_zfitter_equivalent`, `missing_full_covariance`, and
  `blocked_for_final_fit` true.

These toy constants are acceptable because they are mathematical identity
inputs for software sanity checks, not physics constants or claimed ALEPH
radiator precision.

## Process Notes

The repository instructions request subagents with `model: "opus"`, but this
spawn interface exposes no opus override. This limitation is recorded here and
in the session log.

`rg` is not installed in this environment, so standard shell listing and
targeted full-file reads were used instead. Public-source checks used the CERN
CDS PDF and direct HTTP header checks for the missing Ref. 41 URL variants.
