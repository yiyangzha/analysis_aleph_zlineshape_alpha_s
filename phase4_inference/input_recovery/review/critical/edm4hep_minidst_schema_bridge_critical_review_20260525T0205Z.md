# Critical Review: EDM4hep/Mini-DST Schema Bridge Extension

Session: `critical_reviewer_edm4hep_minidst_schema_bridge_20260525T0205Z`

Artifact under review:
`phase4_inference/input_recovery/outputs/edm4hep_minidst_schema_bridge_20260525T0205Z.md`

Machine-readable sidecar:
`phase4_inference/input_recovery/outputs/edm4hep_minidst_schema_bridge_20260525T0205Z.json`

Derived directory:
`phase4_inference/input_recovery/outputs/edm4hep_minidst_schema_bridge_20260525T0205Z/`

## Process Limitation

Repository instructions require review subagents to use `model: "opus"`.
This API does not expose opus to the orchestrator or reviewer surface, so
this review cannot claim opus-subagent compliance. I recorded this limitation
here and in the session log. Standards were not softened.

No LEP RAG/corpus MCP interface or dedicated Read tool is exposed in this
session, and `rg` is not installed. I used the critical reviewer definition,
local methodology files, the extraction convention, the experiment log, the
target artifact/JSON, derived diagnostics, executor plan/log, prior
input-recovery artifacts/reviews, the latest readiness rollup, local `/tmp`
source extracts, `grep`, `find`, `git ls-files`, and pixi-managed Python
checks.

## Verdict

PASS for the scoped EDM4hep/Mini-DST schema-bridge audit.

No Category A, B, or C findings were found. This PASS is only for the scoped
source/provenance audit and blocker bookkeeping. It does not authorize Phase
4b execution, 10 percent validation, analysis-note/PDF updates, human-gate
presentation, Phase 4c, unblinding, fits, cross sections, final results, local
lepton quantities, local `R_l`, local `Gamma_l`, local `N_nu`, local
`alpha_s`, or any alpha_s result.

## Evidence Checks

1. **Source manifest and source identities are supported.** The artifact lists
   arXiv 2603.15493 PDF/e-print, CERN RCS node 3215, Indico 1568843 tutorial,
   CDS records 805824/805894 plus PDFs, and EP-99-104 at
   `edm4hep_minidst_schema_bridge_20260525T0205Z.md:22-39`. The derived
   manifest repeats the URLs, raw cache paths, statuses, SHA-256 values, and
   byte counts at `source_manifest.json:5-103`. Independent `/tmp` inspection
   found the listed raw files present, including `arxiv_2603.15493.pdf`
   (641434 bytes), `indico_20250728_ALEPHDataTutorial.pdf` (1153766 bytes),
   `cds_805824_aleph_93_096.pdf` (3606589 bytes),
   `cds_805894_aleph_93_026.pdf` (8904168 bytes), and `ep_99_104.pdf`
   (1804964 bytes). Independent `sha256sum` matched the manifest checksums for
   the listed raw source files, including
   `95e3f71ce1f7b41114453db06b69815b39af5abd36477ba3829689d5347fe0ac` for the
   arXiv PDF and `d210944a2ef6ea629befcfc082743f3f9debe88848481b1f93cd8991a97e8909`
   for EP-99-104.

2. **The source bridge inventory is not overclaimed.** The markdown states the
   bridge supports preservation and metadata, not activation of the local
   compact `recons_aftercut` archive, at
   `edm4hep_minidst_schema_bridge_20260525T0205Z.md:51-64`. The JSON
   inventory labels Mini-DST source format as `provenance_only`, run records as
   `metadata_bridge_only_not_luminosity_activation`, ALPHA extraction as not a
   local compact denominator proof, EDM4hep subset mapping as negative evidence,
   class 16 as `selection_validation_context_only`, and 1994 MC context as not
   scan-wide local detector MC at
   `edm4hep_minidst_schema_bridge_20260525T0205Z.json:27-96`. Local source
   extracts support this boundary: arXiv text records `/cvmfs/aleph.cern.ch/`
   and `/eos/experiment/aleph/` context, run records, Mini-DST, ALPHA,
   non-exact EDM4hep bank mapping, generator-level MC information, 1994
   validation, class 16 mismatches, and 1994 EDM4hep location in
   `/tmp/.../arxiv_2603.15493.pypdf.txt:178,203,206,215,230-232,262-274,294-334,394-400`.
   The Indico tutorial extract independently contains Mini-DST, class 16,
   `/eos/experiment/aleph/EDM4HEP/DATA/1994_old/LAST`, `RunInformation`,
   `ClassBitset`, and LCAL/SICAL luminosity fields at
   `/tmp/.../indico_20250728_ALEPHDataTutorial.pypdf.txt:77-115,232,283-296`.

