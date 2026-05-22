# Phase 1 Constructive Re-review: ALEPH Z Lineshape Strategy

Reviewer: constructive reviewer  
Session: phase1 rereview after fixer iteration 1  
Artifact: `phase1_strategy/outputs/STRATEGY.md`  
Previous arbiter: `phase1_strategy/review/arbiter/phase1_arbiter_20260522T_phase1.md`  
Fixer log: `phase1_strategy/logs/fixer_phase1_iter1_20260522T.md`

## Verdict

**PASS.**

Finding counts: **A=0, B=0, C=2**.

The revised strategy is stronger in the way that matters: the additions are decision gates and contracts that constrain Phase 2/3/4 behavior, not just explanatory prose. The previous Category A validation-target gap is closed, and the prior Category B items now have enough operational detail to let later executors proceed without silently making physics choices.

## Re-review Scope and Evidence

I read the constructive reviewer definition, physics prompt, revised strategy, previous arbiter verdict, fixer log, experiment log, retrieval log, Phase 1 methodology, review methodology, and `conventions/extraction.md`. RAG tools are still not exposed in this environment, so this review relies on the local artifacts and logged public-source retrieval.

### Arbiter Item 1: Validation Targets

**Resolved.** The revised reference table now covers every requested output. The strategy binds same-experiment ALEPH and LEP/PDG targets in [D4] (`STRATEGY.md` lines 53-62), including an explicit `alpha_s(M_Z)` row with the ALEPH `R_l`-based value and PDG/electroweak-fit comparison values (`STRATEGY.md` line 62). OPAL and L3 are no longer ambiguous numerical targets; they are explicitly method-context references only (`STRATEGY.md` lines 64-67). This gives Phase 4 enough numerical context for pull checks and avoids inventing OPAL/L3 validation obligations without extracted values.

### Arbiter Item 2: Background Controls

**Resolved.** The strategy now has a source-by-source background and control plan with affected channels, Phase 2 measurement target or priority, estimate source, control handle, normalization strategy, and uncertainty source (`STRATEGY.md` lines 97-109). It explicitly covers two-photon, four-fermion, cosmic, beam-gas/beam-wall, Bhabha t-channel and s/t interference, lepton mis-ID, and tau/hadron migration. The table also avoids guessed normalizations by stating that Phase 2 must measure residual fractions where source-specific numbers have not yet been retrieved (`STRATEGY.md` lines 99-103). This is actionable for Phase 2.

### Arbiter Item 3: Generator and Model Plan

**Resolved.** The generator/model comparison is now a real contract rather than a placeholder. [D13] preserves archived ALEPH MC as the detector-level correction source and limits independent generators to model comparisons unless a detector-simulated alternative is found (`STRATEGY.md` line 135). The first concrete attempts are PYTHIA 8 Monash and HERWIG 7 particle-level generation (`STRATEGY.md` line 137), followed by a five-step procedure and a documented infeasibility criterion (`STRATEGY.md` lines 141-145). The extraction convention rows also carry this through for MC efficiency model, hadronization model, and split-sample closure (`STRATEGY.md` lines 277, 280, and 284).

### Arbiter Item 4: Phase 2/3 Handoff Gates

**Resolved.** The former open-ended questions are now a pass/conditional/fail table (`STRATEGY.md` lines 353-365). The table gives concrete actions for lepton-channel recoverability, generator labels/control purity, MVA input modelling, preselection efficiency energy dependence, event-weight handling, selection approach comparison, and luminosity/energy matching. The MVA input gate uses chi2/ndf thresholds of `<= 3`, `3-5`, and `> 5` with explicit accept, calibrate, and reject actions (`STRATEGY.md` line 361). The selection approach gate includes closure pull, operating-point GoF, period consistency, and electron-channel requirements (`STRATEGY.md` line 364).

### Arbiter Item 5: Luminosity and Beam-Energy Recovery

**Resolved.** The revised strategy makes a machine-readable luminosity and beam-energy table a hard prerequisite before quoting absolute cross sections or lineshape parameters (`STRATEGY.md` line 159). The recovery contract covers ALEPH tables, HEPData, LEP EWWG inputs, matching by local metadata, covariance labels, aggregate-only handling, missing-bin exclusion, and self-consistency-only fallback (`STRATEGY.md` lines 157-170). This directly addresses the circular-fit risk identified by the arbiter and is repeated in the binding decision list as [D14] (`STRATEGY.md` line 325).

