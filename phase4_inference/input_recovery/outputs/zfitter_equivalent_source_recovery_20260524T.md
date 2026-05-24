# ZFITTER-Equivalent Source Recovery Extension

Date: 2026-05-24 UTC
Scope: targeted public source/toolchain metadata recovery for the
`isr_convoluted_fit_implementation` blocker.

## Executive Status

`source_candidates_found_not_activated`

This pass found maintained or recoverable source candidates for the
ZFITTER/TOPAZ0/DIZET toolchain family, but it did not acquire, build,
benchmark, review, or activate any implementation. The
`isr_convoluted_fit_implementation` blocker therefore remains non-passing.

No external Fortran code was integrated. No code payload was downloaded beyond
metadata/header probes needed to identify official source and citation status.
No local archived data, 10 percent data validation, Phase 4b execution package,
human-gate package, Phase 4c output, full unblinding, final hadronic
lineshape values, event-shape values, local lepton values, local `R_l`,
local `Gamma_l`, local `N_nu`, or alpha-s value was produced.

| Flag | Value |
| --- | --- |
| `source_candidate_found` | `true` |
| `implementation_activated` | `false` |
| `blocker_passes` | `false` |
| `phase4b_execution_authorized` | `false` |
| `human_gate_package_ready` | `false` |
| `phase4c_authorized` | `false` |
| `final_results_authorized` | `false` |

## Process And Tool Limitations

- Repository instructions require subagents with `model: "opus"`, but this
  session's API exposes no opus model selector. This pass cannot claim opus
  compliance.
- No dedicated Read tool is exposed in this interface, and `rg` is unavailable.
  Required context was inspected with non-mutating full-file shell fallbacks.
- Public probes were limited to URL headers, page metadata, indexed search
  snippets, and official metadata pages. Code payloads were not downloaded or
  integrated.
- No new scripts were created, and no broad phase tasks were run.

## Source-Probe Summary

| Probe | Result | Interpretation |
| --- | --- | --- |
| DESY ZFITTER download page | HTTP 200. The page identifies ZFITTER as a Fortran package, links CPC program-library entries for v6.21 and v6.42, links the CPC licence, and states that v6.43 and development v6.44 can be obtained on request from Tord Riemann. | Official source/access trail. Source candidate found, request/licence review still required. |
| SANC/JINR ZFITTER page | Direct `curl` returned HTTP/2 protocol/empty-reply errors in this session, but indexed public evidence identifies the page as documenting ZFITTER versions through v6.43 and a DIZET v6.45 archive. | Partial public source/access trail. Needs direct access retry or maintainer contact before activation. |
| Elsevier/Digital Commons Data ZFITTER record | HTTP 200. Metadata identifies ZFITTER v6.42, Catalogue Id `ADMJ_v2_0`, DOI `10.17632/3s638dgjgh.1`, imported from the CPC Program Library, with CPC licence. | Official CPC-imported source candidate for ZFITTER v6.42. Not activated. |
| arXiv `hep-ph/0507146` | HTTP 200 for abstract page. E-print HEAD returns `application/gzip` with TeX-source archive filename. | Manual/citation source for ZFITTER v6.42, not an activated code source. |
| DIZET v6.45 arXiv/CPC trail | arXiv `2301.07168` abstract and e-print headers reachable. Indexed CPC/ScienceDirect metadata identifies DIZET v6.45, CPC DOI `10.1016/j.cpc.2023.108846`, CPC Library files DOI `10.17632/2fr58v92xc.1`, and a Code Ocean capsule. | Maintained electroweak-library candidate related to ZFITTER/DIZET. Not sufficient for ALEPH final-model activation. |
| TOPAZ0 Mendeley/CPC record | HTTP 200. Metadata identifies TOPAZ0 4.0, Catalogue Id `ACNT_v3_0`, DOI `10.17632/k5mzn97gnk.1`, imported from CPC, with CPC licence. | TOPAZ0 source candidate exists for v4.0, while ALEPH cited TOPAZ0 4.4 as a cross-check. Version gap remains. |
| Old CPC host `cpc.cs.qub.ac.uk` | DNS resolution failed for direct summary URLs in this session. | Negative access evidence for the old CPC host only; Mendeley/Elsevier CPC-imported records remain reachable. |

## Recovered Source Candidates

### ZFITTER v6.42 / v6.43 / v6.44

The DESY download page (`https://zfitter.desy.de/download/`) is the cleanest
official source trail. It states that ZFITTER v6.21 and v6.42 are available
through CPC program-library entries and that ZFITTER v6.43 and development
v6.44 can be received on request from Tord Riemann. The page also links the
CPC licence.

