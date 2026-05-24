# Executor Log: Ref. 41 Period/Covariance Recovery

Session: `ref41_period_covariance_recovery_20260524T`
Date: 2026-05-24 UTC

## Start

- Started from `/sandbox/work/jfc/src/agents/executor.md` and
  `/sandbox/work/jfc/src/agents/README.md` for a tightly scoped Phase 4b
  input-recovery extension.
- Process limitation: repository instructions require subagents with
  `model: "opus"`, but this session's API exposes no opus model selector. This
  pass cannot claim opus compliance.
- Tooling limitation: no dedicated Read tool is exposed in this interface, and
  `rg` is unavailable. Required context was inspected with non-mutating
  full-file shell fallbacks.
- Scope guard: this pass does not execute Phase 4b, run 10 percent validation,
  prepare a human-gate package, authorize Phase 4c, unblind full data, quote
  final hadronic lineshape values, revive D19, open D22 as a measurement path,
  activate corrections, or construct fit covariance.

## Public Probes

- Checked old ALEPH Ref. 41 ALPUB URL variants. The `http://alephwww.cern.ch`
  encoded-space URL redirects through `aleph.web.cern.ch` and ends at HTTP
  403. The direct `https://aleph.web.cern.ch/ALPUB/paper/paper%2099.html`
  URL also returns HTTP 403. The no-space `paper99.html` variant returned HTTP
  503 during this pass.
- Checked the LAPP activity-report URL identified by the orchestrator. Web
  search exposes the bibliographic line for "Complementary informations on the
  paper Measurement of the Z resonance parameters at LEP" with ALEPH 99-086 /
  PHYSIC 99-033. Direct curl access to the PDF URL returned HTTP 503 HTML in
  this session, so this pass records the indexed search result as
  bibliographic/source-existence evidence only.
- Checked CERN CDS identifier queries for `ALEPH 99-086` and `PHYSIC 99-033`.
  Direct curl access to the search endpoint returned the CERN Document Server
  "Access Forbidden" page. Indexed search only recovered the Ref. 41 citation
  inside the EP-99-104 PDF, not the complementary package.
- Checked HEPData/public search results for the 1999 ALEPH Z-resonance
  complementary material. Search results surfaced older ALEPH electroweak
  records and related Z-pole material, but not the ALEPH 99-086 / PHYSIC
  99-033 covariance package.

## Decision

- The actual Ref. 41 complementary covariance package was not recovered.
- No equivalent official covariance/run-period package was recovered.
- Therefore the exact local period/luminosity mapping and full fit covariance
  blockers remain non-passing. The LAPP report evidence is recorded only as
  bibliographic/source-existence evidence.
