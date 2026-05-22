# Phase 1 Constructive Review: ALEPH Z Lineshape

Artifact reviewed: `phase1_strategy/outputs/STRATEGY.md`

Role: constructive reviewer

RAG status: LEP RAG tools were not exposed in this environment. I used the
artifact, logs, methodology, extraction convention, and light source checking
against public references already cited by the strategy.

Verdict: ITERATE. The strategy has the right broad shape, especially the
non-circular luminosity decision, the conditional lineshape path, and the
cut-based/MVA/hybrid classification menu. It should not advance until the
Category A item and Category B items below are resolved.

Finding counts: A=1, B=5, C=1.

## Category A

### A1. Published numerical validation targets are incomplete for the requested measurement

Evidence:
- The physics prompt requests all of `M_Z`, `Gamma_Z`, `sigma^0_had`,
  `N_nu`, and `alpha_s(M_Z)` from `R_l`: `prompt.md` lines 3-11.
- The Phase 1 methodology requires published numerical results, including
  central values and uncertainties, to be extracted during Phase 1:
  `methodology/03-phases.md` line 228.
- The strategy's reference table has numerical ALEPH lineshape and `R_l`
  targets, and an EWWG `N_nu` target, but no `alpha_s(M_Z)` target:
  `phase1_strategy/outputs/STRATEGY.md` lines 53-60.
- The OPAL and L3 rows do not contain central values or uncertainties; they
  only say that OPAL/L3 report final parameters or measurements:
  `phase1_strategy/outputs/STRATEGY.md` lines 57-58.
- The strategy still plans a final comparison panel including
  `alpha_s(M_Z)` against ALEPH, LEP EWWG, and PDG/reference values:
  `phase1_strategy/outputs/STRATEGY.md` line 232. Those values are not
  actually bound as Phase 4 targets.

Why this blocks advancement:
Phase 4 cannot apply the validation-target rule or make the final comparison
plot if Phase 1 has not declared numerical targets for every requested result.
This is not a literature-polish issue: `alpha_s(M_Z)` is one of the requested
deliverables, and the strategy currently has no quantitative published target
or pull definition for it.

Source-check note:
- Public source checking found suitable numerical targets are available, so
  the omission is not justified by inaccessible literature. The strategy
  already cites the ALEPH Zedometry paper at
  https://cds.cern.ch/record/396345/files/ep-99-104.pdf, and OPAL/L3 public
  records are at https://arxiv.org/abs/hep-ex/0012018 and
  https://arxiv.org/abs/hep-ex/0002046.

Required fix:
Add a validation-target table covering every reported quantity: ALEPH, OPAL
or L3 where applicable, LEP EWWG/PDG global targets, and a specific
`alpha_s(M_Z)` reference target with uncertainty and source. For rows retained
as method references rather than numerical targets, say explicitly why no
numeric target is used.

## Category B

### B1. Phase 2/3 handoff gates need pass/fail thresholds, not only questions

Evidence:
- The handoff is currently a list of questions:
  `phase1_strategy/outputs/STRATEGY.md` lines 212-223.
- The MVA approach says labels must be "reliable" and inputs with "poor"
  data/MC agreement must be rejected or calibrated, but does not define
  either threshold: `phase1_strategy/outputs/STRATEGY.md` lines 100-104.
- The methodology gives concrete gates that should be carried into the
  strategy, including data/MC chi2/ndf reporting in Phase 2 and rejecting or
  calibrating variables with chi2/ndf > 5 before MVA use:
  `methodology/03-phases.md` lines 280, 379, and 384; the review protocol
  repeats this at `methodology/06-review.md` lines 182-183.

Why this matters:
The current gates tell Phase 2 what to look at, but not what outcomes trigger
normal advancement, strategy revision, downscope, or regression. That makes it
too easy for Phase 3 to train or select on marginally modelled variables.

Required fix:
Convert the handoff list into a decision table. Include at minimum:
lepton-channel recoverability thresholds, minimum MC/control purity for labels,
MVA input chi2/ndf acceptance/reweight/reject criteria, preselection efficiency
energy-dependence trigger, and the quantitative figure of merit used to compare
cut-based, MVA, and hybrid approaches.

### B2. The luminosity and lineshape recovery path needs a concrete source and failure checklist

Evidence:
- The strategy correctly forbids deriving luminosity from event counts:
  `phase1_strategy/outputs/STRATEGY.md` lines 7, 114, and 186.
- It requires published or independent luminosity per energy point:
  `phase1_strategy/outputs/STRATEGY.md` line 128.
- The systematic plan says to use published ALEPH/LEP luminosity values and
  not quote absolute lineshape measurements if they are not found:
  `phase1_strategy/outputs/STRATEGY.md` line 170.
- The Phase 2 handoff asks whether independent luminosities are available but
  does not specify the recovery sequence, matching criteria, or minimum
  granularity: `phase1_strategy/outputs/STRATEGY.md` lines 218-220.

