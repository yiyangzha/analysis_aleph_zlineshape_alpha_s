# Phase 4a Constructive Review

Reviewer role: constructive reviewer  
Artifact under review: `phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v1.pdf`, `.md`, `.tex`, `INFERENCE_EXPECTED.md`, and support JSON  
Verdict: **ITERATE**. Category B findings below must be fixed before PASS.

## Scope Checked

- Read the constructive reviewer prompt template from `agents/constructive_reviewer.md`.
- Read the Phase 4a artifact, analysis note markdown/TeX/log, support JSON, `COMMITMENTS.md`, upstream Phase 1-3 artifacts, `experiment_log.md`, `retrieval_log.md`, `methodology/06-review.md`, `methodology/03-phases.md`, `methodology/analysis-note.md`, `methodology/12-downscoping.md`, and `conventions/extraction.md`.
- Checked the compiled PDF artifact exists and is backed by a successful TeX build: `ANALYSIS_NOTE_4a_v1.pdf` is 559,439 bytes and `ANALYSIS_NOTE_4a_v1.log` records `Output written on ANALYSIS_NOTE_4a_v1.xdv (38 pages, 796512 bytes)` at log line 1387.
- Ran `pixi run p4a-check`; it passed with the message that the Phase 4a forbidden-result consistency check passed.

## Findings

### B1. The luminosity/beam-energy blocker is too broad because the cited ALEPH paper contains extractable luminosity and energy inputs

The note and blocker matrix present the independent luminosity/beam-energy table as unrecovered:

- `ANALYSIS_NOTE_4a_v1.md` line 236 says the Phase 3 public-source audit did not recover the luminosity table.
- Line 246 says the beam-energy table was not recovered.
- Line 452 marks the independent luminosity and beam-energy table as `missing`.
- Line 535 leaves recovery of that table as Future Direction priority 3.
- Line 547 says the impact is total because the table was not recovered.
- `retrieval_log.md` lines 33-37 record a public-source audit but only state that no machine-readable ALEPH table was recovered.

That is not precise enough. The cited ALEPH final Zedometry PDF (`CERN-EP-99-104`) contains Table 4 with luminosity-weighted centre-of-mass energies and integrated luminosities for the 1990-1995 ALEPH scan, and Table 21 lists cross-section inputs and notes that complementary tables include covariance information. Source: CERN CDS PDF, `https://cds.cern.ch/record/396345/files/ep-99-104.pdf`.

This does not make the full measurement viable by itself. The lepton-channel samples/labels and off-peak detector modelling remain blocked. But it does mean the luminosity/energy row should not be left as an undifferentiated "missing external input" or deferred wholesale to Future Directions. A <2 hour recovery task exists now:

1. Extract/digitize ALEPH Table 4 into a Phase 4a machine-readable JSON/CSV with period, energy, statistical energy uncertainty, and luminosity.
2. Extract the relevant luminosity systematic/correlation information from the same paper and follow the paper's pointer to the complementary covariance material if still reachable.
3. Update `blocker_matrix.json`, `commitment_status.json`, `expected_diagnostics.json`, and the AN language from "missing" to a more accurate status such as "published PDF inputs found; machine-readable extraction/matching/correlation completeness pending."
4. Add an honest diagnostic matching local data energy ranges/counts to the published ALEPH periods, explicitly without fitting a lineshape or deriving luminosity from local event counts.

This finding is Category B because the current blocked conclusion is still broadly honest, but the path to unblock is materially less accurate than it should be. The note should tell a physicist exactly what source recovery has and has not been done.

### B2. Figure grouping and output-local figure packaging are not ready for an AN version that will be carried forward

The note includes all available Phase 2/3 diagnostic figures, and all 20 figure references resolve from the current output directory. However, the markdown has 20 figure references, zero `COMPOSE:` comments, and zero `FLAGSHIP` comments. The figure paths all point back to upstream phase directories, for example lines 56, 75, 77, 104-110, 380-394, and 591-601 use `../../../phase*_.../figures/...pdf` paths rather than an output-local `figures/` directory.

Methodology requires the note writer to annotate related figure groups in markdown using `<!-- COMPOSE: ... -->` comments; `methodology/03-phases.md` lines 1072-1105 state that these annotations persist across 4a -> 4b -> 4c -> 5. The same methodology section says per-variable distribution surveys and per-cut comparisons are mandatory merge candidates at lines 1141-1145.

The current PDF build did not show overfull boxes or unresolved references, so this is not a rendering failure. It is still a Category B documentation/process issue because the Phase 4a AN is the base document for later phases. The fix is small: copy or symlink the used PDFs into `phase4_inference/4a_expected/outputs/figures/`, update markdown references to `figures/...pdf`, add `COMPOSE` annotations for the Phase 2 variable survey, Phase 3 N-1 figures, selected-variable diagnostics, and appendix event-shape/momentum diagnostics, then recompile the PDF.

## Verified Strengths

- The note does not overclaim a measurement. `expected_diagnostics.json` has `can_quote.M_Z_Gamma_Z_sigma0_had = false`, `can_quote.R_l_N_nu_alpha_s = false`, empty closure/systematic/figure lists, and null fields for all requested physics outputs.
- The AN is explicit that Phase 4b should not proceed as a 10% validation while no expected model exists; see `ANALYSIS_NOTE_4a_v1.md` lines 427 and 431-444.
- The upstream blocker evidence is real: Phase 2 reports 0 strict two-charged data events, 0 electron PID seeds, 0 muon PID seeds, and only 15 low-multiplicity data seeds; Phase 3 records all recovery checks as blocked.
- The circular-luminosity guard is enforced in the current artifact: no luminosity is derived, no absolute cross section is quoted, and `pixi run p4a-check` passed.
- The blocker matrix is useful and specific for channel samples, PID/labels, off-peak detector MC, and the downstream `R_l -> alpha_s(M_Z)` theory contract.

## Constructive Notes

- Keep the blocked-method framing. It is the honest framing for the current local event files.
- After fixing B1, do not promote the luminosity-table recovery into a result. Treat it as source recovery and matching diagnostics only unless the other blockers are solved.
- The Future Directions section is mostly specific and prioritized. After B1, priority 3 should be rewritten as "complete extraction/matching/correlation validation of the published ALEPH luminosity/energy inputs" rather than "recover the table."
- A simple feasibility-flow diagram would improve the note: local archive -> hadronic diagnostics; missing channels/labels/luminosity/off-peak MC -> blocked physics outputs; source recovery -> strategy revision. This is a Category C suggestion, not a PASS blocker.

## Verdict

**ITERATE.** Resolve B1 and B2, recompile the PDF, and re-review the changed blocked-method AN. No Phase 4b 10% validation should proceed from this 4a artifact.
