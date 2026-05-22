# Added Critical Fix-Check Review: Phase 1 Strategy Iteration 1

Reviewer: Added fresh critical reviewer  
Date: 2026-05-22  
Artifact: `phase1_strategy/outputs/STRATEGY.md`  
Prior arbiter verdict: `phase1_strategy/review/arbiter/phase1_arbiter_20260522T_phase1.md`  
Fixer log: `phase1_strategy/logs/fixer_phase1_iter1_20260522T.md`

## Scope and Read Status

This is an independent fix-verification audit focused on whether fixer iteration 1 resolved the arbiter's eight instructions at lines 62-76 of the prior verdict. I read the critical reviewer definition, the prior arbiter verdict, the revised strategy, the fixer log, `prompt.md`, `methodology/06-review.md`, the Phase 1 section of `methodology/03-phases.md`, `conventions/extraction.md`, `methodology/appendix-plotting.md`, `experiment_log.md`, `retrieval_log.md`, and `pixi.toml`.

The LEP RAG tools named in the role template are not exposed in this session. I used the local retrieval log and a limited public-source sanity check of the cited validation targets; I did not introduce uncited external numbers into this review.

No figures or compiled PDF exist at Phase 1, so the figure-physics and plotting checks are not applicable beyond confirming that no Phase 1 figures were produced.

## Verdict

**ITERATE.**

Fixer iteration 1 resolved the prior Category A validation-target issue and most prior Category B issues. One residual Category B remains: the Phase 2/3 handoff table is present and mostly actionable, but the lepton-channel recoverability gate still lacks an operational numerical purity/stability threshold, leaving a subjective pass condition where the arbiter explicitly asked for pass/fail or action thresholds.

## Eight Arbiter Fix Instructions

| # | Arbiter instruction | Status | Evidence |
|---|---|---|---|
| 1 | Complete numerical validation-target table for all requested outputs; make OPAL/L3 role unambiguous. | PASS | The revised table covers $M_Z$, $\Gamma_Z$, $\sigma^0_\mathrm{had}$, $R_\ell$, $N_\nu$, and $\alpha_s(M_Z)$ with ALEPH and LEP/PDG targets at `STRATEGY.md:55-62`. OPAL and L3 are moved to a method-context table and explicitly marked "Method context only" at `STRATEGY.md:64-67`. |
| 2 | Add source-by-source background/control table. | PASS | The table at `STRATEGY.md:101-109` includes the requested two-photon, four-fermion, cosmic, beam-gas/beam-wall, Bhabha t-channel/s/t interference, lepton mis-ID, and tau/hadron migration rows. Each row has affected categories, Phase 2 target/priority, source, control handle, normalization strategy, and uncertainty source. The text forbids guessed fixed normalizations at `STRATEGY.md:99`. |
| 3 | Make generator/model comparisons actionable. | PASS | [D13] fixes archived ALEPH MC as the detector-level correction source and limits independent generators to model comparison unless detector simulation exists at `STRATEGY.md:135`. The first attempts are named as PYTHIA 8 Monash and HERWIG 7 at `STRATEGY.md:137`, with a concrete five-step action/fallback list at `STRATEGY.md:141-145`. The split-MC caveat is explicit at `STRATEGY.md:145` and in the convention enumeration at `STRATEGY.md:284`. |
| 4 | Convert Phase 2/3 handoff questions into a decision table with thresholds/actions. | FAIL | The table exists at `STRATEGY.md:357-365` and has good quantitative thresholds for MVA input modelling (`chi2/ndf <= 3`, `3 < chi2/ndf <= 5`, and `chi2/ndf > 5`) at `STRATEGY.md:361`, preselection energy dependence (2%) at `STRATEGY.md:362`, closure pull and operating-point GoF at `STRATEGY.md:360` and `STRATEGY.md:364`, and luminosity/energy matching at `STRATEGY.md:365`. However, the lepton-channel recoverability pass condition remains "stable high-purity seed selections" at `STRATEGY.md:359` without a numerical purity threshold, stability metric, or minimum per-period/channel support. This leaves the same subjective loophole the arbiter asked the fixer to close. |
| 5 | Specify luminosity and beam-energy recovery. | PASS | [D14] makes a machine-readable luminosity/beam-energy table a hard prerequisite and lists required fields at `STRATEGY.md:159`. The ordered checklist covers ALEPH paper tables, HEPData, LEP EWWG inputs, RunNo/Energy/year/file-period matching, covariance handling, aggregate-only cases, missing-bin behavior, and self-consistency-only fallback at `STRATEGY.md:163-170`. |
| 6 | Write the Phase 4 formula contract. | PASS | The formula contract requires a reviewed module and independent implementation at `STRATEGY.md:189`. It gives the pole cross-section relation at `STRATEGY.md:196-198`, the lepton-width inversion under lepton universality at `STRATEGY.md:201-207`, $\Gamma_\mathrm{had}$ and $\Gamma_\mathrm{inv}$ definitions at `STRATEGY.md:210` and `STRATEGY.md:216-217`, the $N_\nu$ formula at `STRATEGY.md:219-224`, covariance propagation at `STRATEGY.md:224-232`, and the $R_\ell \to \alpha_s(M_Z)$ dependency structure plus exact-source requirement at `STRATEGY.md:236-259`. I do not see a dimensional error in the width inversion: $\Gamma_Z M_Z \sqrt{\sigma^0_\mathrm{had,nat}/(12\pi R_\ell)}$ has units of energy when $\sigma^0_\mathrm{had,nat}$ is in energy$^{-2}$. |
| 7 | Strengthen downscope requirements. | PASS | The strategy now says downscope is allowed only after concrete attempted improvements fail for documented reasons at `STRATEGY.md:344`. The table covers missing lepton-channel MC/labels, off-peak efficiency with single-energy MC, independent generator/model comparison, and data-driven lepton-ID/control samples with required attempts and failure criteria at `STRATEGY.md:346-351`. |
| 8 | Apply Category C cleanup. | PASS | The electron-channel nominal/cross-check boundary is explicit in the background table at `STRATEGY.md:107` and decision list at `STRATEGY.md:323`. Split-MC is labelled split-sample closure, not independent model validation, at `STRATEGY.md:145` and `STRATEGY.md:284`. Pixi status now matches the experiment log and `pixi.toml`: `STRATEGY.md:384` says `pixi.toml` was modified to add `all = "true"`, while `pixi.toml:60` contains `all = "true"` and `experiment_log.md:28-30` records the same. |

