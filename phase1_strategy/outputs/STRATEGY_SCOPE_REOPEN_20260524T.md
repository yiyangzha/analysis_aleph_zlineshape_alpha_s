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

Thrust/event-shape work is reopened only as a Phase 3 support question. This
addendum does not approve or fully define any replacement thrust, moment,
restricted, calibrated, or different event-shape measurement. The current D19
implementation remains `unsupported_downscope_required`; it cannot be revived
directly, and existing Phase 4a/4b thrust artifacts remain audit history only.
Any actual replacement event-shape measurement must receive a new fully
specified Phase 1 addendum and review before Phase 3 may promote it or before
it may feed Phase 4a/4b/4c.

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

## Superseded Decision Map

This addendum is the active traceability surface for stale baseline strategy
language. It does not rewrite the original strategy; it maps the binding
decision labels to their current status.

| Decision | Current status | Scope-reopen interpretation |
| --- | --- | --- |
| D1 | Active guard | Do not derive luminosity from selected counts for any quoted hadronic lineshape measurement. |
| D2 | Downscoped for local measurement | Independent local `N_nu` remains blocked; published-input-derived `N_nu` may appear only as labelled context with D21 classification. |
| D3 | Downscoped/revised | Local `R_l`-based alpha_s remains blocked; current-D19 thrust alpha_s is blocked; any replacement event-shape alpha_s requires D22 plus a new fully specified Phase 1 addendum/review. |
| D4 | Active | ALEPH/LEP lineshape references remain validation and method-parity targets; event-shape references remain source targets only, not approval. |
| D5 | Active guard | Do not proceed as if local four-channel labels exist in the aftercut archive. |
| D6 | Active guard | Four-channel MVA remains infeasible unless external labels or samples are recovered and reviewed. |
| D7 | Downscoped | Local `R_l` counting remains blocked unless missing lepton-channel inputs are recovered. |
| D8 | Active/planned with blockers | Hadronic lineshape preparation remains active, but final fit values require all six blocker gates to pass. |
| D9 | Active guard | Direct missing-energy counting is not the nominal `N_nu` path. |
| D10 | Revised | Local `R_l` alpha_s and current-D19 thrust alpha_s are blocked; replacement event-shape alpha_s is not approved by this addendum and is governed by D22. |
| D11 | Active guard | Systematic variations must come from measured or cited uncertainties. |
| D12 | Downscoped | Electron-channel use in local `R_l` is blocked with the independent local lepton branch. |
| D13 | Active/planned | Archived MC may support hadronic efficiency studies and future support diagnostics, but current-D19 thrust products remain audit history. |
| D14 | Blocked for final results | A reviewed luminosity, beam-energy, and covariance package is required before absolute cross sections or lineshape parameters are quoted. |
| D15 | Revised | Active scope is the hadronic-lineshape preparation branch plus labelled published-input context; blocked four-channel work and unsupported current-D19 work remain separate. |
| D16 | Active | Machine-readable provenance labels must be exactly the four labels in this addendum. |
| D17 | Revised | Unfolding conventions apply only to a future replacement event-shape measurement after a fully specified Phase 1 addendum/review; current-D19 unfolding artifacts are audit history. |
| D18 | Active guard | Published-input-derived `R_l` and `N_nu` are context/reference quantities only. |
| D19 | Downscoped/replaced by D22 for future support | The baseline particle-level thrust implementation is `unsupported_downscope_required` and cannot be revived directly. |
| D20 | Revised | Event-shape correction-method parity is a requirement for a future fully defined replacement measurement, not approval of the current-D19 bin-by-bin or NNLS products. |
| D21 | Active guard | Every published-input or mixed-provenance comparison must be classified as independent, partially correlated/mixed-provenance, or tautological/formula reproduction. |
| D22 | Active support question only | Phase 3 may produce a non-tuned support artifact, but no replacement event-shape measurement is approved or allowed to feed Phase 4 until a new fully specified Phase 1 addendum and review exists. |

## Replacement Thrust Support Path

The current D19 path is not approved. The reviewed Phase 3 regression set
`d19_status = unsupported_downscope_required` for the nominal stored
`passesAll` plus `t/Thrust` support path. The exact current-path failures
must remain visible in downstream artifacts:

