# Phase 1 Arbiter Review: ALEPH Z Lineshape Strategy

Arbiter: Phase 1 arbiter  
Date: 2026-05-22  
Artifact: `phase1_strategy/outputs/STRATEGY.md`  
Reviews adjudicated:

- `phase1_strategy/review/physics/phase1_physics_review_20260522T_phase1.md`
- `phase1_strategy/review/critical/phase1_critical_review_20260522T_phase1.md`
- `phase1_strategy/review/constructive/phase1_constructive_review_20260522T_phase1.md`

## Scope and RAG Status

I read the arbiter role definition, the physics prompt, the strategy artifact, all three review outputs, `methodology/06-review.md`, the Phase 1 section of `methodology/03-phases.md`, `conventions/extraction.md`, `experiment_log.md`, `retrieval_log.md`, `phase1_strategy/CLAUDE.md`, and `pixi.toml`.

The requested LEP RAG tools are not exposed in this environment either. I did not invent or claim corpus results. This adjudication relies on the artifact, review files, logs, local methodology/convention files, and the public-source retrieval recorded by the executor.

## Verdict

**ITERATE.**

The strategy has a sound physics skeleton, especially the non-circular luminosity decision [D1], the conditional lineshape path [D8], the invisible-width choice for `N_nu`, and the refusal to substitute an event-shape `alpha_s` result. It cannot advance because the numerical validation-target table is incomplete for the requested measurement, including `alpha_s(M_Z)`. Multiple Category B issues also need correction before a PASS because they are concrete Phase 1 strategy requirements, not downstream implementation details.

No Phase 1 regression or escalation is required. The issues are local to the strategy artifact and can be fixed in a normal Phase 1 iteration, followed by re-review.

## Structured Adjudication Table

| # | Finding | Source | Their Cat | Final Cat | Rationale |
|---|---|---:|---:|---:|---|
| 1 | Published numerical validation targets are incomplete, especially for `alpha_s(M_Z)`, and OPAL/L3 are ambiguous as numerical targets versus method references. | Critical A-1; Constructive A1; Physics C5 | A, A, C | A | Reviewers disagree only on severity. I side with Category A because Phase 1 explicitly requires extracting published central values and uncertainties from 2-3 reference analyses, and the strategy's table gives ALEPH lineshape/R_l and LEP `N_nu` targets but no `alpha_s(M_Z)` target. The strategy also lists OPAL and L3 without numerical values while planning a final `alpha_s` comparison panel. This blocks the Phase 4 validation-target rule. |
| 2 | Background estimation/control-region strategy is too generic and lacks order-of-magnitude priorities. | Critical B-1; Constructive B5 | B, B | B | Both reviewers agree. Phase 1 requires background estimation strategy and control regions. The strategy classifies backgrounds by channel, but the actual plan is mostly "MC/control regions" without source-specific handles for cosmic, beam-gas/beam-wall, two-photon, Bhabha, lepton mis-ID, and tau/hadron migration. The Phase 1 local instructions also require relative importance estimates. |
| 3 | Independent generator/model-comparison and hadronization plan is conditional, not actionable. | Critical B-2; Constructive B4 | B, B | B | Both reviewers agree in substance. `conventions/extraction.md` requires MC efficiency-model and hadronization comparisons, and Phase 1 methodology requires an independent generator or a documented particle-level fallback. The strategy says "if available or generated" but names no generator/source, generation target, correction-MC role, or failure path. |
| 4 | Phase 2/3 handoff gates are questions without pass/fail thresholds. | Constructive B1 | B | B | Valid single-reviewer finding. The strategy asks the right questions but does not define operational thresholds for lepton recoverability, label reliability, MVA input modeling, preselection energy dependence, or approach comparison. Later Phase 3 decisions need quantitative gates, especially the data/MC `chi2/ndf > 5` MVA-input rejection/calibration rule. |
| 5 | Luminosity and beam-energy recovery path needs a concrete source and failure checklist. | Constructive B2 | B | B | Valid single-reviewer finding. The strategy correctly forbids circular luminosity derivation, but the convention specifically requires exhausting cited paper tables, HEPData, and LEP EWWG inputs before any fallback. A machine-readable luminosity/energy table requirement and missing-bin policy should be in Phase 1. This reduces circular-fit risk before Phase 4. |
| 6 | Invisible-width and `alpha_s(M_Z)` extraction contracts are not formula-complete enough. | Constructive B3; Physics C1, C2 | B, C, C | B | Reviewers disagree on severity. I assign B because the requested derived quantities depend on conventions, unit conversions, covariance propagation, and external electroweak/QCD inputs. The strategy states the route but leaves the Phase 4 formula contract too implicit. This is a fixable Phase 1 weakness that could otherwise create biased or inconsistent Phase 4 implementations. |
| 7 | Limitations and downscope paths lack required attempted-improvement criteria. | Constructive B4; related to Critical B-2 | B, B | B | Valid. The strategy is honest about single-energy MC, possible missing lepton channels, and possible MVA label failure, but several downscope clauses are phrased as "if feasible" without a required attempt list or failure criteria. Methodology requires evidence of attempted improvement before accepting limitations. |
| 8 | Electron-channel decision boundary should be explicit. | Physics C3 | C | C | Valid suggestion. The strategy identifies Bhabha/t-channel complications, but it should state when the electron channel is excluded from the nominal `R_l` average or retained only as a cross-check. This is not a blocker because the complication is already acknowledged. |
| 9 | Split-MC closure must not be overstated as independent generator/model validation. | Physics C4 | C | C | Valid suggestion. The strategy already says pulls must be non-tautological, and `conventions/extraction.md` allows MC splitting when only one sample exists. The revised text should label this as split-sample closure unless an independent generator, production, or data control sample is used. |
| 10 | Pixi audit trail is internally inconsistent. | Critical C-2; Constructive C1 | C, C | C | Both reviewers agree. The strategy says `pixi.toml` was not modified, while `experiment_log.md` records adding `all = "true"` and `pixi.toml` contains that task. This is audit cleanup, not a physics blocker. |

