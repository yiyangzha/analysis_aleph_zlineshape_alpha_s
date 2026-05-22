# Phase 3 Plan: Revised Selection and Processing

Date: 2026-05-22T20:15:49Z

## Governing Scope

This Phase 3 execution follows the revised Phase 1 strategy and the Phase 2
finding that the local `aftercut` ntuples do not support the original
four-channel event-count measurement by themselves. Phase 3 will not quote
or prepare an independent local-file measurement of `R_l`, `N_nu`, or
`alpha_s(M_Z)`, and it will not quote absolute `M_Z`, `Gamma_Z`, or
`sigma0_had` without an independent luminosity and beam-energy table.

The phase has two conservative goals:

1. Run targeted recovery checks for the missing inputs needed to resume the
   original measurement.
2. Build hadronic-only feasibility and archival-validation diagnostics,
   labelled explicitly as diagnostics rather than the requested full
   measurement.

## Scripts to Write

All persistent scripts will live in `phase3_selection/src/` and will use
`logging` with `rich`, `uproot`, `awkward`, `numpy`, `hist`, `matplotlib`,
and `mplhep` as applicable.

| Script | Purpose | Outputs |
|---|---|---|
| `recovery_checks.py` | Search local data/MC trees and branch schemas for missing channel labels, inclusive or leptonic samples, PID/lepton-ID clues, off-peak MC, and local luminosity/beam-energy tables. Summarize RAG/web-search status from the phase record. | `recovery_status.json`, `strategy_blockers.json` |
| `hadronic_diagnostics.py` | Implement diagnostic hadronic selections and cutflows. Compare at least two approaches: the archive `passesAll` flag and explicit reconstructed cuts; include loose and tight variants where meaningful. Produce machine-readable cutflows, variable-quality decisions, selection comparison, and histogram inputs. | `hadronic_cutflows.json`, `selection_comparison.json`, `variable_quality.json`, `hadronic_histograms.npz` |
| `plot_hadronic_diagnostics.py` | Read Phase 3 machine-readable outputs and create PDF+PNG figures with ALEPH open-data labels, CMS mplhep style, ratio panels with `hspace=0`, and co-generated captions. | `figures/*.pdf`, `figures/*.png`, `figure_captions.json` |
| `write_selection.py` | Render the primary Phase 3 artifact from JSON/NPZ outputs, the revised strategy, and Phase 2 summaries. | `outputs/SELECTION.md` |

## Recovery Checks

The recovery script will check:

- Local file inventory under `/sandbox/work/data` and `/sandbox/work/mc`,
  including non-ROOT and unexpected ROOT files.
- Tree availability, with emphasis on `t`, `tgen`, `tgenBefore`, and any
  tree names suggesting inclusive or leptonic content.
- Branch availability for validated labels or lepton-ID clues:
  `process`, `pid`, `charge`, pass flags, lepton-like names, luminosity,
  beam-energy, run/subperiod, and truth-channel names.
- Whether `process` or analogous labels are non-trivial in reconstructed or
  generator trees.
- Whether `pid` has an authoritative mapping in local metadata. If no mapping
  is present, PID-based electron or muon statements remain diagnostic only.
- Whether data and MC include off-peak detector-level coverage beyond the
  1994 near-peak MC.
- Whether local files contain a machine-readable luminosity or beam-energy
  table. If not, the artifact will document the unrecovered external table as
  a blocker rather than deriving luminosity from event counts.

If a recovery check succeeds, `strategy_blockers.json` will mark the affected
blocker as conditionally resolved and `SELECTION.md` will state that a strategy
review/update is required before activating the full measurement path.

## Hadronic Diagnostic Selection

The diagnostic selections will use reconstructed event-level quantities that
Phase 2 established as present:

- `passesAll` and component pass flags.
- `nChargedHadrons` and `nParticle`.
- `missP`, `missPt`, scalar visible momentum from `pmag`.
- `Thrust`, `Sphericity`, and `Aplanarity` as diagnostic variables only,
  not as precision MVA inputs.

Planned approach comparison:

| Approach | Definition | Figure of merit |
|---|---|---|
| Archive flag | `passesAll` as stored in the ntuple. | Retention, monotonic relation to component flags, data/MC normalized-shape chi2 for diagnostic variables. |
| Explicit loose hadronic | Reconstructed cuts approximating hadronic-Z topology: charged multiplicity, visible momentum proxy, and missing-momentum quality. | Retention and data/MC normalized-shape chi2 on the same variables as the archive flag. |
| Explicit tight hadronic | Stronger version of the explicit cuts to test stability, not a nominal measurement selection. | Retention change and stability of diagnostic data/MC comparisons. |

Every cut used in the explicit selections will have an N-1 or direct
cut-motivation plot. Cutflows will be checked to be monotonically
non-increasing. No correction factors, response matrix, extraction closure,
or lineshape fit will be produced because the full measurement is blocked by
missing channel and luminosity inputs.

## Figures to Produce

Figures will be saved as both PDF and PNG in `phase3_selection/outputs/figures/`.
The exact set may be adjusted if the recovery script finds additional
inputs, but the planned diagnostic figures are:

- Recovery status summary or local input-availability table figure if useful.
- Hadronic selection cutflow comparison for data and MC.
- Selection approach comparison, using retention and diagnostic chi2.
- N-1 charged multiplicity for explicit hadronic selections.
- N-1 scalar visible momentum for explicit hadronic selections.
- N-1 missing momentum or missing transverse momentum for explicit selections.
- Data/MC normalized ratio plots after the selected diagnostic selection for
  charged multiplicity, visible momentum, missing momentum, and thrust or
  sphericity.

Each figure will have a 2-5 sentence caption in `figure_captions.json` and
will be referenced in `SELECTION.md`.

## Pixi Tasks

Add persistent tasks:

- `p3-recovery`
- `p3-diagnostics`
- `p3-plots`
- `p3-artifact`
- `p3`

Update `all` so it runs the full chain through Phase 3:

`p2` chain -> `p3-recovery` -> `p3-diagnostics` -> `p3-plots` -> `p3-artifact`

## Verification

Before final response, run:

- `pixi run p3`
- `pixi run lint-plots`
- `pixi run all`
- `pixi run git diff --check`

Also self-check the Phase 3 artifact against the revised strategy decisions
and `conventions/extraction.md`, explicitly marking blocked full-measurement
requirements rather than omitting them.

## Artifact Structure

`phase3_selection/outputs/SELECTION.md` will include:

- Summary of revised scope and original-objective blockers.
- Targeted recovery checks performed and their status.
- Final decision on whether the original measurement can proceed from
  available inputs.
- Hadronic-only diagnostic object definitions and selections.
- Approach comparison and cutflow tables.
- Variable-quality table and data/MC diagnostic comparisons.
- Method health assessment, with full-measurement correction and closure
  tests marked not applicable because the measurement is blocked.
- Code/pixi commands and open issues.