| Partition | Current D19 status | chi2/ndf | p-value |
| --- | --- | ---: | ---: |
| nominal peak | `fail_chi2_alarm` | 23.2301 | 4.14e-40 |
| 1994 near peak | `fail_chi2_alarm` | 22.4517 | 1.22e-38 |

The binding D22 rule is support-only. Phase 3 may ask whether the archive has
a plausible, non-tuned event-shape support candidate. It may not promote that
candidate into a measurement. Before any thrust distribution, thrust moment,
calibrated restricted observable, or different event-shape observable enters
Phase 4a/4b/4c, a new Phase 1 addendum and review must define, at minimum:

- particle-level observable, included particles, lifetime threshold, ISR/FSR
  treatment, phase space, normalization, and binning or moment definition;
- reconstructed observable, branch semantics, event selection, and any
  restriction or calibration rule;
- reference targets and citation keys for particle-level spectra, moments,
  theory calculation, hadronization correction, fit range, and alpha-s method;
- correction or unfolding method, covariance construction, alternative-method
  cross-check, and acceptance gates;
- systematic plan with every variation tied to a measured or cited
  uncertainty.

Because this addendum defines no replacement observable at that depth, every
replacement or moment/restricted/different-event-shape candidate has
measurement status `requires_new_phase1_addendum`. No output under this
addendum may set `approved_for_phase4a = true` for a replacement event-shape
measurement.

Any Phase 3 support artifact must be non-destructive and machine-readable,
for example `phase3_selection/outputs/replacement_event_shape_support.json`.
It must include the fields below.

| Field | Required value or acceptance test | Failure consequence |
| --- | --- | --- |
| `candidate_id` | Stable identifier for the support candidate. | Missing field gives `support_schema_failed`; candidate cannot be reviewed. |
| `candidate_class` | One of `thrust_distribution`, `thrust_moment`, `restricted_event_shape`, or `different_event_shape`, used for support inventory only. | Any other value gives `support_schema_failed`. |
| `measurement_definition_status` | `requires_new_phase1_addendum` for all candidates under this addendum. | Any value implying approval gives `phase4_use_blocked`. |
| `approved_for_phase4a` | Must be `false` under this addendum. | `true` is a process failure and blocks downstream use. |
| `uses_current_d19_path` | Must be `false`; the nominal stored `passesAll` plus `t/Thrust` path is not reusable as-is. | `true` gives `blocked_direct_d19_revival`. |
| `d19_failure_summary_present` | Must be `true` and include the two failure rows above. | Missing summary gives `support_review_blocked`. |
| `predeclared_before_4b_residuals` | Must be `true` with timestamp before any revised ten percent residual inspection. | `false` gives `blocked_posthoc_candidate`. |
| `no_tuning_status` | Must be `attested_no_residual_tuning`; branch, selection, binning, covariance, systematic size, fit range, and method cannot be chosen to improve existing ten percent residuals. | Any tuning evidence gives `blocked_tuned_candidate`. |
| `branch_semantics_status` | Must be `reviewed_semantics_passed` from archive documentation, event-by-event recomputation, or reviewed source evidence; mechanical branch agreement alone is insufficient. | Otherwise `support_failed_branch_semantics`. |
| `detector_support_status` | `support_passed` only if predeclared peak and 1994 near-peak partitions satisfy chi2/ndf <= 3, p >= 0.05, and max single pull <= 5. | Otherwise `support_failed_detector_alarm`; no measurement addendum may use it without explaining remediation. |
| `closure_status` | `support_closure_passed` only for independent or split-MC closure with p > 0.05 if a correction method is tested. | Failure keeps the candidate support-only and blocks measurement promotion. |
| `covariance_status` | `support_covariance_passed` only if tested covariance is PSD, condition number < 1e10, and full-covariance chi2 is reported. | Failure blocks measurement promotion. |
| `source_targets` | Must list exact source targets: `aleph_2004_event_shapes`, `opal_2005_event_shape_distributions_moments`, `opal_2011_resummed_nnlo_event_shapes`, plus any newly recovered corpus source. | Missing source targets give `support_sources_incomplete`. |

If no support candidate passes these support tests, event-shape work remains
narrowly blocked while hadronic lineshape preparation continues.

