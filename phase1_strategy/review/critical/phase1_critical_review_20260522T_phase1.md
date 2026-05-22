# Phase 1 Critical Review: ALEPH Z Lineshape Strategy

Reviewer role: critical reviewer.
Artifact under review: `phase1_strategy/outputs/STRATEGY.md`.
Physics prompt: `prompt.md`.

RAG status: the requested LEP RAG tools (`search_lep_corpus`, `get_paper`,
`compare_measurements`) are not exposed in this session. I used the local
artifact/retrieval log and limited web source checks against the cited public
CDS/arXiv records. This limitation matches `retrieval_log.md:5-6`.

## Verdict

Do not PASS yet. I found 1 Category A issue and 2 Category B issues that must
be resolved before Phase 1 can advance. I also found 2 Category C cleanup
items.

Counts:

| Category | Count |
|---|---:|
| A | 1 |
| B | 2 |
| C | 2 |

## Findings

### A-1: Published numerical reference targets are incomplete, including for the requested `alpha_s(M_Z)` result

The Phase 1 methodology requires the strategy to identify 2-3 reference
analyses, tabulate their systematic programs, and "Extract published numerical
results (central values and uncertainties at representative kinematic points)"
before Phase 4 (`methodology/03-phases.md:227-233`). The review protocol says
Phase 1 omissions in the reference/systematic completeness check are Category A
when not justified (`methodology/06-review.md:301-304`).

The strategy table includes four references
(`phase1_strategy/outputs/STRATEGY.md:53-58`), but only
ALEPH 1999 and LEP EWWG 2006 have numerical targets. The OPAL row says only
"OPAL reports final Z resonance parameters"
(`phase1_strategy/outputs/STRATEGY.md:57`), and the L3 row says only "L3
reports Z-resonance cross sections..."
(`phase1_strategy/outputs/STRATEGY.md:58`), with no central values or
uncertainties. The retrieval log shows those OPAL and L3 sources were
retrieved (`retrieval_log.md:15-18`), so the missing numerical targets are not
explained by absent source access.

The prompt explicitly asks for `alpha_s(M_Z)` from `R_l`
(`prompt.md:3-10`). The strategy commits to this route
(`phase1_strategy/outputs/STRATEGY.md:26`,
`phase1_strategy/outputs/STRATEGY.md:118`,
`phase1_strategy/outputs/STRATEGY.md:188`), but the reference/validation table does
not give any published `alpha_s(M_Z)` validation target. The ALEPH 1999 source
cited by the strategy publishes an `alpha_s(M_Z)` result and a neutrino-count
result in the same Zedometry paper, but the ALEPH table row in the strategy
only lists `M_Z`, `Gamma_Z`, `sigma^0_had`, and `R_l`
(`phase1_strategy/outputs/STRATEGY.md:55`).
This leaves the Phase 4 validation-target rule without a binding comparison
for one of the requested outputs.

Required fix: choose the 2-3 reference analyses that are actually binding and
extract central values plus uncertainties for the observables they constrain.
At minimum, add a published `alpha_s(M_Z)` target from ALEPH/PDG or another
cited source, and either add OPAL/L3 numerical targets or remove/relocate those
rows as non-binding context. If a reference is retained only for methodology,
label it as such and do not count it as one of the 2-3 numerical validation
references.

### B-1: Background estimation/control-region strategy is too generic

Phase 1 requires the strategy to identify backgrounds and propose a background
estimation strategy and control regions (`methodology/03-phases.md:191-193`).
The strategy classifies hadronic, electron, muon, and tau backgrounds
(`phase1_strategy/outputs/STRATEGY.md:62-86`), which is good, but it does not define concrete control
regions or sidebands. The systematic plan reduces the background treatment to
"Estimate two-photon, four-fermion, cosmic/beam backgrounds, mis-ID, and
Bhabha t-channel contributions with source-specific uncertainties from MC or
references" (`phase1_strategy/outputs/STRATEGY.md:174`).

That statement is not enough for a precision lineshape/counting analysis. The
major reducible/instrumental backgrounds named in the artifact have different
control handles: cosmic muons, beam-gas/beam-wall events, two-photon events,
Bhabha t-channel contamination, tau/hadron migration, and lepton
misidentification should not all be delegated to an unspecified "MC/control
regions" bucket.

Required fix: add a table with one row per major background source giving the
planned estimate source, control/sideband definition or external reference,
normalization strategy, and uncertainty source. If a source has no feasible
data control region in the archived ntuples, say that explicitly and make the
external/reference uncertainty binding.

### B-2: Independent generator/model-comparison plan is conditional but not actionable

For measurements, the Phase 1 methodology requires theory comparison inputs to
include at least one generator independent of the MC used for corrections, or
to document the absence as a limitation with a particle-level-only comparison
plan (`methodology/03-phases.md:241-248`). The extraction convention also
requires MC efficiency-model and hadronization-model variations
(`conventions/extraction.md:81-83`, `conventions/extraction.md:96-97`).

