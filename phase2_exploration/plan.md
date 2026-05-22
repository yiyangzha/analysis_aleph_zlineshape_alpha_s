# Phase 2 Exploration Plan

Date: 2026-05-22  
Executor role: `agents/executor.md`  
Phase template: `phase2_exploration/CLAUDE.md`

This plan is written before opening data or MC files and before writing
analysis code. Phase 2 will characterize the archived ALEPH ROOT samples,
audit the `aftercut` processing, establish baseline yields, and determine
whether e+e-, mu+mu-, and tau+tau- event-count measurements remain feasible.

## Governing Inputs

- Required methodology and plotting rules have been read from disk using
  complete-file reads or whole-file extraction fallbacks.
- Upstream strategy gates are binding, especially [D1], [D5], [D8], [D12],
  [D13], [D14], [A1], [A2], [A3], [L1], [L2], and [L3].
- RAG tools are not exposed in this executor session. I will use public-source
  fallback only for object-definition context, append that limitation to
  `retrieval_log.md`, and avoid numeric constants without a cited source.

## Data-Access Order

1. Metadata inventory only: enumerate `/sandbox/work/data` and
   `/sandbox/work/mc`, then inspect ROOT keys, tree names, branches, types,
   entry counts, aliases, and recoverable title/metadata through `uproot`.
2. Small-slice prototype: load at most approximately 1000 events from each
   distinct tree class needed to understand jagged structure, branch semantics,
   weight/flag non-triviality, and candidate lepton/hadron seed definitions.
3. Runtime estimate: time the small-slice processing and extrapolate before
   any full-sample pass.
4. Full metadata/statistics pass only after the estimate shows local execution
   is reasonable. If a full pass is above 2 minutes, use a simple multicore or
   staged approach; if above 15 minutes, stop and document the scale-out need.

## Persistent Scripts

All scripts will live in `phase2_exploration/src/`, use `logging` with
`rich`, and be run only through pixi tasks.

| Script | Purpose | Main outputs |
|---|---|---|
| `inventory_samples.py` | Complete ROOT-file inventory, tree/branch schema, entry counts, branch-type summaries, weight/flag branch audit, and basic metadata recovery. | `outputs/sample_inventory.json`, `outputs/schema_summary.json`, `outputs/weight_flag_audit.json` |
| `explore_events.py` | Small-slice prototype and full pass for event-level summaries, data-quality checks, baseline yields, lepton/hadron seed counts, MC truth availability, generator/tree archaeology, and data/MC comparison inputs. | `outputs/event_summary.json`, `outputs/yields.json`, `outputs/variable_survey.json`, `outputs/histograms.npz` |
| `plot_exploration.py` | Produce Phase 2 figures from the machine-readable summaries and histogram artifacts. | PDF+PNG figures under `outputs/figures/` |
| `write_exploration.py` | Render the primary artifact from JSON/NPZ summaries and a maintained caption table. | `outputs/EXPLORATION.md` |
| `self_review.py` | Run the Phase 2 self-check, including artifact existence, plot-rule grep checks, log updates, and PDF-build result capture. | `review/self/phase2_self_review_*.md` |

## Planned Pixi Tasks

- `p2-inventory`: run the inventory script.
- `p2-explore`: run the event exploration script.
- `p2-plots`: generate Phase 2 figures.
- `p2-artifact`: write `EXPLORATION.md`.
- `p2-self-review`: write the self-review.
- `p2`: run the full Phase 2 chain.
- `all`: replace the current no-op with the Phase 2 reproducibility chain
  because Phase 2 will be the first persistent analysis-code phase.

## Checks and Measurements

### Complete Sample Inventory

- Record every ROOT file under `/sandbox/work/data` and `/sandbox/work/mc`.
- For each file: keys/classes, tree names, branch names/types, entry counts,
  branch interpretations, aliases where present, and file-level metadata.
- Identify energy/year/run coverage from event branches when present.
- Report whether cross-section/luminosity metadata are present locally; if
  absent, flag the independent luminosity lookup as unresolved rather than
  deriving it from event counts.

### Data Archaeology

- Audit all branches whose names suggest weights, flags, quality bits,
  pass/fail decisions, generator metadata, truth labels, or object IDs.
