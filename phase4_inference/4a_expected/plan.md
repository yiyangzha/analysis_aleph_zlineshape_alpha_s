# Phase 4a Expected-Results Execution Plan

## Scope

Phase 4a will produce an expected-results and feasibility artifact for the ALEPH Z-lineshape analysis. The original full four-channel measurement is currently blocked by Phase 2 and Phase 3 findings, so this phase will not build a nominal likelihood, response matrix, correction-factor chain, closure test, or expected physics result that assumes missing inputs exist.

## Scripts

- `phase4_inference/src/write_expected_feasibility.py`: generate machine-readable status summaries and `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED.md` from prior artifacts.
- The script will read prior JSON outputs and markdown artifacts, but it will not read real data or MC event files because Phase 4a has no scientifically valid expected-result computation to run without the missing external inputs.
- Add a `p4a-expected` pixi task for the script.
- Update `all` to run through Phase 4a after Phase 2 and Phase 3 tasks.

## Artifacts

- Primary artifact: `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED.md`.
- Machine-readable support files:
  - `phase4_inference/4a_expected/outputs/blocker_matrix.json`
  - `phase4_inference/4a_expected/outputs/commitment_status.json`
  - `phase4_inference/4a_expected/outputs/expected_diagnostics.json`
- If root-level `COMMITMENTS.md` is absent, create it from Phase 1 decision labels and extraction convention "Will implement" items, marking blocked/downscoped items with evidence rather than dropping them.

## Figures

No figures are planned for Phase 4a. Producing a figure would risk implying expected measurement results, systematic impacts, or covariance information that cannot be computed with the current inputs. Therefore `pixi run lint-plots` is not required unless implementation touches plotting code.

## Blocked Items

The following are blocked unless authoritative public or local sources recover the missing inputs during implementation:

- Expected $M_Z$, $\Gamma_Z$, and $\sigma^0_\mathrm{had}$ from an absolute lineshape fit, because independent luminosity and beam-energy tables and off-peak detector-level MC or validated acceptance corrections are missing.
- Expected $R_l$, $N_\nu$, and $\alpha_s(M_Z)$, because inclusive/leptonic samples or per-channel counts, validated q qbar/e/mu/tau labels or PID mapping, and four-channel efficiencies/migrations are missing.
- Systematic propagation, covariance matrices, and closure tests for the requested extraction, because the nominal measurement model cannot be constructed without those inputs.
- Any luminosity derived from local event counts and theory, because it violates strategy decision [D1] and would be circular.

## Verification

- Run `pixi run p4a-expected`.
- Run `git diff --check`.
- Run a lightweight consistency check that `INFERENCE_EXPECTED.md` does not quote forbidden expected values for $M_Z$, $\Gamma_Z$, $\sigma^0_\mathrm{had}$, $R_l$, $N_\nu$, or $\alpha_s(M_Z)$ as local results.
- Check `git status --short` and commit completed Phase 4a work with conventional commit messages.
