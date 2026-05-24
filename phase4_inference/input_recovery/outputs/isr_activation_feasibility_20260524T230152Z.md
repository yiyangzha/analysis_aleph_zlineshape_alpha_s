# ISR Activation Feasibility Extension

Date: 2026-05-24 UTC
Scope: targeted Phase 4b executor extension for the
`isr_convoluted_fit_implementation` blocker.

## Executive Status

`activation_plan_ready_not_implemented`

This pass advances the prior `source_candidates_found_not_activated` status
to a conservative acquisition/build/benchmark plan that is ready for review,
but not implemented. Public payload acquisition succeeded for ZFITTER v6.42,
DIZET v6.45, and TOPAZ0 v4.0 into a temporary non-repo directory under visible
CPC or GPLv3 metadata. No third-party code was committed, unpacked into the
repository, integrated, built, benchmarked, reviewed, or connected to local
fit inputs.

The `isr_convoluted_fit_implementation` blocker remains non-passing:
`current_passes=false`.

## Process Limitation

Repository instructions require subagents to use `model: "opus"`, but this
API exposes no opus model option. This execution cannot claim opus compliance.
This limitation is recorded here, in the JSON artifact, in the plan, in the
session log, and in `experiment_log.md`.

No dedicated Read tool is exposed in this interface, and `rg` is unavailable.
Required context was read using non-mutating full-file shell fallbacks.

## Authorization Guard

| Flag | Value |
| --- | --- |
| `phase4b_execution_authorized` | `false` |
| `ten_percent_validation_executed` | `false` |
| `analysis_note_updated` | `false` |
| `pdf_updated` | `false` |
| `human_gate_package_ready` | `false` |
| `phase4b_human_gate_authorized` | `false` |
| `phase4c_authorized` | `false` |
| `full_unblinding_performed` | `false` |
| `final_results_authorized` | `false` |
| `local_R_l_authorized` | `false` |
| `local_N_nu_authorized` | `false` |
| `alpha_s_authorized` | `false` |
| `fit_performed` | `false` |
| `benchmark_executed` | `false` |
| `code_payload_committed_to_repo` | `false` |
| `third_party_code_integrated` | `false` |
| `third_party_code_built` | `false` |

Allowed provenance labels remain exactly
`measured_from_archived_data`, `measured_from_MC`,
`published_external_input`, and `theory_input`.

## Source-Access Findings

| Candidate | Access/licence evidence | Payload status | Activation status |
| --- | --- | --- | --- |
| DESY ZFITTER source trail | The official DESY page remains the access trail for ZFITTER v6.21/v6.42 CPC entries and request-only v6.43/v6.44. | No DESY request-only payload acquired. | Official access/request path only. |
| ZFITTER v6.42 DOI `10.17632/3s638dgjgh.1` | Dataset page exposes CPC licence metadata and public `download all` route. | Acquired to `/tmp`; checksum and zip inventory recorded. | Build/benchmark plan ready, not implemented. |
| DIZET v6.45 DOI `10.17632/2fr58v92xc.1` | Dataset page exposes GPLv3 licence metadata and public `download all` route; article DOI trail is `10.1016/j.cpc.2023.108846`. | Acquired to `/tmp`; checksum and zip inventory recorded. | Build/benchmark plan ready, not implemented. |
| TOPAZ0 DOI `10.17632/k5mzn97gnk.1` | Dataset page exposes CPC licence metadata and public `download all` route. | Acquired to `/tmp`; checksum and zip inventory recorded. | Build/benchmark plan ready, not implemented; TOPAZ0 4.0 does not close the ALEPH TOPAZ0 4.4 version gap. |

The public API metadata endpoints that require authorization returned
`Unauthorized`; this is not blocking for the current conclusion because the
browser-facing public zip route provided payloads. `HEAD` requests through the
signed S3 redirect ended in S3 403, while `GET` downloads succeeded. No further
endpoint waiting was performed.

## Temporary Payload Manifest

All payloads remain outside git under
`/tmp/isr_activation_feasibility_20260524T230152Z/payloads`.

| Candidate | Temporary file | Size bytes | SHA256 |
| --- | --- | ---: | --- |
| ZFITTER v6.42 | `zfitter_3s638dgjgh_1.zip` | 186238 | `ed9a0806f61fbed169c6da39d1aaaa53f03130d945f9843bb27d425d0867efe1` |
| DIZET v6.45 | `dizet_2fr58v92xc_1.zip` | 266308 | `fd1b860fb0b20e0bf757e08a57acfc5c4b4d52636a2d13f2117f8998b724d327` |
| TOPAZ0 v4.0 | `topaz0_k5mzn97gnk_1.zip` | 165312 | `ca7ea335ef7e833e7b1872e4a1b930d9735e1594216746358843a08acda545a5` |

Zip-level inventory:

| Candidate | Contained file | Contained size bytes |
| --- | --- | ---: |
| ZFITTER v6.42 | `ZFITTER a semi-analytical program for fermion pair production in  e  +  e  ... annihilation, from version 6.21 to version 6.42/admj_v2_0.tar.gz` | 185824 |
| DIZET v6.45 | `Computer package DIZET v. 6.45/DIZET_v6.45.tar.gz` | 274313 |
| TOPAZ0 v4.0 | `TOPAZ0 4.0 ... A new version of a computer program for evaluation of deconvoluted and realistic observables at LEP 1 and LEP 2/acnt_v3_0.gz` | 169875 |

The payloads were not unpacked beyond `unzip -l` inventory inspection and were
not built.

## Activation Plan Ready For Review

1. Review CPC and GPLv3 licence obligations for temporary build, local patching,
   citation, and redistribution. Do not commit third-party source to this
   repository.
2. Keep acquired archives and checksum manifests in an ignored external-source
   work area outside git.
3. Unpack only after licence review, preserving the original archives and
   checksums.
4. Add pixi-managed Fortran compiler/build tooling only if feasibility builds
   require it.
5. Build ZFITTER v6.42, DIZET v6.45, and TOPAZ0 v4.0 in isolated temporary
   build directories. Do not integrate with analysis scripts during this
   feasibility step.
6. Define benchmark cards from CPC examples and ALEPH/LEP published tool
   references before running any local-data comparison.
7. Benchmark numerical outputs against cited ZFITTER/TOPAZ0/DIZET examples and
   assess ALEPH ZFITTER 6.10 compatibility versus recovered later versions.
8. Require independent review of licence status, build logs, benchmark
   agreement, version compatibility, and analysis-integration boundaries.
9. Only after review, connect the selected implementation to non-circular
   corrected hadronic inputs and the full covariance package.

## Blocker Verdict

`isr_convoluted_fit_implementation.current_passes=false`.

The blocker is not passing because the required activation criteria have not
been met. Code was acquired only as temporary public payload archives outside
the repository; it was not committed, unpacked into the repo, built through
pixi, benchmarked, reviewed, or connected to non-circular full-covariance
inputs.

The appropriate next status is `activation_plan_ready_not_implemented`. If a
reviewer rejects the licence/access interpretation or requires authenticated
API metadata before acquisition can be considered clear, the fallback status is
the previous `source_candidates_found_not_activated`.

## Machine-Readable Output

- `phase4_inference/input_recovery/outputs/isr_activation_feasibility_20260524T230152Z.json`

## Verification

Required checks run after artifact generation:

```bash
pixi run py -c "..."
git diff --check
```
