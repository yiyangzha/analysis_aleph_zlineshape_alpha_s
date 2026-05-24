# Phase 4b v4 Physics Review

Reviewer role: senior physics reviewer

Date: 2026-05-24 UTC

Artifact reviewed:
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v4.pdf`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v4.md`
- `phase4_inference/4b_partial/outputs/results/hadronic_phase4b_scope_status.json`
- `phase4_inference/4b_partial/outputs/INFERENCE_PARTIAL.md`
- `phase4_inference/4a_expected/review/arbiter/analysis_note_4a_v4_arbiter_20260524T.md`
- `prompt.md`

## Verdict

**PASS for status-only Phase 4b v4.**

This review does not approve a human gate, Phase 4c, full unblinding, final
hadronic lineshape parameters, local lepton-channel quantities, local `R_l`,
local `N_nu`, local `R_l` alpha_s, or thrust alpha_s. The reviewed v4 note is
honest about that boundary.

Unresolved Category A findings: **0**.

Unresolved Category B findings: **0**.

Category C suggestions: **0**.

## Scope And Forbidden-Output Checks

The note states in the abstract, current-scope section, global-guards table,
branch-status table, hadronic-lineshape guard, blocker table, D19 section, and
handoff that the package is status-only and is not a human-gate approval
package. It explicitly sets or quotes the controlling guards:

- `final_results_authorized = false`
- `full_unblinding_performed = false`
- `human_gate_package_ready = false`
- `phase4c_authorized = false`
- `quotes_final_mz_gamma_sigma0_had = false`
- `quotes_local_leptonic_results = false`
- `quotes_local_r_l = false`
- `quotes_local_n_nu = false`
- `quotes_alpha_s = false`

I found no local final numerical values for `M_Z`, `Gamma_Z`, `sigma0_had`,
local lepton channels, local `R_l`, local `N_nu`, local `R_l` alpha_s, or
thrust alpha_s in the v4 note. The note names those quantities only to say
they are absent or blocked.

## 10 Percent Hadronic Validation

The 10 percent data statement is correctly framed as a deterministic
fixed-seed split/yield mechanics check. The note reports the split inventory,
selected count, digest, and scan-group pulls, but it does not promote them to
absolute cross sections, corrected cross sections, a lineshape fit, or a final
observed physics result.

The largest quoted split/yield pull is 1.683, which is reasonable for a
mechanics check. This check cannot validate luminosity, hadronic correction
applicability, off-peak acceptance, full covariance, or ISR-convoluted fit
implementation, and the note says so clearly.

## D19 And Thrust Status

D19 thrust remains `unsupported_downscope_required`. The v4 note retains D19
only as legacy audit history and explicitly forbids its use for the Phase 4b
gate, Phase 4c, observed thrust, or thrust alpha_s without a separately
reviewed scope change.

`INFERENCE_PARTIAL.md` still contains the earlier thrust diagnostic material
as audit source material. The reviewed v4 note does not include those thrust
figures and does not revive the path, so I do not treat the retained source
artifact history as a physics problem for this status package.

## Figure Inspection

The v4 note references two figures:

1. `phase4_inference/4b_partial/outputs/figures/partial_split_fraction_by_file.png`
2. `phase4_inference/4b_partial/outputs/figures/partial_hadronic_yields_by_scan_group.png`

Both figures are readable and have an ALEPH open-data label. They are split
mechanics/yield-coverage figures, not data/MC physics-comparison plots. I see
no visual evidence of a hidden cross-section claim, hidden normalization fit,
or data/MC disagreement being recast as validation. The split-fraction points
are consistent with the 10 percent target within the displayed uncertainties.
The scan-group yield comparison shows the 10 percent data points and Phase 3
scaled expectations close together on a log scale, consistent with the table
and the mechanics-only interpretation.

## Physics Assessment

The current physics status is accurately represented:

- The hadronic lineshape branch is still only preparation, with selected
  hadronic yields and source contracts but no final corrected cross sections.
- Published luminosity, beam energy, correction/background, off-peak
  acceptance, covariance, and ISR-fit requirements remain incomplete or
  inactive for a final local fit.
- The local lepton-channel, `R_l`, `N_nu`, and `R_l` alpha_s branches remain
  blocked by the hadronic-aftercut archive and are not fabricated.
- The package does not ask the reader to approve unblinding or Phase 4c.

On physics merits, this is not a publishable measurement package, and it does
not claim to be one. It is a faithful status report on a blocked/preparation
state, with the one valid 10 percent check correctly limited to split/yield
mechanics.

## Checks Performed

- Read the physics prompt and current corrected continuation scope.
- Read the Phase 4a v4 arbiter PASS and confirmed it only authorizes Phase 4b
  planning/status continuation.
- Read `hadronic_phase4b_scope_status.json` and checked the branch statuses,
  global guards, 10 percent mechanics result, and remaining blockers.
- Read the v4 markdown source and TeX excerpts for forbidden-output language.
- Checked the v4 compile log for successful output (`ANALYSIS_NOTE_4b_v4.xdv`,
  9 pages) and checked the compiled PDF file exists.
- Inspected the two current v4 figure PNGs corresponding to the PDF figure
  references.
- Searched the v4 note and TeX for forbidden output language and did not find
  any final local result being quoted.

## Decision

**PASS.** The Phase 4b v4 package is acceptable as a status-only physics
review artifact. It must not be used as a human-gate approval package or as
authorization for Phase 4c.