- For scalar candidate branches: unique values when small-cardinality, range,
  mean, finite fraction, and non-triviality.
- For jagged candidate branches: per-event length, flattened value summaries,
  small-cardinality value tables where feasible, and pathological values.
- Characterize `aftercut` processing by comparing branch-level pass flags,
  visible event structure, and available public-source context. Published
  luminosity-by-energy recovery is attempted through public fallback; if not
  found, the preselection-efficiency cross-check remains an explicit Phase 4
  input instead of a computed number.

### Event and Truth Content

- Identify whether MC truth trees contain generator-level particles, PDG IDs,
  status-like flags, hard-process labels, event weights, or channel labels.
- Document generator-level object definitions usable for future PYTHIA/HERWIG
  comparisons: stable-particle candidate status, visible-particle treatment,
  tau-decay visibility, and ISR/FSR observability. If the archive does not
  expose enough truth information, document the missing pieces.

### Baseline Yields and Channel Feasibility

- Report baseline entries by year, file, recovered energy, `passesAll`, and
  relevant preselection flags.
- Build minimal exploratory seed categories only after inspecting branch
  semantics on slices:
  - hadronic seed: high charged multiplicity and event-preselection flags;
  - e+e- seed: low multiplicity, opposite charge if available, high visible
    momentum/energy proxy, electron-like `pid` or particle content if
    interpretable;
  - mu+mu- seed: low multiplicity, opposite charge if available, muon-like
    `pid` or track-only topology if interpretable;
  - tau+tau- seed: low multiplicity, missing-momentum and visible-energy
    topology, separated from e/mu seeds.
- Decide whether the Phase 1 lepton-channel recoverability gate passes,
  is marginal, or fails. If it fails, record a strategy revision input for
  `R_l`, `N_nu`, and `alpha_s(M_Z)`.

### Candidate Variable Survey

- Survey at least the event variables identified in Phase 1 when present:
  charged multiplicity, total particle multiplicity, missing momentum,
  missing transverse momentum, thrust, sphericity, aplanarity, visible
  momentum/energy proxies, ISR/missing-momentum flags, and PID summaries.
- Produce data/MC comparisons normalized to equal area where absolute MC
  normalization lacks independent luminosity/cross-section information.
- Compute chi2/ndf where both samples have enough populated bins; otherwise
  report why the statistic is not meaningful.
- Rank or categorize variables by data/MC modelling quality and, where labels
  or high-purity seed categories exist, by separation power.

## Planned Figures

Each figure will be produced as both PDF and PNG in
`phase2_exploration/outputs/figures/`, with `mh.style.use("CMS")`,
`figsize=(10, 10)`, `mh.histplot`, ALEPH open-data/open-simulation labels,
no titles, no hardcoded numeric font sizes, and captions drafted in the
artifact.

- Data energy spectrum / event-count scan inventory.
- MC truth/reconstruction energy coverage summary.
- Data/MC event-level comparisons for charged multiplicity, total
  multiplicity, missing momentum, missing transverse momentum, thrust,
  sphericity, aplanarity, and visible energy/momentum proxy when present.
- Seed-category yield summary if seeds are supported.
- Weight/flag non-triviality diagnostic for the most relevant non-constant
  branch if present.

## Artifact Structure

`phase2_exploration/outputs/EXPLORATION.md` will contain:

1. Summary
2. Required context and retrieval status
3. Complete sample inventory and schema
4. Data-quality and weight/flag audit
5. MC generation and truth-level archaeology
6. `aftercut` and preselection findings
7. Baseline yields and energy coverage
8. Lepton-channel feasibility decision
9. Candidate variable survey with chi2/ndf and modelling-quality categories
10. Figures with 2-5 sentence captions
11. Strategy revision inputs
12. Code and pixi reproduction commands
13. Open issues for Phase 3 and Phase 4

## Verification and Self-Review

Before final commit, I will run:

- `pixi run p2`
- `pixi run lint-plots`
- `pixi run all`
- minimal Phase 5 PDF stub test with `pixi run build-pdf`, followed by stub
  deletion
- `git diff --check`

I will inspect rendered PNGs enough to catch empty plots, missing experiment
labels, bad legends, axis/title violations, and obvious ratio/normalization
mistakes before writing the self-review.