## Findings

### B-1. Handoff gate still leaves lepton recoverability subjective

The arbiter asked for pass/fail or action thresholds for lepton-channel recoverability. The revised handoff table says the pass threshold is that e+e-, mu+mu-, and tau+tau- candidates are present and can form "stable high-purity seed selections" in the periods used for $R_\ell$ (`STRATEGY.md:359`). It does not define "high-purity", "stable", a minimum category yield, a period-consistency threshold, or a minimum channel coverage requirement.

This is weaker than the neighboring gates: MVA-input modelling has explicit `chi2/ndf` bands (`STRATEGY.md:361`), preselection energy dependence has a 2% threshold (`STRATEGY.md:362`), and selection comparison is tied to closure pull < 2 sigma and operating-point `chi2/ndf <= 3` (`STRATEGY.md:364`). Because lepton-channel survival is a known feasibility constraint for $R_\ell$, $N_\nu$, and $\alpha_s(M_Z)$ (`STRATEGY.md:7`, `STRATEGY.md:47`, `STRATEGY.md:336`), an undefined "high-purity" gate could let Phase 2 advance on a subjective judgment.

Required fix: add an operational Phase 2 threshold or action rule for lepton-channel recoverability, for example a minimum purity target or a requirement that any lower-purity seed must still pass a specified closure/migration-matrix/period-stability criterion before it can support the nominal $R_\ell$ extraction. The exact value should be chosen by the strategy owner, but it must not remain an undefined adjective.

## New A/B Issue Check

- Formula errors introduced by the fix: **none found**. The width algebra is dimensionally consistent under the stated lepton-universality assumption (`STRATEGY.md:196-224`), and the alpha_s section explicitly prevents quoting a result before replacing the dependency placeholder with the exact cited formula (`STRATEGY.md:251`).
- Uncited numerical constants introduced by the fix: **none requiring A/B action found**. Published validation values are cited in the target table (`STRATEGY.md:55-62`), the SM invisible-width ratio is cited at `STRATEGY.md:224`, local data/MC inventory numbers are identified as `uproot` metadata checks at `STRATEGY.md:30-45`, and threshold values in the handoff table cite methodology/convention rules where applicable (`STRATEGY.md:360-362`).
- Circularity loopholes introduced by the fix: **none found**. The strategy blocks derived luminosity at `STRATEGY.md:7`, requires an independent machine-readable luminosity/beam-energy table before absolute measurements at `STRATEGY.md:159`, handles aggregate/missing luminosity cases at `STRATEGY.md:168-170`, and repeats the no-back-calculation warning at `STRATEGY.md:388`.

## Regression Checklist

- Validation test failures without three documented remediation attempts: not applicable; Phase 1 has no validation tests.
- Single systematic >80% of total uncertainty: not applicable; no uncertainty budget exists yet.
- GoF toy distribution inconsistent with observed chi2: not applicable.
- Flat-prior gate excluding >50% of bins: not applicable.
- Tautological comparison presented as independent validation: not triggered. Split-MC is explicitly labelled split-sample closure (`STRATEGY.md:145`, `STRATEGY.md:284`).
- Visually identical distributions that should be independent: not applicable; no figures exist.
- Result >30% relative deviation from a well-measured reference value: not applicable; Phase 1 defines targets but extracts no results.
- Binding [D] commitments fulfilled by strategy text: partially. [D1]-[D14] are present at `STRATEGY.md:312-325`; the residual B finding concerns making [D5]/Phase 2 handoff operational enough for later enforcement.
- Fit chi2 identically zero: not applicable; no fit exists.

No Phase Regression trigger is present. The remaining issue is a local Phase 1 fix-and-re-review item.

## Counts

- Category A: 0
- Category B: 1
- Category C: 0

