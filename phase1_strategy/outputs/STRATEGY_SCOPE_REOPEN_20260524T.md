# Phase 1 Strategy Scope-Reopen Addendum

Date: 2026-05-24 UTC

This is the controlling Phase 1 scope-reopen addendum for the corrected
hadronic-only continuation. It is non-destructive relative to
`phase1_strategy/outputs/STRATEGY.md`: the original strategy remains audit
history, while this addendum supersedes only stale or over-broad scope
language identified by
`phase1_strategy/review/regression/REGRESSION_TICKET_SCOPE_REOPEN_20260524T.md`.

This addendum does not approve the Phase 4b human gate, Phase 4c, full
unblinding, or any final physics result. It defines what may be re-executed
and what remains blocked.

## Process Limitations

Repository instructions require analysis subagents to be spawned with
`model: "opus"`. This execution interface exposes no model override, so this
Phase 1 scope-reopen executor used the inherited model available here and
logged the limitation in
`phase1_strategy/logs/executor_scope_reopen_strategy_20260524T.md`.

Repository instructions also ask subagents to use a dedicated Read tool for
full-file reads. This interface exposes no dedicated Read tool, so full-file
reads were performed through `pixi run py` as the safe local fallback.

## Inputs And Review Boundary

This addendum was prepared after reading the executor role definition, the
Phase 1 instructions, the scope-reopen regression ticket, current prompt and
commitment surfaces, current Phase 1 strategy, Phase 3 D19 regression
artifacts, Phase 4b v6 arbiter and gate artifacts, retrieval history,
extraction and unfolding conventions, and relevant methodology files for
Phase 1, orchestration, artifacts, review, and numeric input policy.

The governing downstream boundary is:

- Phase 1 scope is reopened for hadronic lineshape continuation and a possible
  replacement thrust support path.
- Phase 3 and Phase 4 must be re-executed or extended non-destructively before
  any revised 4b validation can resume.
- The existing Phase 4b v6 PASS is a status/downscope PASS only. It is not a
  human-gate approval package.
- Phase 4c remains unauthorized.

## Corrected Scope Split

### Still Blocked

The following remain blocked by the local archived hadronic-aftercut ntuples
and must not be fabricated:

- independent local e+e-, mu+mu-, and tau+tau- event classification;
- local `R_l`;
- local `Gamma_l`;
- local `N_nu`;
- local `R_l` alpha_s.

The reviewed evidence remains binding: Phase 2 and Phase 3 did not recover
local lepton-channel labels, no validated compact `pid` mapping exists,
strict low-prong data events are absent, and the local `process` branch is
constant at `-1`. These facts block the independent four-channel branch, not
the hadronic-only branch.

### Active Or Reopened

The active hadronic-only continuation is:

- archived selected hadronic yields, with provenance
  `measured_from_archived_data`;
- MC-derived hadronic efficiency or response candidates, with provenance
  `measured_from_MC`;
- published ALEPH/LEP luminosities, beam energies, correction/background
  candidates, covariance inputs, and reference quantities, with provenance
  `published_external_input`;
- ISR/QED/electroweak/QCD formulas and fit-model assumptions, with provenance
  `theory_input`.

Hadronic lineshape preparation remains active through the v6 blocker
resolution path in this addendum. Final local `M_Z`, `Gamma_Z`, or
`sigma0_had` remain blocked until all blocker criteria are satisfied and
reviewed.

Thrust/event-shape work is reopened only as a replacement support path pending
Phase 3 evidence and review. The current D19 implementation remains
`unsupported_downscope_required`; it cannot be revived directly, and existing
Phase 4a/4b thrust artifacts remain audit history only.

Published-input-derived `R_l` and `N_nu` may be used only as labelled context
or reference quantities. Every such row must state all inputs, use the
provenance labels above, and classify the comparison under the D21
independence/tautology rule as independent, partially correlated or
mixed-provenance, or tautological/formula reproduction.

## Binding Provenance Categories

Every future strategy table, input table, JSON payload, and analysis-note
input ledger must use exactly one of these labels for each input:

| Label | Meaning | Examples |
| --- | --- | --- |
| `measured_from_archived_data` | Quantity measured directly from the local archived data files. | selected hadronic yields, local detector-level distributions, split-sample diagnostics |
| `measured_from_MC` | Quantity measured from local or generated MC. | efficiencies, response matrices, closure quantities, MC-derived correction candidates |
| `published_external_input` | Cited external measurement or official source input. | ALEPH luminosities, beam energies, published correction/background candidates, published `R_l`, published `N_nu`, covariance inputs |
| `theory_input` | Formula, coefficient, or modelling assumption from a cited theory source. | ISR convolution, Breit-Wigner model, QED/EW/QCD corrections, perturbative alpha-s coefficients |