The strategy repeatedly makes this conditional rather than actionable:
"if alternative MC can be obtained or generated" for MC efficiency model
(`phase1_strategy/outputs/STRATEGY.md:151`), "using alternative generator
information where available" for hadronization
(`phase1_strategy/outputs/STRATEGY.md:154`), and "Compare available
generators or generated alternatives"
(`phase1_strategy/outputs/STRATEGY.md:177`). It does not name a
generator, data source, generation target, or fallback particle-level-only
comparison. The only related limitation is single-energy MC
(`phase1_strategy/outputs/STRATEGY.md:49`,
`phase1_strategy/outputs/STRATEGY.md:201`,
`phase1_strategy/outputs/STRATEGY.md:208`), which does not cover correction-MC
independence.

Required fix: name the independent generator/model source to try in Phase 4
(for example, a specific PYTHIA/HERWIG setup or a cited LEP generator
comparison), state which MC remains the correction source, and define what
happens if generation/source retrieval fails. If no independent generator is
feasible, add a labelled limitation and a particle-level-only comparison plan.

### C-1: Reference-role accounting should be clarified

The methodology asks for 2-3 reference analyses (`methodology/03-phases.md:227`).
The strategy table contains four entries
(`phase1_strategy/outputs/STRATEGY.md:55-58`): ALEPH, LEP
EWWG, OPAL, and L3. This is not itself a physics error, but it makes the
binding target set ambiguous, especially because the text later says "The
ALEPH and LEP EWWG numbers are binding Phase 4 comparison targets"
(`phase1_strategy/outputs/STRATEGY.md:60`) while OPAL and L3 remain in the same reference table.

Suggested cleanup: split the table into "Binding numerical validation targets"
and "Methodology/context references", or reduce it to 2-3 fully populated
binding references.

### C-2: Pixi status prose contradicts the experiment log

The strategy says "`pixi.toml` was not modified and no `all` task update was
needed for Phase 1" (`phase1_strategy/outputs/STRATEGY.md:242`). The experiment log says "Added
`all = \"true\"` to `pixi.toml`" and then verified `pixi run all`
(`experiment_log.md:28-30`). This is a small audit-trail inconsistency.

Suggested cleanup: update the strategy prose to match the log.

## Checks With No Additional A/B Findings

- Extraction convention coverage: the strategy explicitly activates
  `conventions/extraction.md` and enumerates each standard configuration,
  required systematic source, and validation check in
  `phase1_strategy/outputs/STRATEGY.md:135-162`.
  The two weak spots I found are already captured as B-1 and B-2.
- Unfolding convention applicability: `conventions/unfolding.md:6-10` applies
  to detector-level distributions corrected to particle-level results. The
  nominal strategy is category counting plus corrected rates and width/ratio
  extraction (`phase1_strategy/outputs/STRATEGY.md:5`,
  `phase1_strategy/outputs/STRATEGY.md:24-26`,
  `phase1_strategy/outputs/STRATEGY.md:137`), so the
  statement that unfolding is not applicable to the nominal strategy is
  acceptable. If later phases introduce unfolded differential distributions,
  the strategy correctly says the convention must be activated by update or
  regression (`phase1_strategy/outputs/STRATEGY.md:137`).
- Selection exploration: the strategy commits to at least two qualitatively
  different approaches and gives metrics for the Phase 3 comparison
  (`phase1_strategy/outputs/STRATEGY.md:90-108`). It also gives a concrete
  MVA infeasibility path if labels are not recoverable
  (`phase1_strategy/outputs/STRATEGY.md:100-104`).
- Circularity protection: [D1] and [D8] correctly forbid deriving luminosity
  from the same event counts for quoted measurements
  (`phase1_strategy/outputs/STRATEGY.md:7`,
  `phase1_strategy/outputs/STRATEGY.md:114`,
  `phase1_strategy/outputs/STRATEGY.md:186`,
  `phase1_strategy/outputs/STRATEGY.md:246`), matching the
  extraction-convention circular-luminosity warning
  (`conventions/extraction.md:216-241`).
- Numeric constants: I did not find an uncited physics constant in the strategy.
  The physics values that are present are attached to cited sources
  (`phase1_strategy/outputs/STRATEGY.md:13`,
  `phase1_strategy/outputs/STRATEGY.md:15`,
  `phase1_strategy/outputs/STRATEGY.md:25-26`,
  `phase1_strategy/outputs/STRATEGY.md:55-56`). The issue is missing target extraction, not uncited
  constants.
- Figures: Phase 1 produced no figures or PDF, so the plotting/PDF visual
  checks are not applicable at this gate.

## Competing-Group Gap

If a competing group published the same analysis next month, they would likely
have a complete numerical comparison table for ALEPH/OPAL/L3/LEP targets and a
source-by-source background-control plan before touching Phase 3. Those gaps
are fixable in Phase 1 and should not be deferred.