No reviewer Category A or B finding is dismissed. No plot-validator red flags apply because Phase 1 produced no figures.

## Independent Regression and Checklist Audit

- Validation failures without three remediation attempts: **not applicable**. Phase 1 has no validation tests or extracted results.
- Single systematic greater than 80% of total uncertainty: **not applicable**. No uncertainty budget exists yet.
- GoF toy inconsistency: **not applicable**. No GoF or toy distribution exists yet.
- Flat-prior or wholesale bin exclusion greater than 50%: **not applicable**. No bin exclusions exist yet.
- Tautological comparison presented as independent validation: **not triggered yet**. The strategy protects against circular luminosity via [D1]/[D8], but the luminosity recovery plan must be made executable as a Category B fix.
- Visually identical distributions that should be independent: **not applicable**. No figures/distributions were produced.
- Result more than 30% from a well-measured reference value: **not applicable**. No results have been extracted. However, the missing `alpha_s(M_Z)` validation target is Category A because it would prevent this rule from being applied later.
- Binding [D] commitments traceable: **partially traceable but needs repair**. [D1], [D2], [D5]-[D11] are present in the strategy. [D3]/[D4] are weakened by the missing `alpha_s(M_Z)` target and formula contract. [D8] is sound but needs a source/failure checklist for luminosity and beam energy.
- Circular fit/luminosity risk: **recognized but not fully operationalized**. The strategy says not to derive luminosity from event counts and theory cross sections, but Phase 1 must specify the concrete lookup, matching, machine-readable table, and fallback policy so Phase 4 cannot silently drift into a circular fit.
- Fit chi2 identically zero: **not applicable**. No fit has been performed.

There is no regression trigger requiring an investigator at this stage. The required action is a Phase 1 strategy fix and re-review.

## Fixer Instructions

Fix all Category A and B items before requesting re-review. Category C cleanup should be applied in the same iteration because the artifact is already being revised.

1. **Complete the numerical validation-target table.** Add published central values and uncertainties for every requested output: `M_Z`, `Gamma_Z`, `sigma^0_had`, `R_l`, `N_nu`, and `alpha_s(M_Z)`. At minimum, add a cited `alpha_s(M_Z)` target suitable for the planned `R_l` extraction. Decide which 2-3 references are binding numerical validation targets. If OPAL and/or L3 remain in the table, either add their numerical targets or move them to a clearly labelled method/context-reference table.

2. **Add a source-by-source background/control table.** For each major background in each channel, list expected order of magnitude or Phase 2 measurement target, estimate source, control/sideband handle or external reference, normalization strategy, and uncertainty source. Include at least two-photon, four-fermion, cosmic, beam-gas/beam-wall, Bhabha t-channel/s-t interference, lepton mis-ID, and tau/hadron migration.

3. **Make generator/model comparisons actionable.** Name the independent generator/model source to try, for example a specific PYTHIA/HERWIG setup or a cited LEP generator comparison, and state which MC remains the correction source. Define the particle-level-only fallback and what evidence is required before declaring independent generator comparison infeasible.

4. **Convert the Phase 2/3 handoff questions into a decision table.** Include pass/fail or action thresholds for lepton-channel recoverability, generator-label reliability or control-sample purity, MVA input data/MC agreement (`chi2/ndf` accept/reweight/reject policy), preselection efficiency energy dependence, event-weight handling, and the quantitative figure of merit for cut-based versus MVA versus hybrid selection.

5. **Specify luminosity and beam-energy recovery.** Add an ordered checklist covering ALEPH paper tables, HEPData if available, LEP EWWG inputs, matching by `RunNo`/`Energy`/`year`/file period, covariance handling, aggregate-only cases, missing-bin behavior, and the requirement for a machine-readable luminosity/energy table before any Phase 4 absolute cross section or lineshape fit.

6. **Write the Phase 4 formula contract.** Add explicit equations and assumptions for `Gamma_ll`, `Gamma_had`, `Gamma_inv`, `N_nu`, covariance propagation from fitted observables, and the `R_l -> alpha_s(M_Z)` inversion. List the external electroweak/QCD inputs still to retrieve, including scheme, quark-mass/singlet treatment, and N4LO coefficients, and require an independent numerical implementation cross-check in Phase 4a.

7. **Strengthen downscope requirements.** For each major limitation, require attempted improvements before downscope: channel-MC search/generation, off-peak efficiency reweighting or acceptance study, particle-level generator comparison, data-driven lepton-ID/control samples, and documented failure criteria. Replace vague "if feasible" clauses with concrete attempts and evidence requirements.

8. **Apply Category C cleanup.** Add the electron-channel nominal/cross-check decision boundary, label split-MC closure as split-sample closure rather than independent model validation, and correct the pixi status prose to match `experiment_log.md` and `pixi.toml`.

After the fixer updates `STRATEGY.md`, the orchestrator should obtain a fresh re-review that explicitly verifies each A/B item above before advancing Phase 1.

## Final Decision

ITERATE.
