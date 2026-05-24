# Physics Review: Hadronic Period-Mapping Diagnostic

Review target: commit `6f8889a09f7ffe1bb51c2758dcf5afe0721794c1`

Artifact: `phase4_inference/4a_expected/outputs/HADRONIC_PERIOD_MAPPING.md`

Supporting outputs reviewed:

- `phase4_inference/4a_expected/outputs/hadronic_period_mapping_diagnostics.json`
- `phase4_inference/4a_expected/outputs/hadronic_period_mapping_diagnostics.csv`
- `phase4_inference/4a_expected/outputs/figures/hadronic_period_mapping_archive_fraction.png`
- `phase4_inference/4a_expected/outputs/figures/hadronic_period_mapping_archive_fraction.pdf`

## Verdict

PASS for this targeted Phase 4a hadronic period-mapping diagnostic only.

This PASS does not approve Phase 4b, Phase 4c, the final hadronic lineshape
fit, any local lepton-channel extraction, local `R_l`, local `Gamma_l`, local
`N_nu`, local `R_l` alpha_s, or D19 thrust. The artifact correctly leaves
Phase 4b/4c/final fit blocked by missing period/luminosity/prescale semantics,
local correction applicability, covariance, source-specific background inputs,
off-peak acceptance, and ISR-convoluted lineshape implementation.

## Physics Assessment

The diagnostic honestly inspects the available local metadata. The JSON branch
metadata shows local identifiers and analysis-state branches: `EventNo`,
`RunNo`, `year`, `Energy`, `particleWeight`, and the stored selection flags.
`RunNo` is useful as a local run identifier, but the reviewed metadata does not
contain a branch that proves ALEPH-publication period labels, luminosity
denominators, prescale corrections, archive subsampling fractions, or
period-level covariance. The artifact's conclusion that these semantics remain
unavailable from branch metadata follows.

The local-to-published mapping is appropriately limited. Matching local energy
clusters to ALEPH Table 4 rows is a diagnostic association, not a proof of
publication period boundaries. The artifact explicitly notes the many-to-one
energy assignments and residuals, including sparse or imperfect scan-period
matching, and does not derive luminosity from local counts.

The archive fraction treatment is physically acceptable for this diagnostic.
The quantity `N_selected / (L_Table4 * sigma_Table21)` is consistently labelled
as a diagnostic implied archive fraction using an external reference. The JSON
anti-tautology guard records that the published cross sections are used only as
an external reference, not as a correction, calibration, or fit input. The CSV
and figure are consistent with this: the peak rows have large row-to-row spread
and the 1995 peak value above unity is not hidden or corrected away.

The low/high scan group stability hypothesis is appropriately cautious. The
reported low-scan and high-scan coefficients of variation are small, but each
group has only two independent rows. The artifact labels both as
`requires_source_validation_not_a_correction`, and the three-scan aggregation
is explicitly marked diagnostic-only and not usable as a fit replacement. That
is the correct physics stance.

The figure was inspected. It is not a data/MC comparison and does not support a
final calibration. It visually reinforces the stated conclusion: broad peak
scatter, sparse low/high scan stability, and no basis for a period-level
luminosity or correction model.

## Findings

No Category A findings.

No Category B findings.

Category C:

- The machine-readable no-local-coverage lists are nested under
  `published_mapping`, while the markdown says they are in the JSON output
  under their names. This is not a physics blocker because the lists are
  present and reviewable, but future artifacts should state the nested JSON
  path explicitly.
- The label `independent_absolute_validation` could be read too strongly
  outside this diagnostic context. The prose and anti-tautology guard prevent a
  blocking overclaim here, but a future iteration would be clearer with a label
  such as `external_reference_available_for_diagnostic`.

## Scope Guard

Accepted as Phase 4a readiness evidence only for the narrow claim that the
local compact hadronic archive lacks branch-level period, luminosity, prescale,
and subsampling semantics, and that any apparent archive-fraction pattern
requires source validation before use.

Not approved:

- Phase 4b partial-data validation
- Phase 4c full-data results
- Final hadronic lineshape fit
- Local lepton, `R_l`, `Gamma_l`, `N_nu`, or `R_l` alpha_s branches
- D19 thrust revival; it remains `unsupported_downscope_required`
