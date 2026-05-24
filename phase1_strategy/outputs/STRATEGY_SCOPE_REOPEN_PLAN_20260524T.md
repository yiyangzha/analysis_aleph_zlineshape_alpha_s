# Phase 1 Scope-Reopen Plan

Date: 2026-05-24 UTC

Scope: plan only. This file does not modify `prompt.md`, `STRATEGY.md`, or
`COMMITMENTS.md`; it defines the proposed non-destructive Phase 1 regression
and scope revision responding to
`phase1_strategy/review/regression/REGRESSION_TICKET_SCOPE_REOPEN_20260524T.md`.

## Process limitations logged

- The repository requires analysis subagents to be spawned with
  `model: "opus"`. This execution interface exposes no model override, so I
  will use the inherited model available here and record that limitation in
  the session log and final response.
- This execution interface exposes no dedicated Read tool. I used
  `pixi run py` full-file reads as the safe local fallback and avoided
  bare `python`, `cat`, `sed`, `head`, and `tail`.
- No human gate or Phase 4c authorization will be issued.

## Inputs read for this plan

- `/sandbox/work/jfc/src/agents/executor.md`
- `phase1_strategy/CLAUDE.md`
- `phase1_strategy/review/regression/REGRESSION_TICKET_SCOPE_REOPEN_20260524T.md`
- `prompt.md`
- `COMMITMENTS.md`
- `phase1_strategy/outputs/STRATEGY.md`
- `phase3_selection/outputs/SELECTION_PHASE3_REGRESSION_FROM_4A.md`
- `phase3_selection/outputs/phase3_regression_d19_status_from_4a.json`
- `phase4_inference/4b_partial/review/arbiter/phase4b_v6_arbiter_20260524T.md`
- `phase4_inference/4b_partial/outputs/HADRONIC_LINESHAPE_GATE_v6.md`
- `retrieval_log.md`
- `conventions/extraction.md`
- `conventions/unfolding.md`
- `methodology/03-phases.md`
- `methodology/03a-orchestration.md`
- `methodology/05-artifacts.md`
- `methodology/06-review.md`
- `methodology/02-inputs.md`

## Proposed artifacts after approval

1. Write
   `phase1_strategy/outputs/STRATEGY_SCOPE_REOPEN_20260524T.md` as the
   controlling Phase 1 scope-reopen addendum. It will not overwrite
   `STRATEGY.md`; it will explicitly supersede only the stale or over-broad
   scope language identified in the regression ticket.
2. Append a dated addendum to `prompt.md` preserving prior scope history while
   recording the corrected current interpretation:
   - local leptonic and local `R_l` branches remain blocked;
   - current D19 remains unsupported and cannot be revived directly;
   - hadronic lineshape is reopened through the v6 blocker-resolution path;
   - thrust/event-shape work may be reopened only through a replacement
     support path that passes evidence and review.
3. Update `COMMITMENTS.md` as the current commitment tracker:
   - revise D3, D10, D15, D17, D19, D20, and affected unfolding rows so
     "current D19 path unsupported" is not read as "all thrust impossible";
   - keep D19 current implementation `[D]`;
   - add a replacement thrust support path as `[A]` pending evidence and
     review;
   - preserve D1, D5, D7, D12, D18, and D21 guards.
4. Append `experiment_log.md` and
   `phase1_strategy/logs/executor_scope_reopen_strategy_20260524T.md` with
   the approved scope revision, process limitations, commands run, and
   downstream cascade notes.
5. Commit the approved Phase 1 scope revision with:
   `fix(phase1): reopen corrected hadronic scope`

## Required scope split

The revision will separate three branches.

### Still blocked

These remain blocked by the archived hadronic-aftercut files and must not be
fabricated:

- independent local e/mu/tau event classification;
- local `R_l`;
- local `Gamma_l`;
- local `N_nu`;
- local `R_l` alpha_s.

The addendum will retain the existing evidence: no strict two-prong data
population, no recovered local lepton-channel labels, no validated compact
`pid` mapping, and constant `process = -1`.

### Active or reopened

- Hadronic lineshape preparation and eventual fit are reopened only through
  the six v6 blockers listed below. V6 remains a status/downscope package,
  not a human-gate package.
