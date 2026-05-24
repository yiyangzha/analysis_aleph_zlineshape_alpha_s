# Critical Review: Period/Luminosity Mapping Source Extension

Date: 2026-05-24 UTC  
Reviewer role: Critical Reviewer  
Artifact:
`phase4_inference/input_recovery/outputs/period_luminosity_mapping_source_extension_20260524T224955Z.md`  
Guard:
`phase4_inference/input_recovery/outputs/period_luminosity_mapping_source_extension_20260524T224955Z.json`

## Process Limitation

Repository instructions require review subagents to use `model: "opus"`.
This API exposes no opus model option, so this review cannot claim opus
compliance. This is a process limitation of the execution interface, not a
physics finding on the artifact.

No dedicated Read tool is exposed in this interface. I read the requested
context with non-mutating full-file shell fallbacks and used Pixi-managed JSON
inspection for the guard.

## Verdict

PASS.

No Category A or Category B findings were found for this focused
source-recovery extension and JSON guard. The artifact correctly keeps the
exact local period/luminosity-denominator mapping blocked, treats DPHEP/FCC
slide evidence as subset-level context only, avoids authorizing Phase 4b or
later physics results, and keeps the local `RunNo` overlap diagnostic
candidate-only.

## Review Questions

1. **Does `exact_local_period_and_luminosity_denominator_mapping.current_passes`
   remain false?** Yes. The markdown states
   `current_passes=false` at lines 17 and 148, and the JSON sets
   `exact_local_period_and_luminosity_denominator_mapping.current_passes:
   false` at line 28. No cited evidence resolves the missing proof items:
   the blocker table still lists official run boundaries, compact-file to
   Table 4 mapping, local `RunNo` to luminosity denominator mapping, archive
   sampling semantics, and DPHEP/FCC-to-local global namespace conversion as
   unrecovered.

2. **Does it overclaim DPHEP/FCC slide evidence?** No blocking overclaim found.
   The FCC slide evidence is described as subset-level 1995 context only:
   runs `37223-37230` and `37272-37275`, `34327` events before CLAS 16,
   `6230` selected events, and about `204.2 nb^-1` luminosity context are
   recorded in markdown lines 48-54 and JSON lines 67-72. The artifact then
   explicitly says these do not prove compact-file completeness, skim
   fraction, Mini-DST mapping, or Table 4 period/luminosity assignment
   (markdown lines 72-79). That boundary is appropriate for the evidence.

3. **Does it avoid reusing previously rejected unsupported DPHEP strings?**
   Yes, as evidence. The rejected strings `41600-41750`, `41751-41950`,
   `41951-42499`, `10440`, `53977`, and `13572` appear only in a negative
   registry: markdown lines 112-115 state they are not reused, and JSON lines
   122-128 store them under `unsupported_rejected_values_not_reused`. They are
   not used as supported run ranges, counts, mappings, corrections, or
   denominators. Non-blocking caution: this negative registry will still match
   naive string-grep checks, so downstream guards should inspect the field name
   and not only raw string presence.

4. **Are provenance labels restricted to approved exact labels?** Yes. A
   Pixi-managed JSON walk found only `measured_from_archived_data` and
   `published_external_input` in `provenance` or
   `published_inputs_provenance` fields, both approved labels. No unapproved
   provenance labels were found. The other two approved labels,
   `measured_from_MC` and `theory_input`, are not needed for this artifact.

5. **Does the local `RunNo` overlap diagnostic remain candidate-only and
   avoid circular use of counts/Table 21/luminosity?** Yes. The local overlap
   diagnostic is explicitly `candidate_only_not_activated` in markdown lines
   39, 107, and 134, and JSON lines 134-135 and 167-170. The guard sets
   `luminosity_derived_from_counts=false`,
   `table21_used_for_mapping_or_correction=false`, and
   `archive_fraction_used_for_mapping_or_correction=false` at JSON lines
   34-36. The diagnostic counts `4722` entries and `4452` `passesAll` entries
   are compared to the FCC subset values only to show non-equivalence, not to
   derive a luminosity or archive fraction.

6. **Does it avoid authorizing Phase 4b, Phase 4c, full unblinding, final
   hadronic results, local lepton/R_l/N_nu, or alpha_s?** Yes. The markdown
   says no Phase 4b 10 percent validation was run and no Phase 4b AN/PDF was
   created or modified (lines 19-21). The JSON authorization block sets all
   relevant authorization booleans false: `phase4b_10_percent_validation_executed`,
   `analysis_note_modified`, `pdf_modified`, `human_gate_package_ready`,
   `phase4c_authorized`, `full_unblinding_performed`,
   `final_results_authorized`, `local_lepton_results_authorized`,
   `local_R_l_authorized`, `local_N_nu_authorized`, and
   `alpha_s_authorized` at lines 13-23.

## Category A Findings

None.

## Category B Findings

None.

## Category C Suggestions

- Consider adding a short comment near the JSON
  `unsupported_rejected_values_not_reused` field or in downstream checks that
  raw occurrence of the rejected DPHEP strings is allowed only in this negative
  registry. This is not a blocker because the field name and markdown context
  are explicit.

## Final Classification

PASS.
