from __future__ import annotations

import json
import logging
from pathlib import Path
from textwrap import dedent

from rich.logging import RichHandler


logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    handlers=[RichHandler(rich_tracebacks=True)],
)
log = logging.getLogger(__name__)

ROOT = Path(__file__).resolve().parents[2]
PHASE4 = Path(__file__).resolve().parents[1]
OUT = PHASE4 / "4a_expected" / "outputs"

STRATEGY = ROOT / "phase1_strategy" / "outputs" / "STRATEGY.md"
EXPLORATION = ROOT / "phase2_exploration" / "outputs" / "EXPLORATION.md"
SELECTION = ROOT / "phase3_selection" / "outputs" / "SELECTION.md"
BLOCKERS_JSON = ROOT / "phase3_selection" / "outputs" / "strategy_blockers.json"
RECOVERY_JSON = ROOT / "phase3_selection" / "outputs" / "recovery_status.json"
RETRIEVAL_LOG = ROOT / "retrieval_log.md"
CONVENTIONS = ROOT / "conventions" / "extraction.md"
COMMITMENTS = ROOT / "COMMITMENTS.md"


def read_json(path: Path) -> dict:
    return json.loads(path.read_text())


def write_json(path: Path, payload: object) -> None:
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")


def md_table(headers: list[str], rows: list[list[str]]) -> str:
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join(["---"] * len(headers)) + " |",
    ]
    lines.extend("| " + " | ".join(row) + " |" for row in rows)
    return "\n".join(lines)


