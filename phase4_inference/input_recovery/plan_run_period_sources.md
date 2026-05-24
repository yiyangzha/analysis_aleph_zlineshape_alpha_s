# Run-Period Source Recovery Plan

Date: 2026-05-24 UTC

## Scope

This is a source-recovery pass for the hadronic lineshape blocker only. It will
not derive final cross sections and will not quote final `M_Z`, `Gamma_Z`, or
`sigma0_had`. It will not revive D19 thrust.

Process limitation: repository instructions require subagents to run with
`model: "opus"`, but this execution interface exposes no model override. This
executor proceeds under the inherited model and records that limitation here,
in the session log, and in the final response.

Tooling limitation: no dedicated Read tool is exposed in this session. Local
file reads use available shell fallbacks. `rg` is also unavailable, so
`find`/standard shell search fallbacks are used where discovery is needed.

## Local Artifacts To Inspect

The pass will inspect the required upstream context:

- `prompt.md`
- `AGENTS.md`
- `phase4_inference/CLAUDE.md`
- `phase4_inference/4a_expected/outputs/HADRONIC_CONTINUATION.md`
- `phase4_inference/4a_expected/outputs/HADRONIC_APPLICABILITY.md`
- `phase4_inference/4a_expected/outputs/HADRONIC_PERIOD_MAPPING.md`
- `phase4_inference/input_recovery/outputs/source_recovery.md`
- `phase4_inference/input_recovery/outputs/local_recoverability.md`
- `phase4_inference/input_recovery/outputs/UNBLOCKING_REQUEST.md`
- `phase4_inference/src/aleph_ep_99_104_inputs.py`
- `experiment_log.md`
- `retrieval_log.md`

The pass will also use existing local input-recovery outputs if needed for
source inventory consistency, especially the recovered hadronic-correction
candidate artifacts from ALEPH CERN-EP-99-104.

## Public Sources To Inspect

Priority sources:

1. ALEPH CERN-EP-99-104 / EPJ C 14 (2000) 1-50 on CDS, including Tables 4,
   9, 21, Section 8, Section 13, and the Ref. 41 pointer.
2. Public traces of ALEPH Ref. 41: ALEPH 99-086 / PHYSIC 99-033,
   "Complementary information on the paper Measurement of the Z Resonance
   Parameters at LEP", including variants of the printed ALEPH ALPUB URL.
3. ALEPH open-data, DPHEP, ALPHA, Mini-DST, DST, MIT-format, and EDM4hep
   documentation that could define archive sampling/subsample semantics or
   local ROOT conversion metadata.
4. CERN records, HEPData, INSPIRE, arXiv, and other primary/near-primary
   records for ALEPH luminosity period definitions, run-number ranges,
   prescales, selected-event archive fractions, and hadronic correction
   applicability.

## Exact Claims Needed

The search will try to recover citable claims for:

- A mapping from local `RunNo` or local file names to official ALEPH Table 4
  period labels.
- Official run-number ranges for 1990-1995 ALEPH Z-scan periods.
- Luminosity denominator semantics for Table 4 rows, including treatment of
  `peak-no-sical` and `peak-pre-scan` rows whose luminosity is labelled
  indicative from selected hadrons.
- Prescale, archive sampling, subsample, or MIT-format semantics explaining
  whether the local archived selected hadronic files represent all selected
  events or a documented fraction.
- Hadronic efficiency/background/correction definitions that can be applied
  to the local compact aftercut archive, rather than only to the official
  ALEPH publication selections.
- Full or complementary covariance material from Ref. 41 or equivalent
  source, if publicly recoverable.

## Source-Strength Classification

- `confirmed_primary`: directly stated in an ALEPH paper, ALEPH public note,
  CERN record, official data-release documentation, HEPData record, or
  equivalent primary source and directly applicable to the claim.
- `confirmed_secondary`: stated in a credible secondary or preservation
  source, but not itself the original analysis or data-release authority.
- `partial_context`: source documents related concepts but does not provide
  the exact mapping or applicability needed for the local archive.
- `negative_evidence`: searched source/path explicitly lacks the needed
  information or remains inaccessible.
- `hypothesis_only`: numerically plausible or inferred from diagnostics, but
  no source defines the mapping; not usable as a correction or fit input.

## Planned Artifacts

- Primary markdown artifact:
  `phase4_inference/input_recovery/outputs/run_period_source_recovery.md`
- Optional machine-readable summary:
  `phase4_inference/input_recovery/outputs/run_period_source_recovery.json`
- Session log:
  `phase4_inference/logs/executor_run_period_sources_20260524T.md`
- Updates to `experiment_log.md` and `retrieval_log.md`

Verification will run `git diff --check`. No scripts or figures are planned,
so no pixi check is required unless this plan changes.
