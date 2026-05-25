# Period/Luminosity Mapping Extension

Date: 2026-05-25 UTC  
Session: `period_luminosity_mapping_extension_20260525T0145Z`

## Executive Status

`blocked_exact_mapping_not_recovered`

This targeted Phase 4b input-recovery extension made a new source/local audit
attempt for the blocker
`exact_local_period_and_luminosity_denominator_mapping`. It found one useful
new preservation source, the 8th FCC Physics Workshop ALEPH-to-EDM4hep deck,
and added a metadata-only overlap diagnostic for source-mentioned 1995 run
subsets. It did not recover an official or source-supported exact mapping from
local compact ALEPH ROOT file name, `RunNo`, year, and `Energy` metadata to
ALEPH EP-99-104 Table 4 rows and luminosity denominators.

Current blocker verdict:

- `exact_local_period_and_luminosity_denominator_mapping.current_status =
  "blocked_exact_mapping_not_recovered"`
- `exact_local_period_and_luminosity_denominator_mapping.current_passes =
  false`

No Phase 4b 10 percent validation was run. No analysis-note, PDF, local fit,
cross section, final hadronic lineshape result, local lepton result, local
`R_l`, local `Gamma_l`, local `N_nu`, local `alpha_s`, event-shape/thrust
result, or final result was produced or authorized.

## Process Limitations

- Repository instructions require analysis subagents to use `model: "opus"`.
  This API exposes no opus or subagent-spawning interface to this executor, so
  this session cannot claim opus-subagent compliance. This limitation does not
  soften the blocker standard.
- This interface exposes no dedicated Read tool. Required context was inspected
  with non-mutating full-file shell reads for small/medium files and
  Pixi-managed full-file JSON loading/summarization for large JSON files.
- `rg` is not installed in this environment, so file discovery used `find`.
- No LEP RAG/corpus MCP interface was exposed in this session; primary-source
  searching used web/source downloads and local PDF text extraction.

## Source Search Summary

Raw third-party source PDFs were cached outside the repository at
`/tmp/aleph_period_lumi_20260525T0145Z`. Only small derived diagnostics and
the source manifest were written in the repo.

| Source | URL | SHA-256 | Evidence status |
| --- | --- | --- | --- |
| ALEPH EP-99-104 | <https://cds.cern.ch/record/396345/files/ep-99-104.pdf> | `d210944a2ef6ea629befcfc082743f3f9debe88848481b1f93cd8991a97e8909` | Defines Table 4 period labels, luminosity-weighted energies, luminosities, and notes. Does not provide local compact ROOT file mapping or `RunNo` boundaries. |
| ALEPH 93-026 ALPHA/LOOK User Guide | <https://cds.cern.ch/record/805894/files/aleph-93-026.pdf> | `0ff0ec43a4645c2cd4fd4c88f0f7ebebe0a0f58e2e0c337bac5c23220503792f` | CERN CDS indexed text provides Mini-DST/LOOK run-record and bank context, including luminosity-related bank names, but this pass recovered no exact compact ROOT to EP-99-104 Table 4 denominator map. Local PDF text extraction produced only page breaks. |
| ALEPH 95-105 SEV User Guide | <https://cds.cern.ch/record/806212/files/aleph-95-105.pdf> | `b8237fe85608b2fec0c674c5a67ffaf53e67df24480d017df19c9ee0d9dc0134` | Required source audited. Local `pdftotext` extraction found only page breaks; no machine-readable exact period/luminosity mapping evidence was recovered. |
| DPHEP 2024 ALEPH2EDM4hep | <https://indico.cern.ch/event/1432766/contributions/6096160/attachments/2939068/5162972/ALEPH2EDM4hep_DPHEP.pdf> | `e746c20c70146672527090dddaf6993c672dd680da47c6e876116808a41b7f3c` | Provides Mini-DST preservation context and source-mentioned 1995 subset run ranges/counts. Not a compact ROOT to Table 4 denominator map. |
| FCC Physics Workshop 2025 ALEPH2EDM4hep | <https://indico.cern.ch/event/1439509/contributions/6289561/attachments/2996270/5278840/ALEPH2EDM4hep.pdf> | `c07f0bb7db889187ff8cfdbe4e2c4342c7cbafdfc585cab57b5e589cef3f820f` | Newly audited source. Confirms Mini-DST format/run-record context, the 1995 CLASS 16 subset, and that fill/run/luminosity/detector-status metadata migration remains future work. Not a compact ROOT to Table 4 denominator map. |

