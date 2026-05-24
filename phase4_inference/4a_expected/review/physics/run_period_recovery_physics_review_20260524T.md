# Physics Review: Run-Period Input-Recovery Diagnostic

Reviewer role: Physics Reviewer  
Commit reviewed: `0954b9a feat(phase4): recover local run period metadata`  
Review scope: targeted Phase 4a input-recovery diagnostic only

Artifacts reviewed:

- `phase4_inference/input_recovery/outputs/run_period_source_recovery.md`
- `phase4_inference/input_recovery/outputs/run_period_source_recovery.json`
- `phase4_inference/input_recovery/outputs/run_period_local_metadata.md`
- `phase4_inference/input_recovery/outputs/run_period_local_metadata.json`

Context reviewed:

- `prompt.md`
- `phase4_inference/CLAUDE.md`
- `phase4_inference/4a_expected/outputs/HADRONIC_CONTINUATION.md`
- `phase4_inference/4a_expected/outputs/HADRONIC_APPLICABILITY.md`
- `phase4_inference/4a_expected/outputs/HADRONIC_PERIOD_MAPPING.md`
- `phase4_inference/input_recovery/outputs/UNBLOCKING_REQUEST.md`

## Verdict

PASS for the diagnostic conclusion only.

The reviewed artifacts honestly support `partial_source_found` for public
source recovery and `local_metadata_insufficient` for local metadata recovery.
They do not unblock final hadronic cross sections, an ISR-convoluted hadronic
lineshape fit, `M_Z`, `Gamma_Z`, `sigma0_had`, Phase 4b, Phase 4c, local
lepton-channel quantities, local `R_l`, local `N_nu`, local `R_l` alpha_s, or
D19 thrust.

## Findings

No Category A findings.

No Category B findings.

Category C:

- `run_period_source_recovery.json` records `final_cross_sections_derived:
  false`, `final_lineshape_parameters_quoted: false`, and
  `d19_thrust_revived: false`, but it does not carry equivalent explicit
  machine-readable false flags for local lepton-channel, local `R_l`, local
  `N_nu`, and local `R_l` alpha_s revival. The markdown and surrounding
  context do not revive those paths, so this is not a blocker. Adding those
  flags would make automated downstream guards less dependent on prose.
- The 2024 DPHEP slide-deck run ranges are correctly labelled partial context.
  Future artifacts should keep the slide event counts adjacent to the local
  selected counts whenever these ranges are shown, because the mismatch is an
  important guard against accidentally treating the slide examples as the local
  archive denominator.

## Physics Assessment

The public-source recovery conclusion is physically sound. EP-99-104 remains
the correct primary source for ALEPH Table 4 luminosities and energy points,
Table 9 hadronic correction candidates, Table 21 published reference cross
sections, and the Section 13 fit contract. The artifact does not overclaim
these inputs: it explicitly says they do not map local merged `RunNo` or file
content to Table 4 rows, do not establish local archive sampling, and do not
provide the missing Ref. 41 covariance package.

The new 2024 ALEPH-to-EDM4hep DPHEP material is handled with appropriate
caution. The 1995 low/peak/high ranges, `41600-41750`, `41751-41950`, and
`41951-42499`, are plausible scan-context examples, not authoritative mapping
for the local ROOT archive. The artifact correctly notes that the source does
not state Table 4 row labels, luminosity denominators, local file coverage, or
covariance mapping, and that its event counts do not match the local selected
counts. That prevents the obvious overclaim.

The local metadata recovery is also honest. The JSON was loaded in full and
shows useful local fields, including `RunNo`, `EventNo`, `year`, `Energy`,
`particleWeight`, `passesAll`, local selection flags, `process`, `isMC`, and
`subDir`. None of the candidate fields is marked as establishing official
period semantics, a luminosity denominator, or a prescale/archive fraction.
The listed blockers follow directly: no official Table 4 period label, no
local Table 4 run-boundary source, no local luminosity denominator, no
prescale/subsample contract, and peak-only local MC coverage.

The nearest-energy Table 4 matching is acceptable as a diagnostic and not more
than that. The artifact assigns 12 local selected-count candidates to Table 4
rows and leaves 15 rows without local selected assignments, but every assigned
row is labelled `nearest_energy_candidate_only_missing_official_run_boundaries`.
Several same-year assignments have overlapping run ranges and many local
energy values, especially in 1993, 1994, and 1995, so the artifact is right not
to promote this to official period membership or covariance input.

No circular calibration is introduced. The public source artifact explicitly
rejects treating `N_selected/(L_Table4*sigma_Table21)` as a source-validated
archive sampling fraction, because that would turn the published Table 21
answer into a correction. The local metadata artifact does not use Table 21 to
derive any correction or cross section; it only reports local metadata and
candidate Table 4 associations. Published luminosities remain external inputs,
not quantities derived from local event counts.

No unsupported revival is present. D19 thrust remains out of scope. Local
lepton-channel measurements, local `R_l`, local `N_nu`, and local `R_l` alpha_s
remain blocked by the hadronic-aftercut archive limitation and are not
reintroduced by these diagnostics.

## Scope Boundary

This PASS means only that the two input-recovery diagnostics make a defensible
negative/partial claim: the recovered public and local evidence is useful
provenance context but still insufficient for a non-circular hadronic
lineshape fit.

Not approved:

- final hadronic cross sections
- final `M_Z`, `Gamma_Z`, or `sigma0_had`
- Phase 4b partial-data validation or any unblinding step
- Phase 4c full-data results
- local lepton, local `R_l`, local `N_nu`, or local `R_l` alpha_s extraction
- D19 thrust revival