def strategy_decisions() -> list[dict[str, str]]:
    return [
        {
            "id": "D1",
            "commitment": "Do not derive luminosity from the same event counts and theory cross sections.",
            "status": "implemented",
            "phase4a_status": "Implemented as a hard guard: no luminosity is derived and no absolute result is quoted.",
            "evidence": "STRATEGY.md [D1]; strategy_blockers.json blocks absolute measurements without independent luminosity and beam energy.",
        },
        {
            "id": "D2",
            "commitment": "Extract N_nu through the invisible-width method.",
            "status": "blocked",
            "phase4a_status": "Blocked because sigma0_had and R_l inputs cannot be measured from available files.",
            "evidence": "strategy_blockers.json has can_quote_M_Z_Gamma_Z_sigma0_had=false and can_quote_R_l_N_nu_alpha_s=false.",
        },
        {
            "id": "D3",
            "commitment": "Extract alpha_s(M_Z) through N4LO QCD corrections to R_l.",
            "status": "blocked",
            "phase4a_status": "Blocked because R_l is not recoverable and exact QCD/EW inputs remain downstream retrieval requirements.",
            "evidence": "STRATEGY.md [D3], [D10]; strategy_blockers.json blocks R_l, N_nu, alpha_s(M_Z).",
        },
        {
            "id": "D4",
            "commitment": "Use ALEPH 1999 and LEP EWWG 2006 as binding validation targets.",
            "status": "implemented",
            "phase4a_status": "Implemented by preserving those references as validation targets, without quoting local expected results.",
            "evidence": "STRATEGY.md reference table; retrieval_log.md Phase 1 source checks.",
        },
        {
            "id": "D5",
            "commitment": "Do not proceed as if four physics channels are selectable from local aftercut files alone.",
            "status": "implemented",
            "phase4a_status": "Implemented as a hard guard: four-channel extraction is not attempted.",
            "evidence": "EXPLORATION.md lepton-channel recoverability failure; SELECTION.md original-measurement decision.",
        },
        {
            "id": "D6",
            "commitment": "Treat MVA-based four-channel classification as infeasible unless external labels or samples are recovered.",
            "status": "implemented",
            "phase4a_status": "Implemented: no MVA, migration matrix, or four-channel classifier is built.",
            "evidence": "SELECTION.md targeted recovery checks and method-health assessment.",
        },
        {
            "id": "D7",
            "commitment": "Treat R_l as the nominal counting-ratio extraction only if missing channel inputs are recovered.",
            "status": "blocked",
            "phase4a_status": "Blocked because inclusive/leptonic samples or published per-channel counts remain missing.",
            "evidence": "strategy_blockers.json first blocking input; recovery_status.json inclusive_or_leptonic_sample_availability.",
        },
        {
            "id": "D8",
            "commitment": "Attempt lineshape fitting only after multiple scan points and independent luminosities and beam energies are recovered.",
            "status": "blocked",
            "phase4a_status": "Blocked because independent luminosity/beam-energy inputs and off-peak detector modelling are absent.",
            "evidence": "strategy_blockers.json third and fourth blocking inputs; recovery_status.json energy coverage.",
        },
        {
            "id": "D9",
            "commitment": "Do not use direct missing-energy counting as the nominal N_nu path.",
            "status": "implemented",
            "phase4a_status": "Implemented: no missing-energy N_nu result or proxy is quoted.",
            "evidence": "STRATEGY.md [D9]; Phase 4a expected diagnostics contain no N_nu result.",
        },
        {
            "id": "D10",
            "commitment": "Do not substitute event-shape alpha_s for the requested R_l-based extraction.",
            "status": "implemented",
            "phase4a_status": "Implemented: no event-shape alpha_s calculation or result is produced.",
            "evidence": "STRATEGY.md [D10]; Phase 4a expected diagnostics contain no alpha_s result.",
        },
        {
            "id": "D11",
            "commitment": "Size systematic variations from measured or cited uncertainties, not arbitrary inflations.",
            "status": "implemented",
            "phase4a_status": "Implemented as a guard: no systematic variation is invented while the measurement model is blocked.",
            "evidence": "AGENTS.md and methodology/03-phases.md systematic variation sizing rule.",
        },
        {
            "id": "D12",
            "commitment": "Use the electron channel in nominal R_l only if Bhabha and s/t-interference correction and covariance are implemented.",
            "status": "blocked",
            "phase4a_status": "Blocked with the rest of the lepton-channel extraction.",
            "evidence": "STRATEGY.md [D12]; strategy_blockers.json missing lepton samples and labels.",
        },
        {
            "id": "D13",
            "commitment": "Use archived ALEPH MC as detector-level correction source and independent generators only for model comparison.",
            "status": "blocked",
            "phase4a_status": "Downscoped for Phase 4a because no detector-level correction chain or corrected observable can be activated.",
            "evidence": "SELECTION.md says correction factors are not built; strategy_blockers.json blocks off-peak detector modelling.",
        },
        {
            "id": "D14",
            "commitment": "Require a machine-readable luminosity and beam-energy table before quoting absolute cross sections or lineshape parameters.",
            "status": "implemented",
            "phase4a_status": "Implemented as a hard guard: absolute expected results are not quoted.",
            "evidence": "strategy_blockers.json can_quote_M_Z_Gamma_Z_sigma0_had=false.",
        },
        {
            "id": "D15",
            "commitment": "Preserve the original measurement goal if inputs are recovered; do not redefine success around hadronic-only diagnostics.",
            "status": "implemented",
            "phase4a_status": "Implemented: Phase 4a labels the original measurement blocked instead of replacing it.",
            "evidence": "SELECTION.md summary and open issues; this INFERENCE_EXPECTED.md blocker matrix.",
        },
    ]


