# Period/Luminosity Mapping Source Extension

Date: 2026-05-24 UTC  
Session: `period_luminosity_mapping_extension_20260524T224955Z`

## Executive Status

`blocked_exact_mapping_not_recovered`

This targeted Phase 4b source-recovery extension found useful public
DPHEP/FCC preservation context and a local `RunNo` overlap diagnostic for one
1995 subset. It did not recover an official or source-supported exact mapping
from local compact archived ALEPH ROOT files (`RunNo`, file name, `Energy`,
year) to ALEPH EP-99-104 Table 4 rows and luminosity denominators.

The blocker
`exact_local_period_and_luminosity_denominator_mapping.current_passes=false`.
The hadronic lineshape path remains source-blocked for absolute
cross-sections, a Phase 4b human gate, Phase 4c, full unblinding, and final
`M_Z`, `Gamma_Z`, or `sigma0_had` values. No Phase 4b 10 percent validation
was run, and no Phase 4b analysis-note or PDF files were created or modified.

## Process Limitations

- Repository instructions require analysis subagents to use `model: "opus"`,
  but this API exposes no opus option. This execution cannot claim opus
  compliance.
- No dedicated Read tool is exposed in this interface, and `rg` is not
  installed. Required context was inspected with non-mutating full-file shell
  fallbacks.

## Source Status Summary

| Source | Evidence recovered | Status |
| --- | --- | --- |
| ALEPH EP-99-104 Table 4, transcribed in `phase4_inference/src/aleph_ep_99_104_inputs.py` | Official period labels, luminosity-weighted energies, luminosities, and luminosity-status notes. | `source_confirmed_but_not_blocker_resolving` |
| 2nd FCC Italy & France Workshop, Jacopo Fanini, `Aleph2EDM4hep.pdf`, 2024-11-06, <https://indico.cern.ch/event/1457081/contributions/6166116/attachments/2960576/5207373/Aleph2EDM4hep.pdf> | Subset-level 1995 runs, CLAS 16 validation context, selected-event counts, example Mini-DST file names, file-size caveat, and FCCAnalysis-vs-ALPHA validation counts. | `source_confirmed_but_not_blocker_resolving` |
| DPHEP Workshop, Jacopo Fanini, `ALEPH2EDM4hep_DPHEP.pdf`, 2024-10-02, <https://indico.cern.ch/event/1432766/contributions/6096160/attachments/2939068/5162972/ALEPH2EDM4hep_DPHEP.pdf> | Prior reviewed source context for the same ALEPH-to-EDM4hep preservation path. Unsupported 1995 run/count strings from an earlier artifact are not reused. | `source_confirmed_but_not_blocker_resolving` |
| Local compact ROOT file `/sandbox/work/data/LEP1Data1995_recons_aftercut-MERGED.root` | Contains local `RunNo` entries overlapping the FCC subset run numbers. Counts do not match the FCC subset count or selected count. | `candidate_only_not_activated` |
| Current nearest-energy local-to-Table-4 diagnostic in `phase3_selection/outputs/hadronic_period_luminosity_map.json` | Candidate row assignments by same-year nearest energy. | `candidate_only_not_activated` |

## FCC Workshop Source Findings

The 2nd FCC Italy & France Workshop slide deck is relevant and citable
preservation context. The locally extracted PDF text supports the following
source-level values:

- A 1995 LEP1 subset at about 91 GeV is shown for runs `37223-37230` and
  `37272-37275`, with `34327` events before the displayed CLAS 16 simple-cut
  selection.
- The displayed CLAS 16 hadronic cuts require at least five TPC tracks with
  impact-parameter, track-coordinate, angular, and charged-track-energy
  requirements. The slide reports `6230` selected events and an illustrative
  luminosity of about `204.2 nb^-1` for that subset.
- The same slide reports simple subset-level hadronic cross-section estimates
  at about 89, 91, and 93 GeV with statistical errors only. These are recorded
  as slide context only; they are not used as local results, corrections,
  calibrations, or luminosity denominators.
- The deck gives an example Mini-DST path
  `/eos/experiment/aleph/LEP1/DATA/MINI/1995/Y15223.44.AL` and states that the
  EDM4hep ROOT file contains only a small part of the data dumped in the text
  file.
- The validation table compares FCCAnalysis and ALPHA CLAS 16 selected counts
  for files `1992/Y15222.40.AL`, `1993/Y15223.10.AL`, `1994/ZD4007.1.AL`,
  `1995/Y15223.28.AL`, and `1995/Y15223.44.AL`, with reported relative
  differences from `0.00%` to `0.04%`.
