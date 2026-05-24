# Physics Review: Hadronic Correction-Candidate Addendum

Role: physics reviewer  
Session: `hadronic_corrections_physics_review_20260524T`  
Date: 2026-05-24  
Commit under review: `e216f4b feat(phase4): add hadronic correction source candidates`  
Artifact: `phase4_inference/4a_expected/outputs/HADRONIC_CONTINUATION.md`

## Verdict

PASS for this hadronic lineshape correction-candidate addendum only.

This PASS approves the addendum as a Phase 4a preparation/status artifact. It
does not approve Phase 4b, does not approve the Phase 4b human gate, and does
not authorize Phase 4c or any final hadronic lineshape result.

## Category A Findings

None.

## Category B Findings

None.

## Category C Findings

C1. Keep the nearest-energy period-mapping residuals prominent in any later
note text if these rows are promoted beyond preparation.

The JSON correctly blocks every row from final-fit use and carries exact
mapping limitations row by row. Several selected-yield assignments still have
non-negligible nearest-energy residuals, including the rows later marked as
requiring exact local period mapping. This is acceptable in this addendum
because no corrected cross section or fit is quoted, but the mapping residuals
must remain visible before any future Phase 4b/4c use.

C2. For maintainability, consider adding one top-level hadronic-candidate
object to `hadronic_lineshape_input_table.json` in a later cleanup.

The current row-level serialization is physically clear: published ALEPH
candidate corrections are separate from local MC efficiency candidates and all
rows are `blocked_for_final_fit`. A top-level copy would reduce duplication and
make machine checks simpler, but this is not a physics blocker.

## Scope Checks

- The addendum honestly separates published ALEPH correction candidates from
  activated local corrections. The published trigger, charged-track,
  calorimeter, combined-selection, off-peak, and fit-contract entries are
  explicitly labelled as candidate/source-evidence/future-contract material,
  not as corrections applied to the compact aftercut archive.
- No final physics result is overclaimed. `M_Z`, `Gamma_Z`, and `sigma0_had`
  are not quoted in the prose, and the status JSON has `fit_quoted: false`
  with all three result fields set to null.
- Local lepton, local `R_l`, local `Gamma_l`, local `N_nu`, and local
  `R_l`-based `alpha_s` paths are not revived. Published-input-derived
  quantities remain labelled as external/reference only.
- D19 remains `unsupported_downscope_required`; it blocks thrust/D19
  downstream use but is not incorrectly used to block hadronic lineshape
  preparation.
- Phase 4c hadronic remains `not_authorized_until_phase4b_hadronic_gate`.

## Physics Assessment

The recovered ALEPH hadronic correction candidates are physically plausible for
LEP1 hadronic Z selections: near-unity trigger efficiency, charged-track and
calorimeter selection efficiencies around 97-99%, sub-percent tau and
two-photon contamination, O(0.1%) selection systematics, strong same-year
correlations, and an off-peak acceptance effect below 0.1%. The model contract
also has the right physics ingredients for a later lineshape fit: ISR
convolution, an s-dependent-width Breit-Wigner convention, beam-energy and
luminosity uncertainty treatment, and a full input-error matrix.

The important point is that the addendum does not activate those values as
local corrections. That limitation is stated in the prose, in the input table,
and in `hadronic_lineshape_status.json`. This is the correct physics posture:
ALEPH Table 9 describes official ALEPH selections and combined cross sections,
while the local files are compact hadronic aftercut ntuples. Selection
equivalence, exact period mapping, background applicability, off-peak
acceptance, and covariance remain unresolved.

## Blocker Checks

No blockers are incorrectly removed. The artifact retains the required gaps:

- reviewed local applicability of source-specific hadronic background
  fractions and uncertainties;
- full generated-to-selected efficiency, or a reviewed justification for using
  published ALEPH correction candidates on the compact aftercut archive;
- off-peak acceptance-versus-energy correction or matched off-peak detector MC;
- active beam-energy, luminosity, correction, statistical, and systematic
  covariance;
- an implemented ISR-convoluted Breit-Wigner fit against non-circular corrected
  local cross sections.

The anti-tautology guard is also intact: luminosity is not derived from local
event counts, and no local absolute cross section or lineshape parameter is
formed.

## Method-Health Checks

- Figure inspection: not applicable. The targeted addendum contains no figures
  and no compiled addendum PDF was provided for this specific artifact.
- Statistical-methodology checks: no fit, chi2, pull, GoF, covariance
  inversion, or extracted result is presented in this addendum.
- Suspiciously-good-agreement check: not applicable; there is no agreement
  claim or validation result.
- Tautology check: PASS. The addendum does not use count-derived luminosity and
  does not calibrate corrections by forcing agreement with a reference result.
- Validation-target check: not applicable; no result is compared with a
  well-measured reference value.
- Binding-commitment check: the addendum remains consistent with the Phase 1
  hadronic-lineshape prerequisites, especially the non-circular luminosity
  requirement and the rule that `M_Z`, `Gamma_Z`, and `sigma0_had` may not be
  quoted until non-circular inputs and covariance are complete.

## Checks Run

| Check | Result |
| --- | --- |
| `pixi run p4a-check` | PASS: forbidden-result consistency check passed |
| `git diff --check` | PASS: no whitespace errors reported |

## Process Notes

- I read `agents/physics_reviewer.md` and used the physics-review role
  template.
- Repository instructions require subagents to use `model: "opus"`, but this
  interface exposes no model override. I proceeded under the available model
  and record this as a tooling limitation.
- The dedicated Read tool is not exposed in this interface. I used local shell
  reads and structured JSON parsing through `pixi run py`.
- `rg` and `jq` are not installed in this environment; file discovery and JSON
  inspection used fallbacks.
- I did not modify source files, physics artifacts, or machine-readable
  products. This review file and the paired session log are the only intended
  writes.
