# Constructive Reviewer Log: Hadronic Period Mapping

## 2026-05-24 UTC

- Started constructive review for commit `6f8889a feat(phase4): add hadronic period mapping diagnostics`.
- Role definition read from `agents/constructive_reviewer.md`; review followed the constructive reviewer prompt template.
- Repository instructions require subagents to use `model: "opus"`, but the available tool interface for this review exposes no opus override. This review proceeded under the inherited model and records that limitation here.
- No dedicated Read tool is exposed in this session. Local shell reads and pixi-backed structured JSON inspection were used as the available fallback. `rg` and `jq` were unavailable, so standard shell discovery and `pixi run py` JSON parsing were used.
- Reviewed `phase4_inference/4a_expected/outputs/HADRONIC_PERIOD_MAPPING.md`.
- Reviewed `phase4_inference/4a_expected/outputs/hadronic_period_mapping_diagnostics.json`, including nested `local_file_diagnostics`, `published_mapping`, `denominator_semantics`, `anti_tautology_guard`, and `branch_status` sections.
- Reviewed `phase4_inference/4a_expected/outputs/figures/hadronic_period_mapping_archive_fraction.png`; the PNG is present, nonempty, and visually shows the intended archive-fraction diagnostic pattern.
- Reviewed `COMMITMENTS.md`, `experiment_log.md`, and `conventions/extraction.md` for commitment and calibration-independence context.
- Main evidence noted:
  - `RunNo` and `EventNo` are present, but there is no branch proving an ALEPH publication period label, luminosity denominator, prescale correction, or archive subsampling fraction.
  - Table 4 mapping uses external published year/energy information and does not derive luminosity from counts.
  - The Table 21 archive-fraction quantity is labelled as an external-reference diagnostic only and is not used as correction, calibration, or fit input.
  - Global independent-row archive-fraction coefficient of variation is about 0.204; low-scan and high-scan groups are more stable at about 0.0266 and 0.0201.
  - The 1995 peak diagnostic fraction exceeds one, so the naive archive-fraction interpretation is not sufficient and needs source validation.
- Wrote review to `phase4_inference/4a_expected/review/constructive/hadronic_period_mapping_constructive_review_20260524T.md`.
- Verdict: PASS for this targeted diagnostic only, with Category C clarity/actionability suggestions. This does not approve Phase 4b, Phase 4c, the final hadronic fit, or any blocked lepton/`R_l`/D19 path.
