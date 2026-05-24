# Critical Review: Run-Period Recovery Diagnostics

Date: 2026-05-24 UTC  
Reviewer role: critical reviewer  
Scope: targeted Phase 4a input-recovery diagnostic only

## Verdict

PASS for the diagnostic conclusion. I find no Category A or Category B issue
that blocks accepting the two recovery diagnostics as evidence for
`partial_source_found` and `local_metadata_insufficient`.

This review does not approve final hadronic cross sections, `M_Z`,
`Gamma_Z`, `sigma0_had`, local lepton-channel quantities, local `R_l`, local
`N_nu`, or local `R_l` alpha_s. The artifacts keep those quantities blocked.

## Findings

### C1. Normalize source-strength labels between markdown and JSON

The source-recovery JSON and markdown are semantically consistent, but the
machine-readable `strength` strings are combined tokens while the markdown
splits the same meaning into prose. For example,
`run_period_source_recovery.json` has
`confirmed_primary_for_published_inputs_partial_context_for_local_mapping`
at line 16 and `confirmed_secondary_partial_context` at line 30, while
`run_period_source_recovery.md` renders these as `confirmed_primary` plus
`partial_context` at line 25 and `confirmed_secondary` / `partial_context`
at line 27. This is not a physics or status problem, but exact token parity
would make future automated consistency checks easier.

### C2. Mention non-tree ROOT files in the local-metadata markdown inventory

The JSON shows that `/sandbox/work/data/Something.root` was inspected as a
valid ROOT file with a non-tree `TH1F` object (`run_period_local_metadata.json`
lines 7593-7600), and the event summary marks it as `has_t_tree: false`
(`run_period_local_metadata.json` lines 2606-2611). The markdown inventory
lists only files with `t` trees (`run_period_local_metadata.md` starts the
inventory at line 31) and does not mention that non-tree ROOT files were
found and excluded from event-level matching. This does not affect the
diagnostic conclusion, because the file has no `t` tree and contributes zero
selected events, but an explicit "non-tree files inspected and excluded" note
would improve audit completeness.

### C3. Add an ambiguity summary for large nearest-energy residuals

The local matching is correctly labelled diagnostic-only, but several
candidate assignments have large nearest-energy residuals. The markdown
already reports `1995:peak-pre-scan` with residual `0.489997` GeV at
`run_period_local_metadata.md` line 116, and the JSON also contains rows above
100 MeV for `1994:peak-no-sical`, `1995:peak-pre-scan`, and `1995:peak`
(`run_period_local_metadata.json` lines 2392, 2467, and 2548). Because the
artifact never promotes nearest-energy matching to an official period map,
this is not a blocker. A compact summary of rows above a residual threshold
would make the "candidate-only" status harder to misread.

## Evidence Checks

- Non-final scope is explicit: `run_period_source_recovery.md` states no final
  cross sections or final lineshape values are derived or quoted at line 18;
  `run_period_local_metadata.md` repeats the no-final-result guard at line 9.
- Source-recovery status is justified as partial: the markdown status is
  `partial_source_found` at line 8; Ref. 41 remains unrecovered with HTTP 403
  evidence at line 26; the 2024 DPHEP source is limited to partial 1995
  run-range context at line 27; and the impact statement keeps the branch at
  `active_preparation_fit_not_quoted` at line 147.
- The source-recovery JSON matches the non-final status: `scope` has
  `final_cross_sections_derived: false`, `final_lineshape_parameters_quoted:
  false`, and `d19_thrust_revived: false`; structured parsing reported
  `executive_status: partial_source_found` and five source records.
- Local metadata status is justified: `run_period_local_metadata.md` reports
  `local_metadata_insufficient` at line 5, while the JSON records
  `can_match_runno_to_official_boundaries: false`,
  `official_run_boundaries_source_available: false`, 12 locally assigned
  candidate Table 4 rows, and 15 Table 4 rows without local assignment
  (`run_period_local_metadata.json` lines 78828-78832).
- JSON and markdown agree on the local Table 4 candidate rows: a structured
  check found all 12 assigned rows and selected counts in the markdown, and
  the assigned selected-count sum is 2,889,543, equal to the summed selected
  data count in the JSON.
- The local script uses pixi-compatible dependencies: it imports `numpy`,
  `uproot`, and `rich.logging.RichHandler` at
  `phase4_inference/src/inspect_run_period_local.py` lines 12-14; all three
  are declared in `pixi.toml` dependencies. The pixi task
  `p4-run-period-local` is defined at `pixi.toml` line 96 and included in the
  `all` chain at line 98.
- The matching logic is not silently promoted to official period mapping:
  `nearest_table4_row` matches same-year Table 4 rows by absolute energy
  residual in `inspect_run_period_local.py` line 180, and serialized
  assignments are explicitly marked "nearest same-year ALEPH Table 4 sqrt(s)
  using local Energy; diagnostic only" at line 348.
- No bare `print()` usage was found in `inspect_run_period_local.py`; logging
  uses `RichHandler`. `pixi run -- python -m py_compile
  phase4_inference/src/inspect_run_period_local.py` passed.
- JSON validation passed for both reviewed JSON files with
  `pixi run -- python -m json.tool ... >/dev/null`. `git diff --check` passed
  before writing this review.

## Process Notes

The repository instructions require subagents to run with `model: "opus"`,
but this spawn interface exposes no model override. This limitation is
recorded here and in the session log. No dedicated Read tool, `rg`, or `jq`
was available; I used full-file shell reads for moderate-sized files and
pixi-backed structured JSON parsing for the large local-metadata JSON.

No figure review was performed because the targeted diagnostics under review
produced no figures. No BibTeX validation was performed because this
diagnostic review has no AN `references.bib`.
