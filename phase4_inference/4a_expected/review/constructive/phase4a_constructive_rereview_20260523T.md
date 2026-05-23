# Phase 4a Constructive Re-review

Role: constructive reviewer  
Target: Phase 4a expected-results re-review after fixes, current HEAD `e756310`  
Recommendation: **PASS**

## Scope and Evidence Read

I reviewed the constructive-reviewer definition, the Phase 4a instructions, review protocol, Phase 4a methodology, analysis-note requirements, extraction conventions, upstream Phase 1-3 artifacts, `COMMITMENTS.md`, `INFERENCE_EXPECTED.md`, the Phase 4a AN markdown, compiled PDF, support JSON files, experiment/retrieval logs, and the previous Phase 4a arbiter finding.

The compiled PDF is present and readable. `pixi exec --spec poppler pdfinfo phase4_inference/4a_expected/outputs/ANALYSIS_NOTE_4a_v1.pdf` reports 39 pages and 562595 bytes.

## Previous Constructive/Arbiter Items

| Item | Re-review status | Evidence |
| --- | --- | --- |
| ALEPH luminosity/beam-energy source recovery | Resolved for Phase 4a blocked-method scope | `aleph_ep_99_104_inputs.json` now transcribes Table 2, Table 4, Tables 5-7, and local-year Table 21 context rows. `aleph_ep_99_104_mapping.json` maps all 3050610 local data entries to nearest same-year Table 4 scan points while preserving residuals and limitations. |
| Honest treatment of recovered inputs | Resolved | `INFERENCE_EXPECTED.md` states the status changed to `published_pdf_inputs_transcribed_mapping_partial`, not measurement-ready. The AN says the recovery narrows the blocker but does not activate an absolute measurement at `ANALYSIS_NOTE_4a_v1.md:66`, and says no local event counts are divided by luminosity or fit targets at `:81`. |
| Phase 2 sparse ratio display | Resolved for constructive scope | The experiment log records the Phase 2 sparse-ratio display-mask fix at `experiment_log.md:138-143`; AN captions explicitly state that the Phase 2 display-only sparse-bin mask is applied while quantitative diagnostics retain all bins, e.g. `ANALYSIS_NOTE_4a_v1.md:113`, `:115`, and `:636-646`. |
| Output-local figure packaging and carry-forward grouping | Resolved | All AN figure references use `figures/...pdf`; output-local figures exist under `phase4_inference/4a_expected/outputs/figures/`. The AN includes `COMPOSE` and `FLAGSHIP` annotations at `ANALYSIS_NOTE_4a_v1.md:91-92`, `:127-130`, `:144`, `:421`, and `:635`. |
| Bibliography metadata repair | Resolved for constructive scope | `references.bib` now contains ALEPH DOI/journal/pages and OPAL/L3 DOI/journal/pages metadata; the experiment and retrieval logs record the metadata repair at `experiment_log.md:145-150` and `retrieval_log.md:56-58`. |

## Constructive Assessment

The blocked-method story is now clear enough for Phase 4a. The abstract and introduction state that no independent values of $M_Z$, $\Gamma_Z$, $\sigma^0_{had}$, $R_\ell$, $N_\nu$, or $\alpha_s(M_Z)$ can be quoted from the current inputs (`ANALYSIS_NOTE_4a_v1.md:11`, `:30-32`). The Results section repeats the same boundary, lists null expected-result fields from `expected_diagnostics.json`, and explicitly says Phase 4b should not proceed as a 10% validation of the original measurement (`:473-498`, `:567`).

The recovered ALEPH source inputs are presented constructively and honestly. The note distinguishes source recovery from active use: Table 4 luminosities and energy rows are transcribed, Table 2 covariance content is transcribed but not activated, Tables 5-7 are source-recovery evidence, and Table 21 is context only (`ANALYSIS_NOTE_4a_v1.md:54-66`). The mapping table includes residuals up to 0.209001 GeV for `LEP1Data1994P3` and 0.489997 GeV for `LEP1Data1995` (`:68-79`), which prevents the narrative from overstating feasibility. The machine-readable mapping reaches the same conclusion: all entries are nearest-assigned, but exact period labels, indicative-luminosity rows, full covariance, lepton-channel inputs, and off-peak detector modelling remain blockers.

The remaining blockers are actionable and specific. `blocker_matrix.json` names the required unblocking inputs: inclusive or channel-specific event records or citable per-period channel counts; authoritative channel labels or PID mapping; reviewed conversion of the transcribed luminosity/energy/correlation material into exact local period bins with full covariance; off-peak detector-level MC or a validated acceptance-versus-energy correction; and the exact $R_\ell \to \alpha_s(M_Z)$ theory contract after $R_\ell$ exists. The AN reproduces that matrix at `ANALYSIS_NOTE_4a_v1.md:488-498` and turns it into ordered next actions in Future Directions at `:571-582`.

The note avoids the main honesty traps. It does not derive luminosity from event counts, does not use Table 21 cross sections as a hidden fit target, does not quote reference values as local results, does not promote hadronic diagnostics into a four-channel measurement, and does not invent closure tests, covariance matrices, systematic budgets, or expected central values. `expected_diagnostics.json` supports this with `can_quote` false for both observable groups, null physics results, empty closure tests, and empty propagated systematics.

## Findings

No Category A or Category B findings.

### Category C

1. The next iteration would benefit from a compact "active use contract" checklist for the recovered ALEPH source inputs. The current text already says what is missing, but a small table separating "transcribed", "mapped", "covariance-algebra ready", "period-assignment ready", and "fit-use approved" would make the pause/resume decision even less ambiguous.

2. The PDF renders several long file paths and table entries awkwardly in narrow tables, especially in the data and provenance tables. This is not a Phase 4a constructive blocker because the PDF is readable and the scientific story is intact, but a future typesetting pass should shorten path labels or move path-heavy tables to a wider appendix format.

## Regression Check

- Validation failures without remediation: not applicable; no active validation test is claimed.
- Single systematic above 80% of total uncertainty: not applicable; no systematic budget is produced.
- GoF toy distribution inconsistent with observed chi2: not applicable; no fit is performed.
- Flat-prior gate excluding more than 50% of bins: not applicable.
- Tautological comparison as independent validation: not found. The mapping test is explicitly metadata-only, and the circular-luminosity guard is stated.
- Visually identical independent distributions: not assessed as a plot-validator task; no evidence from the reviewed artifacts.
- Result more than 30% from a well-measured reference: not applicable; all local physics results are null.
- Phase 1 commitments fulfilled or formally downscoped: yes for Phase 4a blocked scope; D8/D14 are now partial source recovery plus blocked active-use status, not unrecovered-table claims.
- Fit chi2 identically zero: not applicable; no fit is performed.

## Recommendation

**PASS.** The revised Phase 4a artifact set gives an honest blocked-method record, recovers the previously missed ALEPH source inputs without overstating feasibility, and leaves concrete unblocking requirements for the next iteration or pause. No Category A or B issue blocks Phase 4a re-review from the constructive-reviewer perspective.