The Elsevier/Digital Commons Data mirror
(`https://elsevier.digitalcommonsdata.com/datasets/3s638dgjgh/1`) gives
machine-readable metadata for ZFITTER v6.42, including Catalogue Id
`ADMJ_v2_0`, DOI `10.17632/3s638dgjgh.1`, CPC article DOI
`10.1016/j.cpc.2005.12.009`, and CPC licence metadata. The record describes
ZFITTER as a Fortran program for fermion-pair production and radiative
corrections at high-energy e+e- colliders.

These records establish a source candidate and citation trail. They do not
activate an implementation because the source has not been acquired under a
reviewed access/licence plan, built, benchmarked, or reviewed inside this
analysis.

### DIZET v6.45

Public indexed metadata for `https://arxiv.org/abs/2301.07168` and the CPC
article trail identifies DIZET v6.45 as a Fortran electroweak/QCD library
related to the ZFITTER package. The indexed ScienceDirect/CPC metadata lists
the CPC article DOI `10.1016/j.cpc.2023.108846`, a CPC Library link to
program files at DOI `10.17632/2fr58v92xc.1`, and a Code Ocean capsule.

DIZET v6.45 is a plausible maintained electroweak-library candidate, but it is
not by itself an ALEPH ZFITTER 6.10-equivalent ISR-convoluted hadronic
lineshape implementation. Activation would require a version-compatibility
study against the ALEPH ZFITTER 6.10 contract and benchmark tests.

### TOPAZ0

The Mendeley Data record `https://data.mendeley.com/datasets/k5mzn97gnk/1`
identifies TOPAZ0 4.0, Catalogue Id `ACNT_v3_0`, DOI
`10.17632/k5mzn97gnk.1`, CPC article DOI `10.1016/S0010-4655(98)00080-0`,
and CPC licence metadata. This is a TOPAZ0 source candidate, but the ALEPH
model contract names TOPAZ0 4.4 as a cross-check. The v4.0 record therefore
does not close the TOPAZ0 version gap.

## Activation Guard

`source_candidate_found` is not equivalent to `implementation_activated`.

The `isr_convoluted_fit_implementation` blocker must remain non-passing unless
all of the following are true in reviewed artifacts:

1. Code is actually acquired under reviewed access and licence terms.
2. The build is performed through pixi-managed tooling.
3. Benchmarks reproduce cited ALEPH/LEP/ZFITTER/TOPAZ0/DIZET reference
   outputs before local 10 percent data use.
4. ALEPH ZFITTER 6.10 versus recovered later-version compatibility is assessed.
5. The implementation is reviewed.
6. The fit is connected to full-covariance, non-circular corrected inputs.

This pass does not attempt any of those activation steps. The current blocker
status remains `reduced_toy_diagnostic_not_zfitter_equivalent`.

## Blocker Impact

| Blocker | Prior status | New evidence | Updated status |
| --- | --- | --- | --- |
| `isr_convoluted_fit_implementation` | `reduced_toy_diagnostic_not_zfitter_equivalent` | Official/recoverable source candidates found for ZFITTER v6.42, request-only ZFITTER v6.43/v6.44, DIZET v6.45, and TOPAZ0 4.0. No code acquired, built, benchmarked, or reviewed. | `source_candidates_found_not_activated` |
| `full_fit_covariance` | `row_level_candidate_covariance_not_final_fit_covariance` | No covariance package recovered or built. | `row_level_candidate_covariance_not_final_fit_covariance` |
| `exact_local_period_and_luminosity_denominator_mapping` | `blocked_exact_mapping_not_recovered` | No new period/luminosity mapping source recovered. | `blocked_exact_mapping_not_recovered` |
| `correction_background_applicability` | `candidate_only_not_activated` | No compact-aftercut correction/background applicability source recovered. | `candidate_only_not_activated` |
| `full_generated_to_selected_efficiency` | `near_peak_generated_before_candidate_audited_not_scan_wide_final` | No scan-wide efficiency source recovered. | `near_peak_generated_before_candidate_audited_not_scan_wide_final` |
| `offpeak_acceptance_or_detector_mc` | `STILL BLOCKED` | No off-peak detector MC or acceptance-versus-energy source recovered. | `STILL BLOCKED` |

## Next Action

`prepare_reviewed_activation_plan_or_request_external_access`

A future activation plan should first decide whether to pursue request-only
ZFITTER v6.43/v6.44, CPC ZFITTER v6.42, DIZET v6.45, TOPAZ0, or a hybrid
approach. The plan must include licence/access review, pixi-managed Fortran
build isolation, benchmark definitions, ALEPH 6.10 compatibility checks, and
explicit proof that full-covariance non-circular inputs are available before
any Phase 4b package uses the implementation.

## Machine-Readable Output

- `phase4_inference/input_recovery/outputs/zfitter_equivalent_source_recovery_20260524T.json`

## Verification

Completed verification:

```bash
pixi run py -m json.tool phase4_inference/input_recovery/outputs/zfitter_equivalent_source_recovery_20260524T.json
git diff --check
```
