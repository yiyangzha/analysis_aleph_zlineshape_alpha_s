# Constructive Review: Phase 4a Hadronic Period-Mapping Diagnostic

Review scope: commit `6f8889a feat(phase4): add hadronic period mapping diagnostics`.

Reviewed artifact:

- `phase4_inference/4a_expected/outputs/HADRONIC_PERIOD_MAPPING.md`
- `phase4_inference/4a_expected/outputs/hadronic_period_mapping_diagnostics.json`
- `phase4_inference/4a_expected/outputs/figures/hadronic_period_mapping_archive_fraction.png`
- `COMMITMENTS.md`
- `experiment_log.md`
- `conventions/extraction.md`

## Verdict

PASS for this targeted hadronic period-mapping diagnostic only.

This review does not approve Phase 4b, Phase 4c, any final hadronic lineshape fit, any final `M_Z`, `Gamma_Z`, `sigma0_had`, local lepton-channel quantity, local `R_l`, local `N_nu`, or alpha_s result. The blocked lepton, `R_l`, and D19 thrust paths remain out of scope.

## Findings

No Category A or Category B findings.

### Category C: Add an explicit next-action block

The diagnostic makes the blocker sharper, but the artifact would be easier to hand to the next executor if it ended with a short "Next diagnostic action" section. The concrete next step should be:

1. Recover or construct an independent RunNo-to-ALEPH-period source map from ALEPH run/luminosity metadata, HEPData, archived job bookkeeping, or original production metadata.
2. Join that source map to the local `RunNo` groups, then re-aggregate selected local counts by official Table 4 period boundaries rather than by nearest local `Energy`.
3. Use `EventNo` only as an event identity/de-duplication handle, not as period evidence.
4. Recompute the archive-fraction diagnostic by official run-period bins, with special checks for the 1992 LCAL/SICAL split, 1994 no-SICAL period, and 1995 peak/pre-scan rows.

This is a clarity/actionability improvement, not a blocker for accepting this diagnostic. The current artifact already states that `RunNo` and `EventNo` are local identifiers, not proof of ALEPH-publication period labels or denominator semantics.

### Category C: Define or soften `independent_absolute_validation`

The category label `independent_absolute_validation` is defensible in context because the text repeatedly says the archive fractions are external-reference diagnostics only, not corrections or fit inputs. However, the label is stronger than the surrounding conclusion. A future revision should either define the label in the artifact or rename it to something like `external_reference_diagnostic` for rows where Table 21 cross sections enter.

This matters because the extraction convention explicitly treats back-substitution from a reference as diagnostic, not calibration. The artifact follows that rule, but the category string could be misread out of context.

### Category C: Point to nested JSON paths

The prose says rows with no local coverage are explicit in the JSON under `table4_rows_with_no_local_coverage` and `table21_rows_with_no_local_coverage`. In the actual JSON these live under `published_mapping`. Similarly, archive-fraction rows and spread summaries live under `denominator_semantics`. A short machine-readable-output schema note would make downstream reuse less error-prone.

## Constructive Assessment

The diagnostic materially improves the period/denominator situation. Before this artifact, the hadronic path had a broad blocker: exact period mapping and denominator semantics were unresolved. This artifact narrows that to concrete facts:

- Local files contain `RunNo`, `EventNo`, `year`, and `Energy`, but no luminosity, prescale, explicit ALEPH period label, or archive subsampling fraction.
- Local energy clustering can assign selected counts to published Table 4 rows, but many-to-one assignments are common and cannot replace official run-period boundaries or covariance.
- Diagnostic archive fractions have large row-to-row spread, with global coefficient of variation about 0.204 for independent rows.
- Low-scan and high-scan archive-fraction groups are relatively stable, with coefficients of variation about 0.0266 and 0.0201, respectively, which is a useful source-validation hypothesis.
- Peak rows are not stable, and the 1995 peak row has an implied fraction above one. That is a strong warning that the naive "archive fraction" interpretation is incomplete for at least some peak-period denominator, selection, luminosity, or published-cross-section semantics.

The source-validation hypotheses are framed honestly. The artifact says the Table 21-derived fractions are external-reference checks only and explicitly not corrections, calibrations, or fit inputs. That is the right framing under the extraction convention's calibration-independence and circular-luminosity cautions.

The plot is useful for this diagnostic: it makes the low/high scan stability and peak-row instability immediately visible. It should not be used as evidence that a correction has been recovered.

## Regression Checklist

- Validation test failures without three documented remediation attempts: no new validation failure in this diagnostic.
- Single systematic > 80% of total uncertainty: not applicable; no systematic budget is claimed.
- GoF toy distribution inconsistent with observed chi2: not applicable; no fit is quoted.
- Flat-prior gate excluding > 50% of bins: not applicable.
- Tautological comparison presented as independent validation: no. Table 21 is used as an external-reference diagnostic, not as a calibration or fit input.
- Visually identical distributions that should be independent: no.
- Result with > 30% relative deviation from a well-measured reference: no final physics result is quoted. The >1 archive-fraction diagnostic is correctly treated as a blocker/source-validation clue, not as a measurement.
- Binding commitments from strategy fulfilled for this diagnostic scope: yes. D1, D8, D14, D16, and D21 are respected within this non-final hadronic preparation artifact.
- Fit chi2 identically zero: not applicable; no fit is quoted.

## Final Statement

Accept this artifact as a targeted Phase 4a hadronic period-mapping diagnostic. It sharpens the next work item: recover independent run-period/luminosity metadata and validate the archive-fraction hypothesis at RunNo-resolved official period boundaries before any hadronic lineshape fit or Phase 4b gate is considered.
