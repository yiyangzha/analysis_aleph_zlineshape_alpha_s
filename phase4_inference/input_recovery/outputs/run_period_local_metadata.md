# Local Run/Period Metadata Recovery

## Executive Status

`local_metadata_insufficient`

The local ROOT archives contain useful provenance fields, including `RunNo`, `EventNo`, `year`, `Energy`, `passesAll`, data/MC flags, local selection flags, and MC generator/reconstruction trees. They do not contain a source that maps selected hadronic events to official ALEPH Table 4 period labels by run boundaries, nor do they contain luminosity denominators, prescale contracts, or archive sampling-fraction semantics. Nearest-energy matching to the transcribed Table 4 rows is possible as a diagnostic, but it remains candidate-only because the official period-boundary and subsample semantics are absent locally.

No final cross sections, `M_Z`, `Gamma_Z`, `sigma0_had`, local lepton-channel quantity, local `R_l`, local `N_nu`, local `R_l` alpha_s, or D19 thrust result is derived or quoted here.

## Source Basis

| Source | Use |
| --- | --- |
| `prompt.md` | Corrected hadronic-only scope and no-final-result guard. |
| `AGENTS.md` | Process, pixi, provenance, and anti-circularity rules. |
| `phase4_inference/CLAUDE.md` | Phase 4 inference and extraction requirements. |
| `phase4_inference/4a_expected/outputs/HADRONIC_CONTINUATION.md` | Current hadronic lineshape blocker context. |
| `phase4_inference/4a_expected/outputs/HADRONIC_APPLICABILITY.md` | Prior applicability diagnostic and semantic blockers. |
| `phase4_inference/4a_expected/outputs/HADRONIC_PERIOD_MAPPING.md` | Prior nearest-energy period-mapping diagnostic. |
| `phase4_inference/input_recovery/outputs/source_recovery.md` | External source recovery status. |
| `phase4_inference/input_recovery/outputs/local_recoverability.md` | Prior local archive recoverability scan. |
| `phase4_inference/input_recovery/outputs/UNBLOCKING_REQUEST.md` | Existing missing-input request. |
| `phase4_inference/src/aleph_ep_99_104_inputs.py` | Transcribed ALEPH EP 99-104 Table 4 values used for candidate matching. |
| `COMMITMENTS.md` | Binding anti-circularity and hadronic-branch commitments. |
| `/sandbox/work/data` | Local ALEPH data ROOT metadata. |
| `/sandbox/work/mc` | Local ALEPH MC ROOT metadata. |

Numeric values in this artifact come from local ROOT metadata under `/sandbox/work/data` and `/sandbox/work/mc`, or from the ALEPH Table 4 transcription in `phase4_inference/src/aleph_ep_99_104_inputs.py`.

## Inventory

