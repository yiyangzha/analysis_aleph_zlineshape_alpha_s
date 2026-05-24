from __future__ import annotations

import json
import logging
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from rich.logging import RichHandler

from aleph_ep_99_104_inputs import ALEPH_EP_99_104_INPUTS

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    handlers=[RichHandler(rich_tracebacks=True)],
)
log = logging.getLogger(__name__)

HERE = Path(__file__).resolve().parent
PHASE4 = HERE.parent
ROOT = PHASE4.parent
OUT = PHASE4 / "4a_expected" / "outputs"
INPUT_RECOVERY = PHASE4 / "input_recovery" / "outputs"
CONTRACT_JSON = OUT / "hadronic_correction_contract.json"
CONTRACT_MD = OUT / "HADRONIC_CORRECTION_CONTRACT.md"

STATUS_PUBLISHED_ONLY = "published_candidate_only"
STATUS_DENOMINATOR_NOT_PROVEN = "local_denominator_not_proven"
STATUS_MISSING_BACKGROUND_LABELS = "missing_background_channel_labels"
STATUS_MISSING_SELECTION_EQUIVALENCE = "missing_selection_equivalence_source"
STATUS_BLOCKED_FINAL_XS = "blocked_for_final_cross_sections"

FIELDS_OF_INTEREST = {
    "RunNo",
    "EventNo",
    "year",
    "Energy",
    "particleWeight",
    "passesAll",
    "passesNTupleAfterCut",
    "passesTotalChgEnergyMin",
    "passesNTrkMin",
    "passesSTheta",
    "passesMissP",
    "passesISR",
    "passesWW",
    "passesNeuNch",
    "passesLEP1TwoPC",
    "process",
    "isMC",
    "subDir",
    "nChargedHadrons",
    "artificAcceptEffCorrection",
}

PHASE_TRANSITION_GUARDS = {
    "source_preparation_only": True,
    "phase4b_authorized": False,
    "phase4c_authorized": False,
    "human_gate_package_ready": False,
    "unblinding_authorized": False,
    "final_results_authorized": False,
}


def created_utc() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat()


def read_json(path: Path) -> Any:
    return json.loads(path.read_text())


def write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    log.info("Wrote %s", path)


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)
    log.info("Wrote %s", path)


def md_table(headers: list[str], rows: list[list[Any]]) -> str:
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join(["---"] * len(headers)) + " |",
    ]
    lines.extend("| " + " | ".join(str(item) for item in row) + " |" for row in rows)
    return "\n".join(lines)


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))


def compact_local_fields(local_metadata: dict[str, Any]) -> list[dict[str, Any]]:
    fields = []
    for field in local_metadata["candidate_fields"]:
        if field["branch"] not in FIELDS_OF_INTEREST:
            continue
        fields.append(
            {
                "branch": field["branch"],
                "present_in_trees": field["present_in_trees"],
                "sample_kinds": field["sample_kinds"],
                "semantic_assessment": field["semantic_assessment"],
                "establishes_official_period_semantics": field[
                    "establishes_official_period_semantics"
                ],
                "establishes_luminosity_denominator": field[
                    "establishes_luminosity_denominator"
                ],
                "establishes_prescale_or_archive_fraction": field[
                    "establishes_prescale_or_archive_fraction"
                ],
                "sufficient_for_selection_equivalence": False,
                "sufficiency_reason": (
                    "The field is local metadata or a local selection flag; no "
                    "current source maps it to the official ALEPH generated "
                    "denominator, Table 9 selection denominator, or background "
                    "subtraction denominator."
                ),
            }
        )
    return sorted(fields, key=lambda item: item["branch"])


def candidate_status(candidate: dict[str, Any]) -> dict[str, Any]:
    name = candidate["name"]
    local_use = candidate["local_use"]
    local_status = STATUS_PUBLISHED_ONLY
    if local_use == "source_evidence_only":
        local_status = "source_evidence_only"
    if local_use == "future_model_contract_not_implemented":
        local_status = "future_model_contract_only"
    return {
        "component_id": name,
        "source_location": candidate["source_location"],
        "values": candidate["values"],
        "published_status": local_status,
        "local_applicability_status": STATUS_DENOMINATOR_NOT_PROVEN,
        "selection_equivalence_status": STATUS_MISSING_SELECTION_EQUIVALENCE,
        "background_channel_status": (
            STATUS_MISSING_BACKGROUND_LABELS
            if "background" in json.dumps(candidate["values"])
            else "not_background_component"
        ),
        "final_cross_section_status": STATUS_BLOCKED_FINAL_XS,
        "activated_for_local_correction": False,
        "reason": (
            "The value is a citable official ALEPH candidate, but the current "
            "sources do not prove that the local compact aftercut archive has "
            "the same generated-to-selected denominator or background "
            "subtraction denominator."
        ),
    }


