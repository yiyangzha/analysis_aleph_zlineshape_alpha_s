# Ref. 41 Period/Covariance Recovery Extension

Date: 2026-05-24 UTC
Scope: targeted external-source recovery for ALEPH Ref. 41 / ALEPH 99-086 /
PHYSIC 99-033 and exact run-period/covariance source recovery.

## Executive Status

`bibliographic_source_existence_only`

This pass found additional public bibliographic evidence that ALEPH 99-086 /
PHYSIC 99-033 existed as complementary information for the final ALEPH
Z-resonance paper. It did not recover the actual complementary covariance
package and did not recover an equivalent official covariance/run-period
package.

Per the approved constraint, bibliographic evidence from the LAPP activity
report is useful source-existence evidence only. It does not make any
hadronic lineshape blocker pass.

No final values, activated corrections, fit covariance matrices, Phase 4b
execution package, 10 percent validation, human-gate package, Phase 4c output,
full unblinding, event-shape result, local lepton result, local `R_l`,
`Gamma_l`, `N_nu`, or alpha-s result was produced.

## Process And Tool Limitations

- Repository instructions require subagents with `model: "opus"`, but this
  session's API exposes no opus model selector. This pass cannot claim opus
  compliance.
- No dedicated Read tool is exposed in this interface, and `rg` is unavailable.
  Required context was inspected with non-mutating full-file shell fallbacks.
- No new scripts were created. Public-source checks used direct URL/search
  probes and narrow shell commands.

## Source-Probe Summary

| Probe | Result | Interpretation |
| --- | --- | --- |
| `http://alephwww.cern.ch/ALPUB/paper/paper%2099.html` | HTTP 302 to `http://aleph.web.cern.ch/ALPUB/paper/paper%2099.html`, then HTTP 302 to HTTPS, then HTTP 403. | Old printed Ref. 41 URL path remains inaccessible. Negative access evidence only. |
| `https://aleph.web.cern.ch/ALPUB/paper/paper%2099.html` | HTTP 403 with `content-type: text/html`. | Direct current ALEPH URL remains inaccessible. Negative access evidence only. |
| `https://aleph.web.cern.ch/ALPUB/paper/paper99.html` | HTTP 503 during this pass. | No-space variant did not recover content. Negative access evidence only. |
| `https://lapp.in2p3.fr/IMG/pdf/RAPPORT_COMPLET_1998-1999.pdf` | Indexed web result lists `Complementary informations on the paper "Measurement of the Z resonance parameters at LEP" -- ALEPH electroweak group, B. Pietrzyk, ALEPH 99-086 PHYSIC 99-033`. Direct curl returned HTTP 503 HTML in this session. | Bibliographic/source-existence evidence only. The covariance package itself was not recovered. |
| CERN CDS searches for `ALEPH 99-086` and `PHYSIC 99-033` | Direct curl to CDS search returned an "Access Forbidden" page; indexed search recovered the Ref. 41 citation inside EP-99-104. | Confirms the citation trail but not the package. |
| HEPData/public indexed searches for 1999 ALEPH Z-resonance covariance material | Results surfaced older ALEPH electroweak records and related Z-pole material, not ALEPH 99-086 / PHYSIC 99-033. | No machine-readable final 1999 covariance or exact run-period package recovered. |

## Recovered Evidence

### LAPP Activity Report Bibliographic Entry

The public indexed LAPP activity-report result at
`https://lapp.in2p3.fr/IMG/pdf/RAPPORT_COMPLET_1998-1999.pdf` lists the
following item in the ALEPH/LAPP report inventory:

- `Complementary informations on the paper "Measurement of the Z resonance
  parameters at LEP" -- ALEPH electroweak group, B. Pietrzyk, ALEPH 99-086
  PHYSIC 99-033`.

This is source-existence and bibliographic evidence. It is consistent with
the Ref. 41 citation in ALEPH CERN-EP-99-104, but it does not provide the full
cross-section/asymmetry systematic errors, correlation matrices, exact
run-period mapping, luminosity-denominator mapping, or local archive
applicability documentation needed for a reviewed local hadronic lineshape
fit.

### EP-99-104 Ref. 41 Citation Trail

Indexed CDS/PDF search still recovers only the Ref. 41 citation in the final
ALEPH Z-resonance paper:

- ALEPH Collaboration, "Complementary information on the paper Measurement of
  the Z Resonance Parameters at LEP", printed URL
  `http://alephwww.cern.ch/ALPUB/paper/paper 99.html`, ALEPH 99-086,
  PHYSIC 99-033.

That citation remains useful for the unblocking request and source trail, but
it is not a substitute for the covariance package.

## Blocker Impact

| Blocker | Prior status | New evidence | Updated status |
| --- | --- | --- | --- |
| `exact_local_period_and_luminosity_denominator_mapping` | `blocked_exact_mapping_not_recovered` | No official local run/subperiod to ALEPH Table 4 mapping recovered. No run-number namespace/conversion, file-provenance mapping, or luminosity-denominator mapping recovered. | `blocked_exact_mapping_not_recovered` |
| `full_fit_covariance` | `row_level_candidate_covariance_not_final_fit_covariance` | Ref. 41 bibliographic existence strengthened, but no actual covariance package or equivalent official covariance recovered. | `row_level_candidate_covariance_not_final_fit_covariance` |
| `correction_background_applicability` | `candidate_only_not_activated` | No source recovered proving EP-99-104 correction/background applicability to the compact local aftercut denominator. | `candidate_only_not_activated` |
| `full_generated_to_selected_efficiency` | `near_peak_generated_before_candidate_audited_not_scan_wide_final` | No scan-wide efficiency or denominator-semantics package recovered. | `near_peak_generated_before_candidate_audited_not_scan_wide_final` |
| `offpeak_acceptance_or_detector_mc` | `STILL BLOCKED` | No off-peak detector MC or cited acceptance-versus-energy correction package recovered. | `STILL BLOCKED` |
| `isr_convoluted_fit_implementation` | `reduced_toy_diagnostic_not_zfitter_equivalent` | No fit-model implementation or benchmark package created in this recovery pass. | `reduced_toy_diagnostic_not_zfitter_equivalent` |

## Authorization Status

| Flag | Value |
| --- | --- |
| `actual_ref41_package_recovered` | `false` |
| `equivalent_official_covariance_run_period_package_recovered` | `false` |
| `blockers_promoted_to_passing` | `false` |
| `phase4b_execution_authorized` | `false` |
| `ten_percent_validation_executed` | `false` |
| `human_gate_package_ready` | `false` |
| `phase4c_authorized` | `false` |
| `full_unblinding_performed` | `false` |
| `final_results_authorized` | `false` |
| `activated_corrections_created` | `false` |
| `fit_covariance_created` | `false` |

## Conclusion

The LAPP activity report strengthens the source-existence record for ALEPH
99-086 / PHYSIC 99-033, but the actual Ref. 41 complementary covariance
package remains unrecovered. No equivalent official covariance/run-period
package was found. The hadronic lineshape branch therefore remains
`active_preparation_fit_not_quoted`, with all relevant blockers non-passing.

The next useful action remains external input recovery: provide ALEPH Ref. 41
or an equivalent official package containing the cross-section/asymmetry
systematic errors, correlation matrices, exact run-period mapping, luminosity
denominator semantics, and any local archive mapping/correction-applicability
metadata.
