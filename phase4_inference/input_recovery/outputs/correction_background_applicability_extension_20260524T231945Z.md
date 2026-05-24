# Correction/Background Applicability Source Extension

Date: 2026-05-24 UTC
Session: `correction_background_applicability_extension_20260524T231945Z`

## Executive Status

`candidate_only_not_activated`

This targeted Phase 4b source/local-semantics extension found no evidence that
advances `correction_background_applicability` beyond
`candidate_only_not_activated`. ALEPH EP-99-104 Table 9 remains a valid
published source for official ALEPH hadronic correction and background
candidates. The DPHEP/FCC CLAS 16 material remains useful preservation and
subset-validation context. The local compact flags remain useful metadata.
None of these sources proves denominator equivalence or source-specific
background applicability for the local compact aftercut archive.

The blocker
`correction_background_applicability.current_passes=false`. No Phase 4b 10
percent validation was run, and no analysis-note markdown, TeX, or PDF files
were created or modified.

## Process Limitations

- Repository instructions require analysis subagents to use `model: "opus"`,
  but this API exposes no opus option. This execution cannot claim opus
  compliance.
- No dedicated Read tool is exposed in this interface, and `rg` is not
  installed. Required context was inspected with non-mutating full-file shell
  fallbacks.

## Evidence Evaluation

| Evidence class | What it supports | Applicability status |
| --- | --- | --- |
| ALEPH EP-99-104 Table 9 source text and transcribed candidates | Official ALEPH charged-track, calorimeter, and combined hadronic correction/background candidates, with published uncertainties and correlations in the official analysis context. | `published_external_input_candidate_only` |
| Existing hadronic correction contract | Prior source-traced contract that keeps every published correction/background component inactive because local denominator equivalence and local background labels are missing. | `candidate_only_not_activated` |
| Local compact metadata and flags | `RunNo`, `EventNo`, `year`, `Energy`, `passesAll`, `passesNTupleAfterCut`, other selection flags, `process`, `subDir`, `isMC`, and weights support provenance and diagnostic grouping. | `local_metadata_insufficient` |
| DPHEP/FCC CLAS 16 validation context | Subset-level ALEPH-to-EDM4hep validation, example Mini-DST file names, simple CLAS 16 selected-count comparisons, and local `RunNo` overlap evidence from the period/luminosity extension. | `source_confirmed_but_not_blocker_resolving` |
| Phase 4b input-recovery readiness extension | All six hadronic lineshape blockers remain non-passing, including `correction_background_applicability`. | `downstream_readiness_blocked` |

## Strict Applicability Tests

| Required proof | Recovered? | Finding |
| --- | --- | --- |
| Denominator equivalence between EP-99-104 Table 9 selections and the local compact aftercut archive | no | The local archive is an aftercut hadronic compact archive. No source maps local compact `passes*` flags or file semantics one-to-one to the official charged-track or calorimeter denominators. |
| Source-specific local tau, two-photon, Bhabha, muon, beam-gas, and cosmic background applicability | no | Published background values exist, but no local compact source supplies source-specific background channel labels or yields in the same denominator. Local `process` is not a usable background/channel label. |
| Correction/background uncertainties applicable to the local compact denominator | no | EP-99-104 reports official uncertainties, but no source proves they propagate unchanged to this local compact archive. |
| Correction/background covariance applicable to the local compact denominator | no | The existing correction contract links this to a missing required source. No Ref. 41 or equivalent local covariance package has been recovered for this purpose. |
| FCC/CLAS16 proof that local compact files implement EP-99-104 correction/background semantics | no | FCC/CLAS16 validates a preservation/simple-cut workflow for Mini-DST or EDM4hep examples. It does not map the local compact aftercut ROOT files to Table 9 denominators or background subtraction categories. |
| Selected-count or Table 21 agreement as correction/background calibration | no | This remains forbidden. Agreement with selected counts or Table 21 is diagnostic only and is not used as a correction, background, luminosity, or archive-fraction input. |

## Component Status

| Component | Published source status | Local status | Reason not activated |
| --- | --- | --- | --- |
| `hadronic_trigger_efficiency` | published candidate | `candidate_only_not_activated` | No source proves local compact generated-to-selected denominator equivalence. |
| `charged_track_hadronic_selection` | published candidate | `candidate_only_not_activated` | No source proves local compact denominator equivalence or local tau/two-photon/Bhabha/muon background applicability. |
| `calorimeter_hadronic_selection` | published candidate | `candidate_only_not_activated` | No source proves local compact denominator equivalence or local tau/two-photon/Bhabha/muon background applicability. |
| `combined_hadronic_selection_systematics` | published candidate | `candidate_only_not_activated` | No source proves the official combined-selection systematic and correlation model applies to the local compact archive. |
| `offpeak_acceptance_and_detector_mc` | source evidence only | `candidate_only_not_activated` | Local detector-level MC remains peak-only in the metadata context and no source provides scan-wide off-peak compact-archive applicability. |

## DPHEP/FCC CLAS 16 Context

The reviewed period/luminosity mapping extension records useful FCC workshop
evidence: subset 1995 run ranges, CLAS 16 simple-cut selection context, example
Mini-DST file names, validation counts comparing FCCAnalysis and ALPHA, and a
local compact `RunNo` overlap diagnostic. That evidence is not sufficient here
because the correction/background blocker requires a different proof:
source-specific applicability of official ALEPH hadronic corrections and
backgrounds to the local compact aftercut archive denominator.

CLAS 16 validation can support preservation-workflow consistency. It does not
show that `LEP1Data*_recons_aftercut-MERGED.root` is a complete selected sample
in the same denominator as EP-99-104 Table 9, and it does not provide local
tau-pair, two-photon, Bhabha, muon, beam-gas, or cosmic background categories,
uncertainties, or covariance.

## Local Compact Flags

The local flags are not meaningless: they support archive provenance and
diagnostic selected-event definitions inside the compact files. However, no
local or external source recovered in this pass states that `passesAll`,
`passesNTupleAfterCut`, `passesLEP1TwoPC`, or related flags reproduce the
official ALEPH charged-track or calorimeter selection denominators used for
Table 9. The local `process` field remains unusable as a source-specific
background label.

## Authorization Status

| Flag | Value |
| --- | --- |
| `phase4b_execution_authorized` | `false` |
| `phase4b_10_percent_validation_executed` | `false` |
| `human_gate_package_ready` | `false` |
| `phase4b_human_gate_authorized` | `false` |
| `phase4c_authorized` | `false` |
| `full_unblinding_performed` | `false` |
| `final_results_authorized` | `false` |
| `local_R_l_authorized` | `false` |
| `local_N_nu_authorized` | `false` |
| `alpha_s_authorized` | `false` |

No final hadronic cross sections, final lineshape parameters, local lepton
quantities, local `R_l`, local `N_nu`, event-shape result, or alpha-s result is
authorized by this extension.

## Blocker Verdict

`correction_background_applicability.current_status =
"candidate_only_not_activated"`

`correction_background_applicability.current_passes = false`

The next required evidence is still a source-supported selection-equivalence
and background-applicability package for the local compact aftercut archive,
including denominator semantics, source-specific background categories,
uncertainties, and covariance.

## Machine-Readable Output

- `phase4_inference/input_recovery/outputs/correction_background_applicability_extension_20260524T231945Z.json`
