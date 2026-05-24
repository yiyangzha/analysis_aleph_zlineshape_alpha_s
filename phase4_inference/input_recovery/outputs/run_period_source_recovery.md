# Run-Period Source Recovery for Hadronic Lineshape

Date: 2026-05-24 UTC  
Access date for public links: 2026-05-24 UTC

## Executive Status

`partial_source_found`

This pass recovered partial public source context for ALEPH hadronic
run-period semantics, but it does not unblock the official local hadronic
lineshape path. The strongest new item is a 2024 ALEPH-to-EDM4hep DPHEP slide
deck that gives limited preservation and CLAS 16 hadronic-selection context.
It is useful context, but it does not define the full local ROOT archive
mapping to ALEPH Table 4, luminosity denominator semantics, archive sampling
fractions, a local `RunNo` namespace/conversion, or correction applicability.

No final cross sections or final `M_Z`, `Gamma_Z`, or `sigma0_had` values are
derived or quoted here. D19 thrust remains out of scope and is not revived.

## Source Inventory

| Source | URL/path | Claim checked | Result | Strength |
| --- | --- | --- | --- | --- |
| ALEPH Collaboration, "Measurement of the Z Resonance Parameters at LEP", CERN-EP-99-104 / EPJ C 14 (2000) 1-50 | `https://cds.cern.ch/record/396345` and `https://cds.cern.ch/record/396345/files/ep-99-104.pdf` | Official Table 4 period labels, luminosities, energy points, hadronic correction definitions, Table 21 reference cross sections, and Ref. 41 covariance pointer | Confirms official ALEPH publication inputs and correction candidates. Does not map local merged `RunNo`/file content to Table 4 rows or local archive sampling. Ref. 41 remains required for full covariance/source details. | `confirmed_primary` for published ALEPH inputs; `partial_context` for local archive mapping |
| ALEPH Ref. 41 complementary information, ALEPH 99-086 / PHYSIC 99-033 | Printed URL in EP-99-104: `http://alephwww.cern.ch/ALPUB/paper/paper 99.html`; checked encoded and `paper99` variants through `aleph.web.cern.ch` | Complementary cross-section/asymmetry systematic errors, correlation matrices, and possible period/source details | Not recovered. `curl -L -I` on 2026-05-24 redirects to `https://aleph.web.cern.ch/...` and returns HTTP 403 for both encoded-space and no-space variants. | `negative_evidence` |
| Jacopo Fanini, "ALEPH DATA IN EDM4HEP", DPHEP Workshop, 2024-10-02 | `https://indico.cern.ch/event/1432766/contributions/6096160/attachments/2939068/5162972/ALEPH2EDM4hep_DPHEP.pdf` | Mini-DST/DST preservation path, MIT-format semantics, limited 1995 example context, and CLAS 16 hadronic-selection context | Confirms preservation context and gives limited 1995 example context, but this artifact does not claim DPHEP-supported 1995 run ranges or event counts. The checked CLAS 16 text supports a hadronic-selection context based on track count, track quality, angular criteria, and total charged-energy criteria. It does not define Table 4 luminosity denominators, archive fractions, or a local ROOT `RunNo` namespace/conversion. | `confirmed_secondary` / `partial_context` |
| Existing local period diagnostic | `phase4_inference/4a_expected/outputs/HADRONIC_PERIOD_MAPPING.md` | Whether local archive branches expose official period/subsample semantics | Confirms local files contain `RunNo`, `EventNo`, `year`, and `Energy`, but no branch proving official ALEPH Table 4 period label, luminosity denominator, prescale, or sampling fraction. | `confirmed_local_diagnostic` |
| Existing local recoverability scan | `phase4_inference/input_recovery/outputs/local_recoverability.md` | Whether local archive or auxiliary files contain missing inclusive/leptonic/off-peak/source metadata | Confirms no additional local auxiliary mapping, PID/channel mapping, or off-peak detector-level MC was recovered under `/sandbox/work`. | `confirmed_local_diagnostic` |
| HEPData / public search for final ALEPH 1999 Zedometry tables | `https://www.hepdata.net/search/?collaboration=ALEPH&observables=SIG&page=1&q=&sort_by=title&sort_order=&subject_areas=hep-ex` and public search results | Machine-readable final ALEPH Table 4/Ref. 41 covariance or run-period metadata | No final ALEPH 1999 Zedometry period/covariance package was recovered. Search results expose older or unrelated ALEPH records, not the needed complementary material. | `negative_evidence` |
| CERN Open Data / ALEPH public pages | Public searches for ALEPH PID, reconstructed aftercut, Mini-DST, and open-data schema terms | Local compact ROOT schema and sampling semantics | No public data-release page was recovered that defines the local `recons_aftercut` ROOT schema, period mapping, or sample fraction. | `negative_evidence` |

## Confirmed Source Claims

### Official ALEPH Publication Inputs

EP-99-104 remains the primary source for the official ALEPH Z-resonance
publication inputs. For this blocker, the confirmed claims are:

- Table 4 defines the official data-sample rows with year, period label,
  luminosity-weighted centre-of-mass energy, integrated luminosity, and
  luminosity statistical uncertainty where applicable.
- Two rows in Table 4 are not ordinary measured-luminosity rows in the local
  sense already recorded in the repository: `1994:peak-no-sical` and
  `1995:peak-pre-scan` have luminosity status transcribed locally as
  `indicative_from_selected_hadrons`.
- Sections 8.1-8.3 and Table 9 define official ALEPH hadronic selection,
  efficiency, background, and systematic candidates for the publication
  analysis.
