# Phase 4b v5 Constructive Review

Reviewer: constructive
Date: 2026-05-24 UTC
Artifact: `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v5.{md,pdf}`

## Verdict

PASS for the Phase 4b v5 status/diagnostic note.

This is a pass only for status documentation and candidate-diagnostic
communication. It does not authorize the Phase 4b human gate, Phase 4c, full
unblinding, final local hadronic lineshape parameters, local lepton-channel
quantities, local `R_l`, local `N_nu`, alpha-s, or D19 thrust revival.

## Finding Counts

| Category | Count |
| --- | ---: |
| A | 0 |
| B | 0 |
| C | 2 |

## Scope And Guard Assessment

The v5 note honestly communicates the generated-before scan-aggregate
progress without promoting it to a result. The abstract states that the note is
not a human-gate package and does not authorize Phase 4c. The current-scope
guard table carries `final_results_authorized=false`,
`human_gate_package_ready=false`, `phase4c_authorized=false`,
`fixed_seed_10_percent_only=true`, and the other no-final-result guards.

The generated-before path is framed correctly as candidate-only. The note
states that `tgenBefore` has more entries than `t` and needs semantic review
before it can become the nominal generated-before denominator. The serialized
scan aggregate agrees with the note values:

| Scan group | Candidate sigma [nb] | Table 21 reference [nb] | Ratio | Pull |
| --- | ---: | ---: | ---: | ---: |
| low_scan | 10.2373 ± 0.0927 | 9.9346 ± 0.0288 | 1.03047 | 3.1169 |
| peak | 31.8079 ± 0.0654 | 30.5137 ± 0.0238 | 1.04241 | 18.6053 |
| high_scan | 14.0460 ± 0.1035 | 14.1695 ± 0.0340 | 0.991286 | -1.1336 |

The Table 21 comparison is guarded properly. Both the markdown and JSON state
that Table 21 is validation-only and that
`table21_used_for_calibration=false`; I found no language implying that Table
21 was used to tune, choose, or calibrate the generated-before efficiency.

The toy fit is framed correctly as underconstrained plumbing. The note reports
three scan-group points, three toy parameters, `ndf=0`, `p-value=null`,
`fit_triviality_alarm=true`, and `validation_use=not_validation_underconstrained`.
It explicitly states that the fit is not an ISR-convoluted Breit-Wigner or a
validation of local `M_Z`, `Gamma_Z`, or `sigma0_had`.

The remaining blockers are clear and consistent with the gate-status JSON:
period/luminosity-denominator mapping, correction/background applicability,
generated-before denominator semantics, off-peak acceptance or detector MC,
full covariance, and ISR-convoluted fit implementation.

## Constructive Findings

### C1: Make the peak Table 21 pull read as an action item, not just context

The note already says the 18.6-sigma peak pull is not validation and cannot be
used as a calibration target. For the next revision, add one explicit sentence
near the Table 21 comparison saying that this pull remains a blocker to be
understood before activating the generated-before efficiency. This would help
prevent a reader from interpreting "scale diagnostic" as "close enough".

### C2: Add pass/fail criteria for the next hadronic gate iteration

The blocker table is accurate. A future approval package would be clearer if
each blocker also named the evidence required to retire it, for example:
reviewed `tgenBefore` denominator equivalence, activated correction/background
applicability with covariance, off-peak acceptance correction or justified
absence, and a non-toy ISR-convoluted fit with positive degrees of freedom.
This is not required for the v5 status note, but it would make the handoff more
operational.

## Checks Run

- `pixi run p4b-check` passed.
- `git diff --check` passed before writing this review.
- JSON spot checks were run through `pixi run py` because `jq` is not
  installed in this environment.
- PDF text smoke checks could not be run because `pdftotext` and `pdfinfo`
  are not installed. The PDF file exists, and the experiment log records that
  the v5 typesetter compiled a 10-page PDF with no unresolved references,
  citations, or overfull hboxes.

## Process Notes

The spawn interface for this review exposes no `model: "opus"` override,
despite the repository instruction requiring all subagents to use opus. This
limitation is recorded in the session log for this review.

No files were edited except this review artifact and the requested session log.
