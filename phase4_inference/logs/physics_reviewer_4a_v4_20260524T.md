# Physics Reviewer Session Log: Phase 4a v4

Date: 2026-05-24  
Reviewer role definition: `/sandbox/work/jfc/src/agents/physics_reviewer.md`  
Review output: `phase4_inference/4a_expected/review/physics/analysis_note_4a_v4_physics_review_20260524T.md`

## Process Notes

- Repository instructions request `model: "opus"` for subagents, but this spawn interface exposes no opus/model override. I recorded this limitation here as requested.
- No dedicated Read tool is exposed in this interface. I used shell file reads and read the requested context files completely where needed.
- `rg` is not installed in the local environment, so I used `find`, `grep`, `sed`, and `pixi run py -m json.tool` fallbacks.
- I did not modify files outside the requested review/log write scope.

## Files Inspected

- `/sandbox/work/jfc/src/agents/physics_reviewer.md`
- `prompt.md`
- `phase4_inference/CLAUDE.md`
- `phase4_inference/4a_expected/outputs/INFERENCE_EXPECTED.md`
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v4.md`
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v4.pdf`
- `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v4.log`
- `phase4_inference/4a_expected/outputs/HADRONIC_APPLICABILITY.md`
- `phase4_inference/4a_expected/outputs/HADRONIC_CONTINUATION.md`
- `phase4_inference/4a_expected/outputs/HADRONIC_CORRECTION_CONTRACT.md`
- `phase4_inference/4a_expected/outputs/HADRONIC_COVARIANCE_CONTRACT.md`
- `phase4_inference/4a_expected/outputs/HADRONIC_ISR_MODEL_CONTRACT.md`
- `phase4_inference/4a_expected/outputs/HADRONIC_OFFPEAK_ACCEPTANCE.md`
- `phase4_inference/4a_expected/outputs/HADRONIC_PERIOD_MAPPING.md`
- `phase4_inference/4a_expected/outputs/results/hadronic_lineshape_status.json`
- `phase4_inference/4a_expected/outputs/results/d19_thrust_status.json`
- `phase4_inference/4a_expected/outputs/results/corrected_scope_branch_status.json`
- `phase4_inference/4a_expected/outputs/hadronic_correction_contract.json`
- `phase4_inference/4a_expected/outputs/figures/*.png`

## PDF And Figure Checks

- Confirmed the compiled PDF artifact exists at `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v4.pdf`.
- Checked the TeX compilation log. The log reports `Output written on ANALYSIS_NOTE_4a_v4.xdv (40 pages, 803364 bytes)` and did not show unresolved-reference/citation errors in the searched warning lines.
- The local environment did not provide `pdfinfo`, `pdftotext`, `pdftocairo`, `mutool`, `gs`, `qpdf`, `PyPDF2`, `pypdf`, `pypdfium2`, or `fitz`; ImageMagick PDF rendering is blocked by policy. I therefore inspected the markdown/TeX/log inputs and all quick-look figure PNGs corresponding to the PDF figures.
- Built temporary contact sheets under `/tmp/aleph_p4a_v4_figs/` for visual inspection of all figure PNGs. These temporary files are outside the repository and are not committed.

## Review Summary

The Phase 4a v4 note is a preparation artifact, not a result note. It correctly:

- keeps final `M_Z`, `Gamma_Z`, and `sigma0_had` unquoted;
- keeps local e/mu/tau, local `R_l`, local `Gamma_l`, local `N_nu`, and local `R_l` alpha-s blocked;
- keeps D19 thrust at `unsupported_downscope_required` and uses thrust content only as audit history;
- separates archived-data, MC, published-input, and theory/model provenance;
- records the covariance, correction/background, ISR, off-peak, and period-mapping gaps as blockers instead of silently activating them;
- refuses Phase 4b/4c authorization in the correction/background and off-peak guards.

The raw data/MC figures show substantial disagreement in several detector-level variables. This is acceptable for this Phase 4a package because the note uses them as diagnostic/blocker evidence and explicitly quarantines them from validation or final-result claims.

Final verdict: PASS for Phase 4a preparation only. No Category A or B physics findings remain.