## Hadronic Lineshape Blocker-Resolution Path

The Phase 4b v6 gate identifies the hadronic lineshape work queue. The six
blocking criteria below must be resolved before any final local
`M_Z`, `Gamma_Z`, or `sigma0_had` is quoted.

Every blocker gate must write both markdown and JSON evidence. The JSON rows
must include `blocker_id`, `status`, `artifact`, `source_keys`,
`validation_procedure`, `quantitative_result`, and `failure_consequence`.
The only passing statuses are named in the table.

| Blocker | Required artifact | Passing `status` | Source and citation requirements | Quantitative acceptance and validation | Failure consequence |
| --- | --- | --- | --- | --- | --- |
| `exact_local_period_and_luminosity_denominator_mapping` | `phase3_selection/outputs/hadronic_period_luminosity_map.json` | `period_lumi_mapping_passed` | Local `RunNo`/`EventNo`/`year`/`Energy` grouping plus cited ALEPH Table 4 luminosity and energy rows, and any recovered run-period source. | Every quoted selected event maps to exactly one cited luminosity denominator or is excluded as `excluded_unmapped`; `unmatched_included_events = 0`; included local energy groups match a cited row within the source-reported beam-energy uncertainty; luminosity is never derived from selected counts. | `period_lumi_mapping_blocked`; absolute cross sections and final lineshape parameters remain blocked, with local counts allowed only as inventory. |
| `correction_background_applicability` | `phase4_inference/input_recovery/outputs/hadronic_correction_background_applicability.json` | `correction_background_applicability_passed` | Each correction/background row has central value, uncertainty, covariance key, applicability proof, and citation to ALEPH EP-99-104, Ref. 41 if recovered, local MC, or an independent control source. | Every active row has `applicability_status = source_backed_applicable` and `not_table21_calibration = true`; Table 21 may appear only with `role = validation_reference`; rows lacking uncertainty or covariance linkage are not active corrections. | `correction_background_applicability_blocked`; corrected cross sections and final resonance parameters remain blocked. |
| `full_generated_to_selected_efficiency` | `phase3_selection/outputs/hadronic_generated_to_selected_efficiency.json` | `generated_to_selected_efficiency_passed` | Local MC source, selected-event definition, generated-before-selection denominator definition, and any cited efficiency/acceptance cross-check. | Efficiency must be `measured_from_MC` with generated-before-selection denominator semantics, `0 < efficiency <= 1`, numerator/denominator event counts recorded, and scan-wide applicability or a source-backed extrapolation covariance for every included point. Selected-denominator-only efficiencies have status `selected_denominator_only_blocked`. | `generated_to_selected_efficiency_blocked`; efficiency-corrected scan cross sections and final fit values remain blocked. |
| `offpeak_acceptance_or_detector_mc` | `phase4_inference/input_recovery/outputs/offpeak_acceptance_model.json` | `offpeak_acceptance_passed` | Off-peak detector MC matched to the compact aftercut schema, or a cited acceptance-versus-energy correction with uncertainty and covariance. | Every off-peak quoted point has an acceptance central value, uncertainty, and covariance row; single-energy peak MC alone cannot validate off-peak acceptance. If only peak acceptance is validated, scan-dependent final results remain blocked. | `offpeak_acceptance_blocked`; off-peak corrected cross sections and scan-dependent final lineshape fits remain blocked. |
| `full_fit_covariance` | `phase4_inference/4a_expected/outputs/hadronic_fit_covariance.json` | `fit_covariance_passed` | Statistical, luminosity, beam-energy, efficiency, background, correction, acceptance, and model covariance components, each with provenance and citations or measured-source artifacts. | Total covariance is symmetric and PSD with minimum eigenvalue >= `-1e-10 * max(diagonal)`; condition number < 1e10; component and total matrices are machine-readable; full-covariance chi2 is reported, with diagonal chi2 diagnostic-only. | `fit_covariance_blocked`; no final `M_Z`, `Gamma_Z`, `sigma0_had`, or human-gate package may quote the fit. |
| `isr_convoluted_fit_implementation` | `phase4_inference/4a_expected/outputs/isr_convoluted_fit_contract.json` | `isr_fit_contract_passed` | Cited ISR-convoluted Breit-Wigner, ZFITTER, or demonstrably equivalent LEP lineshape model source, including fit convention and active theory inputs. | Toy Lorentzian status is `toy_diagnostic_only`. Passing requires ISR convolution enabled and reproduction on published ALEPH/LEP source inputs: each of `M_Z`, `Gamma_Z`, and `sigma0_had` must reproduce the cited reference fit within its quoted total uncertainty before local final values are quoted. | `isr_fit_contract_blocked`; resonance-parameter fits remain diagnostics only. |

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

