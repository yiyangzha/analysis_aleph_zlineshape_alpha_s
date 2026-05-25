# Ref. 41 Covariance Package Recovery Extension

Date: 2026-05-25 UTC  
Session: `executor_ref41_covariance_package_recovery_20260525T`  
Scope: targeted Phase 4b input-recovery executor extension for
`full_fit_covariance`.

## Executive Status

`ref41_published_fit_and_input_correlation_package_recovered_local_covariance_not_constructable`

The exact CERN CDS lead for Ref. 41 was followed successfully. CDS record
647436 and its attached Ref. 41 files were retrieved into a documented `/tmp`
cache, and small derived table/manifest/summary artifacts were written under
`phase4_inference/input_recovery/outputs/ref41_covariance_package_20260525T/`.
The recovered package is CERN-ALEPH-99-086 / CERN-ALEPH-PHYSIC-99-033,
also printed in the note as ALEPH-99/086 / PHYSIC-99/033.

This is a real evidence improvement over the prior
`bibliographic_source_existence_only` status. The package contains published
external line-shape and lepton forward-backward asymmetry input data,
systematic-error correlation matrices, final published fit results, and final
published fit correlation matrices. Compact ZFITTER 6.23 fit-result tables and
their covariance matrices have been conservatively transcribed or derived from
the published total errors and correlations.

The blocker still does not pass. The recovered material is a published
external covariance/input package, not a reviewed local compact-archive
covariance for a non-circular hadronic lineshape likelihood. Exact local
period/luminosity mapping, correction/background applicability, off-peak
acceptance or detector-MC applicability, and final local corrected-row
covariance construction remain unresolved.

No Phase 4b 10 percent validation was run. No analysis-note markdown, TeX, or
PDF was updated. No cross sections, final fits, event-shape/thrust result,
local lepton result, local `R_l`, local `Gamma_l`, local `N_nu`, local
alpha_s, or final alpha_s result was produced or authorized.

## Process Limitations

- Repository instructions require analysis subagents to use `model: "opus"`,
  but this API does not expose opus to the orchestrator/executor surface. This
  execution cannot claim opus compliance. Standards were not softened because
  of this limitation.
- Fixer limitation for review iteration B1: repository instructions require
  `model: "opus"`, but this API still does not expose opus to the
  orchestrator/fixer surface. This fixer cannot claim opus compliance, and
  standards were not softened because of this limitation.
- This interface exposes no Claude Read tool. Context inspection used
  non-mutating full-file shell fallbacks and pixi-managed Python for
  structured checks. `rg` is also unavailable locally.
- The requested rollup markdown path exists. The exact requested rollup JSON
  path without `outputs/results/` does not exist; the available machine-readable
  rollup used here is
  `phase4_inference/4b_partial/outputs/results/phase4b_input_recovery_readiness_rollup_20260525T001341Z.json`.
- No commit was made.

## Source Manifest

Raw third-party files were not placed in the repository. They were downloaded
to `/tmp/ref41_covariance_package_20260525T`; full extracted text/page JSON
derivatives are not repo outputs. Committed outputs are limited to compact
derived tables, inventories, manifests, and summaries. The compact non-repo
cache manifest is
`phase4_inference/input_recovery/outputs/ref41_covariance_package_20260525T/ref41_extracted_cache_manifest_20260525T.json`.

| File | URL | HTTP | Bytes | SHA256 |
| --- | --- | --- | ---: | --- |
| `cds_record.html` | `https://cds.cern.ch/record/647436` | 200 | 20676 | `e374f2170cba951cc55a8bac3df897af3a5f8b99848437570250da44b61e938a` |
| `ewnote.ps.gz` | `https://cds.cern.ch/record/647436/files/ewnote.ps.gz?version=1` | 200 | 80518 | `1a8c820114d38c2c90362f66feaa6b1f323c49319f034803f4b0a65ef70cd622` |
| `ewnote1.ps.gz` | `https://cds.cern.ch/record/647436/files/ewnote1.ps.gz?version=1` | 200 | 67744 | `6c980c4dd2c9af0daefd177f1152cb4d603bdba5d8fc8f4c3a9c3cfc8f322fef` |
| `ewnote.txt` | `https://cds.cern.ch/record/647436/files/ewnote.txt?version=1` | 200 | 482 | `9d05d907c8fb694f363adf3c9d71a8e1aa791a9680368f538b01523f002f5ab4` |
| `ewnote1.txt` | `https://cds.cern.ch/record/647436/files/ewnote1.txt?version=1` | 200 | 433 | `5e9bb5e5816804af0c14ca72ac1b0618385dc8f1a0725dd611436c0e88f17b66` |
| `xafits.ps.gz` | `https://cds.cern.ch/record/647419/files/xafits.ps.gz?version=1` | 200 | 212678 | `462697b771caa401eb6bcb7df3c48854f516e9811d9183ff2effa3949c66c8c6` |