- A replacement thrust support path is reopened only as a reviewed
  evidence path. The current nominal stored `passesAll` plus `t/Thrust` D19
  path remains `unsupported_downscope_required` and cannot be revived
  directly.
- Published-input-derived `R_l` and `N_nu` are allowed only as labelled
  context/reference quantities with D21 independence/tautology classification.

## Required provenance categories

Every strategy table and every future machine-readable input row must use
exactly one of these categories:

- `measured_from_archived_data`: selected yields, distributions, and
  diagnostics measured directly from local archived data.
- `measured_from_MC`: efficiencies, response matrices, closure quantities,
  and MC-derived correction candidates from local or generated MC.
- `published_external_input`: ALEPH/LEP/PDG/public-paper luminosities, beam
  energies, cross sections, backgrounds, corrections, covariance inputs,
  published `R_l`, published `N_nu`, and other cited external measurements.
- `theory_input`: ISR/QED/electroweak/QCD formulas, perturbative
  coefficients, fit-model assumptions, and theory uncertainties.

## Phase 3 acceptance tests for replacement thrust support

The strategy addendum will require a new Phase 3 artifact before any
replacement thrust path can feed Phase 4a. Acceptance tests:

1. Predeclare the candidate support path before any revised Phase 4b
   10 percent residual is inspected. No branch, binning, correction method,
   covariance size, systematic magnitude, or fit range may be chosen to
   improve the existing 10 percent residuals.
2. Preserve the existing D19 failure numbers as blockers for the current path:
   nominal peak chi2/ndf = 23.2301 with p = 4.14e-40, and 1994 near-peak
   chi2/ndf = 22.4517 with p = 1.22e-38.
3. Establish branch and selection semantics from archive documentation,
   event-by-event recomputation, or a reviewed source. Mechanical branch
   consistency alone is not enough.
4. Demonstrate detector-level support on predeclared peak and 1994 near-peak
   partitions. Default gate: fail if chi2/ndf > 3, p < 0.05, or any single
   pull > 5, unless the strategy addendum formally defines and justifies a
   stricter or different gate before validation.
5. If a calibrated, restricted, coarser-bin, or moment-level path is proposed,
   document why it is physics-defined rather than tuned; classify whether it
   remains a thrust distribution, a thrust moment result, or a different
   observable.
6. Pass unfolding-convention gates before observed thrust or thrust alpha_s:
   precise particle-level definition, split-sample closure, graded stress
   tests, prior/model dependence, covariance PSD and condition checks,
   full-covariance chi2, and an alternative correction method cross-check.
7. Use event-shape method-parity sources already in the record
   (ALEPH 2004, OPAL 2005, OPAL 2011) and retry LEP corpus tools if exposed.
8. If no replacement path passes, keep thrust blocked narrowly and preserve
   the hadronic lineshape branch.

## Hadronic lineshape blocker-resolution path

The strategy addendum will convert the v6 blockers into explicit acceptance
tests:

1. `exact_local_period_and_luminosity_denominator_mapping`: produce a
   reviewed mapping from local archived rows/runs/energies to published ALEPH
   luminosity denominators. No luminosity may be derived from selected counts.
2. `correction_background_applicability`: activate only source-backed
   correction and background inputs applicable to the compact aftercut
   archive; Table 21 remains validation-only, not calibration.
3. `full_generated_to_selected_efficiency`: resolve generated-before versus
   selected-denominator semantics, derive MC efficiency as
   `measured_from_MC`, and establish scan-wide applicability or block final
   scan results.
4. `offpeak_acceptance_or_detector_mc`: recover off-peak detector MC or a
   cited acceptance-versus-energy correction with uncertainty/covariance.
   Without this, final scan-dependent cross sections remain blocked.
5. `full_fit_covariance`: assemble a final covariance including statistical,
   luminosity, beam-energy, efficiency, background, correction, acceptance,
   and model terms, with PSD and condition-number checks.
6. `isr_convoluted_fit_implementation`: replace the toy Lorentzian diagnostic
   with a cited ISR-convoluted Breit-Wigner/ZFITTER-equivalent fit contract
   before quoting `M_Z`, `Gamma_Z`, or `sigma0_had`.

The v6 reduced fit stays a non-final diagnostic with poor GoF. It does not
authorize a measurement, human gate, Phase 4c, or full unblinding.