| Convention item | Active branch | Status | Acceptance test | Downstream artifact |
| --- | --- | --- | --- | --- |
| MC pseudo-data for Phase 4a | Hadronic lineshape; published-input context | Will implement | Phase 4a expected values use MC, cited external inputs, or pseudo-data only; full archived-data selected yields may be carried as readiness bookkeeping, not as final expected central values. | `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED.md` |
| Fixed random seed | Hadronic lineshape; replacement support diagnostics | Will implement | Seeds recorded for MC splits, toys, bootstraps, pseudo-data, and ten percent validation splits. | Phase 3/4 JSON metadata |
| Per-subperiod granularity | Hadronic lineshape | Will implement where mapping passes | Results are split by validated local-to-published period/energy denominator; unmapped groups are excluded or labelled blocked. | `phase3_selection/outputs/hadronic_period_luminosity_map.json` |
| Counting vs likelihood extraction | Hadronic lineshape; blocked four-channel branch | Will implement for hadronic fit; blocked for local `R_l` | Hadronic branch uses a covariance-aware likelihood or chi2 fit; local `R_l` counting rows remain blocked until lepton inputs are recovered. | `phase4_inference/4a_expected/outputs/isr_convoluted_fit_contract.json` |
| Uncertainty propagation | Hadronic lineshape; published-input context | Will implement | Correlated inputs propagate through toys, nuisance model, or analytical derivatives checked against toys for dominant terms. | `phase4_inference/4a_expected/outputs/hadronic_fit_covariance.json` |
| Efficiency binning | Hadronic lineshape; future event-shape measurement | Will implement when active | Bins are documented, motivated, and merged or blocked where MC statistics fail the convention target; no hidden fine-bin correction is allowed. | Efficiency or response JSON in Phase 3/4 outputs |
| Data-derived calibration or scale factors | Hadronic lineshape | Conditional; otherwise blocked | Independent control-derived calibration is used if available; if not feasible, the MC value must carry measured/cited data-MC difference or the correction remains inactive. | Correction/background applicability JSON |
| Calibration independence | Hadronic lineshape; published-input context | Will implement | Back-substitution from target cross sections, Table 21 agreement, or count-derived luminosity is diagnostic only and never a calibration. | Hadronic gate JSON and D21 input ledger |
| Tag/selection efficiency | Hadronic lineshape | Will implement | Selection efficiency varied within measured or cited uncertainty and traced to generated-before-selection denominator semantics. | Hadronic efficiency JSON |
| Efficiency correlation | Blocked four-channel double-tag branch | Not applicable because no double-tag or hemisphere-counting result is active | If lepton/double-tag inputs are later recovered, correlation factors must be measured from MC/control data before local `R_l` use. | Future four-channel addendum only |
| MC efficiency model | Hadronic lineshape; future event-shape measurement | Will implement | Alternative generator, cited correction, or documented infeasibility is required; source-specific uncertainty is propagated. | Efficiency/systematics JSON |
| Non-signal contamination | Hadronic lineshape | Will implement | Background fractions have measured/cited central values, uncertainties, and covariance keys before activation. | Correction/background applicability JSON |
| Background composition | Hadronic lineshape | Will implement | Alternative composition model or cited mixture uncertainty is propagated; otherwise background correction is inactive. | Correction/background applicability JSON |
| Hadronization model | Hadronic efficiency; future event-shape measurement | Will implement where relevant | Generator or published nonperturbative variation is source-backed; arbitrary envelopes are not allowed. | Systematics table in Phase 4 |
| Physics parameters | Hadronic lineshape; future event-shape measurement | Will implement where relevant | Z-pole, heavy-flavour, tau, QCD, and event-shape parameters use cited uncertainties only. | Systematics table in Phase 4 |
| Flavour composition | Hadronic lineshape; blocked four-channel branch | Conditional | If a correction depends on flavour mixture, production fractions and uncertainties are cited or measured; local lepton composition remains blocked. | Systematics/input ledger |
| Production fractions | Hadronic lineshape; published-input context | Conditional | Any external production fraction input includes central value, uncertainty, covariance/correlation assumption, and citation. | Input ledger |
| Independent closure test | Hadronic lineshape corrections; future event-shape measurement | Will implement | Independent or split-MC closure pull < 2 sigma for extraction-like corrections; self-consistency-only tests are labelled algebra checks. | Closure JSON and INFERENCE artifacts |
| Parameter sensitivity table | Hadronic lineshape | Will implement | Each MC-derived input reports `abs(dResult/dParam) * sigma_param`; dominant terms are flagged. | Systematics impact JSON |
| Operating-point stability with GoF | Hadronic selection; replacement support diagnostics | Will implement | Selection/candidate variations report extracted value or diagnostic plus chi2/ndf; configurations with chi2/ndf > 3 cannot be selected for precision alone. | Phase 3 support and Phase 4 validation artifacts |
| Per-subperiod consistency | Hadronic lineshape | Will implement where mapping passes | Per-period results and chi2/ndf are reported; inconsistent periods trigger blocker or regression review. | Phase 4b validation artifact |
| Ten percent diagnostic sensitivity | Hadronic lineshape; future event-shape measurement | Will implement in Phase 4b only | Ten percent validation includes diagnostics sensitive to data/MC differences, not only a final derived quantity. | `phase4_inference/4b_partial/outputs/INFERENCE_PARTIAL.md` |
| Circular luminosity pitfall | Hadronic lineshape | Active guard | Published luminosity is used or the result is labelled self-consistency only; deriving luminosity from selected counts blocks measurement claims. | Hadronic period/luminosity map and input ledger |
| Correlated uncertainty treatment | Hadronic lineshape; published-input context | Will implement | Shared systematics are carried as correlated covariance terms, not added in quadrature as independent. | `hadronic_fit_covariance.json` |

