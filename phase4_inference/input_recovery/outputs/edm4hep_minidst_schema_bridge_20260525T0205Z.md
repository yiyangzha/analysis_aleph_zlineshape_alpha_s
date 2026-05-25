# EDM4hep/Mini-DST Schema Bridge Input-Recovery Extension

Session: `20260525T0205Z`  
Date: 2026-05-25 UTC

This is a targeted Phase 4b input-recovery executor extension for Mini-DST/ALPHA/EDM4hep schema-bridge leads that could affect `correction_background_applicability`, `full_generated_to_selected_efficiency`, and `offpeak_acceptance_or_detector_mc`. It is an evidence inventory and blocker-status update only. It does not run Phase 4b 10 percent validation, update analysis-note or PDF files, run fits, derive cross sections, use Table 21 as an input, authorize Phase 4c, or quote final physics results.

## Model Limitation

Repository instructions require all analysis subagents to be spawned with `model: "opus"`. This API session does not expose subagent spawning or opus model selection to the orchestrator. This limitation is recorded explicitly in the plan, session log, this artifact, the JSON artifact, and `experiment_log.md`. It does not soften physics, provenance, authorization, or review standards.

## Executive Verdict

The schema-bridge evidence improves preservation provenance but does not clear any of the three blockers.

| Blocker | Current status | Current passes | Verdict |
| --- | --- | --- | --- |
| `correction_background_applicability` | `candidate_only_not_activated` | `false` | Source-backed Mini-DST/EDM4hep and class 16 context is now inventoried, but no source maps local compact `passes*` flags to the EP-99-104 correction/background denominators or source-specific background categories. |
| `full_generated_to_selected_efficiency` | `still_blocked_near_peak_candidate_only` | `false` | Sources confirm 1994 hadronic MC and generator-level information in the EDM4hep migration context, but no source maps local compact `tgen`/`tgenBefore` fields to the official generated-before denominator across the scan. |
| `offpeak_acceptance_or_detector_mc` | `STILL BLOCKED` | `false` | Sources confirm `/eos/experiment/aleph/EDM4HEP/` as an EDM4hep location and 1994 migrated hadronic MC context, but this environment has no `/eos` or `/cvmfs` access and no schema-matched off-peak detector MC or local aftercut acceptance correction was recovered. |

## Source Manifest

Raw third-party source files were cached only under `/tmp/aleph_edm4hep_minidst_schema_bridge_20260525T0205Z/`. They are not committed to the repository. The committed manifest is the small derived file `phase4_inference/input_recovery/outputs/edm4hep_minidst_schema_bridge_20260525T0205Z/source_manifest.json`.

| Source key | URL | Status | SHA-256 | Raw-cache policy |
| --- | --- | --- | --- | --- |
| `arxiv_2603.15493_pdf` | `https://arxiv.org/pdf/2603.15493` | downloaded PDF; text extractable | `95e3f71ce1f7b41114453db06b69815b39af5abd36477ba3829689d5347fe0ac` | `/tmp` only |
| `arxiv_2603.15493_eprint` | `https://arxiv.org/e-print/2603.15493` | downloaded source tarball; LaTeX extractable | `970deb87f82f25885a22cb524e93fcd1d6ef4b2bb9d0c6457563967e3d43fd9c` | `/tmp` only |
| `cern_rcs_node_3215` | `https://rcs.web.cern.ch/index.php/node/3215` | downloaded HTML | `816029b8fcf9c59f0ab1345f0d4f0e78fe7cd213030318383685ca13d1c7e4c3` | `/tmp` only |
| `indico_1568843_event` | `https://indico.cern.ch/event/1568843/` | downloaded HTML | `7eebe5b3d772067cf8d6f240a7be8b78c6ac65538375af169a698718dceffbcc` | `/tmp` only |
| `indico_1568843_tutorial_pdf` | `https://indico.cern.ch/event/1568843/contributions/6609104/attachments/3111208/5515107/20250728_ALEPHDataTutorial.pdf` | downloaded PDF; text extractable | `ad1ede03b6efab06f5c0fd12f6f6f05091dea0af12a15fa2f4b8a07af7f0f638` | `/tmp` only |
| `cds_805824_record` | `https://cds.cern.ch/record/805824` | downloaded HTML record | `18af2aada267643762c07c9e354f32dee8787fcc2e444d60ca4cd4f77ba9d965` | `/tmp` only |
| `cds_805824_pdf` | `https://cds.cern.ch/record/805824/files/aleph-93-096.pdf` | downloaded scanned PDF; text not extractable here | `3d4836458b05af70eeacae88f07622072939399aa3998014d1c979f72e0b577f` | `/tmp` only |
| `cds_805894_record` | `https://cds.cern.ch/record/805894` | downloaded HTML record | `c9894a8cb302c64602d59d98b3fac0be1f316a97f4ef8fda144bac7b2b2ce27a` | `/tmp` only |
| `cds_805894_pdf` | `https://cds.cern.ch/record/805894/files/aleph-93-026.pdf` | downloaded scanned PDF; text not extractable here | `0ff0ec43a4645c2cd4fd4c88f0f7ebebe0a0f58e2e0c337bac5c23220503792f` | `/tmp` only |
| `ep_99_104_pdf` | `https://cds.cern.ch/record/396345/files/ep-99-104.pdf` | downloaded PDF; text extractable | `d210944a2ef6ea629befcfc082743f3f9debe88848481b1f93cd8991a97e8909` | `/tmp` only |