The older prose labels "measured from archived data", "measured from MC",
"published external input", and "theory input" are audit-history language
only. New machine-readable outputs must use the underscore labels exactly.

## Replacement Thrust Support Path

The current D19 path is not approved. The reviewed Phase 3 regression set
`d19_status = unsupported_downscope_required` for the nominal stored
`passesAll` plus `t/Thrust` support path. The exact current-path failures
must remain visible in downstream artifacts:

| Partition | Current D19 status | chi2/ndf | p-value |
| --- | --- | ---: | ---: |
| nominal peak | `fail_chi2_alarm` | 23.2301 | 4.14e-40 |
| 1994 near peak | `fail_chi2_alarm` | 22.4517 | 1.22e-38 |

Any replacement thrust support path must be defined before inspecting any
revised Phase 4b ten percent residuals. No branch, selection, binning,
correction method, covariance size, systematic magnitude, fit range, or
method choice may be selected to improve agreement with the existing ten
percent validation residuals.

Phase 3 must produce a new non-destructive support artifact before any
replacement thrust path feeds Phase 4a. Minimum acceptance tests:

1. Predeclare the replacement scope and classify it as a thrust distribution,
   thrust moment, calibrated restricted observable, or different event-shape
   observable.
2. Establish branch and selection semantics from archive documentation,
   event-by-event recomputation, or a reviewed source. Mechanical branch
   agreement alone is not sufficient.
3. Demonstrate detector-level support on predeclared peak and 1994 near-peak
   partitions. The default gate is fail if chi2/ndf > 3, p < 0.05, or any
   single pull > 5, unless a stricter or different gate is justified before
   validation.
4. If a restricted, calibrated, coarser-bin, or moment-level path is proposed,
   document why it is physics-defined rather than tuned to data/MC residuals.
5. Satisfy unfolding conventions before any observed thrust or thrust alpha-s
   result: precise particle-level definition, split-sample closure, graded
   stress tests, prior/model dependence, covariance PSD and condition checks,
   full-covariance chi2, data/MC input validation, and an alternative
   correction method cross-check.
6. Use event-shape method-parity sources already in the record, including
   ALEPH 2004, OPAL 2005, and OPAL 2011, and retry LEP corpus/RAG tools if
   they become available.
7. If no replacement path passes these tests, thrust remains narrowly blocked
   while hadronic lineshape work continues.

## Hadronic Lineshape Blocker-Resolution Path

The Phase 4b v6 gate identifies the hadronic lineshape work queue. The six
blocking criteria below must be resolved before any final local
`M_Z`, `Gamma_Z`, or `sigma0_had` is quoted.

| Blocker | Required resolution before human gate or final result |
| --- | --- |
| `exact_local_period_and_luminosity_denominator_mapping` | Produce a reviewed mapping from local archived rows/runs/energies to published ALEPH luminosity denominators. Do not derive luminosity from selected counts. |
| `correction_background_applicability` | Activate only source-backed correction and background inputs applicable to the compact aftercut archive. Published Table 21 remains validation-only, not calibration or tuning. |
| `full_generated_to_selected_efficiency` | Resolve generated-before versus selected-denominator semantics, derive efficiency as `measured_from_MC`, and establish scan-wide applicability or block scan-wide final results. |
| `offpeak_acceptance_or_detector_mc` | Recover off-peak detector MC or a cited acceptance-versus-energy correction with uncertainty and covariance. Without this, scan-dependent final cross sections remain blocked. |
| `full_fit_covariance` | Assemble final covariance from statistical, luminosity, beam-energy, efficiency, background, correction, acceptance, and model terms; validate PSD and condition number. |
| `isr_convoluted_fit_implementation` | Replace the toy Lorentzian diagnostic with a cited ISR-convoluted Breit-Wigner or ZFITTER-equivalent fit contract before quoting resonance parameters. |

The v6 reduced fit remains a non-final diagnostic with poor GoF. It does not
authorize a measurement, human gate, Phase 4c, or full unblinding.

## Literature And Source Status

The requested LEP RAG/corpus tools were not exposed in the recorded executor
sessions. Public ALEPH/LEP sources were used as fallback and logged in
`retrieval_log.md`.

Recovered or used public source classes include ALEPH EP-99-104 / EPJ C 14
source material, LEP EWWG 2006, OPAL/L3 lineshape method references, PDG/QCD
sources, ALEPH/OPAL event-shape references, Rivet/HEPData context, and public
ALEPH data-preservation context. These sources support strategy-level method
and provenance decisions, not final local measurements by themselves.

Still unrecovered as of this addendum:

- ALEPH Ref. 41 / ALEPH 99-086 / PHYSIC 99-033 complementary covariance
  material;
- schema-matched off-peak detector-level MC;
- a local compact-aftercut archive sampling or run-period map sufficient to
  prove exact denominator equivalence;