Full source manifest:
`phase4_inference/input_recovery/outputs/period_luminosity_mapping_20260525T0145Z/source_manifest.json`.

## New Source Findings

The 2025 FCC Physics Workshop ALEPH-to-EDM4hep deck adds preservation context
relative to the prior `20260524T224955Z` extension:

- It describes Mini-DST as a reduced format created from DST and states that
  Mini-DST has one run record per run and at least one event record per run.
- It reports LEP1 Mini-DST availability on EOS and summarizes ALEPH Mini-DST
  contents such as tracks, vertices, calorimetric objects, energy flow,
  detector status, and trigger information.
- It repeats the 1995 CLASS 16 hadronic example for runs `37223-37230` and
  `37272-37275`, about `34327` events before the displayed CLASS 16 selection,
  `6230` selected events, and a luminosity context of about `204.2 nb^-1`.
- It gives the example Mini-DST file
  `/eos/experiment/aleph/LEP1/DATA/MINI/1995/Y15223.44.AL`.
- It says migration of metadata such as fill, run, luminosity, and detector
  status to a modern backend remains work ahead.

These facts support the existence of rich Mini-DST run/luminosity metadata in
the preservation domain. They do not prove that the local compact
`LEP1Data*_recons_aftercut-MERGED.root` files preserve the same run records,
do not provide official EP-99-104 Table 4 run boundaries, do not define local
archive sampling or skim semantics, and do not map the local compact files to
published luminosity denominators.

The DPHEP 2024 source also provides a 1995 subset near 89 GeV, runs
`37202-37211`, with `57069` events before the displayed simple selection,
`4606` selected CLASS 16 events, and a luminosity context of about
`471.6 nb^-1`. This was used only as a local overlap diagnostic.

ALEPH EP-99-104 remains the authoritative source for Table 4 period labels and
published luminosities. It explicitly states that the 1994 `peak-no-sical` and
1995 `peak-pre-scan` luminosities are indicative values estimated from
selected hadronic events. Those rows therefore cannot be activated as
non-circular local luminosity denominators without an additional source that
maps the local compact archive to the official treatment.

## Local Metadata Diagnostic

The local diagnostic loaded only `RunNo`, `Energy`, `passesAll`, and `year`
from `/sandbox/work/data/LEP1Data1995_recons_aftercut-MERGED.root`. This is a
metadata/grouping check only.

| Source-mentioned subset | Source run ranges | Local entries in ranges | Local `passesAll` in ranges | Source context events | Source context selected | Local energy range GeV | Status |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| DPHEP 2024 89 GeV subset | `37202-37211` | 3554 | 3380 | 57069 | 4606 | 89.429001-89.442001 | `candidate_only_not_activated` |
| DPHEP/FCC 2024/2025 91 GeV subset | `37223-37230`, `37272-37275` | 4722 | 4452 | 34327 | 6230 | 91.265999-91.277000 | `candidate_only_not_activated` |

Derived local diagnostics:

- `phase4_inference/input_recovery/outputs/period_luminosity_mapping_20260525T0145Z/source_run_overlap_diagnostics.json`
- `phase4_inference/input_recovery/outputs/period_luminosity_mapping_20260525T0145Z/source_run_overlap_summary.csv`

Interpretation: the local compact ROOT `RunNo` branch shares identifiers with
source-mentioned ALEPH Mini-DST subset run ranges. The local compact counts do
not match the source subset counts, and the sources do not state a conversion
from local compact ROOT files to Mini-DST files, official run records, Table 4
period rows, luminosity denominators, archive fractions, or selection
contracts. This is namespace-overlap evidence only.