def extraction_commitments() -> list[dict[str, str]]:
    blocked = "Blocked because the nominal four-channel/counting or lineshape model cannot be constructed from current inputs."
    return [
        ("MC pseudo-data for Phase 4a", "blocked", blocked),
        ("Fixed random seed", "not_applicable", "Not used in Phase 4a because no pseudo-data generation or subsampling is performed."),
        ("Per-subperiod granularity", "blocked", "Year and energy metadata exist, but no luminosity table supports per-period extraction."),
        ("Counting vs likelihood extraction", "blocked", blocked),
        ("Uncertainty propagation", "blocked", "No result, covariance, or transformed quantity exists to propagate."),
        ("Efficiency binning", "blocked", "No four-channel efficiency or acceptance model can be defined."),
        ("Data-derived calibration or scale factors", "blocked", "No independent control sample or PID mapping exists for the missing lepton channels."),
        ("Calibration independence", "implemented", "Implemented as a guard: no back-substitution or circular calibration is used."),
        ("Tag/selection efficiency", "blocked", blocked),
        ("Efficiency correlation", "blocked", blocked),
        ("MC efficiency model", "blocked", "Single-energy local MC cannot support scan-dependent detector corrections."),
        ("Non-signal contamination", "blocked", "No signal-region category model or background-control model can be built."),
        ("Background composition", "blocked", "No category background mixture exists without lepton samples and labels."),
        ("Hadronization model", "blocked", "No corrected hadronic or R_l observable exists for generator comparison."),
        ("Physics parameters", "blocked", "External parameter variations are not meaningful without an active extraction formula."),
        ("Flavour composition", "blocked", "No hadronic/leptonic migration model exists."),
        ("Production fractions", "blocked", "No external production fractions enter an active model."),
        ("Independent closure test", "blocked", "A closure test would be tautological or impossible without labels and independent inputs."),
        ("Parameter sensitivity table", "blocked", "No model parameters enter an active extraction."),
        ("Operating point stability", "not_applicable", "Phase 3 operating points were diagnostic only; Phase 4a has no measurement operating point."),
        ("Per-subperiod consistency", "blocked", "No extracted result exists to compare across periods."),
        ("10% diagnostic sensitivity", "blocked", "Deferred until a valid expected model exists; Phase 4b cannot proceed while Phase 4a is blocked."),
    ]


def reference_systematics() -> list[dict[str, str]]:
    rows = [
        ("Luminosity", "Required", "ALEPH/LEP/OPAL/L3 method context", "Blocked: no independent machine-readable table recovered."),
        ("Beam energy", "Required", "ALEPH/LEP/OPAL/L3 method context", "Blocked: no beam-energy table with uncertainties/correlations recovered."),
        ("Selection efficiency and acceptance", "Required", "ALEPH/LEP/OPAL/L3 method context", "Blocked for the full measurement; only hadronic diagnostics exist."),
        ("Lepton ID, category migration, and Bhabha treatment", "Required", "ALEPH/LEP/L3 method context", "Blocked: lepton samples, labels, PID mapping, and electron-channel corrections are missing."),
        ("Background normalization and composition", "Required", "ALEPH/LEP/OPAL/L3 method context", "Blocked: no channel model or control-region model can be built."),
        ("ISR, FSR, and electroweak radiative corrections", "Required", "LEP pseudo-observable method context", "Blocked: no corrected cross sections or R_l input exist."),
        ("Hadronization and QCD model for alpha_s", "Required", "ALEPH/PDG/QCD references", "Blocked: R_l is unavailable, so no alpha_s inversion is attempted."),
        ("MC statistics", "Required when efficiencies/backgrounds are derived", "Reference analyses propagate finite simulated samples", "Blocked: no efficiency or background estimate is derived."),
        ("Correlated covariance and fit model", "Required", "LEP EWWG and final lineshape analyses", "Blocked: no valid likelihood or chi2 model exists."),
    ]
    return [
        {
            "source": source,
            "conventions": conventions,
            "references": references,
            "this_analysis": status,
        }
        for source, conventions, references, status in rows
    ]


