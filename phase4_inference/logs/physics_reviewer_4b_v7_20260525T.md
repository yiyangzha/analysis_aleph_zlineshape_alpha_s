# Physics Reviewer Log: Phase 4b v7

Session: `physics_reviewer_4b_v7_20260525T`

Role definition used: `/sandbox/work/jfc/src/agents/physics_reviewer.md`.

Process limitations:
- Repository instructions require `model: "opus"`, but this API exposes no
  opus override.
- No dedicated Read tool is available in this interface.
- `pdfinfo`, `pdftotext`, Ghostscript, and PDF rasterization were unavailable
  or blocked; reviewed the compiled PDF through existence/build-log checks,
  compiled `.tex`, source markdown, JSON artifacts, and referenced figure
  images.

Artifacts reviewed:
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v7.pdf`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v7.md`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v7.tex`
- `phase4_inference/4b_partial/outputs/ANALYSIS_NOTE_4b_v7.log`
- `phase4_inference/4b_partial/outputs/INFERENCE_PARTIAL.md`
- `phase4_inference/4b_partial/outputs/REFERENCE_INPUT_HADRONIC_LINESHAPE_4B.md`
- `phase4_inference/4b_partial/outputs/results/reference_input_hadronic_lineshape_fit.json`
- `phase4_inference/4b_partial/outputs/results/hadronic_phase4b_scope_status.json`
- `phase4_inference/input_recovery/outputs/reference_input_contract_20260525Trefinput.md`
- `phase1_strategy/outputs/STRATEGY.md` decision labels relevant to hadronic
  lineshape, external inputs, thrust, and provenance.
- `phase4_inference/src/p4b_reference_input_lineshape.py`
- `phase4_inference/src/plot_p4b_reference_input_lineshape.py`

Figures inspected:
- `phase4_inference/4b_partial/outputs/figures/partial_split_fraction_by_file.png`
- `phase4_inference/4b_partial/outputs/figures/partial_hadronic_yields_by_scan_group.png`
- `phase4_inference/4b_partial/outputs/figures/reference_input_hadronic_lineshape_fit.png`

Outcome:
- Wrote `phase4_inference/4b_partial/review/physics/analysis_note_4b_v7_physics_review_20260525T.md`.
- Verdict: FAIL for Phase 4b reference-input human-gate approval as written.
- Blocking reason: the nominal fit is a published-reference closure because it
  fits `table21_reference_nb` and derives correction factors as
  `table21_reference_nb / local_candidate_sigma`. This is not an archived-data
  validation unless explicitly downgraded to a closure/formula-reproduction
  check.
- Strict independent ALEPH reproduction blockers were not treated as hard
  blockers for the corrected reference-input path.
- No commit was made.