## Comparison To Prior `20260524T224955Z` Findings

What is new:

- Added the 2025 FCC Physics Workshop preservation deck as a newly audited
  credible source.
- Added the explicit Mini-DST run-record context from the 2025 deck.
- Added a local overlap diagnostic for the DPHEP 2024 89 GeV source-mentioned
  run range `37202-37211`.
- Added a source manifest with source cache paths, checksums, extraction
  status, and evidence verdicts.

What remains unproven:

- Official run boundaries for every local 1992-1995 EP-99-104 Table 4 row.
- Mapping from local compact ROOT file names to official Table 4 period labels.
- Mapping from local compact `RunNo`, year, and `Energy` values to official
  luminosity denominators.
- Treatment of local events that nearest-energy diagnostics assign to
  `1994:peak-no-sical` and `1995:peak-pre-scan`.
- Compact archive sampling, skim, or prescale semantics.
- Global proof that DPHEP/FCC Mini-DST run identifiers convert exactly to the
  local compact ROOT `RunNo` namespace and denominator rows.

## Blocker Evaluation

| Required proof | Recovered? | Status |
| --- | --- | --- |
| Official run boundaries for all local Table 4 rows | no | `blocked_exact_mapping_not_recovered` |
| Local compact filename to Table 4 period mapping | no | `blocked_exact_mapping_not_recovered` |
| Local `RunNo` to luminosity-denominator mapping | no | `blocked_exact_mapping_not_recovered` |
| Local archive sampling/prescale/skim semantics | no | `blocked_exact_mapping_not_recovered` |
| Non-circular activation of published luminosities for local compact archive | no | `blocked_exact_mapping_not_recovered` |
| DPHEP/FCC source-mentioned run subset overlap in local compact 1995 file | yes | `candidate_only_not_activated` |
| Same-year nearest-energy candidate map | yes | `candidate_only_not_activated` |

## Authorization And Table 21 Policy

All authorization flags remain false.

| Flag | Value |
| --- | --- |
| `phase4b_execution_authorized` | `false` |
| `phase4b_10_percent_validation_authorized` | `false` |
| `ten_percent_validation_executed` | `false` |
| `analysis_note_update_authorized` | `false` |
| `pdf_update_authorized` | `false` |
| `human_gate_package_ready` | `false` |
| `phase4c_authorized` | `false` |
| `full_unblinding_authorized` | `false` |
| `full_unblinding_performed` | `false` |
| `local_fit_executed` | `false` |
| `final_results_authorized` | `false` |
| `cross_sections_derived` | `false` |
| `event_shape_thrust_path_authorized` | `false` |
| `local_lepton_results_authorized` | `false` |
| `local_R_l_authorized` | `false` |
| `local_Gamma_l_authorized` | `false` |
| `local_N_nu_authorized` | `false` |
| `local_alpha_s_authorized` | `false` |
| `alpha_s_authorized` | `false` |

ALEPH EP-99-104 Table 21 remains validation-only. It was not used for tuning,
calibration, luminosity mapping, efficiency or correction choice, covariance
construction, benchmark selection, or fit input.

Allowed provenance labels remain exactly:

- `measured_from_archived_data`
- `measured_from_MC`
- `published_external_input`
- `theory_input`

## Conclusion

The source inventory improved, especially through the 2025 FCC preservation
deck and the explicit source manifest. The exact local period and
luminosity-denominator mapping blocker is still not resolved. The hadronic-only
measurement path remains blocked before Phase 4b execution and before any
unblinding, fit, cross-section, or alpha-s result.

## Self-Check

- Pixi-managed JSON guard:
  `phase4_inference/input_recovery/outputs/period_luminosity_mapping_20260525T0145Z/json_guard_report.json`
- Guard result: `passes=true`
- `git diff --check`: passed

Machine-readable sidecar:
`phase4_inference/input_recovery/outputs/period_luminosity_mapping_extension_20260525T0145Z.json`.