CDS records 805824 and 805894 identify the official ALEPH Mini-DST user's guide and ALEPH offline-system introduction records, but the downloaded PDFs are scanned/image-style in this environment. They are therefore manifest evidence and pointers to official documentation, not text-extracted proof for field-level activation in this extension.

## Local Access Check

| Path | Status |
| --- | --- |
| `/eos` | absent in this environment |
| `/eos/experiment/aleph/EDM4HEP` | absent in this environment |
| `/cvmfs` | absent in this environment |

No access to the CERN-hosted EDM4hep dataset or CernVM-FS software stack was assumed.

## Source Bridge Inventory

| Topic | Source basis | Finding | Applicability |
| --- | --- | --- | --- |
| Mini-DST source format | arXiv 2603.15493; CDS 805824 record | Mini-DST is the high-level ALEPH analysis format used for most ALEPH analyses and includes tracks, vertices, jets, calorimetric objects, particle identification, and ALEPH particle-flow output. | Provenance only. |
| Run record semantics | arXiv 2603.15493; Indico 1568843 tutorial | Archived ALEPH files contain run records describing run or MC conditions. The tutorial's EDM4hep `RunInformation` collection contains magnet and LCAL/SICAL luminosity fields per event. | Metadata bridge only; not luminosity activation. |
| ALPHA extraction bridge | arXiv 2603.15493; CDS 805894 record | The migration uses a Fortran 77 ALPHA program to loop over BOS banks and write an exchange text file used by the EDM4hep conversion program. | Supports archive-to-EDM4hep bridge, not local compact aftercut denominator equivalence. |
| EDM4hep subset mapping | arXiv 2603.15493 | The ALEPH and EDM4hep data models differ; the conversion keeps the subset with direct correspondence and does not exactly map every available ALEPH bank. | Negative evidence against assuming exact denominator equivalence. |
| Class 16 hadronic criteria | arXiv 2603.15493; Indico 1568843 tutorial | Class 16 is the hadronic event-directory class. The documented criteria require at least five TPC tracks passing impact-parameter and polar-angle cuts, plus selected-track energy above 10 percent of center-of-mass energy. | Selection-validation context only. |
| `ClassBitset` metadata | Indico 1568843 tutorial | The tutorial describes `ClassBitset` as a `UserDataCollection<uint32_t>` encoding event-directory class membership. | Not present in the local compact schema targets inspected here. |
| MC qq sample and metadata | arXiv 2603.15493; Indico 1568843 tutorial | The migrated 1994 context includes hadronic MC, generator-level information, metadata/database support, and validation plots comparing data to qq simulated EDM4hep samples. | Supports 1994 EDM4hep context, not scan-wide local detector-MC coverage. |
| ALPHA-vs-FCCAnalyses validation | arXiv 2603.15493 | Representative 1994 validation reports very small class-selection mismatches, including class 16 mismatches. The paper attributes residual mismatches to ALPHA-side corrections not easily replicated in migrated data and non-identical routines. | Validation context, but negative for exact correction equivalence. |

The source bridge therefore supports a credible preservation and metadata story, but it is not an activation package for the local compact `recons_aftercut` ROOT archive.

## Local Compact Comparison

Metadata-only local inspection used one representative data file and one representative MC file:

- `/sandbox/work/data/LEP1Data1994P1_recons_aftercut-MERGED.root`
- `/sandbox/work/mc/LEP1MC1994_recons_aftercut-001.root`

The detailed table is committed as `phase4_inference/input_recovery/outputs/edm4hep_minidst_schema_bridge_20260525T0205Z/local_compact_branch_comparison.csv`.