def build_background_components(candidates: list[dict[str, Any]]) -> list[dict[str, Any]]:
    components = []
    for item in candidates:
        values = item["values"]
        background_keys = [key for key in values if "background" in key]
        if not background_keys:
            continue
        components.append(
            {
                "component_id": item["name"],
                "source_location": item["source_location"],
                "published_background_fields": {
                    key: values[key] for key in background_keys
                },
                "published_status": STATUS_PUBLISHED_ONLY,
                "local_background_channel_status": STATUS_MISSING_BACKGROUND_LABELS,
                "local_denominator_status": STATUS_DENOMINATOR_NOT_PROVEN,
                "final_cross_section_status": STATUS_BLOCKED_FINAL_XS,
                "activated_for_subtraction": False,
                "reason": (
                    "Local `process` is not a usable channel label, and no "
                    "current source supplies local tau, two-photon, Bhabha, "
                    "muon, beam-gas, or cosmic background yields in the local "
                    "compact archive denominator."
                ),
            }
        )
    return components


def build_contract() -> dict[str, Any]:
    correction_candidates = read_json(
        INPUT_RECOVERY / "hadronic_correction_candidates_ep_99_104.json"
    )
    source_recovery = read_json(INPUT_RECOVERY / "run_period_source_recovery.json")
    local_metadata = read_json(INPUT_RECOVERY / "run_period_local_metadata.json")
    covariance_contract = read_json(OUT / "hadronic_covariance_contract.json")

    candidates = correction_candidates["candidate_groups"]
    local_fields = compact_local_fields(local_metadata)
    candidate_matrix = [candidate_status(candidate) for candidate in candidates]
    background_components = build_background_components(candidates)

    exact_request = (
        "Please provide the official ALEPH 1990-1995 Z-scan run-period "
        "mapping and local archive metadata needed to connect `RunNo`, file "
        "names, and energy metadata in the archived selected hadronic ROOT "
        "files to ALEPH Table 4 period labels and luminosity denominators. "
        "The needed package should include run-number ranges for each Table 4 "
        "row, the run-number namespace or conversion needed to compare DPHEP "
        "run context with local ROOT `RunNo` values, any file-provenance "
        "mapping, any prescale/skim/archive sampling fraction or MIT-format "
        "subsample semantics, treatment of `peak-no-sical` and "
        "`peak-pre-scan` rows whose luminosities are indicative from selected "
        "hadrons, and the ALEPH Ref. 41 covariance/source package or "
        "equivalent correction and covariance metadata. If EP-99-104 Table 9 "
        "hadronic efficiency/background corrections are intended to apply to "
        "the archived aftercut ROOT files, please provide the "
        "selection-equivalence or closure documentation establishing that "
        "denominator match, including source-specific background applicability "
        "for tau-pair, two-photon, Bhabha, muon, beam-gas, and cosmic "
        "backgrounds and the uncertainty/correlation model for the local "
        "compact archive."
    )

    return {
        "created_utc": created_utc(),
        "executive_status": {
            "status": "nonfinal_applicability_contract_source_traced",
            "all_published_correction_components_candidate_only": True,
            "any_component_activated_for_local_final_correction": False,
            "blocked_for_final_cross_sections": True,
            "final_lineshape_parameters_quoted": False,
            "final_corrected_cross_sections_quoted": False,
        },
        "process_limitations": [
            'Repository instructions request subagents with model: "opus", but this spawn interface exposes no model override.',
            "No dedicated Read tool is exposed in this interface; local repository discovery used shell reads after `rg` was unavailable.",
        ],
        "source_basis": [
            {
                "path": rel(INPUT_RECOVERY / "hadronic_correction_candidates_ep_99_104.json"),
                "role": "official ALEPH hadronic correction/background candidates",
                "status": correction_candidates["status"],
            },
            {
                "path": rel(INPUT_RECOVERY / "run_period_source_recovery.json"),
                "role": "external source recovery for period and correction applicability",
                "status": source_recovery["executive_status"],
            },
            {
                "path": rel(INPUT_RECOVERY / "run_period_local_metadata.json"),
                "role": "local compact archive field inventory",
                "status": local_metadata["executive_status"],
            },
            {
                "path": rel(OUT / "hadronic_covariance_contract.json"),
                "role": "correction/background covariance readiness",
                "status": covariance_contract["executive_status"],
            },
            {
                "path": rel(PHASE4 / "src" / "aleph_ep_99_104_inputs.py"),
                "role": "transcribed EP-99-104 Tables 4, 9, and fit/covariance source inputs",
                "status": "published_external_input_transcription",
            },
        ],
        "published_correction_candidates": candidate_matrix,
        "local_field_inventory_for_equivalence": local_fields,
        "denominator_equivalence_checks": [
            {
                "check_id": "official_selection_definition_match",
                "can_perform_with_current_sources": "partial_semantic_inventory_only",
                "status": STATUS_MISSING_SELECTION_EQUIVALENCE,
                "finding": (
                    "Local flags resemble a hadronic aftercut chain, but no "
                    "source maps them one-to-one to the official ALEPH "
                    "charged-track or calorimeter selections."
                ),
            },
            {
                "check_id": "complete_generated_to_selected_denominator",
                "can_perform_with_current_sources": False,
                "status": STATUS_DENOMINATOR_NOT_PROVEN,
                "finding": (
                    "The local compact files are aftercut ntuples. They do not "
                    "supply a full generated event denominator for data or a "
                    "source proving selected-event completeness."
                ),
            },
            {
                "check_id": "period_luminosity_denominator_match",
                "can_perform_with_current_sources": "nearest_energy_candidate_only",
                "status": STATUS_DENOMINATOR_NOT_PROVEN,
                "finding": (
                    "Local year and energy metadata support diagnostic "
                    "nearest-energy grouping, but no official run-boundary or "
                    "luminosity-denominator mapping is recovered."
                ),
            },
            {
                "check_id": "background_denominator_match",
                "can_perform_with_current_sources": False,
                "status": STATUS_MISSING_BACKGROUND_LABELS,
                "finding": (
                    "The current local metadata do not provide source-specific "
                    "background channel labels or local background yields."
                ),
            },
            {
                "check_id": "offpeak_acceptance_match",
                "can_perform_with_current_sources": False,
                "status": "missing_offpeak_detector_mc_or_closure",
                "finding": (
                    "EP-99-104 documents official off-peak MC/acceptance "
                    "treatment, but local detector-level MC is not matched to "
                    "the full off-peak scan archive."
                ),
            },
        ],
        "background_applicability_components": background_components,
        "correction_activation_matrix": [
            {
                "component_id": item["component_id"],
                "candidate_status": item["published_status"],
                "local_applicability_status": item["local_applicability_status"],
                "activated": item["activated_for_local_correction"],
                "blocking_status": item["final_cross_section_status"],
            }
            for item in candidate_matrix
        ],
        "covariance_link": {
            "hadronic_correction_background_covariance_status": "missing_required_source",
            "source": rel(OUT / "hadronic_covariance_contract.json"),
            "implication": (
                "Even if a correction candidate were accepted, final corrected "
                "cross sections would still require source-specific correction "
                "and background covariance."
            ),
        },
        "blocked_statuses": [
            STATUS_PUBLISHED_ONLY,
            STATUS_DENOMINATOR_NOT_PROVEN,
            STATUS_MISSING_BACKGROUND_LABELS,
            STATUS_MISSING_SELECTION_EQUIVALENCE,
            STATUS_BLOCKED_FINAL_XS,
        ],
        "anti_circularity_guards": {
            "derive_correction_from_table21_agreement": False,
            "derive_correction_from_local_archive_fraction": False,
            "derive_luminosity_from_counts": False,
            "quote_final_corrected_cross_sections": False,
            "fit_mz_gamma_z_sigma0_had": False,
            "allowed_use_of_table21_or_archive_fraction": "external_diagnostic_only_not_correction",
        },
        "phase_transition_guards": PHASE_TRANSITION_GUARDS,
        "external_source_request": exact_request,
        "final_result_guard": (
            "No hadronic correction/background component is active for final "
            "local corrected cross sections. Final cross sections and fitted "
            "`M_Z`, `Gamma_Z`, and `sigma0_had` remain blocked until local "
            "selection-equivalence, denominator completeness, background "
            "applicability, off-peak acceptance, and covariance sources are "
            "recovered and reviewed."
        ),
        "source_constants": {
            "ep_99_104_source": ALEPH_EP_99_104_INPUTS["source"],
            "note": (
                "Numeric correction/background candidates are copied only from "
                "the transcribed EP-99-104 source artifacts and are not used to "
                "compute local corrected cross sections."
            ),
        },
    }


