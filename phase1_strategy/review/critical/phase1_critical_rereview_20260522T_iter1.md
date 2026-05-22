# Phase 1 Critical Re-Review: ALEPH Z Lineshape Strategy, Iteration 1

Reviewer role: critical reviewer  
Artifact under review: `phase1_strategy/outputs/STRATEGY.md`  
Prior verdict: `phase1_strategy/review/arbiter/phase1_arbiter_20260522T_phase1.md`  
Fixer log: `phase1_strategy/logs/fixer_phase1_iter1_20260522T.md`

## Inputs and RAG Status

I read `agents/critical_reviewer.md`, `prompt.md`, the revised strategy, the prior arbiter verdict, the fixer log, `experiment_log.md`, `retrieval_log.md`, `methodology/06-review.md`, `methodology/03-phases.md`, `methodology/appendix-plotting.md`, `phase1_strategy/CLAUDE.md`, and `conventions/extraction.md`. No dedicated RAG tools (`search_lep_corpus`, `get_paper`, `compare_measurements`) are exposed in this environment, so I did not invent corpus results. I used the strategy, logs, methodology, conventions, and spot checks against the cited public primary sources.

Phase 1 produced no figures or compiled PDF, so the figure/PDF visual checks are not applicable at this gate. The plotting appendix was read for later-phase checklist coverage.

## Verdict

**PASS for critical re-review.**

The revised artifact resolves the prior arbiter's Category A and B items. I find no new Category A or B blockers. One Category C suggestion is recorded below; it does not block Phase 1 advancement.

| Category | Count |
|---|---:|
| A | 0 |
| B | 0 |
| C | 1 |

## Arbiter Item Verification

| Arbiter item | Re-review status | Evidence |
|---|---|---|
| A: published numerical validation targets incomplete | Resolved | The revised table now covers all requested outputs: $M_Z$, $\Gamma_Z$, $\sigma^0_\mathrm{had}$, $R_\ell$, $N_\nu$, and $\alpha_s(M_Z)$ with cited central values and uncertainties in `STRATEGY.md:55-62`. OPAL and L3 are now explicitly method-context references, not ambiguous numerical targets, in `STRATEGY.md:64-67`. Public source spot checks agree with the inserted values: the ALEPH abstract gives the same lineshape, $N_\nu$, and $\alpha_s(M_Z)$ numbers; the LEP EWWG source gives $N_\nu=2.9840 ± 0.0082$ and the Z-pole combination values; the PDG QCD review gives $\alpha_s(M_Z)=0.1180 ± 0.0009$ and the electroweak value $0.1221 ± 0.0027$. |
| B: background/control strategy too generic | Resolved | A source-by-source table now lists two-photon, four-fermion, cosmic, beam-gas/beam-wall, Bhabha t-channel and s/t interference, lepton mis-ID, and tau/hadron migration with affected categories, control/sideband handles, normalization strategy, and uncertainty source in `STRATEGY.md:101-109`. The strategy explicitly avoids guessed normalizations and makes Phase 2 measurement of fractions mandatory in `STRATEGY.md:99`. |
| B: independent generator/model comparison not actionable | Resolved | [D13] states that archived ALEPH MC remains the detector-level correction source and independent generators are model comparisons only in `STRATEGY.md:135`. The first attempts are named: PYTHIA 8 Monash and HERWIG 7, with particle-level scope and variables in `STRATEGY.md:137`. The action sequence and infeasibility evidence requirements are listed in `STRATEGY.md:139-145`. |
| B: Phase 2/3 gates lacked thresholds | Resolved | The handoff table now gives pass/conditional/fail actions for lepton recoverability, labels/control purity, MVA input data/MC chi2/ndf, preselection energy dependence, event weights, selection comparison, and luminosity/energy matching in `STRATEGY.md:357-365`. The MVA rule carries concrete thresholds: chi2/ndf <= 3 accept, 3-5 calibrate/reweight, >5 reject unless independently calibrated in `STRATEGY.md:361`. |
| B: luminosity and beam-energy recovery path insufficient | Resolved | [D14] requires a machine-readable luminosity/beam-energy table before quoting absolute lineshape measurements in `STRATEGY.md:159`. The ordered recovery checklist covers ALEPH tables, HEPData, LEP EWWG inputs, event matching by `RunNo`/`Energy`/`year`/period, covariance labels, aggregate-only handling, missing-bin exclusion, and self-consistency-only fallback in `STRATEGY.md:161-170`. |
| B: invisible-width and alpha_s formula contract incomplete | Resolved | The width algebra now states the LEP pole relation and the derived formulas for $\Gamma_{\ell\ell}$, $\Gamma_\mathrm{had}$, $\Gamma_\mathrm{inv}$, and $N_\nu$ in `STRATEGY.md:193-222`, with full-covariance propagation in `STRATEGY.md:224-232`. I also sanity-checked the algebra numerically using the ALEPH table values: with $41.559$ nb converted to natural units, the formula gives $\Gamma_{\ell\ell}=0.084093$ GeV, $\Gamma_\mathrm{had}=1.742833$ GeV, $\Gamma_\mathrm{inv}=0.499987$ GeV, and $N_\nu=2.985875$, consistent at the expected rounded-input level with the ALEPH target $2.983 ± 0.013$. The $\alpha_s$ inversion dependency structure and exact Phase 4a retrieval inputs are now listed in `STRATEGY.md:234-259`. |
| B: limitations lacked attempted-improvement criteria | Resolved | The downscope table now lists required attempts and failure criteria for missing lepton-channel MC/labels, off-peak efficiency with single-energy MC, independent generator/model comparison, and data-driven lepton-ID/control samples in `STRATEGY.md:342-351`. These cover the "attempt before downscope" requirement. |
| C cleanup: electron-channel boundary, split-MC wording, pixi status | Resolved | The electron channel enters the nominal $R_\ell$ average only if Bhabha t-channel and s/t-interference correction and covariance are implemented; otherwise it is a cross-check in `STRATEGY.md:107` and `[D12]` at `STRATEGY.md:323`. Split-MC is labelled split-sample closure, not independent model validation, in `STRATEGY.md:145` and `STRATEGY.md:284`. The pixi prose now matches the experiment log by saying `pixi.toml` was modified to add `all = "true"` in `STRATEGY.md:384`, consistent with `experiment_log.md:28-30`. |