- an acceptance-versus-energy correction with uncertainty and covariance
  matched to the local compact aftercut schema;
- independent local lepton-channel inputs.

Future executors should retry LEP corpus/RAG retrieval if those tools become
available. If not, they must continue using cited public sources and log the
tool limitation.

## Conventions Enumeration Under Corrected Scope

### Extraction Convention

| Convention item | Status under corrected scope |
| --- | --- |
| MC pseudo-data for Phase 4a | Will implement for any extraction-like expected result. Phase 4a must not compute final expected values from real data. |
| Fixed random seed | Will implement for pseudo-data, MC splits, bootstraps, and ten percent validation splits. |
| Per-subperiod granularity | Will implement for hadronic lineshape rows where local-to-published mapping is validated. |
| Counting vs likelihood extraction | Will implement as a hadronic lineshape fit with covariance. Local `R_l` counting is not applicable because local lepton channels remain blocked. |
| Uncertainty propagation | Will implement for hadronic lineshape and published-input-derived context quantities. No local lepton uncertainty budget will be fabricated. |
| Efficiency binning and MC efficiency model | Will implement for hadronic efficiency and any approved replacement thrust support path. Not applicable to blocked local lepton channels. |
| Calibration independence | Will implement. Table 21 agreement and back-substitution may be diagnostic only, never primary calibration. |
| Tag or hemisphere efficiency correlation | Not applicable because no double-tag or hemisphere-counting result is active. |
| Non-signal contamination and background composition | Will implement for hadronic lineshape only with source-specific measured or cited uncertainties. |
| MC model dependence, flavour/sample composition, production fractions | Will implement where they affect hadronic efficiency, correction, or thrust response. Blocked local lepton composition remains not applicable. |
| Independent closure, parameter sensitivity, operating-point stability, per-subperiod consistency, and ten percent diagnostic sensitivity | Will implement for active hadronic or approved replacement thrust paths before any human gate. |

### Unfolding Convention

| Convention item | Status under corrected scope |
| --- | --- |
| Precise particle-level definition | Will implement for any approved replacement thrust path. Current D19 remains unsupported for direct use. |
| Correction procedure with closure and stress validation | Will implement before observed thrust or thrust alpha-s is quoted. |
| Statistical, systematic, and total covariance matrix | Will implement with PSD and condition-number checks. |
| Alternative method cross-check | Will implement for a replacement thrust path. If no valid path exists, thrust remains blocked. |
| Literature extraction from at least two event-shape references | Will implement using ALEPH 2004, OPAL 2005, OPAL 2011, and any newly available corpus sources. |
| Prior/model dependence and data/MC input validation | Will implement before observed thrust or thrust alpha-s. Current D19 failures remain visible evidence, not tunable residuals. |
| Applicability to hadronic lineshape | Not applicable except where detector-response or efficiency corrections are used as supporting inputs; the primary hadronic lineshape branch is a rate/fit problem, not an unfolded distribution. |

## Downstream Cascade

The compliant continuation is:

1. Phase 1 review of this addendum and the updated commitment surface with
   the required strategy review panel.
2. Phase 3 non-destructive re-execution or extension for hadronic handoff and
   replacement thrust support determination.
3. Phase 3 review. Any replacement thrust branch must pass support, no-tuning,
   and unfolding-convention checks before Phase 4a use.
4. Phase 4a expected inference and analysis-note update under the revised
   scope, with compiled PDF review.
5. Phase 4b ten percent validation rerun only after revised Phase 4a PASS.
6. Human gate presentation only after revised Phase 4b 4-bot+bib PASS and a
   compiled PDF package.

This addendum does not authorize step 6. It does not authorize Phase 4c.

## Verification Commands For This Addendum

The Phase 1 scope-reopen edit was checked with:

```bash
pixi run py - <<'PY'
from pathlib import Path
checks = {
    'phase1_strategy/outputs/STRATEGY_SCOPE_REOPEN_20260524T.md': [
        'measured_from_archived_data',
        'measured_from_MC',
        'published_external_input',
        'theory_input',
        'current D19 implementation remains',
        'exact_local_period_and_luminosity_denominator_mapping',
    ],
    'prompt.md': [
        'Scope-reopen correction, 2026-05-24',
        'replacement thrust support path',
        'unsupported_downscope_required',
    ],
    'COMMITMENTS.md': [
        'measured_from_archived_data',
        'measured_from_MC',
        'published_external_input',
        'theory_input',
        'Replacement thrust support path',
    ],
}
for path, needles in checks.items():
    text = Path(path).read_text()
    missing = [needle for needle in needles if needle not in text]
    if missing:
        raise SystemExit(f'{path} missing {missing}')
print('scope revision text checks passed')
PY
git diff --check
```

Formal review remains required. This local verification checks consistency of
the edit, not physics approval.