| File | Kind | t entries | Selected definition | Selected count | Run range | Year values | Energy range GeV | Relevant fields |
| --- | --- | ---: | --- | ---: | --- | --- | --- | --- |
| `LEP1Data1992_recons_aftercut-MERGED.root` | data | 551474 | passesAll if present, otherwise all t entries | 522526 | 14209-17864 | `{'1992': 551474}` | 91.269997-91.276001 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1Data1993_recons_aftercut-MERGED.root` | data | 538601 | passesAll if present, otherwise all t entries | 510056 | 20165-23546 | `{'1993': 538601}` | 89.377998-93.043999 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1Data1994P1_recons_aftercut-MERGED.root` | data | 433947 | passesAll if present, otherwise all t entries | 411001 | 25520-27530 | `{'1994': 433947}` | 91.143997-91.233002 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1Data1994P2_recons_aftercut-MERGED.root` | data | 447844 | passesAll if present, otherwise all t entries | 424139 | 26691-28877 | `{'1994': 447844}` | 91.169998-91.217003 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1Data1994P3_recons_aftercut-MERGED.root` | data | 483649 | passesAll if present, otherwise all t entries | 458027 | 26800-30353 | `{'1994': 483649}` | 91.143997-91.428001 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1Data1995_recons_aftercut-MERGED.root` | data | 595095 | passesAll if present, otherwise all t entries | 563794 | 35482-37853 | `{'1995': 595095}` | 89.417999-92.985001 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-001.root` | mc | 19158 | passesAll if present, otherwise all t entries | 18131 | 10-10 | `{'1994': 19158}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-002.root` | mc | 19470 | passesAll if present, otherwise all t entries | 18451 | 20-20 | `{'1994': 19470}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-003.root` | mc | 19378 | passesAll if present, otherwise all t entries | 18343 | 30-30 | `{'1994': 19378}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-004.root` | mc | 19193 | passesAll if present, otherwise all t entries | 18203 | 40-40 | `{'1994': 19193}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-005.root` | mc | 19369 | passesAll if present, otherwise all t entries | 18343 | 50-50 | `{'1994': 19369}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-006.root` | mc | 19206 | passesAll if present, otherwise all t entries | 18173 | 60-60 | `{'1994': 19206}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-007.root` | mc | 19337 | passesAll if present, otherwise all t entries | 18322 | 70-70 | `{'1994': 19337}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-008.root` | mc | 19335 | passesAll if present, otherwise all t entries | 18325 | 80-80 | `{'1994': 19335}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-009.root` | mc | 19285 | passesAll if present, otherwise all t entries | 18257 | 90-90 | `{'1994': 19285}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-010.root` | mc | 19171 | passesAll if present, otherwise all t entries | 18145 | 100-100 | `{'1994': 19171}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-011.root` | mc | 19262 | passesAll if present, otherwise all t entries | 18269 | 110-110 | `{'1994': 19262}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-012.root` | mc | 19304 | passesAll if present, otherwise all t entries | 18257 | 120-120 | `{'1994': 19304}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-013.root` | mc | 19359 | passesAll if present, otherwise all t entries | 18327 | 130-130 | `{'1994': 19359}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-014.root` | mc | 19370 | passesAll if present, otherwise all t entries | 18374 | 140-140 | `{'1994': 19370}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-015.root` | mc | 19246 | passesAll if present, otherwise all t entries | 18231 | 150-150 | `{'1994': 19246}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-016.root` | mc | 19340 | passesAll if present, otherwise all t entries | 18317 | 160-160 | `{'1994': 19340}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-017.root` | mc | 19345 | passesAll if present, otherwise all t entries | 18276 | 170-170 | `{'1994': 19345}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-018.root` | mc | 19437 | passesAll if present, otherwise all t entries | 18416 | 180-180 | `{'1994': 19437}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-019.root` | mc | 19288 | passesAll if present, otherwise all t entries | 18259 | 190-190 | `{'1994': 19288}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-020.root` | mc | 19236 | passesAll if present, otherwise all t entries | 18298 | 200-200 | `{'1994': 19236}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-021.root` | mc | 19268 | passesAll if present, otherwise all t entries | 18265 | 210-210 | `{'1994': 19268}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-022.root` | mc | 19295 | passesAll if present, otherwise all t entries | 18247 | 220-220 | `{'1994': 19295}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-023.root` | mc | 19208 | passesAll if present, otherwise all t entries | 18200 | 230-230 | `{'1994': 19208}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-024.root` | mc | 19289 | passesAll if present, otherwise all t entries | 18241 | 240-240 | `{'1994': 19289}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-025.root` | mc | 19231 | passesAll if present, otherwise all t entries | 18236 | 250-250 | `{'1994': 19231}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-026.root` | mc | 19290 | passesAll if present, otherwise all t entries | 18277 | 260-260 | `{'1994': 19290}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-027.root` | mc | 19181 | passesAll if present, otherwise all t entries | 18162 | 270-270 | `{'1994': 19181}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-028.root` | mc | 19198 | passesAll if present, otherwise all t entries | 18144 | 280-280 | `{'1994': 19198}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-029.root` | mc | 19302 | passesAll if present, otherwise all t entries | 18288 | 290-290 | `{'1994': 19302}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-030.root` | mc | 19338 | passesAll if present, otherwise all t entries | 18327 | 300-300 | `{'1994': 19338}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-031.root` | mc | 19261 | passesAll if present, otherwise all t entries | 18267 | 310-310 | `{'1994': 19261}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-032.root` | mc | 19290 | passesAll if present, otherwise all t entries | 18291 | 320-320 | `{'1994': 19290}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-033.root` | mc | 19249 | passesAll if present, otherwise all t entries | 18253 | 330-330 | `{'1994': 19249}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-034.root` | mc | 19281 | passesAll if present, otherwise all t entries | 18289 | 340-340 | `{'1994': 19281}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-035.root` | mc | 19275 | passesAll if present, otherwise all t entries | 18292 | 350-350 | `{'1994': 19275}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-036.root` | mc | 19190 | passesAll if present, otherwise all t entries | 18138 | 360-360 | `{'1994': 19190}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-037.root` | mc | 19234 | passesAll if present, otherwise all t entries | 18232 | 370-370 | `{'1994': 19234}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-038.root` | mc | 19512 | passesAll if present, otherwise all t entries | 18515 | 380-380 | `{'1994': 19512}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-039.root` | mc | 19320 | passesAll if present, otherwise all t entries | 18324 | 390-390 | `{'1994': 19320}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |
| `LEP1MC1994_recons_aftercut-040.root` | mc | 19296 | passesAll if present, otherwise all t entries | 18301 | 400-400 | `{'1994': 19296}` | 91.199997-91.199997 | RunNo, EventNo, year, Energy, particleWeight, passesAll, process, isMC, subDir |

The `selected_count` column is a non-final local archive count using `passesAll` where present. It is a diagnostic count only and is not used as a correction, luminosity derivation, or cross-section result.

## Candidate Metadata Fields

| Field | Present in | Assessment | Official period? | Luminosity? | Prescale/archive fraction? |
| --- | --- | --- | --- | --- | --- |
| `Energy` | data, mc; 46 files | Local centre-of-mass energy metadata. It supports nearest-energy candidate matching to transcribed Table 4 rows, but the matching is diagnostic without official run/period boundaries. | no | no | no |
| `EventNo` | data, mc; 46 files | Local event identifier. Useful for deduplication/provenance, but it does not encode period, luminosity, prescale, or archive-fraction semantics. | no | no | no |
| `isMC` | data, mc; 46 files | Data/MC flag only. It does not establish period, luminosity, or subsample semantics. | no | no | no |
| `particleWeight` | data, mc; 46 files | Per-event scalar weight field. Local summaries do not identify it as an archive sampling, luminosity, or prescale correction. | no | no | no |
| `passesAll` | data, mc; 46 files | Local selection flag. It can define selected-event subsets inside the compact archive, but it does not establish official ALEPH luminosity denominators, period labels, or archive sampling fractions. | no | no | no |
| `passesISR` | data, mc; 46 files | Local selection flag. It can define selected-event subsets inside the compact archive, but it does not establish official ALEPH luminosity denominators, period labels, or archive sampling fractions. | no | no | no |
| `passesLEP1TwoPC` | data, mc; 46 files | Local selection flag. It can define selected-event subsets inside the compact archive, but it does not establish official ALEPH luminosity denominators, period labels, or archive sampling fractions. | no | no | no |
| `passesNTupleAfterCut` | data, mc; 46 files | Local selection flag. It can define selected-event subsets inside the compact archive, but it does not establish official ALEPH luminosity denominators, period labels, or archive sampling fractions. | no | no | no |
| `process` | data, mc; 46 files | Local process field is not a usable channel/sample label in prior recovery; observed values do not encode official periods or subsampling. | no | no | no |
| `RunNo` | data, mc; 46 files | Local run identifier. Useful for provenance, but no local or transcribed official ALEPH Table 4 run-boundary table is available, so it does not establish official period labels. | no | no | no |
| `subDir` | data, mc; 46 files | Local production/subdirectory code candidate. No local source maps it to official ALEPH periods, luminosity rows, or archive sampling fractions. | no | no | no |
| `weight` | data, mc; 46 files | Per-particle vector weight field. It does not establish event-level period or luminosity semantics. | no | no | no |
| `year` | data, mc; 46 files | Local year metadata. It narrows candidate Table 4 rows but does not split same-year periods or define luminosity denominators. | no | no | no |

## Table 4 Matching Test

Matching method: Local selected events are grouped by local year and Energy, then assigned to the nearest transcribed ALEPH Table 4 row in that year. This is diagnostic only.

| Table 4 row | Local selected count | Candidate RunNo range | Local energy values | Max residual GeV | Status |
| --- | ---: | --- | ---: | ---: | --- |
| `1992:lcal` | 324135 | 14209-16480 | 1 | 0.000001 | nearest_energy_candidate_only_missing_official_run_boundaries |
| `1992:sical` | 198391 | 16651-17864 | 1 | 0.000003 | nearest_energy_candidate_only_missing_official_run_boundaries |
| `1993:peak-pre-scan` | 135619 | 20165-21181 | 44 | 0.027002 | nearest_energy_candidate_only_missing_official_run_boundaries |
| `1993:peak-2` | 62981 | 21203-23546 | 54 | 0.054002 | nearest_energy_candidate_only_missing_official_run_boundaries |
| `1993:peak` | 218880 | 20628-23523 | 61 | 0.043003 | nearest_energy_candidate_only_missing_official_run_boundaries |
| `1993:peak+2` | 92576 | 21225-23478 | 54 | 0.051003 | nearest_energy_candidate_only_missing_official_run_boundaries |
| `1994:peak-no-sical` | 360292 | 25781-30270 | 65 | 0.209001 | nearest_energy_candidate_only_missing_official_run_boundaries |
| `1994:peak` | 932875 | 25520-30353 | 102 | 0.053003 | nearest_energy_candidate_only_missing_official_run_boundaries |
| `1995:peak-pre-scan` | 209082 | 35482-37754 | 37 | 0.489997 | nearest_energy_candidate_only_missing_official_run_boundaries |
| `1995:peak-2` | 60632 | 37118-37818 | 30 | 0.022001 | nearest_energy_candidate_only_missing_official_run_boundaries |
| `1995:peak` | 196355 | 35734-37747 | 24 | 0.121996 | nearest_energy_candidate_only_missing_official_run_boundaries |
| `1995:peak+2` | 97725 | 37121-37853 | 33 | 0.019003 | nearest_energy_candidate_only_missing_official_run_boundaries |

Result: local `year` and `Energy` can be nearest-matched to transcribed ALEPH Table 4 rows for candidate grouping. Local `RunNo` ranges can be reported for those candidate groups. However, no local or transcribed source supplies official ALEPH Table 4 run boundaries, so `RunNo` cannot validate the candidate grouping as official period membership.

## Subsample And Luminosity Semantics

| Question | Local answer | Status |
| --- | --- | --- |
| Official period labels in event data? | No branch or object found. | blocker remains |
| Official run ranges for Table 4 rows? | No local boundary table found; transcribed Table 4 has period labels, energies, luminosities, and statuses but not run ranges. | blocker remains |
| Luminosity denominators in local files? | No local luminosity branch/object found. Published luminosities remain external inputs only. | blocker remains |
| Prescale/subsample semantics? | No prescale or archive-fraction branch/object found. | blocker remains |
| Archive fraction correction? | Not established. Any count ratio or implied fraction remains diagnostic and must not be used as a correction. | blocker remains |
| MC sample coverage? | Local MC files are peak-only by reconstructed `Energy`; no off-peak detector-level MC coverage is present. | blocker remains |

## Non-Final Diagnostics

The JSON output contains per-file schemas, relevant branch metadata, local selected counts, candidate Table 4 assignments, local energy residuals, and local `RunNo` ranges. These quantities are provenance diagnostics only. They are not cross sections, correction factors, luminosity estimates, prescale estimates, or archive-fraction corrections.

## Remaining Blockers

- No branch or ROOT metadata object names an official ALEPH Table 4 period label.
- No local file contains ALEPH Table 4 run boundaries; local RunNo ranges cannot be compared to an official range table.
- No branch or ROOT metadata object provides an integrated-luminosity denominator, luminosity block, or per-period luminosity status.
- No branch or ROOT metadata object provides prescale, archive sampling fraction, or compact-subsample contract semantics.
- Local MC files carry reconstructed Energy metadata only at the local peak value and do not provide off-peak detector-level coverage.

## External Request

Provide an authoritative ALEPH local-archive metadata source that maps local ROOT file names and `RunNo` values to official ALEPH Table 4 period labels and run ranges, including luminosity-row membership for split periods such as 1992 lcal/sical and 1994/1995 peak/pre-scan rows. The source must also state whether the compact aftercut ROOT files are complete selected samples or sampled/subprescaled archives, and if sampled, provide the official sampling fractions or event-selection contract with uncertainties. If this source is unavailable, provide official per-period selected hadronic counts, efficiencies, backgrounds, luminosity covariance, beam-energy covariance, and off-peak acceptance corrections sufficient for a non-circular hadronic lineshape fit.

## Machine-Readable Output

- `phase4_inference/input_recovery/outputs/run_period_local_metadata.json`

## Reproduction

```bash
pixi run p4-run-period-local
```