## Literature and source status

The revised scope will state:

- LEP RAG/corpus tools were unavailable in prior recorded sessions.
- Public ALEPH/LEP sources were used as fallback, including ALEPH EP-99-104,
  LEP EWWG 2006, OPAL/L3 method references, PDG/QCD sources, and public
  event-shape references.
- ALEPH Ref. 41 / ALEPH 99-086 / PHYSIC 99-033 and schema-matched off-peak
  detector MC or acceptance corrections remain unrecovered.
- Future agents must retry LEP corpus/RAG retrieval if those tools appear;
  otherwise they must continue with cited public sources and log the
  limitation.

## Conventions enumeration under corrected scope

### Extraction convention

- MC pseudo-data for Phase 4a: Will implement for any extraction-like
  expected result; real data must not be used to compute Phase 4a final
  expected values.
- Fixed random seed: Will implement for pseudo-data, MC splits, and the
  10 percent validation split.
- Per-subperiod granularity: Will implement for hadronic lineshape rows
  where local-to-published mapping is validated.
- Counting vs likelihood extraction: Will implement as a hadronic
  lineshape fit with covariance; local `R_l` counting is not applicable
  because the local lepton branch remains blocked.
- Uncertainty propagation: Will implement for hadronic lineshape and
  published-input-derived context quantities; no local lepton uncertainty
  budget will be fabricated.
- Efficiency binning and MC efficiency model: Will implement for hadronic
  efficiency and any future valid thrust support; not applicable to blocked
  local lepton channels.
- Calibration independence: Will implement. Back-substitution from Table 21
  or reference cross sections may be diagnostic only.
- Tag/hemisphere efficiency correlation: Not applicable because no
  double-tag or hemisphere-counting result is active.
- Background contamination/composition: Will implement for hadronic
  lineshape only with source-specific measured or cited uncertainties.
- MC model dependence, flavour/sample composition, and production fractions:
  Will implement where they affect hadronic efficiency, correction, or
  thrust response; blocked local lepton-channel composition remains not
  applicable.
- Independent closure, parameter sensitivity, operating-point stability,
  per-subperiod consistency, and 10 percent diagnostic sensitivity:
  Will implement for active hadronic or approved replacement thrust paths
  before any human gate.

### Unfolding convention

- Precise particle-level definition: Will implement for any approved
  replacement thrust path; current D19 remains unsupported for direct use.
- Correction procedure with closure/stress validation: Will implement before
  observed thrust or thrust alpha_s is quoted.
- Statistical, systematic, and total covariance matrix: Will implement with
  PSD and condition-number checks.
- Alternative method cross-check: Will implement for a replacement thrust
  path; if no valid path exists, thrust remains blocked.
- Literature extraction from at least two references: Will implement using
  ALEPH 2004, OPAL 2005, OPAL 2011, and any newly available corpus sources.
- Prior/model dependence and data/MC input validation: Will implement before
  observed thrust or alpha_s. Current D19 failures remain visible evidence,
  not tunable residuals.
- Unfolding conventions are not applicable to the hadronic lineshape fit
  except where detector-response or efficiency corrections are used as
  supporting inputs.

## Verification and review plan after edits

Planned local checks:

```bash
pixi run py - <<'PY'
from pathlib import Path
checks = {
    'phase1_strategy/outputs/STRATEGY_SCOPE_REOPEN_20260524T.md': [
        'measured_from_archived_data',
        'current D19',
        'exact_local_period_and_luminosity_denominator_mapping',
    ],
    'prompt.md': [
        'scope reopen',
        'current D19',
        'replacement thrust',
    ],
    'COMMITMENTS.md': [
        'measured_from_MC',
        'published_external_input',
        'theory_input',
        'unsupported_downscope_required',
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
git status --short
```

Formal review after the approved edit must be a Phase 1 4-bot strategy
review using the repository-defined roles and `model: "opus"` where the
orchestrator interface supports it. In this interface I cannot enforce that
model override, so any local review emulation would be logged as inherited
model only and should not be mistaken for an opus-panel review.

## Stop condition

After this plan is approved, I will make only the Phase 1 scope/commitment
edits above, run the verification checks, and commit. I will not authorize
the Phase 4b human gate, Phase 4c, full unblinding, or any final physics
result.