Why this matters:
The non-circularity decision is strong, but it needs an executable lookup and
validation plan. A later executor needs to know whether aggregate luminosity is
enough, what to do with run/energy mismatches, and which public sources must be
exhausted before falling back to a self-consistency diagnostic.

Required fix:
Add a luminosity/energy recovery checklist: ALEPH paper tables, HEPData if
available, LEP EWWG inputs, run-period matching with `RunNo`/`Energy`/`year`,
beam-energy covariance handling, and explicit actions for aggregate-only or
missing bins. Require a machine-readable luminosity table before Phase 4
absolute cross sections.

### B3. The invisible-width and `alpha_s(M_Z)` extraction paths are not formula-complete enough for review

Evidence:
- `N_nu` is defined as an invisible-width extraction, but the strategy only
  says to derive `Gamma_inv/Gamma_ll` from `sigma^0_had` and `R_l`:
  `phase1_strategy/outputs/STRATEGY.md` line 25.
- `alpha_s(M_Z)` is assigned to N4LO QCD corrections, but the strategy does
  not state the electroweak prefactor, quark-mass/singlet treatment, inversion
  equation, scheme, or closure test: `phase1_strategy/outputs/STRATEGY.md`
  lines 26, 118, and 179.
- The strategy plans a width-extraction diagram connecting
  `sigma^0_had`, `R_l`, `Gamma_inv`, `N_nu`, and `alpha_s(M_Z)`, but the
  corresponding equations and assumptions are not yet specified:
  `phase1_strategy/outputs/STRATEGY.md` line 238.

Why this matters:
The requested final measurement depends on transformations where unit
conversions, lepton-universality assumptions, Bhabha treatment, and
electroweak/QCD inputs can bias the result if handled inconsistently.

Required fix:
Add the explicit Phase 4 formula contract: equations for `Gamma_ll`,
`Gamma_had`, `Gamma_inv`, `N_nu`, covariance propagation from the fitted
observables, and the `R_l -> alpha_s(M_Z)` inversion. List the exact external
inputs still to retrieve and require an independent numerical implementation
cross-check in Phase 4a.

### B4. Limitations need attempted-improvement requirements before downscope

Evidence:
- The single-energy MC limitation is acknowledged:
  `phase1_strategy/outputs/STRATEGY.md` lines 49, 134, and 208.
- MVA labels are allowed to be downscoped if unavailable, with an attempt to
  obtain or generate samples "if feasible": `phase1_strategy/outputs/STRATEGY.md`
  line 102.
- MC model dependence and hadronization comparisons are conditional on
  alternatives being "available or generated," with no required attempt list:
  `phase1_strategy/outputs/STRATEGY.md` lines 151 and 176.
- The methodology requires attempted improvement before accepting limitations:
  `methodology/03-phases.md` line 92.

Why this matters:
The strategy is honest about constraints, but reviewers need proof later that
the analysis tried to recover information rather than simply carrying broad
limitations into the uncertainty budget.

Required fix:
For each major limitation, add concrete attempted-improvement requirements:
search/generate channel MC, attempt off-peak efficiency reweighting or
particle-level generator comparisons, test data-driven lepton-ID/control
samples, and document failure criteria before downscope is accepted.

### B5. Background taxonomy lacks quantitative priorities and control handles

Evidence:
- The strategy lists background classes for hadronic, electron, muon, and tau
  categories: `phase1_strategy/outputs/STRATEGY.md` lines 62-86.
- The Phase 1 instructions require relative-importance estimates, at least at
  order-of-magnitude level: `phase1_strategy/CLAUDE.md` line 62.
- The current text labels some backgrounds as "large enough" or "expected to
  be small" but does not provide approximate rates, expected dominant sources,
  or control-region handles for each channel.

Why this matters:
For a precision rate measurement, the later systematic plan needs to know
which backgrounds are rate-critical, which are shape/radiative-model issues,
and which can be bounded. Without this, Phase 2/3 may spend effort on the
wrong controls.

Required fix:
Add an order-of-magnitude background table by channel. Include likely dominant
backgrounds, expected scale from references or MC to be measured in Phase 2,
and the planned control or sideband handle.

## Category C

### C1. The pixi/all-task audit trail is internally inconsistent

Evidence:
- The strategy says `pixi.toml` was not modified and no `all` task update was
  needed: `phase1_strategy/outputs/STRATEGY.md` line 242.
- The experiment log says `all = "true"` was added:
  `experiment_log.md` line 29.
- `pixi.toml` currently contains `all = "true"` at line 60.

Suggested fix:
Make the strategy and experiment log agree. The current no-op `all` task is
reasonable for Phase 1 because no persistent analysis scripts exist, but the
artifact should not state that `pixi.toml` was unmodified.

## Constructive Closeout

The strongest parts of the strategy are worth preserving: the explicit
anti-circular luminosity decision, the conditional treatment of the lineshape,
the invisible-width choice for `N_nu`, and the refusal to substitute an
event-shape `alpha_s` measurement. The fixes above mainly turn those choices
into auditable Phase 2/3 gates and Phase 4 validation contracts.
