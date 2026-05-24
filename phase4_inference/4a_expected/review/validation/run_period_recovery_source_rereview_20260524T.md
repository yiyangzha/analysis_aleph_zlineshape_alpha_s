# Run-Period Recovery Source Re-Review

Date: 2026-05-24 UTC  
Validator: fresh source/provenance re-validator  
Scope: targeted Phase 4a input-recovery diagnostic after fix commit `e24455a`. This validation does not approve final `M_Z`, `Gamma_Z`, `sigma0_had`, cross sections, or any Phase 4b unblinding.

## Verdict

**PASS for the targeted diagnostic conclusion.** I find no remaining Category A or Category B source/provenance findings for A1/A2/B1 after `e24455a`.

The fixed artifacts now support the conservative conclusion: public source recovery is partial only, Ref. 41 remains unrecovered, local archive sampling/prescale/subsample semantics are not sourced, EP-99-104 Table 9 remains a correction candidate only, and final hadronic lineshape parameters remain blocked pending external source recovery.

## Artifacts Reviewed

- `phase4_inference/input_recovery/outputs/run_period_source_recovery.md`
- `phase4_inference/input_recovery/outputs/run_period_source_recovery.json`
- `phase4_inference/input_recovery/outputs/UNBLOCKING_REQUEST.md`
- `phase4_inference/input_recovery/outputs/run_period_local_metadata.md`
- `phase4_inference/input_recovery/outputs/run_period_local_metadata.json`
- Previous validation blocker: `phase4_inference/4a_expected/review/validation/run_period_recovery_source_validation_20260524T.md`
- Previous constructive blocker: `phase4_inference/4a_expected/review/constructive/run_period_recovery_constructive_review_20260524T.md`

## Sources Spot-Checked

- ALEPH Collaboration, "Measurement of the Z Resonance Parameters at LEP", CERN-EP-99-104 / EPJ C 14 (2000) 1-50: <https://cds.cern.ch/record/396345> and <https://cds.cern.ch/record/396345/files/ep-99-104.pdf>.
- Jacopo Fanini, "ALEPH DATA IN EDM4HEP", DPHEP Workshop, 2024-10-02: <https://indico.cern.ch/event/1432766/contributions/6096160/attachments/2939068/5162972/ALEPH2EDM4hep_DPHEP.pdf>.
- ALEPH Ref. 41 printed target from EP-99-104: `http://alephwww.cern.ch/ALPUB/paper/paper 99.html`.
- HEPData ALEPH search page cited by the recovery artifact: <https://www.hepdata.net/search/?collaboration=ALEPH&observables=SIG&page=1&q=&sort_by=title&sort_order=&subject_areas=hep-ex>.

Local URL checks for Ref. 41 on this re-review redirected the old `alephwww.cern.ch` address to `aleph.web.cern.ch`; DNS resolution of the redirected host failed in this session. That is still negative evidence for recovery in this environment and does not contradict the artifact's core conclusion that Ref. 41 remains unrecovered.

## Re-Check Results

### A1: Unsupported DPHEP run ranges and event counts

**Resolved.** The active source artifact no longer contains the unsupported DPHEP 1995 range/count table. Searches over `run_period_source_recovery.md`, `run_period_source_recovery.json`, and `UNBLOCKING_REQUEST.md` found no occurrences of the previous unsupported strings:

- `41600`, `41750`, `41751`, `41950`, `41951`, `42499`
- `10440`, `53977`, `13572`

The JSON key `limited_1995_run_ranges` has been removed and replaced with `limited_1995_context`, whose notes explicitly state that the artifact no longer claims DPHEP-supported 1995 run ranges or event counts.

### No unsupported replacement numbers

**Resolved.** I found no new DPHEP replacement run ranges, event counts, or derived numeric substitutions in the active source/unblocking artifacts. The remaining large numbers in the active artifacts are source identifiers, dates, publication identifiers, DOI/arXiv metadata, or local metadata values already scoped as diagnostics in `run_period_local_metadata.md/json`.

### A2: CLAS 16 wording

**Resolved.** The fixed CLAS 16 wording is now limited to source-supported hadronic-selection context:

- track count / at least five charged particles;
- track-quality criteria;
- angular criteria;
- total charged-energy requirement.

The prior unsupported thrust-axis condition is gone. The only remaining `thrust` hit in the reviewed source JSON/markdown is the explicit guard that D19 thrust is not revived.

### B1: Local ROOT `RunNo` namespace/conversion

**Resolved.** The fixed source artifact and unblocking request now explicitly require either:

- a run-number namespace/conversion proving whether DPHEP run context and local ROOT `RunNo` values use the same convention; or
- a file-provenance mapping defining the connection.

This appears in `run_period_source_recovery.md` in the executive status, limited DPHEP context, hypotheses table, unblocking request, exact request text, and impact statement. It is also present in `run_period_source_recovery.json` and in the P2 explicit access request in `UNBLOCKING_REQUEST.md`.

## Core Conclusion Checks

- **Ref. 41 unrecovered:** still honest. The artifacts continue to request ALEPH 99-086 / PHYSIC 99-033 or an equivalent official covariance package, and no recovered local or public source package is presented as a substitute.
- **No archive sampling/prescale/subsample semantics:** still honest. The source and local metadata artifacts state that no source defines archive sampling, prescale, skim, retention, MIT-format subsample, or compact archive fraction semantics.
- **No Table 9 applicability to compact aftercut archive:** still honest. EP-99-104 Table 9 remains a citable official correction candidate, but the artifacts do not activate it for local compact aftercut yields without denominator-equivalence or closure documentation.
- **No circular replacement:** still honest. The source artifact explicitly rejects treating local `N_selected/(L_Table4*sigma_Table21)` patterns as source evidence.
- **Final physics status:** still honest. No final cross sections or final lineshape parameters are derived or quoted in the reviewed artifacts.

## Residual Notes

- This PASS is limited to the targeted run-period/source-recovery diagnostic after `e24455a`.
- This PASS does not approve final `M_Z`, `Gamma_Z`, `sigma0_had`, full covariance treatment, Table 9 correction activation, or Phase 4b data validation.
- No Category C changes are required before accepting the diagnostic conclusion.

## Final Classification

- Category A: none remaining.
- Category B: none remaining.
- Category C: none requiring action.

Overall: **PASS for the targeted diagnostic conclusion only.**