def build_blocker_matrix(strategy_blockers: dict, recovery: dict) -> list[dict[str, str]]:
    evidence_by_input = {
        "inclusive or leptonic event samples, or published per-channel counts": (
            "Phase 2 reports no strict two-charged data events and only diagnostic low-multiplicity seeds; "
            "Phase 3 reports no local leptonic sample filenames and no published per-channel counts recovered."
        ),
        "validated q qbar/e/mu/tau labels or authoritative PID/lepton-ID mapping": (
            "Phase 2 and Phase 3 report process=-1 in reconstructed and generator trees and no authoritative compact-pid mapping."
        ),
        "independent luminosity and beam-energy table with uncertainties/correlations": (
            "Phase 3 public-source audit did not recover a machine-readable final ALEPH per-energy/period luminosity and beam-energy table."
        ),
        "off-peak detector-level MC or validated acceptance-versus-energy correction": (
            "Recovery JSON records data energy coverage across the scan while local detector-level MC has one reconstructed energy value."
        ),
    }
    exact_by_input = {
        "inclusive or leptonic event samples, or published per-channel counts": (
            "Inclusive or channel-specific event records, or citable per-energy/per-period counts for hadronic, e+e-, mu+mu-, and tau+tau- channels, "
            "with selection definitions, backgrounds, efficiencies, and covariance."
        ),
        "validated q qbar/e/mu/tau labels or authoritative PID/lepton-ID mapping": (
            "Authoritative ALEPH archive documentation mapping compact pid values and/or event labels to q qbar, e+e-, mu+mu-, tau+tau-, "
            "plus validation of channel purity or contamination."
        ),
        "independent luminosity and beam-energy table with uncertainties/correlations": (
            "Machine-readable per-energy/per-period integrated luminosity and beam-energy values from a dedicated luminosity/energy source, "
            "including statistical, systematic, and correlation information."
        ),
        "off-peak detector-level MC or validated acceptance-versus-energy correction": (
            "Detector-level MC at the scan energies, or a measured/cited acceptance-versus-energy correction with uncertainty and closure evidence."
        ),
    }
    matrix = []
    for item in strategy_blockers["blocking_inputs"]:
        matrix.append(
            {
                "required_input": item["input"],
                "status": item["status"],
                "needed_for": item["needed_for"],
                "evidence": evidence_by_input[item["input"]],
                "exact_input_required": exact_by_input[item["input"]],
            }
        )
    matrix.append(
        {
            "required_input": "Exact R_l to alpha_s(M_Z) theory contract",
            "status": "blocked_after_R_l",
            "needed_for": "alpha_s(M_Z)",
            "evidence": "STRATEGY.md lists exact N4LO coefficients, EW normalization, mass, singlet, EW-QCD, and inversion checks as Phase 4 retrieval inputs.",
            "exact_input_required": "Cited formula and coefficients, electroweak normalization, mass/singlet/mixed corrections, uncertainties, and independent numerical validation.",
        }
    )
    return matrix


def build_expected_diagnostics(strategy_blockers: dict, recovery: dict) -> dict:
    return {
        "scope": "Phase 4a expected-results feasibility, not a physics-result extraction.",
        "can_quote": {
            "M_Z_Gamma_Z_sigma0_had": strategy_blockers["can_quote_M_Z_Gamma_Z_sigma0_had"],
            "R_l_N_nu_alpha_s": strategy_blockers["can_quote_R_l_N_nu_alpha_s"],
        },
        "physics_results": {
            "M_Z": None,
            "Gamma_Z": None,
            "sigma0_had": None,
            "R_l": None,
            "N_nu": None,
            "alpha_s_M_Z": None,
        },
        "reason_no_expected_results": (
            "The inputs required to construct the nominal Asimov model are absent; producing expected values would require circular luminosity, "
            "unvalidated channel categories, or invented correction factors."
        ),
        "recovery_checks": strategy_blockers["recovery_checks"],
        "local_diagnostics_from_prior_phases": {
            "data_energy_min": recovery["data_energy_status"]["min_energy"],
            "data_energy_max": recovery["data_energy_status"]["max_energy"],
            "data_unique_energy_values": recovery["data_energy_status"]["unique_energy_values"],
            "mc_energy_min": recovery["mc_energy_status"]["min_energy"],
            "mc_energy_max": recovery["mc_energy_status"]["max_energy"],
            "mc_unique_energy_values": recovery["mc_energy_status"]["unique_energy_values"],
            "local_auxiliary_candidates": len(recovery["local_auxiliary_candidates"]),
        },
        "systematics_propagated": [],
        "closure_tests": [],
        "figures_produced": [],
    }


