# Plan: Hadronic Off-Peak Acceptance Coverage Contract

Session timestamp: 2026-05-24T12:14:15Z

## Process Limitation

Repository instructions request executor/reviewer subagents with `model: "opus"`, but this spawn interface exposes no opus model override. This limitation will be recorded in this plan, the session log, `experiment_log.md`, the machine-readable output, and the final response.

The repository instructions also ask subagents to use a dedicated Read tool for full-file reading. This spawn interface exposes shell execution but no separate Read tool, so required context was read from disk with non-mutating shell commands. No file outside the requested write scope will be edited.

## Scope

This pass reduces the specific blocker: off-peak acceptance-versus-energy correction or off-peak detector-level MC matched to the local compact aftercut archive. It will produce a non-final, source-traced coverage/applicability contract. It will not quote final corrected cross sections, final lineshape parameters, or activate any off-peak correction unless a source proves local applicability.

## Local Coverage To Summarize

- Local data coverage from the existing recovery artifacts: 1992-1995 selected hadronic aftercut data, with off-peak scan energies in 1993 and 1995 and peak/near-peak coverage in 1992-1995.
- Local detector-level MC coverage from the existing recovery artifacts: 40 1994 reconstructed aftercut MC files with reconstructed `Energy` metadata only at 91.199997 GeV.
- Published ALEPH Table 4 row coverage from the transcribed `ALEPH_EP_99_104_INPUTS`: all 27 rows from 1990-1995, including which rows have local candidate selected-yield assignments and which are outside local data coverage.
- Coverage comparison will be diagnostic only. It will not use Table 21 agreement, archive fractions, or diagnostic selected-rate ratios to infer an off-peak acceptance correction.

## EP-99-104 Source Claims To Use

The artifact will inventory the transcribed EP-99-104 source claims as source context only:

- Section 6.2: ALEPH used large hadronic detector-simulation MC samples, including about 1,000,000 peak events and about 300,000 off-peak events, with detector-response variations by year included.
- Section 6.2: DYMU plus JETSET 7.3 is the primary hadronic generator chain, with HERWIG 5.8 and ARIADNE 4.08 alternative hadronisation samples.
- Section 8.1 and Fig. 5 context: ALEPH studied the charged-track selection energy dependence using peak fully simulated MC weighted with off-peak kinematic-level MC and fully simulated peak+2/peak-2 checks; the off-peak efficiency decrease is stated as <0.1%.
- The source context will remain `published_offpeak_context_candidate` and will not be applied to the local compact archive unless local selection equivalence, off-peak detector MC matching, and uncertainty/covariance treatment are supplied.

## Public Source Search

I will perform focused public-source lookups because the task asks to reduce the blocker as far as local and public sources allow. Searches will target ALEPH EP-99-104, ALEPH Ref. 41/complementary information, HEPData/ALEPH zedometry records, and public ALEPH/open-data documentation that might provide off-peak detector-level MC or schema-matched acceptance-vs-energy corrections. Any lookup attempts and outcomes will be appended to `retrieval_log.md`.

## Active Versus Blocked Criteria

An off-peak correction becomes active only if a source supplies one of the following, with uncertainties and covariance/correlation semantics:

- detector-level off-peak MC samples matched to the local compact aftercut ROOT schema and local selection flags; or
- an acceptance-versus-energy correction explicitly applicable to the local compact aftercut archive denominator and selection; or
- a documented closure/selection-equivalence study tying EP-99-104 official corrections to the local compact archive.

The correction remains blocked if only the following are available:

- local data off-peak coverage without matching detector-level MC;
- peak-only local detector-level MC;
- EP-99-104 official-analysis context not proven applicable to the local compact archive;
- Table 21 agreement, implied archive fractions, or diagnostic selected-rate ratios.

Expected statuses include `local_detector_mc_peak_only`, `published_offpeak_context_candidate`, `missing_local_offpeak_mc`, `missing_schema_matched_acceptance_model`, and `blocked_for_final_cross_sections`.

## Planned Outputs

- `phase4_inference/4a_expected/outputs/HADRONIC_OFFPEAK_ACCEPTANCE.md`
- `phase4_inference/4a_expected/outputs/hadronic_offpeak_acceptance.json`
- Optional script `phase4_inference/src/p4a_hadronic_offpeak_acceptance.py` if structured extraction is clearer than manual artifact assembly.
- Session log updates in `phase4_inference/logs/executor_hadronic_offpeak_20260524T.md`
- `experiment_log.md` entries for plan, source lookup, generation, and verification.
- `retrieval_log.md` entries if public lookups are performed.

## Verification Plan

- Validate JSON with `pixi run py -m json.tool phase4_inference/4a_expected/outputs/hadronic_offpeak_acceptance.json`.
- If a script is added, run `pixi run py -m py_compile phase4_inference/src/p4a_hadronic_offpeak_acceptance.py` and `pixi run py phase4_inference/src/p4a_hadronic_offpeak_acceptance.py`.
- Run `pixi run p4a-check`, `pixi run p4b-check`, and `git diff --check`.
- Commit with a conventional commit message.