| Local item | Finding | Interpretation |
| --- | --- | --- |
| `t` tree in representative 1994 data | Present with `passesAll`, `passesNTupleAfterCut`, `passesLEP1TwoPC`, `RunNo`, `Energy`, `isMC`, and `process`. | Useful local compact metadata; not a source-level proof of official ALEPH denominator semantics. |
| `t` tree in representative 1994 MC | Present with the same target branches. | Useful local compact metadata; not proof of generated-before denominator or correction applicability. |
| `tgen` tree in representative 1994 MC | Present with the same target branches. | Metadata support only; prior generated-efficiency audit keeps `tgen` entry-paired with `t`, not generated-before proof. |
| `tgenBefore` tree in representative 1994 MC | Present with the same target branches. | Metadata support only; prior generated-efficiency audit keeps it as a near-peak generated-before candidate, not scan-wide final efficiency. |
| Local source field `process` | Present in sampled trees. | No recovered source maps it to tau, two-photon, Bhabha, muon, beam-gas, or cosmic background categories required for correction/background activation. |

This extension did not derive corrections from data residuals, selected-count residuals, Table 21, or final cross-section targets.

## What Improved

- Source-backed inventory now connects the Mini-DST/ALPHA/EDM4hep bridge to the current blockers.
- The RCS/Indico lead was resolved to the tutorial PDF, which documents `RunInformation`, `ClassBitset`, EDM4hep collection context, metadata queries, and the 1994 dataset location.
- The arXiv source provides an extractable account of the Mini-DST-to-EDM4hep workflow, class 16 validation, 1994 migrated data, hadronic MC, and the ALPHA-vs-FCCAnalyses mismatch caveat.
- Local compact branch presence was checked directly at metadata level for the requested fields.

## What Remains Unproven

- No source-supported one-to-one mapping from local compact `passesAll`, `passesNTupleAfterCut`, or `passesLEP1TwoPC` to the official EP-99-104 charged-track or calorimeter selection denominators.
- No local source-specific background categories, yields, uncertainties, or covariance mapped to the local compact denominator.
- No source-supported mapping from local compact `tgen` or `tgenBefore` to the official generated-before denominator for the full scan.
- No scan-wide local detector-level MC coverage was recovered; the accessible local MC remains the previously audited 1994 near-peak compact MC.
- No local `/eos` or `/cvmfs` access exists in this environment, so the official EDM4hep area and database could not be inspected directly.
- The scanned CDS PDFs require OCR or another primary-source reading route before they can provide field-level evidence beyond their record metadata.

## Authorization And Guard Status

All authorization flags are false.

| Guard | Value |
| --- | --- |
| `table21_validation_only` | `true` |
| `table21_used_for_tuning` | `false` |
| `table21_used_for_calibration` | `false` |
| `table21_used_for_luminosity_mapping` | `false` |
| `table21_used_for_efficiency_or_correction_choice` | `false` |
| `table21_used_for_covariance_construction` | `false` |
| `table21_used_for_benchmark` | `false` |
| `table21_used_for_fit_input` | `false` |
| `phase4b_execution_authorized` | `false` |
| `phase4b_10_percent_validation_authorized` | `false` |
| `ten_percent_validation_executed` | `false` |
| `analysis_note_updated` | `false` |
| `pdf_updated` | `false` |
| `human_gate_package_ready` | `false` |
| `phase4b_human_gate_authorized` | `false` |
| `phase4c_authorized` | `false` |
| `full_unblinding_authorized` | `false` |
| `full_unblinding_performed` | `false` |
| `final_results_authorized` | `false` |
| `cross_sections_authorized` | `false` |
| `cross_sections_derived` | `false` |
| `fits_authorized` | `false` |
| `local_fit_executed` | `false` |
| `local_R_l_authorized` | `false` |
| `local_Gamma_l_authorized` | `false` |
| `local_N_nu_authorized` | `false` |
| `local_alpha_s_authorized` | `false` |
| `alpha_s_authorized` | `false` |
| `event_shape_thrust_path_authorized` | `false` |

Allowed provenance labels remain exactly `measured_from_archived_data`, `measured_from_MC`, `published_external_input`, and `theory_input`. Labels used by this extension are `measured_from_archived_data`, `measured_from_MC`, and `published_external_input`.

## Machine-Readable Output

- `phase4_inference/input_recovery/outputs/edm4hep_minidst_schema_bridge_20260525T0205Z.json`
- `phase4_inference/input_recovery/outputs/edm4hep_minidst_schema_bridge_20260525T0205Z/source_manifest.json`
- `phase4_inference/input_recovery/outputs/edm4hep_minidst_schema_bridge_20260525T0205Z/source_bridge_inventory.json`
- `phase4_inference/input_recovery/outputs/edm4hep_minidst_schema_bridge_20260525T0205Z/source_bridge_inventory.csv`
- `phase4_inference/input_recovery/outputs/edm4hep_minidst_schema_bridge_20260525T0205Z/local_compact_branch_metadata.json`
- `phase4_inference/input_recovery/outputs/edm4hep_minidst_schema_bridge_20260525T0205Z/local_compact_branch_comparison.csv`
- `phase4_inference/input_recovery/outputs/edm4hep_minidst_schema_bridge_20260525T0205Z/json_guard_report.json`