- The work-ahead slide lists migration of metadata including fill, run,
  luminosity, and detector status to a modern backend as future work. This is
  important negative context: the deck does not present the full metadata
  database or a Table 4 denominator map.

These facts support subset-level ALEPH-to-EDM4hep validation and demonstrate
that run and luminosity metadata exist in the preservation problem domain.
They do not prove that the local compact `LEP1Data*_recons_aftercut-MERGED.root`
files are complete selected samples, do not define any archive sampling or skim
fraction, do not map local compact file names to Mini-DST file names, and do
not assign local compact `RunNo` ranges to EP-99-104 Table 4 rows.

## Local RunNo Overlap Diagnostic

A metadata-only local check was run with `pixi run py` on
`/sandbox/work/data/LEP1Data1995_recons_aftercut-MERGED.root` for the FCC
subset run ranges `37223-37230` and `37272-37275`.

| Quantity | Local compact ROOT value |
| --- | ---: |
| Entries in those run ranges | 4722 |
| `passesAll` entries in those run ranges | 4452 |
| Local run numbers present | `37223`, `37226`, `37228`, `37229`, `37230`, `37272`, `37273`, `37275` |
| Local energy values | about 91.266-91.277 GeV |

This is useful local evidence that some source-mentioned FCC run identifiers
also appear in the compact ROOT `RunNo` branch. It is not enough to activate
the blocker because:

- the local compact count is far below the FCC slide's subset count of
  `34327` events and below the slide's `6230` selected-event count;
- the FCC slide itself warns that an EDM4hep ROOT file may contain only a
  small part of the text dump;
- the local compact file is a merged aftercut ROOT archive, not the cited
  Mini-DST file `Y15223.44.AL`;
- no source states that the local compact `RunNo` namespace is identical to
  the FCC/ALPHA/Mini-DST namespace for all years and rows;
- no source maps the local compact archive to official Table 4 luminosity
  denominators or period splits.

Therefore the local overlap is `candidate_only_not_activated`.

## Previously Rejected DPHEP Claims

The previously rejected 1995 run ranges and event-count strings
`41600-41750`, `41751-41950`, `41951-42499`, `10440`, `53977`, and `13572`
are not reused. The source-supported values in this pass are limited to the
FCC deck values listed above and the local metadata counts measured from the
archived compact ROOT file.

The DPHEP/FCC slide evidence does not prove a global namespace conversion to
local ROOT `RunNo`. At most, this pass observes that the local compact 1995
file contains several `RunNo` values also named in the FCC subset. That is
namespace-overlap evidence, not an official conversion table and not a
Table 4 period/luminosity mapping.

## Blocker Evaluation

| Required proof | Recovered? | Status |
| --- | --- | --- |
| Official run boundaries for every local 1992-1995 Table 4 row | no | `blocked_exact_mapping_not_recovered` |
| Mapping from local compact file names to official Table 4 period labels | no | `blocked_exact_mapping_not_recovered` |
| Mapping from local `RunNo` and `Energy` to official luminosity denominators | no | `blocked_exact_mapping_not_recovered` |
| Treatment of `1994:peak-no-sical` and `1995:peak-pre-scan` as local denominators | no | `blocked_exact_mapping_not_recovered` |
| Local archive prescale, skim, or sampling-fraction semantics | no | `blocked_exact_mapping_not_recovered` |
| Proof that DPHEP/FCC run context converts to local compact ROOT `RunNo` globally | no | `blocked_exact_mapping_not_recovered` |
| Subset-level FCC/ALPHA CLAS 16 validation context | yes | `source_confirmed_but_not_blocker_resolving` |
| Same-year nearest-energy candidate map | yes | `candidate_only_not_activated` |

## Conclusion

The FCC workshop deck improves the source inventory by adding concrete
subset-level run, luminosity, CLAS 16, file-name, and validation-count context.
It does not establish the exact non-circular local period and
luminosity-denominator mapping needed by the hadronic lineshape path.

Current blocker verdict:

`exact_local_period_and_luminosity_denominator_mapping.current_status =
"blocked_exact_mapping_not_recovered"`

`exact_local_period_and_luminosity_denominator_mapping.current_passes = false`

No final hadronic cross sections, final lineshape parameters, local lepton
quantities, local `R_l`, local `N_nu`, event-shape result, or alpha-s result
is authorized by this extension.

## Machine-Readable Output

- `phase4_inference/input_recovery/outputs/period_luminosity_mapping_source_extension_20260524T224955Z.json`