The auxiliary `xafits.ps.gz` source is CERN-ALEPH-99-043 /
CERN-ALEPH-PHYSIC-99-021 context. It was extracted only as a cross-check and
was not substituted for Ref. 41.

## Extraction Method And Quality

- CDS downloads used `curl` into `/tmp`.
- Gzip integrity checks passed for `ewnote.ps.gz`, `ewnote1.ps.gz`, and
  `xafits.ps.gz`.
- `ps2ascii` and Ghostscript were unavailable in this environment, so
  PostScript text was extracted with a pixi-managed Python literal-string
  extractor. This is adequate for text inventory and compact manual
  transcription, but it is not a layout-preserving OCR certification.
- Compact fit-result tables and correlations on the ZFITTER 6.23 pages were
  manually verified against extracted text before writing CSV files.
- Full extracted text/page JSON files are not committed. The full text cache
  references point outside the repository under
  `/tmp/ref41_covariance_package_20260525T`; page JSON must remain in `/tmp`
  or another non-repository cache if regenerated.
- Large line-shape input and systematic-correlation matrices are inventoried
  but not activated as final covariance inputs; their full row layout still
  needs independent validation before numerical use.

## Recovered Inventory

| Source | Pages | Recovered content | Machine-readable status |
| --- | --- | --- | --- |
| `ewnote.ps.gz` | 1-3 | Full line-shape and lepton forward-backward asymmetry input data, with statistical/systematic errors and energy-spread correction convention. | Extracted text only; row tables visible but not layout-certified. |
| `ewnote.ps.gz` | 4-6 | Systematic-error correlation matrices for hadron, electron, muon, and tau cross sections, inter-lepton systematic correlations, and electron cross-section/asymmetry correlations. | Inventory only for large matrices; not activated. |
| `ewnote.ps.gz` | 7 | Electron sigma/A_FB common-error correlations and updated systematic-error breakdown. | Partial CSV transcription for the compact systematic-breakdown table. |
| `ewnote.ps.gz` | 8 | ZFITTER 6.23 9-parameter and 5-parameter fit results and correlation matrices. | CSV transcriptions plus covariance matrices derived from published total errors and correlations. |
| `ewnote.ps.gz` | 9 | Energy calibration signed square-root covariance entries. | Partial CSV transcription of visible entries; source convention is signed square root of covariance. |
| `ewnote1.ps.gz` | 1-9 | August 1999 ZFITTER 6.10 version of the same package class. | Extracted text for cross-check only. |
| `xafits.ps.gz` | all | Auxiliary ALEPH 99-043 fit-method and older line-shape/asymmetry source. | Extracted text for cross-check only; not substituted for Ref. 41. |

Derived files are listed in
`phase4_inference/input_recovery/outputs/ref41_covariance_package_20260525T/source_manifest.json`
and mirrored in the JSON artifact. Full extracted text/page JSON files are not
listed as derived repo outputs.

## Blocker Criteria Comparison

| Criterion | Evidence from Ref. 41 recovery | Pass for local `full_fit_covariance`? |
| --- | --- | --- |
| Final fit covariance | The note provides published 9-parameter and 5-parameter ZFITTER 6.23 final fit correlations and total errors, sufficient to derive published external fit covariances. | No. This is published-fit covariance, not local compact-archive likelihood covariance. |
| Cross-section/asymmetry covariance | The note states and shows the full set of input data, systematic errors, and correlation matrices. | No. This is not yet a validated machine-readable covariance for the accepted local corrected rows. |
| Systematic correlations | Present for published external line-shape/asymmetry inputs. | No for activation; large matrices need layout validation and local-row mapping. |
| Row definitions and units | Present for the published tables, including fit-result units and signed square-root covariance convention for energy-related entries. | No for local mapping; local compact row semantics remain unresolved. |
| Local compact archive covariance | Not provided. | No. |
| Exact local period/luminosity mapping | Not provided. | No. |
| Non-circular hadronic likelihood input | Not established. | No. |

## Table 21 Anti-Circularity

EP-99-104 Table 21 is validation-only. It was not used for tuning,
calibration, luminosity mapping, efficiency/correction choice, covariance
construction, or fit input. No selected-count residuals, archive fractions, or
published final lineshape values were used to infer luminosity, corrections,
efficiency, or covariance.