### Unfolding Convention

| Convention item | Active branch | Status | Acceptance test | Downstream artifact |
| --- | --- | --- | --- | --- |
| Precise particle-level definition | Replacement event-shape support only under this addendum | Requires new Phase 1 addendum before measurement | Future addendum must define particles, lifetime, phase space, ISR/FSR, normalization, and binning/moment; current D19 definition is unsupported for direct use. | Future `STRATEGY_EVENT_SHAPE_REPLACEMENT_*.md` |
| Correction procedure | Future replacement event-shape measurement | Requires new Phase 1 addendum before Phase 4 use | Correction/unfolding method, response construction, and acceptance gates are fixed before residual inspection. | Future Phase 3/4 artifacts |
| Statistical, systematic, and total covariance | Future replacement event-shape measurement | Requires new Phase 1 addendum before Phase 4 use | Machine-readable covariance is PSD, condition number < 1e10, and full-covariance chi2 is reported. | Future covariance JSON |
| Alternative method cross-check | Future replacement event-shape measurement | Requires new Phase 1 addendum before Phase 4 use | At least one independent correction method is run or reviewed infeasibility is documented before observed results. | Future method-cross-check artifact |
| Literature requirement | Replacement support diagnostics | Will implement as source targeting only | Support artifacts must list `aleph_2004_event_shapes`, `opal_2005_event_shape_distributions_moments`, and `opal_2011_resummed_nnlo_event_shapes`; corpus/RAG retrieval is retried if exposed. | `phase3_selection/outputs/replacement_event_shape_support.json` |
| Closure quality gate | Future replacement event-shape measurement | Requires new Phase 1 addendum before Phase 4 use | Independent or split-sample closure p > 0.05; same-sample algebra checks are not validation. | Future closure JSON |
| Stress tests | Future replacement event-shape measurement | Requires new Phase 1 addendum before Phase 4 use | Graded 5%, 10%, 20%, and 50% shape stresses are attempted and failures/remediations documented. | Future stress-test JSON |
| Prior/model dependence | Future replacement event-shape measurement | Requires new Phase 1 addendum before Phase 4 use | Model dependence is measured using alternative MC or cited correction differences with correlations. | Future systematics JSON |
| Covariance validation | Future replacement event-shape measurement | Requires new Phase 1 addendum before Phase 4 use | PSD, condition number < 1e10, correlation visualization, and full-covariance chi2 are mandatory. | Future covariance/correlation figures |
| Data/MC input validation | Replacement support diagnostics; future measurement | Will implement for support, mandatory for measurement | Predeclared detector-level peak and 1994 near-peak gates use chi2/ndf <= 3, p >= 0.05, max pull <= 5; failures block support. | Replacement support JSON |
| Normalize after correction | Future replacement event-shape measurement | Requires new Phase 1 addendum before Phase 4 use | Distribution normalization is applied after correction/efficiency, not before, unless the future addendum cites a different method. | Future correction artifact |
| Flat systematic estimates | Future replacement event-shape measurement | Requires new Phase 1 addendum before Phase 4 use | Bin-dependent propagation is required; assigned flat shifts are rejected unless a cited source defines them. | Future systematics JSON |
| Double-counting model dependence | Future replacement event-shape measurement | Requires new Phase 1 addendum before Phase 4 use | Shared variation mechanisms are merged or orthogonalized before covariance construction. | Future systematics table |
| Response matching strategy | Future replacement event-shape measurement | Requires new Phase 1 addendum before Phase 4 use | Matching or bin-by-bin response follows published event-shape practice or justifies deviations. | Future response artifact |
| Observable redefinition | Replacement support diagnostics; future measurement | Active guard | Changing from thrust to a moment, restricted observable, charged-only observable, or different event shape is a new observable, not a systematic; it requires the new Phase 1 addendum/review above. | Support artifact plus future addendum |
| Applicability to hadronic lineshape | Hadronic lineshape | Not applicable because the primary branch is a rate/fit problem | Unfolding rules apply only to detector-response inputs if a future correction uses an unfolded distribution. | Hadronic fit artifacts |