3. **CDS records are treated as documentation pointers, not text-extracted
   field proof.** The artifact says CDS 805824 and 805894 identify the Mini-DST
   guide and ALEPH offline-system introduction, but that the scanned PDFs are
   manifest evidence only here at
   `edm4hep_minidst_schema_bridge_20260525T0205Z.md:33-39`. The local CDS HTML
   confirms the titles and PDF links: 805824 has the title `ALEPH Mini-DST /
   User's guide (Version 9 0)` and PDF URL at
   `/tmp/.../cds_805824_record.html:11,81,103,220,383`; 805894 has the title
   `ALEPH 101 - An Introduction to the Aleph offline System (Version 1)` and
   PDF URL at `/tmp/.../cds_805894_record.html:11,81,103,220,383`. The manifest
   marks both PDFs as `scanned_pdf_text_not_extractable_here` at
   `source_manifest.json:64-92`.

4. **Local CERN filesystem access is correctly reported absent.** The artifact
   reports `/eos`, `/eos/experiment/aleph/EDM4HEP`, and `/cvmfs` absent at
   `edm4hep_minidst_schema_bridge_20260525T0205Z.md:41-49`, and the JSON sets
   `exists: false` for the same three paths at
   `edm4hep_minidst_schema_bridge_20260525T0205Z.json:7-22`. Independent
   `ls -ld /eos /eos/experiment/aleph/EDM4HEP /cvmfs` returned `No such file or
   directory` for all three paths.

5. **Local compact comparison is metadata-only.** The artifact says the local
   comparison used one representative 1994 data file and one representative
   1994 MC file, and explicitly states no corrections were derived from
   residuals, selected-count residuals, Table 21, or final cross-section targets
   at `edm4hep_minidst_schema_bridge_20260525T0205Z.md:66-83`. The derived CSV
   records branch presence only: representative data `t` entries are 433947 and
   representative MC `t` entries are 19158, with `passesAll`,
   `passesNTupleAfterCut`, `passesLEP1TwoPC`, `RunNo`, `Energy`, `isMC`, and
   `process` marked present but interpreted as
   `present_local_compact_branch_not_source_equivalence_proof` at
   `local_compact_branch_comparison.csv:1-31`. The JSON summary repeats that
   branch presence does not prove denominator, correction, or scan-wide
   acceptance equivalence at
   `edm4hep_minidst_schema_bridge_20260525T0205Z.json:98-113`.

6. **The three requested blocker states remain exact and non-passing.** The
   markdown executive table sets
   `correction_background_applicability = candidate_only_not_activated` false,
   `full_generated_to_selected_efficiency = still_blocked_near_peak_candidate_only`
   false, and `offpeak_acceptance_or_detector_mc = STILL BLOCKED` false at
   `edm4hep_minidst_schema_bridge_20260525T0205Z.md:12-20`. The JSON repeats
   the same exact status/pass pairs at
   `edm4hep_minidst_schema_bridge_20260525T0205Z.json:114-138`. My
   pixi-managed check printed the same three pairs and `False` for all
   `current_passes` values.

7. **Prior artifacts support keeping those blockers closed.** The
   correction/background extension records
   `candidate_only_not_activated` and `current_passes=false` at
   `correction_background_applicability_extension_20260524T231945Z.md:6-22`
   and `:109-119`; it says no source maps local compact `passes*` flags or
   background categories to official denominators at `:43-52`. The generated
   efficiency extension records `t` and `tgen` entries both 771597, `tgenBefore`
   entries 973769, `tgenBefore` energy 91.199997 GeV only, and verdict
   `still_blocked_near_peak_candidate_only` false at
   `generated_efficiency_semantics_extension_20260524T232113Z.md:41-65`
   and `:123-132`. The off-peak extension records peak-only local MC, no
   schema-matched off-peak MC/correction, and `STILL BLOCKED` false at
   `offpeak_acceptance_extension_20260525T000000Z.md:41-62` and `:96-110`.
   The latest readiness rollup still has zero passing blockers and the same
   three non-passing rows at
   `PHASE4B_INPUT_RECOVERY_READINESS_ROLLUP_20260525T0125Z.md:26-33`
   and `:116-125`.