- Section 13 defines the future fit contract: radiative convolution,
  improved-Born Breit-Wigner convention, and use of the full input error
  matrix.
- The paper points to Ref. 41 for the full cross-section/asymmetry
  measurements, systematic errors, and correlation matrices. That source is
  still unrecovered.

These are valid published inputs and correction candidates. They do not by
themselves prove that the local compact aftercut archive denominator equals
the official ALEPH generated-to-selected denominator.

### Limited 1995 DPHEP Context

The 2024 ALEPH-to-EDM4hep DPHEP slides provide limited 1995 preservation
context, but this artifact no longer claims DPHEP-supported low/peak/high run
ranges or event counts. The public DPHEP PDF checked during validation does
not support the previously transcribed 1995 range/count strings, so those
strings are removed rather than replaced with new unreviewed numbers.

Any DPHEP 1995 run context is not usable as a cross-check against local ROOT
`RunNo` values unless an explicit run-number namespace/conversion or
file-provenance mapping is recovered. Without that source, the local `RunNo`
column and the DPHEP example context may use different conventions and cannot
validate official ALEPH Table 4 period membership, luminosity denominators, or
archive sampling fractions.

The same DPHEP slides describe CLAS 16 as a hadronic cut family using at
least five charged particles, track-quality and angular criteria, and a
total charged-energy requirement. That is consistent with a hadronic sample,
but not sufficient to activate official ALEPH Table 9 corrections on the
local compact archive.

## Plausible But Unproven Hypotheses

| Hypothesis | Why plausible | Why not usable |
| --- | --- | --- |
| DPHEP 1995 example context can validate local ROOT `RunNo` period grouping | DPHEP preservation material is relevant to ALEPH LEP1 data preservation. | No source establishes the DPHEP run-number namespace, any conversion to local ROOT `RunNo`, file provenance, Table 4 labels, luminosity denominators, local file coverage, or covariance mapping. |
| Local diagnostic archive fractions represent a documented archive sampling fraction | Local `N_selected/(L_Table4*sigma_Table21)` has some scan-group stability in prior diagnostics. | No public or local source defines those fractions as sampling, prescale, retention, or correction factors. Treating Table 21 agreement as source evidence would be circular. |
| Official ALEPH Table 9 charged-track/calorimeter corrections can be applied directly to local aftercut yields | The local files are hadronic aftercut samples and Table 9 is the official ALEPH hadronic correction source. | The local compact files are already selected aftercut ntuples. No source proves the local denominator matches the official generated-to-selected selection denominator. |

## Unblocking Request

The hadronic lineshape path needs at least one of the following source packages
before the local archive can be used for a reviewed non-circular fit:

1. Official ALEPH run-period mapping for 1990-1995 Z-scan data, including
   run-number ranges for every Table 4 row and explicit treatment of
   `1994:peak-no-sical` and `1995:peak-pre-scan`.
2. Documentation for the local archived selected hadronic ROOT files mapping
   `RunNo`, file name, and `Energy` metadata to ALEPH Table 4 period labels,
   luminosity denominators, and any merge/split rules.
3. An explicit run-number namespace/conversion or file-provenance mapping
   proving whether DPHEP run context and local ROOT `RunNo` values use the same
   convention, or defining the conversion between them.
4. A source defining archive sampling, prescale, skim, MIT-format, or
   subsample semantics for the local selected hadronic files, including
   whether local event counts represent all selected events or a documented
   fraction.
5. ALEPH Ref. 41: ALEPH 99-086 / PHYSIC 99-033 complementary information, or
   an equivalent official package containing cross-section/asymmetry
   systematic errors and correlation matrices.
6. A citable correction-applicability document or closure study showing that
   EP-99-104 Table 9 hadronic efficiency/background corrections apply to the
   local compact aftercut archive denominator, including uncertainty and
   covariance treatment.

Exact request text:

> Please provide the official ALEPH 1990-1995 Z-scan run-period mapping and
> local archive metadata needed to connect `RunNo`, file names, and energy
> metadata in the archived selected hadronic ROOT files to ALEPH Table 4
> period labels and luminosity denominators. The needed package should include
> run-number ranges for each Table 4 row, the run-number namespace or
> conversion needed to compare DPHEP run context with local ROOT `RunNo`
> values, any file-provenance mapping, any prescale/skim/archive sampling
> fraction or MIT-format subsample semantics, treatment of `peak-no-sical` and
> `peak-pre-scan` rows whose luminosities are indicative from selected
> hadrons, and the ALEPH Ref. 41 covariance/source package or equivalent
> correction and covariance metadata. If EP-99-104 Table 9 hadronic
> efficiency/background corrections are intended to apply to the archived
> aftercut ROOT files, please provide the selection-equivalence or closure
> documentation establishing that denominator match.

## Impact On Current Hadronic Lineshape Path

The result is a partial improvement, not an unblock:

- DPHEP 1995 context is not usable as a local ROOT `RunNo` cross-check target
  unless an explicit run-number namespace/conversion or file-provenance
  mapping is recovered.
- EP-99-104 remains the citable primary source for official Table 4 periods,
  luminosities, Table 9 correction candidates, and the Section 13 fit
  contract.
- Ref. 41 remains unrecovered and is still a blocker for full covariance.
- No source validates local archive sampling/prescale semantics.
- No source validates applying Table 9 corrections directly to local compact
  aftercut yields.
- Final hadronic cross sections and final lineshape parameters remain blocked.

Therefore the current hadronic lineshape status remains
`active_preparation_fit_not_quoted`, with final fit inputs still blocked by
source recoverability.