## Downstream Cascade

The compliant continuation is:

1. Phase 1 review of this addendum and the updated commitment surface with
   the required strategy review panel.
2. Phase 3 non-destructive re-execution or extension for hadronic handoff and
   replacement thrust support determination.
3. Phase 3 review. Any replacement event-shape candidate remains support-only
   under this addendum; it cannot feed Phase 4a/4b/4c until a new fully
   specified Phase 1 addendum and review approve the measurement.
4. Phase 4a expected inference and analysis-note update under the revised
   scope, with compiled PDF review.
5. Phase 4b ten percent validation rerun only after revised Phase 4a PASS.
6. Human gate presentation only after revised Phase 4b 4-bot+bib PASS and a
   compiled PDF package.

This addendum does not authorize step 6. It does not authorize Phase 4c.

## Verification Commands For This Addendum

The Phase 1 scope-reopen edit and critical-review fixer pass were checked with:

```bash
pixi run py - <<'PY'
from pathlib import Path
import logging
import re

logging.basicConfig(level=logging.INFO, format='%(message)s')
log = logging.getLogger('scope_reopen_check')

def norm(text):
    return re.sub(r'\s+', ' ', text)

checks = {
    'phase1_strategy/outputs/STRATEGY_SCOPE_REOPEN_20260524T.md': [
        'measured_from_archived_data',
        'measured_from_MC',
        'published_external_input',
        'theory_input',
        'measurement status `requires_new_phase1_addendum`',
        '`period_lumi_mapping_passed`',
        '`fit_covariance_passed`',
        '`isr_fit_contract_passed`',
        'condition number < 1e10',
        'full-covariance chi2',
        '| Convention item | Active branch | Status | Acceptance test | Downstream artifact |',
    ],
    'COMMITMENTS.md': [
        'D22 is support-only',
        'new fully specified Phase 1 addendum/review',
        '`approved_for_phase4a = false`',
    ],
}
for path, needles in checks.items():
    text = Path(path).read_text()
    normalized = norm(text)
    missing = [needle for needle in needles if needle not in normalized]
    if missing:
        raise SystemExit(f'{path} missing {missing}')
log.info('scope-reopen text checks passed')
PY
git diff --check
```

Formal review remains required. This local verification checks consistency of
the edit, not physics approval.