def write_commitments_file(decisions: list[dict[str, str]], conventions: list[dict[str, str]]) -> None:
    lines = [
        "# Commitments Tracking",
        "",
        "Created at Phase 4a because the root `COMMITMENTS.md` file was absent at Phase 4a start.",
        "",
        "Status codes: `[x]` means resolved or enforced in the current blocked scope; `[D]` means formally downscoped or blocked with documented evidence. These entries must be revisited if the missing inputs are recovered.",
        "",
        "## Strategy Decisions",
        "",
    ]
    for decision in decisions:
        box = "[x]" if decision["status"] == "implemented" else "[D]"
        lines.append(f"- {box} {decision['id']}: {decision['commitment']} -- {decision['phase4a_status']} Evidence: {decision['evidence']}")
    lines.extend(["", "## Extraction Convention and Strategy Will-Implement Items", ""])
    for item in conventions:
        status = item["status"]
        box = "[x]" if status == "implemented" or status == "not_applicable" else "[D]"
        lines.append(f"- {box} Extraction: {item['source']} -- {item['phase4a_status']} Evidence: {item['evidence']}")
    COMMITMENTS.write_text("\n".join(lines) + "\n")


def build_artifact(
    strategy_blockers: dict,
    recovery: dict,
    decisions: list[dict[str, str]],
    conventions: list[dict[str, str]],
    references: list[dict[str, str]],
    blocker_matrix: list[dict[str, str]],
    expected_diagnostics: dict,
) -> str:
    decision_rows = [
        [
            d["id"],
            d["commitment"],
            d["status"],
            d["phase4a_status"],
            d["evidence"],
        ]
        for d in decisions
    ]
    convention_rows = [
        [
            c["source"],
            c["status"],
            c["phase4a_status"],
            c["evidence"],
        ]
        for c in conventions
    ]
    reference_rows = [
        [
            r["source"],
            r["conventions"],
            r["references"],
            r["this_analysis"],
        ]
        for r in references
    ]
    blocker_rows = [
        [
            b["required_input"],
            b["status"],
            b["needed_for"],
            b["evidence"],
            b["exact_input_required"],
        ]
        for b in blocker_matrix
    ]
    recovery_rows = [
        [
            check["name"],
            check["status"],
        ]
        for check in strategy_blockers["recovery_checks"]
    ]
    diagnostics_rows = [
        ["Data energy range", f'{recovery["data_energy_status"]["min_energy"]} to {recovery["data_energy_status"]["max_energy"]} GeV', "Phase 3 recovery_status.json"],
        ["Data unique reconstructed-energy values", str(recovery["data_energy_status"]["unique_energy_values"]), "Phase 3 recovery_status.json"],
        ["MC energy range", f'{recovery["mc_energy_status"]["min_energy"]} to {recovery["mc_energy_status"]["max_energy"]} GeV', "Phase 3 recovery_status.json"],
        ["MC unique reconstructed-energy values", str(recovery["mc_energy_status"]["unique_energy_values"]), "Phase 3 recovery_status.json"],
        ["Local auxiliary candidates for luminosity/PID mapping", str(len(recovery["local_auxiliary_candidates"])), "Phase 3 recovery_status.json"],
        ["Can quote absolute lineshape observables", str(strategy_blockers["can_quote_M_Z_Gamma_Z_sigma0_had"]), "Phase 3 strategy_blockers.json"],
        ["Can quote R_l, N_nu, or alpha_s(M_Z)", str(strategy_blockers["can_quote_R_l_N_nu_alpha_s"]), "Phase 3 strategy_blockers.json"],
    ]

    artifact = dedent(
        f"""
        # Phase 4a Expected Inference: Blocked-Method Feasibility Artifact

        ## Summary

        Phase 4a does not produce expected values for $M_Z$, $\\Gamma_Z$, $\\sigma^0_{{had}}$, $R_l$, $N_\\nu$, or $\\alpha_s(M_Z)$. The full requested ALEPH Z-lineshape and $R_l$-based $\\alpha_s(M_Z)$ extraction remains blocked by missing inputs already established in Phase 2 and Phase 3. This artifact preserves the requested measurement goal, records which Phase 4a requirements are implementable, and formally carries the blocked status forward for the note writer and review panel.

        No real-data result is computed in this Phase 4a artifact. No luminosity is derived from local event counts, no event-shape $\\alpha_s$ substitute is introduced, and no correction factors, response matrices, closure tests, or likelihoods are fabricated from unavailable channel labels, lepton samples, luminosity tables, or off-peak detector simulation.

        ## Inputs And Provenance

        This artifact is generated from prior phase artifacts and machine-readable recovery outputs:

        - `phase1_strategy/outputs/STRATEGY.md`, including decisions [D1]-[D15], the Phase 4 formula contract, reference-analysis targets, and the extraction-convention enumeration.
        - `phase2_exploration/outputs/EXPLORATION.md`, which establishes the lepton-channel recoverability failure in the local `aftercut` ntuples.
        - `phase3_selection/outputs/SELECTION.md`, `strategy_blockers.json`, and `recovery_status.json`, which record the targeted recovery checks and current blocker state.
        - `retrieval_log.md`, which records that RAG tools were unavailable and public-source fallback searches did not recover the required final ALEPH machine-readable luminosity/beam-energy table or compact-PID mapping.
        - `conventions/extraction.md`, because the requested analysis is an extraction/counting measurement.

        Public references are used only through sources already recorded in `STRATEGY.md` and `retrieval_log.md`: ALEPH final Zedometry, the LEP/SLD Electroweak Working Group final Z-resonance combination, OPAL and L3 method-context references, PDG QCD context, and the Baikov-Chetyrkin-Kuehn/Rittinger QCD papers. This artifact intentionally does not introduce new numeric constants beyond values traceable to prior machine-readable artifacts.

        ## Current Phase 4a Status

        {md_table(["Check", "Value", "Evidence"], diagnostics_rows)}

        Recovery checks from Phase 3:

        {md_table(["Recovery check", "Status"], recovery_rows)}

        These diagnostics are not expected physics results. They are feasibility diagnostics showing why the nominal expected-results model cannot be constructed honestly.

        ## Blocker Matrix

        {md_table(["Required input", "Status", "Needed for", "Evidence", "Exact input required to unblock"], blocker_rows)}

        ## Strategy Decision Traceability

        {md_table(["Decision", "Commitment", "Status", "Phase 4a disposition", "Evidence"], decision_rows)}

        ## Extraction Convention And Strategy Commitment Status

        `conventions/extraction.md` applies to the requested counting and ratio extraction. The table below compares the convention and Phase 1 "Will implement" items to the current Phase 4a status.

        {md_table(["Requirement", "Status", "Phase 4a disposition", "Evidence"], convention_rows)}

        ## Systematic Completeness Relative To Conventions And References

        The requested Phase 4a systematic program cannot be propagated because the measurement model is not constructible. The completeness table therefore marks each source as blocked rather than omitted.

        {md_table(["Source", "Conventions", "Reference analyses", "This analysis"], reference_rows)}

        No systematic variation is assigned a placeholder or arbitrary uncertainty. That is a deliberate implementation of the systematic variation sizing rule: a fake systematic budget would be less honest than a blocked status.

        ## Expected-Results Diagnostics

        The only scientifically meaningful Phase 4a diagnostics are the blocker-status and recovery-status diagnostics above. The expected-results JSON file records all requested physics outputs as `null`:

        - `M_Z`: `null`
        - `Gamma_Z`: `null`
        - `sigma0_had`: `null`
        - `R_l`: `null`
        - `N_nu`: `null`
        - `alpha_s_M_Z`: `null`

        No covariance matrix, nuisance-parameter fit, toy GoF, closure pull, systematic impact table, or per-systematic impact figure is produced. Each of those objects would require an active measurement model and would be misleading with the current inputs.

        ## Formal Downscoping And Blocked-Method Record

        The full-strength approach is the Phase 1 strategy: recover or use inclusive/four-channel samples, independent luminosities and beam energies, detector-level off-peak modelling or a validated acceptance correction, then construct a counting/lineshape model with cited radiative and QCD inputs. Phase 2 and Phase 3 attempted the local recovery and public-source audit steps available in this environment. They found no usable local lepton samples, no validated q qbar/e/mu/tau labels, no authoritative compact-PID mapping, no local luminosity or beam-energy auxiliary files, no machine-readable final ALEPH luminosity/beam-energy table from the public-source audit, and no off-peak detector-level MC in the local sample.

        The impact is total for the requested Phase 4a physics result: the original measurement cannot produce expected central values, systematic uncertainties, closure tests, or a covariance matrix without violating [D1], [D5], [D7], [D8], [D10], or [D14]. The best achievable Phase 4a output is therefore this blocked-method artifact plus machine-readable blocker and commitment status files.

        This downscope must be carried into the analysis note explicitly. The note should state that the local archive supports hadronic-Z diagnostics but does not yet support the requested full Z-lineshape, invisible-width, or $R_l$-based $\\alpha_s(M_Z)$ measurement. It should also list the exact missing inputs from the blocker matrix and avoid presenting prior ALEPH/LEP reference values as results of this local analysis.

        ## Machine-Readable Outputs

        - `phase4_inference/4a_expected/outputs/blocker_matrix.json`: exact blocker matrix and inputs required to resume the original measurement.
        - `phase4_inference/4a_expected/outputs/commitment_status.json`: status of strategy decisions, extraction commitments, and reference-analysis systematic categories.
        - `phase4_inference/4a_expected/outputs/expected_diagnostics.json`: explicit null physics-result fields and non-result feasibility diagnostics.
        - `COMMITMENTS.md`: root-level tracking file created because it was missing at Phase 4a start.

        ## Code Reference

        - `pixi run p4a-expected` regenerates this artifact and the support JSON files.
        - `pixi run p4a-check` verifies that forbidden local expected-result fields remain null and that the artifact does not contain common result-claim phrases.
        - `pixi run p4a` runs the Phase 4a generation and check chain.

        ## Open Issues

        - Recover inclusive/leptonic event samples or published per-channel counts by energy and period.
        - Recover validated q qbar/e/mu/tau labels or an authoritative ALEPH compact-PID/lepton-ID mapping.
        - Recover independent luminosity and beam-energy tables with uncertainties and correlations.
        - Recover off-peak detector-level MC or a cited and validated acceptance-versus-energy correction.
        - Recover and validate the exact $R_l \\to \\alpha_s(M_Z)$ theory inputs only after $R_l$ itself becomes measurable.

        Until these inputs are recovered and the strategy is revised and re-reviewed, Phase 4b should not proceed as a 10% unblinding of the original measurement.
        """
    ).strip()
    return "\n".join(
        line[8:] if line.startswith("        ") else line
        for line in artifact.splitlines()
    ) + "\n"


