# Critical Review: Phase 4a Hadronic Period-Mapping Diagnostic

Role: critical reviewer  
Session: `hadronic_period_mapping_critical_review_20260524T`  
Date: 2026-05-24  
Scope: commit `6f8889a` (`feat(phase4): add hadronic period mapping diagnostics`)  
Corrected scope: hadronic lineshape preparation only. This review does not demand blocked local lepton, local `R_l`, or D19 thrust paths.

## Process Limitations

- The repository requires analysis subagents to run with `model: "opus"`, but this invocation interface exposes no opus override. I proceeded under the inherited model and record this as a tooling limitation.
- The dedicated Read tool is not exposed here. I used local shell readers and structured JSON parsing through `pixi run py`.
- `rg` is not installed, so discovery/search used `find` and `grep`.
- I did not modify source or analysis artifact files. This review and the matching session log are review outputs only.

## Verdict

PASS for this targeted hadronic period-mapping diagnostic only.

There are no Category A or Category B findings. The diagnostic does not approve Phase 4b, Phase 4c, full-data unblinding, final hadronic lineshape fit values, local lepton-channel quantities, local `R_l`, local `N_nu`, or any `alpha_s` result.

## Findings

### Category A

None.

### Category B

None.

### Category C

C1. Serialize the non-`t` tree metadata scan, or narrow the broadest wording to "`t` tree scalar branches."

Evidence: the diagnostic code opens only `root_file["t"]` and builds `scalar_branches` from that tree (`phase4_inference/src/p4a_hadronic_period_mapping.py`:227-231). The artifact is mostly precise, saying the scan enumerated scalar `t` tree branches (`phase4_inference/4a_expected/outputs/HADRONIC_PERIOD_MAPPING.md`:21-24), but the summary also says the "local files" contain no period/denominator branch (`HADRONIC_PERIOD_MAPPING.md`:12-17). I independently inspected the other data trees listed in `sample_inventory.json`; the only non-`t` relevant scalar token found was `particleWeight` in `BoostedWTAR8Evt` and `BoostedWTAktN2Evt`, with no `RunNo`, period, luminosity, prescale, or trigger branch. This is not blocking, but serializing that metadata would make the "no branch proves period/denominator semantics" conclusion fully auditable from the artifact alone.

C2. Consider visually distinguishing diagnostic-only Table 21 rows in the archive-fraction figure.

Evidence: the plot includes rows with validation categories `diagnostic_only_table21_ratio_only_due_luminosity` and `diagnostic_only_table4_indicative_from_selected_hadrons` (`phase4_inference/src/plot_p4a_hadronic_period_mapping.py`:38-45), but marker color/legend encodes only scan group (`plot_p4a_hadronic_period_mapping.py`:24-33, 56-79). The artifact table correctly marks 1994 `peak-no-sical` and 1995 `peak-pre-scan` as diagnostic-only (`HADRONIC_PERIOD_MAPPING.md`:57-62 and 89-93), and the caption states that the fractions are hypotheses requiring source validation, not corrections (`HADRONIC_PERIOD_MAPPING.md`:108). This is therefore a clarity suggestion, not a blocking misrepresentation.

## Checks Performed

