# Phase 4a Physics Re-Review

Role: focused physics reviewer  
Target: Phase 4a expected-results artifact and AN after critical re-review fixes  
Verdict: **PASS**

## Scope and Evidence Read

I read the governing physics-review template from `/sandbox/work/jfc/src/agents/physics_reviewer.md`; the requested local `agents/physics_reviewer.md` path was not present in this repository. I read in full: `prompt.md`, `phase1_strategy/outputs/STRATEGY.md`, `COMMITMENTS.md`, `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED.md`, `ANALYSIS_NOTE_4a_v1.md`, `expected_diagnostics.json`, `blocker_matrix.json`, `aleph_ep_99_104_mapping.json`, the prior Phase 4a arbiter review, and the critical re-review. The compiled PDF exists at `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v1.pdf` with size 562595 bytes.

I inspected representative figures sufficient for this focused physics review: `energy_coverage`, `charged_multiplicity`, `particle_multiplicity`, `archive_cutflow`, `selection_approach_comparison`, `selected_charged_multiplicity`, and `selected_thrust`. I did not enumerate every figure because the dedicated plot validator covers full image validation.

## Physics Questions

1. **Is the blocked-method conclusion physically honest and defensible?**  
Yes. The prompt asks for Z lineshape parameters, invisible-width `N_nu`, and an `R_l`-based `alpha_s(M_Z)` extraction. The current artifacts correctly state that the required model cannot be built: `expected_diagnostics.json` has `can_quote.M_Z_Gamma_Z_sigma0_had = false`, `can_quote.R_l_N_nu_alpha_s = false`, null physics results for all six requested outputs, no closure tests, no propagated systematics, and no figures produced by Phase 4a inference. The blocker matrix identifies missing lepton/inclusive samples or per-channel counts, missing validated q qbar/e/mu/tau labels or PID mapping, incomplete luminosity/beam-energy period mapping and covariance, missing off-peak detector-level MC or acceptance correction, and the downstream `R_l -> alpha_s` theory contract. Those are real physics blockers, not cosmetic documentation issues.

2. **Did the fixes introduce fake expected results, circular luminosity use, event-shape alpha_s substitution, or hadronic-only redefinition?**  
No. `INFERENCE_EXPECTED.md` explicitly says no real-data result is computed, no luminosity is derived from event counts, no event-shape `alpha_s` substitute is introduced, and no correction factors, response matrices, closure tests, or likelihoods are fabricated. The AN repeats this at the introduction, systematics, cross-checks, null-results table, and conclusion. The ALEPH Table 4 recovery is used only for metadata mapping; `aleph_ep_99_104_mapping.json` records `no_luminosity_fit_or_event_count_luminosity_derivation = true`, and Table 21 is documented as source context only, not a fit target.

3. **Are D1, D9, D10, and D15 respected?**  
Yes. D1 is respected because no local event counts are divided by fitted or back-solved luminosity; luminosity remains a partially recovered but inactive external input. D9 is respected because no direct missing-energy `N_nu` proxy is quoted. D10 is respected because thrust, sphericity, and aplanarity are explicitly diagnostic and not used to extract `alpha_s(M_Z)`. D15 is respected because the note preserves the original requested measurement as blocked and does not redefine success around the hadronic-only archive diagnostics.

4. **Are representative figure disagreements honestly presented as diagnostics rather than precision controls?**  
Yes. The inspected multiplicity and selected-variable ratio plots show non-negligible data/MC disagreements: charged multiplicity is labelled `chi2/ndf = 36.09; poor`, particle multiplicity `90.99; poor`, selected charged multiplicity `25.05`, and selected thrust `6.57`. The AN captions and text use these as evidence for recoverability limits, modelling warnings, and the event-shape-substitution guard. They are not used as calibration controls, systematic constraints, efficiency corrections, or expected-result inputs. The energy-coverage plot honestly shows scan data versus single-energy MC, supporting the off-peak detector-modelling blocker. The archive cutflow and selection-comparison plots are accounting/diagnostic plots, not precision validation.

## Findings

No Category A findings.

No Category B findings.

Category C: `selected_charged_multiplicity` has visibly awkward y-axis/ratio-panel label overlap in the PNG rendering. This is a presentation issue for the plot/rendering reviewers, not a physics blocker, because the plot's physics interpretation is already diagnostic and correctly caveated.

## Regression Checklist

- Validation test failures without three documented remediation attempts: no active validation test exists.
- Single systematic >80% of total uncertainty: no systematic budget exists.
- GoF toy inconsistency: no GoF toys or observed chi2 exist.
- Flat-prior gate excluding >50% of bins: no such gate exists.
- Tautological comparison presented as independent validation: no; the Table 4 mapping is metadata-only and explicitly not a validation fit.
- Visually identical independent distributions: no evidence from inspected figures.
- Result >30% from a well-measured reference: not applicable because no local result is quoted.
- D1-D15 commitments silently replaced: no; D1, D9, D10, and D15 are enforced, and other relevant commitments are blocked/downscoped with evidence.
- Fit chi2 identically zero: not applicable because no fit is performed.

## Recommendation

**PASS.** The Phase 4a blocked-method conclusion is physically honest and defensible. The fixes did not introduce fake expected results, circular luminosity, event-shape `alpha_s`, or a hadronic-only redefinition of the measurement.