def main() -> None:
    for required in [STRATEGY, EXPLORATION, SELECTION, BLOCKERS_JSON, RECOVERY_JSON, RETRIEVAL_LOG, CONVENTIONS]:
        if not required.exists():
            raise FileNotFoundError(required)

    OUT.mkdir(parents=True, exist_ok=True)
    strategy_blockers = read_json(BLOCKERS_JSON)
    recovery = read_json(RECOVERY_JSON)

    decisions = strategy_decisions()
    conventions = [
        {
            "source": source,
            "status": status,
            "phase4a_status": disposition,
            "evidence": "STRATEGY.md extraction convention enumeration; conventions/extraction.md; Phase 3 blocker outputs.",
        }
        for source, status, disposition in extraction_commitments()
    ]
    references = reference_systematics()
    blocker_matrix = build_blocker_matrix(strategy_blockers, recovery)
    expected_diagnostics = build_expected_diagnostics(strategy_blockers, recovery)

    commitment_status = {
        "strategy_decisions": decisions,
        "extraction_commitments": conventions,
        "reference_systematics": references,
    }

    write_json(OUT / "blocker_matrix.json", blocker_matrix)
    write_json(OUT / "commitment_status.json", commitment_status)
    write_json(OUT / "expected_diagnostics.json", expected_diagnostics)
    write_commitments_file(decisions, conventions)

    artifact = build_artifact(
        strategy_blockers,
        recovery,
        decisions,
        conventions,
        references,
        blocker_matrix,
        expected_diagnostics,
    )
    (OUT / "INFERENCE_EXPECTED.md").write_text(artifact)
    log.info("Wrote Phase 4a expected feasibility artifact to %s", OUT / "INFERENCE_EXPECTED.md")


if __name__ == "__main__":
    main()
