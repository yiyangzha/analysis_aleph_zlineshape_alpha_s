# Phase 1 Fixer Iteration 1 Log

## 2026-05-22 18:05 UTC

- Role/protocol: read `agents/fixer.md`; followed understand, locate, fix, verify, propagate, regression-check, and neighborhood-check protocol.
- Scope: edited only `phase1_strategy/outputs/STRATEGY.md`, `experiment_log.md`, `retrieval_log.md`, and this fixer log.

## Findings Addressed

1. Validation targets incomplete.
   - Understand: every requested output needed cited published targets; OPAL/L3 status was ambiguous.
   - Locate: `Reference Analyses and Validation Targets`.
   - Fix: added a full target table for $M_Z$, $\Gamma_Z$, $\sigma^0_\mathrm{had}$, $R_\ell$, $N_\nu$, and $\alpha_s(M_Z)$; made ALEPH, LEP EWWG, and PDG alpha_s context binding; moved OPAL/L3 to method context.
   - Verify: table now has every requested output and each number cites a source.

2. Background/control plan too generic.
   - Locate: `Background Classification`.
   - Fix: added source-by-source control table for two-photon, four-fermion, cosmic, beam-gas/beam-wall, Bhabha t-channel/s-t interference, lepton mis-ID, and tau/hadron migration.
   - Verify: each row has affected channels, Phase 2 target or priority, source, control handle, normalization, and uncertainty source.

3. Generator comparison not actionable.
   - Locate: `Candidate Selection Approaches`.
   - Fix: added [D13] generator/model comparison contract with archived ALEPH MC as correction source, PYTHIA/HERWIG particle-level attempts, and infeasibility evidence requirements.
   - Verify: split-MC closure is explicitly not independent model validation.

4. Phase 2/3 handoff questions lacked thresholds/actions.
   - Locate: `Phase 2 and Phase 3 Handoff`.
   - Fix: replaced questions with decision table covering recoverability, labels/control purity, MVA chi2/ndf thresholds, preselection energy dependence, event weights, selection FOM, and luminosity/energy matching.
   - Verify: each gate has pass, conditional, and fail actions.

5. Luminosity/beam-energy recovery lacked checklist.
   - Locate: `Technique Selection and Justification`.
   - Fix: added [D14] machine-readable table prerequisite and ordered recovery checklist for ALEPH tables, HEPData, LEP EWWG inputs, matching, covariance, aggregate-only cases, missing bins, and self-consistency fallback.
   - Verify: Phase 4 lineshape measurements are blocked unless the table exists.

6. Formula contract incomplete.
   - Locate: after `Correction and Fit Inputs Required`.
   - Fix: added equations for $\Gamma_{\ell\ell}$, $\Gamma_\mathrm{had}$, $\Gamma_\mathrm{inv}$, $N_\nu$, covariance propagation, and the $R_\ell \to \alpha_s(M_Z)$ inversion dependency structure.
   - Verify: external EW/QCD inputs and independent implementation cross-check are required before Phase 4a.

7. Downscope requirements vague.
   - Locate: `Limitations to Carry Forward`.
   - Fix: added concrete required attempts and failure criteria for missing channel MC/labels, off-peak acceptance, generator comparison, and data-driven lepton-ID/control samples.
   - Verify: no major limitation can be accepted without documented attempted improvement.

8. Category C cleanup.
   - Locate: background table, conventions enumeration, and pixi prose.
   - Fix: added electron-channel [D12], renamed split-MC as split-sample closure, and corrected `pixi.toml` status.
   - Verify: nearby sections were scanned for contradictory wording.

## Propagation and Regression Check

- Propagation: no analysis result values were changed; only Phase 1 target/reference values and strategy commitments were added. No downstream artifacts exist yet for these numbers.
- Regression check: no code paths were changed. `pixi run all` passed using the current placeholder task and `git diff --check` passed.
- Neighborhood check: reviewed decision labels [D1]-[D14], limitations [L1]-[L5], convention rows, handoff gates, and pixi status wording for related stale statements.