## Authorization Status

All authorization flags remain false.

| Flag | Value |
| --- | --- |
| `phase4b_execution_authorized` | `false` |
| `phase4b_10_percent_validation_authorized` | `false` |
| `ten_percent_validation_executed` | `false` |
| `analysis_note_update_authorized` | `false` |
| `analysis_note_updated` | `false` |
| `pdf_update_authorized` | `false` |
| `pdf_updated` | `false` |
| `human_gate_authorized` | `false` |
| `human_gate_package_ready` | `false` |
| `phase4b_human_gate_authorized` | `false` |
| `phase4c_authorized` | `false` |
| `full_unblinding_authorized` | `false` |
| `full_unblinding_performed` | `false` |
| `final_results_authorized` | `false` |
| `final_hadronic_lineshape_results_authorized` | `false` |
| `final_physics_results_quoted` | `false` |
| `cross_sections_authorized` | `false` |
| `cross_sections_derived` | `false` |
| `fits_authorized` | `false` |
| `final_fits_authorized` | `false` |
| `local_fit_executed` | `false` |
| `event_shape_measurement_path_open` | `false` |
| `thrust_path_open` | `false` |
| `local_lepton_results_authorized` | `false` |
| `local_R_l_authorized` | `false` |
| `local_Gamma_l_authorized` | `false` |
| `local_N_nu_authorized` | `false` |
| `local_R_l_Gamma_l_N_nu_authorized` | `false` |
| `local_R_l_N_nu_authorized` | `false` |
| `local_alpha_s_authorized` | `false` |
| `alpha_s_authorized` | `false` |
| `final_alpha_s_authorized` | `false` |

## Provenance Labels

Allowed provenance labels remain exactly:
`measured_from_archived_data`, `measured_from_MC`,
`published_external_input`, and `theory_input`.

This extension uses only `published_external_input` for the recovered CDS
materials and `measured_from_archived_data` for the still-unresolved local
compact archive status inherited from prior blocker artifacts.

## Blocker Verdict

`full_fit_covariance.current_status =
"ref41_published_fit_and_input_correlation_package_recovered_local_covariance_not_constructable"`

`full_fit_covariance.current_passes = false`

The status improves because the actual Ref. 41 package is now recovered, not
merely bibliographically identified. It still cannot pass because the full
contract requires a usable, reviewed, non-circular covariance for local
corrected hadronic lineshape rows. Ref. 41 gives published external fit and
input covariance material; it does not by itself solve local period/luminosity
mapping, correction/background applicability, off-peak acceptance, or local
archive covariance construction.

## Machine-Readable Outputs

- `phase4_inference/input_recovery/outputs/ref41_covariance_package_recovery_20260525T.json`
- `phase4_inference/input_recovery/outputs/ref41_covariance_package_20260525T/source_manifest.json`
- `phase4_inference/input_recovery/outputs/ref41_covariance_package_20260525T/ref41_extracted_cache_manifest_20260525T.json`
- `phase4_inference/input_recovery/outputs/ref41_covariance_package_20260525T/recovered_table_matrix_inventory.{csv,json}`
- `phase4_inference/input_recovery/outputs/ref41_covariance_package_20260525T/ref41_zfitter623_9_parameter_fit_results.csv`
- `phase4_inference/input_recovery/outputs/ref41_covariance_package_20260525T/ref41_zfitter623_9_parameter_correlation.csv`
- `phase4_inference/input_recovery/outputs/ref41_covariance_package_20260525T/ref41_zfitter623_9_parameter_covariance_derived.csv`
- `phase4_inference/input_recovery/outputs/ref41_covariance_package_20260525T/ref41_zfitter623_5_parameter_fit_results.csv`
- `phase4_inference/input_recovery/outputs/ref41_covariance_package_20260525T/ref41_zfitter623_5_parameter_correlation.csv`
- `phase4_inference/input_recovery/outputs/ref41_covariance_package_20260525T/ref41_zfitter623_5_parameter_covariance_derived.csv`
- `phase4_inference/input_recovery/outputs/ref41_covariance_package_20260525T/ref41_table1_systematic_breakdown_zfitter623.csv`
- `phase4_inference/input_recovery/outputs/ref41_covariance_package_20260525T/ref41_table2_energy_errors_signed_sqrt_covariance.csv`

Full extracted text/page JSON files for `ewnote.ps`, `ewnote1.ps`, and
`xafits.ps` are intentionally excluded from the committed machine-readable
repo outputs. The six full extraction files identified by review were removed
from git tracking; only `/tmp` or external-cache references may be retained for
that material.