- Anti-tautology and no-correction use of Table 21: the code computes `diagnostic_implied_archive_fraction_from_external_reference = selected / (L * sigma)` only as a diagnostic row and labels the status as `published_sigma_used_only_as_external_reference_not_correction` (`phase4_inference/src/p4a_hadronic_period_mapping.py`:519-545). The JSON has `archive_fraction_used_as_correction: false` and `calibration_from_table21: false`, and `p4a-check` explicitly fails if either becomes true (`phase4_inference/src/check_expected_artifact.py`:169-176).
- No final/local result quote: the artifact says it does not quote final `M_Z`, `Gamma_Z`, `sigma0_had`, local lepton-channel quantities, local `R_l`, local `Gamma_l`, local `N_nu`, or local `R_l` alpha_s (`HADRONIC_PERIOD_MAPPING.md`:5-10). The JSON has `fit_quoted: false` and `physics_results = {"Gamma_Z": null, "M_Z": null, "sigma0_had": null}`. The checker scans forbidden result-claim patterns and the period-mapping artifact (`check_expected_artifact.py`:49-69 and 197-199).
- Branch metadata coverage: the diagnostic scanned 6 data ROOT files, each with 66 scalar `t` branches. The serialized branch summary found `RunNo`, `EventNo`, `year`, `Energy`, `particleWeight`, and pass flags, but no luminosity, prescale, or explicit Table 4 period branch (`HADRONIC_PERIOD_MAPPING.md`:27-40). Structured inspection found 6,132 `RunNo` groups and selected/finite counts of 522526, 510056, 411001, 424139, 458027, and 563794 across the six data files.
- Table 4/Table 21 category handling: `validation_category()` excludes `ratio_only_due_luminosity` rows and non-measured Table 4 luminosity rows from `independent_absolute_validation` (`p4a_hadronic_period_mapping.py`:507-516). The output has 10 `independent_absolute_validation` rows and 2 diagnostic-only rows. Specifically, 1994 `peak-no-sical` and 1995 `peak-pre-scan` are diagnostic-only because their Table 4 luminosity status is `indicative_from_selected_hadrons` and Table 21 marks them ratio-only.
- Mapping and spread numbers: the JSON has 12 Table 4 aggregated rows, 12 archive-fraction rows, and no local coverage for 15 1990-1991 Table 4 rows. The independent-row archive-fraction global summary is count = 10, mean = 0.828183093612836, std = 0.16929465794373247, coefficient of variation = 0.20441694505644586. The low-scan and high-scan hypotheses are explicitly labelled `requires_source_validation_not_a_correction`.
- Pixi task wiring: `p4a-hadronic-period-mapping` is defined as the diagnostic plus plot script (`pixi.toml`:84). The active `p4a` chain includes both new scripts before `write_hadronic_continuation.py` and `check_expected_artifact.py` (`pixi.toml`:89). The active `all` chain also includes both scripts and `check_expected_artifact.py` (`pixi.toml`:97).
- Plot standards: the plot script uses `mh.style.use("CMS")`, `figsize=(10, 10)`, explicit `yerr` via `ax.errorbar`, no title, no numeric `fontsize`, `fontsize="x-small"` for the legend, `mh.label.exp_label(... llabel="Open Data" ...)`, `mh.mpl_magic(ax)`, PDF+PNG saves with `bbox_inches="tight"`, `dpi=200`, `transparent=True`, and `plt.close(fig)` (`plot_p4a_hadronic_period_mapping.py`:52-101). `pixi run lint-plots` reported no plotting violations in 33 files.
- Visual figure check: `hadronic_period_mapping_archive_fraction.png` is non-empty, labels are legible, the legend does not overlap points, and the plotted quantity is explicitly a selected-count over external-reference denominator diagnostic. There is no data/MC ratio panel and no correction curve.

## Verification Commands

| Check | Result |
| --- | --- |
| `pixi run py -m json.tool phase4_inference/4a_expected/outputs/hadronic_period_mapping_diagnostics.json` | PASS: JSON parsed successfully. |
| `pixi run p4a-check` | PASS: Phase 4a forbidden-result consistency check passed. |
| `pixi run lint-plots` | PASS: no plotting violations found in 33 files. |
| Structured JSON inspection with `pixi run py` | PASS: null fit results, false anti-tautology correction/calibration flags, 12 archive-fraction rows, 10 independent rows, 2 diagnostic-only rows. |

## Regression Checklist

- Validation failures without remediation: none introduced by this diagnostic.
- Single systematic >80% of total uncertainty: no active systematic budget is quoted.
- GoF toy inconsistency: no fit or GoF toy distribution is quoted.
- Flat-prior gate excluding >50% of bins: not applicable.
- Tautological comparison: Table 21 is used only as an external-reference diagnostic; no correction, calibration, or fit input is formed.
- Visually identical independent distributions: not applicable; one diagnostic scatter figure is introduced.
- Result >30% from a well-measured reference: no physics result is quoted.
- Binding commitments: D1, D8, D11, D14, D16, and D21 are preserved for this diagnostic. D19 remains blocked/downscoped and is not revived.
- Fit chi2 identically zero: no fit is run or quoted.

No phase-regression trigger is raised by this targeted diagnostic review.