def render_markdown(contract: dict[str, Any]) -> str:
    candidate_rows = [
        [
            item["component_id"],
            item["published_status"],
            item["local_applicability_status"],
            item["background_channel_status"],
            item["final_cross_section_status"],
        ]
        for item in contract["published_correction_candidates"]
    ]
    field_rows = [
        [
            field["branch"],
            ", ".join(field["present_in_trees"]),
            field["semantic_assessment"],
            "no",
        ]
        for field in contract["local_field_inventory_for_equivalence"]
    ]
    check_rows = [
        [
            check["check_id"],
            check["can_perform_with_current_sources"],
            check["status"],
            check["finding"],
        ]
        for check in contract["denominator_equivalence_checks"]
    ]
    background_rows = [
        [
            item["component_id"],
            ", ".join(item["published_background_fields"].keys()),
            item["local_background_channel_status"],
            item["final_cross_section_status"],
        ]
        for item in contract["background_applicability_components"]
    ]
    source_rows = [
        [item["path"], item["role"], item["status"]]
        for item in contract["source_basis"]
    ]
    phase_guard_rows = [
        [key, str(value).lower()]
        for key, value in contract["phase_transition_guards"].items()
    ]

    return "\n\n".join(
        [
            "# Hadronic Correction And Background Applicability Contract",
            "## Executive Status",
            "`nonfinal_applicability_contract_source_traced`.",
            (
                "This contract inventories official ALEPH hadronic "
                "correction/background candidates and tests whether current "
                "local compact-archive sources prove their applicability. They "
                "do not. Every published correction/background component "
                "remains candidate-only for local final corrected cross "
                "sections. No final corrected cross sections are quoted, and "
                "no `M_Z`, `Gamma_Z`, or `sigma0_had` fit is performed."
            ),
            (
                "Process limitation: repository instructions request "
                "subagents with `model: \"opus\"`, but this spawn interface "
                "exposes no model override. Tooling limitation: no dedicated "
                "Read tool is exposed here, and `rg` is unavailable locally."
            ),
            "## Source Basis",
            md_table(["Path", "Role", "Status"], source_rows),
            "## Official Published Candidates Versus Local Applicability",
            md_table(
                [
                    "Component",
                    "Published status",
                    "Local denominator",
                    "Background labels",
                    "Final cross sections",
                ],
                candidate_rows,
            ),
            (
                "The trigger, charged-track, calorimeter, combined-selection, "
                "off-peak-acceptance, and fit-contract items are valid "
                "published ALEPH candidates or source evidence. They are not "
                "activated as local corrections because the local compact "
                "archive is already an aftercut hadronic archive and no "
                "current source proves the official generated-to-selected "
                "denominator equivalence."
            ),
            "## Local Field Inventory For Equivalence",
            md_table(
                ["Field", "Trees", "Assessment", "Sufficient"],
                field_rows,
            ),
            (
                "The local fields are useful for provenance and diagnostic "
                "grouping. They are not sufficient to prove selection "
                "equivalence because none establishes an official ALEPH Table "
                "4 period label, luminosity denominator, prescale/archive "
                "fraction, or Table 9 generated-to-selected denominator."
            ),
            "## Denominator Equivalence Checks",
            md_table(
                ["Check", "Current capability", "Status", "Finding"],
                check_rows,
            ),
            "## Background Applicability",
            md_table(
                [
                    "Component",
                    "Published background fields",
                    "Local channel status",
                    "Final cross sections",
                ],
                background_rows,
            ),
            (
                "Published tau-pair, two-photon, Bhabha, muon, beam-gas, and "
                "cosmic-background statements are source candidates only. The "
                "local compact archive has no usable source-specific "
                "background channel labels or local background yields in the "
                "same denominator, so no background subtraction is activated."
            ),
            "## Anti-Circularity Guard",
            (
                "No correction factor, efficiency, background normalization, "
                "archive fraction, luminosity, or acceptance factor is derived "
                "from Table 21 agreement or from local implied archive "
                "fractions. Those diagnostics remain external consistency "
                "checks only. The contract also does not quote final corrected "
                "cross sections or fit `M_Z`, `Gamma_Z`, or `sigma0_had`."
            ),
            "## Phase Transition Guards",
            md_table(["Guard", "Value"], phase_guard_rows),
            (
                "This contract is source preparation only; it authorizes no "
                "Phase 4b, no Phase 4c, no human-gate/unblinding package, and "
                "no final results. Guard summary: source_preparation_only = "
                "true; phase4b_authorized = false; phase4c_authorized = "
                "false; human_gate_package_ready = false; "
                "unblinding_authorized = false; final_results_authorized = "
                "false."
            ),
            "## External Source Request",
            f"> {contract['external_source_request']}",
            "## Final Result Guard",
            contract["final_result_guard"],
            "## Machine-Readable Output",
            f"- `{rel(CONTRACT_JSON)}`",
            "## Reproduction",
            "```bash\npixi run py phase4_inference/src/p4a_hadronic_correction_contract.py\n```",
        ]
    ) + "\n"


def main() -> None:
    contract = build_contract()
    write_json(CONTRACT_JSON, contract)
    write_text(CONTRACT_MD, render_markdown(contract))


if __name__ == "__main__":
    main()