## Phase 1 Requirement Check

- **Physics prompt coverage:** The prompt requests lineshape parameters, $N_\nu$, and $\alpha_s(M_Z)$ from $R_\ell$ in `prompt.md:3-11`; the strategy targets exactly these outputs in `STRATEGY.md:5`.
- **Sample inventory:** Data and MC file counts, event entries, energy ranges, and local constraints are tabulated in `STRATEGY.md:32-49`.
- **Backgrounds and controls:** Backgrounds are classified by hadronic, electron, muon, and tau categories in `STRATEGY.md:73-95`; the new control table in `STRATEGY.md:101-109` gives source-specific handles.
- **Selection approaches:** Phase 3 must compare cut-based and MVA approaches, with a hybrid fallback, in `STRATEGY.md:113-131`. The MVA feasibility boundary and downscope rule are explicit in `STRATEGY.md:123-127`.
- **MVA/generator feasibility:** The strategy requires independent label/control validation before MVA use in `STRATEGY.md:123`; generator/model attempts and failure documentation are specified in `STRATEGY.md:137-145` and `STRATEGY.md:350`.
- **Luminosity circularity protection:** [D1] forbids deriving luminosity from event counts and theory in `STRATEGY.md:7` and `STRATEGY.md:312`; [D14] and the checklist block lineshape measurements without a machine-readable independent table in `STRATEGY.md:159-170`. This matches the extraction-convention warning that circular luminosity derivation is Category A when published luminosities exist (`conventions/extraction.md:216-241`).
- **Convention coverage:** `conventions/extraction.md` requires MC pseudo-data, fixed seed, per-subperiod granularity, uncertainty propagation, efficiency calibration, systematic sources, independent closure or split-sample closure, sensitivity tables, stability, subperiod checks, and 10% diagnostics (`conventions/extraction.md:27-153`). The revised strategy enumerates each corresponding row with "Will implement" or a scoped applicability note in `STRATEGY.md:265-288`, and the broader systematic plan appears in `STRATEGY.md:294-306`.
- **Downscope evidence:** The strategy now requires documented attempted improvements before accepting major limitations in `STRATEGY.md:342-351`.
- **Numerical constants:** I did not find an uncited physics constant in the revised strategy. The public-reference values are attached to ALEPH, LEP EWWG, PDG, Baikov/Chetyrkin/Kuehn/Rittinger, PYTHIA Monash, or HERWIG 7 citations where they enter the plan.

## Regression Checklist

- Validation failures without three remediation attempts: not applicable; Phase 1 has no validation tests.
- Single systematic >80% of total uncertainty: not applicable; no uncertainty budget exists yet.
- GoF toy inconsistency: not applicable; no fit or toys yet.
- Flat-prior gate excluding >50% of bins: not applicable.
- Tautological comparison presented as independent validation: not triggered. The strategy explicitly blocks circular luminosity and labels split-MC closure correctly.
- Visually identical distributions that should be independent: not applicable; no figures.
- Result with >30% relative deviation from reference: not applicable; no results extracted.
- Binding commitments [D1]-[D14]: present in `STRATEGY.md:312-325` and traceable to concrete strategy sections.
- Fit chi2 identically zero: not applicable; no fit yet. The circular-fit protection is present.

No Phase 1 regression trigger is present.

## Category C

### C-1: Make the reference-systematics comparison more granular before Phase 4a

The revised method-context table is adequate for Phase 1, but it is still broad: OPAL is summarized as covering "luminosity treatment, beam energy, selection efficiency, backgrounds, lepton-pair treatment, QED/EW theory corrections, and correlated fit covariance" in `STRATEGY.md:66`, while L3 is summarized at the sample/acceptance/background/trigger level in `STRATEGY.md:67`. This does not block Phase 1 because the convention enumeration and systematic plan now cover the required sources in `STRATEGY.md:265-306`. For Phase 4a, the executor should turn these broad reference summaries into the required row-by-row completeness table against conventions and reference analyses.

## Competing-Group Gap

After fixer iteration 1, a competing group would still likely have a more granular reference-analysis systematic table before inference, but the strategy now contains the binding numerical targets, background/control handles, selection comparison gates, generator fallback, luminosity circularity protection, formula contracts, and downscope evidence requirements needed to advance to Phase 2. The remaining gap is a Phase 4a implementation-detail risk, not a Phase 1 blocker.