8. **Table 21 and authorization guards are intact.** The markdown states Table
   21 is validation-only and all listed Table 21 use flags, Phase 4b execution,
   10 percent validation, AN/PDF update, human gate, Phase 4c, unblinding,
   final results, cross sections, fits, local electroweak quantities, alpha_s,
   and event-shape/thrust authorizations are false at
   `edm4hep_minidst_schema_bridge_20260525T0205Z.md:101-137`. The JSON has
   `table21_validation_only: true`, all Table 21 use flags false, and all
   authorization flags false at
   `edm4hep_minidst_schema_bridge_20260525T0205Z.json:140-174`, with
   `final_physics_result_authorized: false` at `:194`. The guard report has
   `guard_passed: true`, `errors: []`, all three blocker pass flags false, and
   `raw_large_files_in_repo_output_dir: []` at `json_guard_report.json:1-47`.
   My grep for true authorization/Table-21-use patterns returned no matches.

9. **Provenance labels stay within the allowed set.** The markdown says allowed
   labels remain exactly `measured_from_archived_data`, `measured_from_MC`,
   `published_external_input`, and `theory_input`, and this extension uses only
   the first three at
   `edm4hep_minidst_schema_bridge_20260525T0205Z.md:137`. The JSON records the
   same allowed/used sets at
   `edm4hep_minidst_schema_bridge_20260525T0205Z.json:175-185`.

10. **No raw or large third-party files are committed in the target outputs.**
    The target output directory contains only six derived files, with maximum
    size 10096 bytes (`local_compact_branch_metadata.json`). `find` found no
    `.pdf`, `.root`, `.tar`, or `.html` files and no files larger than 1 MB
    under the target derived directory. `git ls-files` for the target scope lists
    only the markdown, JSON, source manifest, source bridge inventory JSON/CSV,
    local compact branch metadata JSON, local branch comparison CSV, and guard
    report. This matches the artifact's raw-cache claim at
    `edm4hep_minidst_schema_bridge_20260525T0205Z.md:22-24` and JSON raw-cache
    policy at `edm4hep_minidst_schema_bridge_20260525T0205Z.json:5`.

11. **Executor plan/log are consistent with the artifact.** The plan defines the
    scope as evidence inventory/status evaluation only and forbids corrections,
    physics results, Table 21 tuning, luminosity mapping, covariance, and
    unblinding at
    `plan_edm4hep_minidst_schema_bridge_20260525T0205Z.md:23-31`. It requires
    raw downloads to `/tmp`, `/eos`/`/cvmfs` checks, metadata-only local branch
    comparison, conservative blocker status decisions, and a JSON guard at
    `:53-64`. The executor log records `/eos`, `/eos/experiment/aleph/EDM4HEP`,
    and `/cvmfs` absent, raw source cache under `/tmp`, source extraction
    outcomes, preservation-only evidence, metadata-only local branch inspection,
    and final non-passing blocker statuses at
    `executor_edm4hep_minidst_schema_bridge_20260525T0205Z.md:11-34`.

## Regression Checklist

- Validation test failures without 3 documented remediation attempts: not
  applicable. This artifact ran no validation test; it is a source/schema
  bridge audit and keeps Phase 4b validation unauthorized.
- Any single systematic > 80 percent of total uncertainty: not applicable. No
  uncertainty budget or systematic propagation is introduced.
- GoF toy distribution inconsistent with observed chi2: not applicable. No fit
  or GoF toy study is run.
- Flat-prior gate excluding > 50 percent of bins: not applicable. No flat-prior
  gate or bin exclusion is introduced.
- Tautological comparison presented as independent validation: no. The artifact
  explicitly forbids deriving corrections from residuals, selected-count
  residuals, Table 21, or final targets at
  `edm4hep_minidst_schema_bridge_20260525T0205Z.md:83`, and Table 21 use flags
  are false at `edm4hep_minidst_schema_bridge_20260525T0205Z.json:141-148`.
- Visually identical independent distributions: not applicable. No figures or
  distributions are produced.
- Result > 30 percent relative deviation from a well-measured reference value:
  not applicable. No physics result is extracted or quoted.
- Binding strategy commitments silently replaced: no evidence in this scoped
  audit. The artifact preserves the existing blocker boundary and does not
  replace published-input requirements with local residuals or Table 21 tuning.
- Fit chi2 identically zero: not applicable. No local fit is executed.

No regression trigger fires. The artifact preserves the upstream blockers
instead of bypassing them.

## Category A Findings

None.

## Category B Findings

None.

## Category C Suggestions

None.

## Final Classification

PASS.

This PASS is only for the scoped EDM4hep/Mini-DST schema-bridge audit. It does
not authorize Phase 4b execution, 10 percent validation, human-gate
presentation, Phase 4c, unblinding, fits, cross sections, final results, local
lepton quantities, local `R_l`, local `Gamma_l`, local `N_nu`, local
`alpha_s`, or alpha_s.