### Arbiter Item 6: Formula Contract

**Resolved for Phase 1.** The strategy now fixes the Phase 4 algebra while leaving numerical constants to cited retrieval, which is the correct Phase 1 boundary. The width contract states the pole relation, natural-unit conversion requirement, lepton-universality assumption, expressions for `Gamma_ll`, `Gamma_had`, `Gamma_inv`, and `N_nu`, and full-covariance propagation (`STRATEGY.md` lines 187-232). The `R_l -> alpha_s(M_Z)` section gives the dependency structure, requires the exact cited formula before any result is quoted, and lists external EW/QCD inputs and independent implementation checks still required before Phase 4a (`STRATEGY.md` lines 234-259). This is enough to prevent ad-hoc Phase 4 formula choices.

### Arbiter Item 7: Downscope Requirements

**Resolved.** The downscope table now requires concrete attempted improvements and failure criteria before limitations can be accepted (`STRATEGY.md` lines 342-351). It covers missing lepton-channel MC/labels, off-peak efficiency with single-energy MC, independent generator/model comparison, and data-driven lepton-ID/control samples. This matches the methodology requirement that limitations must show attempted improvement, not just be declared.

### Arbiter Item 8: Cleanup

**Resolved.** The electron channel now has a nominal/cross-check decision boundary through [D12] in both the Bhabha row and binding decisions (`STRATEGY.md` lines 107 and 323). Split-MC closure is no longer overstated as independent model validation (`STRATEGY.md` lines 145 and 284). The pixi status prose now acknowledges the current no-op `all = "true"` placeholder instead of claiming no change (`STRATEGY.md` lines 382-386), consistent with `experiment_log.md` and `pixi.toml`.

## Convention and Methodology Checks

- Applicable convention coverage: **sufficient for Phase 1.** The strategy enumerates the extraction convention sources and marks each as "Will implement" with specific local handling where needed (`STRATEGY.md` lines 261-287).
- Reference context: **sufficient for Phase 1.** ALEPH and LEP/PDG targets are numerical validation references; OPAL and L3 are method-context references with explicit non-binding status (`STRATEGY.md` lines 53-67).
- Uncertainty honesty: **improved.** The strategy forbids arbitrary systematic inflation via [D11] (`STRATEGY.md` line 292) and includes data/MC calibration and measured/cited uncertainty language in the background, convention, and systematic plans.
- Limitation honesty: **improved.** The strategy now contains attempted-improvement requirements before downscope (`STRATEGY.md` lines 342-351).
- Resolving power context: **acceptable at Phase 1.** Numerical targets are in place for Phase 4 comparison; resolving power cannot be quantified until Phase 4a expected uncertainties exist.

## Category A Findings

None.

## Category B Findings

None.

## Category C Findings

### C1. Make "high-purity" lepton seed selections numeric during Phase 2

Evidence: the Phase 2/3 handoff table requires e, mu, and tau candidates to form "stable high-purity seed selections" (`STRATEGY.md` line 359), while the next row uses the quantitative split-sample closure pull threshold for the full four-channel migration matrix (`STRATEGY.md` line 360).

Why this is only Category C: the closure and fail-action gates are strong enough to prevent Phase 3 from advancing with unusable labels. Still, Phase 2 should define the actual purity/stability metric once labels or control regions are known, so "high-purity" does not remain a subjective phrase.

### C2. Expand the reference-systematics comparison before Phase 4a

Evidence: OPAL and L3 are correctly moved to method-context-only status (`STRATEGY.md` lines 64-67), and the systematic plan covers the required groups (`STRATEGY.md` lines 290-306). The current reference-analysis table is concise rather than a row-by-row comparison of each published systematic program.

Why this is only Category C: the binding numerical targets and systematic categories are now present, so Phase 2/3 are not blocked. Before Phase 4a, the executor should expand this into the systematic completeness table required by the review protocol, comparing conventions, ALEPH, OPAL/L3 method context, and this analysis source by source.

## Regression Checklist

No regression trigger is present at Phase 1. There are no validation tests, results, GoF values, fit chi2 values, figures, bin exclusions, or systematic budgets yet. The main potential future regression risk, circular luminosity recovery, is now explicitly guarded by [D1], [D8], and [D14] (`STRATEGY.md` lines 7, 151, and 159).

## Closeout

The fixer iteration addressed the prior arbiter items with auditable commitments. The strategy is ready to advance from the constructive-review perspective.
