from __future__ import annotations

import json
import logging
import math
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import numpy as np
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
OUT = PHASE4 / "4a_expected" / "outputs"
INPUT_RECOVERY = PHASE4 / "input_recovery" / "outputs"

STATUS_ACTIVE = "active_preparation_component"
STATUS_AMBIGUOUS = "inactive_ambiguous_source_convention"
STATUS_MISSING = "missing_required_source"
STATUS_NOT_APPLICABLE = "not_applicable_current_scope"


def created_utc() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat()


def read_json(path: Path) -> Any:
    return json.loads(path.read_text())


def clean_json(value: Any) -> Any:
    if isinstance(value, dict):
        return {str(key): clean_json(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [clean_json(item) for item in value]
    if isinstance(value, np.ndarray):
        return clean_json(value.tolist())
    if isinstance(value, np.generic):
        return clean_json(value.item())
    if isinstance(value, float):
        return None if not math.isfinite(value) else value
    return value


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(clean_json(payload), indent=2, sort_keys=True) + "\n")
    log.info("Wrote %s", path)


def validate_matrix(matrix: np.ndarray, *, psd_applicable: bool) -> dict[str, Any]:
    if matrix.ndim != 2 or matrix.shape[0] != matrix.shape[1]:
        raise ValueError(f"Matrix is not square: shape={matrix.shape}")
    finite = bool(np.all(np.isfinite(matrix)))
    symmetric = bool(np.allclose(matrix, matrix.T, rtol=0.0, atol=1e-12))
    if not symmetric:
        raise ValueError("Matrix is not symmetric")
    validation: dict[str, Any] = {
        "shape": [int(matrix.shape[0]), int(matrix.shape[1])],
        "finite": finite,
        "symmetric": symmetric,
        "psd_applicable": psd_applicable,
    }
    if psd_applicable:
        eigenvalues = np.linalg.eigvalsh(matrix)
        validation.update(
            {
                "minimum_eigenvalue": float(np.min(eigenvalues)),
                "is_psd_with_tolerance": bool(np.min(eigenvalues) >= -1e-12),
                "note": "Eigenvalues are reported as validation only; no clipping or PSD forcing is applied.",
            }
        )
    else:
        validation["psd_status"] = "not_evaluated_for_inactive_or_non_covariance_source"
    return validation


def diagonal_matrix(values: list[float]) -> np.ndarray:
    matrix = np.zeros((len(values), len(values)), dtype=float)
    np.fill_diagonal(matrix, values)
    return matrix


def build_selected_count_covariance(hadronic_table: dict[str, Any]) -> dict[str, Any]:
    rows = []
    variances = []
    for row in hadronic_table["rows"]:
        assignment = row["archived_data_assignment"]
        selected = int(assignment["selected_count"])
        if selected <= 0:
            continue
        rows.append(
            {
                "row_id": row["row_id"],
                "selected_count": selected,
                "source": assignment["source"],
                "assignment_method": assignment["assignment_method"],
                "max_assignment_residual_gev": assignment["max_assignment_residual_gev"],
                "local_files": assignment["local_files"],
            }
        )
        variances.append(float(selected))

    matrix = diagonal_matrix(variances)
    return {
        "component_id": "archived_selected_count_statistical_covariance",
        "status": STATUS_ACTIVE,
        "provenance": "measured_from_archived_data",
        "source": "Local archived selected counts from hadronic_lineshape_input_table.json, produced from phase3_selection/outputs/hadronic_yields_corrected_scope.json.",
        "scope_limitation": "Preparation-only selected-count covariance for local archived rows. It is not a corrected cross-section covariance and is not a final fit input.",
        "statistical_model": "Diagonal Poisson counting variance for selected event counts; row-to-row covariance is zero at this preparation level only.",
        "units": "selected_event_count_squared",
        "row_labels": [item["row_id"] for item in rows],
        "rows": rows,
        "matrix": matrix,
        "validation": validate_matrix(matrix, psd_applicable=True),
    }


def build_luminosity_statistical_covariance() -> dict[str, Any]:
    table4 = ALEPH_EP_99_104_INPUTS["tables"]["table4_data_sample"]
    active_rows = []
    inactive_rows = []
    variances = []
    for row in table4:
        row_id = f"{row['year']}:{row['name']}"
        stat_per_mil = row["stat_error_per_mil"]
        if row["luminosity_status"] == "measured" and stat_per_mil is not None:
            sigma = float(row["luminosity_nb_inv"]) * float(stat_per_mil) / 1000.0
            active_rows.append(
                {
                    "row_id": row_id,
                    "luminosity_nb_inv": row["luminosity_nb_inv"],
                    "stat_error_per_mil": stat_per_mil,
                    "sigma_luminosity_nb_inv": sigma,
                }
            )
            variances.append(sigma * sigma)
        else:
            inactive_rows.append(
                {
                    "row_id": row_id,
                    "luminosity_status": row["luminosity_status"],
                    "stat_error_per_mil": stat_per_mil,
                    "reason": "No independent measured luminosity statistical error is transcribed for this row.",
                }
            )

    matrix = diagonal_matrix(variances)
    return {
        "component_id": "table4_luminosity_statistical_covariance",
        "status": STATUS_ACTIVE,
        "provenance": "published_external_input",
        "source": "ALEPH CERN-EP-99-104 Table 4, transcribed in phase4_inference/src/aleph_ep_99_104_inputs.py.",
        "scope_limitation": "Preparation-only luminosity statistical covariance for measured Table 4 luminosity rows. Indicative luminosity rows remain inactive for final fitting.",
        "units": "(nb^-1)^2",
        "row_labels": [item["row_id"] for item in active_rows],
        "rows": active_rows,
        "inactive_rows": inactive_rows,
        "matrix": matrix,
        "validation": validate_matrix(matrix, psd_applicable=True),
    }


def build_luminosity_systematic_period_covariance() -> dict[str, Any]:
    tables = ALEPH_EP_99_104_INPUTS["tables"]
    table5 = tables["table5_luminosity_systematics"]
    table7 = tables["table7_luminosity_correlation_coefficients"]
    label_to_column = {
        "1990": "lcal_1990",
        "1991": "lcal_1991",
        "1992_lcal": "lcal_1992",
        "1992_sical": "sical_1992",
        "1993": "sical_1993",
        "1994": "sical_1994",
        "1995": "sical_1995",
    }
    labels = list(label_to_column)
    columns = table5["columns"]
    total_errors_by_column = dict(zip(columns, table5["rows"]["total_error"], strict=True))
    relative_sigmas = [
        float(total_errors_by_column[label_to_column[label]]) * 1.0e-5 for label in labels
    ]
    rho = np.zeros((len(labels), len(labels)), dtype=float)
    index = {label: pos for pos, label in enumerate(labels)}
    for item in table7["nonzero_coefficients"]:
        row = str(item["row"])
        column = str(item["column"])
        value = float(item["rho"])
        rho[index[row], index[column]] = value
        rho[index[column], index[row]] = value
    cov = rho * np.outer(np.array(relative_sigmas), np.array(relative_sigmas))
    return {
        "component_id": "table5_7_luminosity_systematic_period_relative_covariance",
        "status": STATUS_ACTIVE,
        "provenance": "published_external_input",
        "source": "ALEPH CERN-EP-99-104 Tables 5 and 7, transcribed in phase4_inference/src/aleph_ep_99_104_inputs.py.",
        "scope_limitation": "Source-level period-group relative covariance only. Propagation to local scan rows is not final because exact run-period boundaries, local archive sampling semantics, and indicative-luminosity treatment remain unresolved.",
        "units": "relative_(DeltaL_over_L)^2",
        "row_labels": labels,
        "columns_from_table5": [label_to_column[label] for label in labels],
        "relative_sigmas": relative_sigmas,
        "correlation_matrix": rho,
        "matrix": cov,
        "validation": validate_matrix(cov, psd_applicable=True),
    }


def build_beam_energy_printed_base_matrix() -> dict[str, Any]:
    table2 = ALEPH_EP_99_104_INPUTS["tables"]["table2_energy_covariance"]
    labels = list(table2["labels"])
    matrix = np.zeros((len(labels), len(labels)), dtype=float)
    for row_index, upper_row in enumerate(table2["upper_triangle_printed_base"]):
        for offset, value in enumerate(upper_row):
            column_index = row_index + offset
            matrix[row_index, column_index] = float(value)
            matrix[column_index, row_index] = float(value)
    return {
        "component_id": "table2_beam_energy_printed_base_matrix",
        "status": STATUS_AMBIGUOUS,
        "provenance": "published_external_input",
        "source": "ALEPH CERN-EP-99-104 Table 2, transcribed in phase4_inference/src/aleph_ep_99_104_inputs.py.",
        "scope_limitation": "Inactive because the transcription preserves an unresolved superscript-square convention. The stored matrix contains printed base numbers, not activated MeV^2 covariance values.",
        "units": "printed_base_numbers_with_unresolved_MeV^2_superscript_square_convention",
        "row_labels": labels,
        "matrix": matrix,
        "special_scan_points": table2["special_scan_points"],
        "entry_encoding_note": table2["entry_encoding_note"],
        "validation": validate_matrix(matrix, psd_applicable=False),
    }


def build_correction_background_inventory() -> dict[str, Any]:
    table9 = ALEPH_EP_99_104_INPUTS["tables"]["table9_hadronic_selection_correction_candidates"]
    source_recovery = read_json(INPUT_RECOVERY / "run_period_source_recovery.json")
    return {
        "component_id": "hadronic_correction_background_covariance",
        "status": STATUS_MISSING,
        "provenance": "published_external_input_and_missing_local_applicability_source",
        "source": "ALEPH CERN-EP-99-104 Sections 8.1-8.3 and Table 9, with local applicability limitations from recovered run-period/source artifacts.",
        "available_candidates": {
            "charged_track_selection": table9["charged_track_selection"],
            "calorimeter_selection": table9["calorimeter_selection"],
            "combined": table9["combined"],
        },
        "missing_for_activation": [
            "Selection-equivalence or closure source proving Table 9 denominator applicability to local compact aftercut ntuples.",
            "Source-specific background covariance by local scan point or validated period grouping.",
            "Off-peak acceptance correction matched to local compact archive or detector-level off-peak MC.",
            "Correction covariance propagation into corrected hadronic cross-section rows.",
        ],
        "source_recovery_status": source_recovery["executive_status"],
        "local_applicability_limitation": table9["applicability_limitation"],
        "matrix": None,
        "matrix_status": "not_constructed_missing_required_source",
    }


def build_ref41_inventory() -> dict[str, Any]:
    pointer = ALEPH_EP_99_104_INPUTS["complementary_covariance_pointer"]
    request = read_json(INPUT_RECOVERY / "unblocking_request.json")
    return {
        "component_id": "aleph_ref41_full_covariance_package",
        "status": STATUS_MISSING,
        "provenance": "missing_published_external_input",
        "source": pointer,
        "needed_for": [
            "Full cross-section/asymmetry systematic errors.",
            "Full published correlation matrices.",
            "Reviewable final hadronic cross-section or lineshape covariance.",
        ],
        "external_request_delta": request.get("requests", request),
        "matrix": None,
        "matrix_status": "not_constructed_missing_required_source",
    }


def build_readiness_table(components: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows = []
    for component in components:
        component_id = component["component_id"]
        if component_id == "archived_selected_count_statistical_covariance":
            implication = "usable as selected-count preparation input only"
        elif component_id == "table4_luminosity_statistical_covariance":
            implication = "usable as published-luminosity statistical preparation input only"
        elif component_id == "table5_7_luminosity_systematic_period_relative_covariance":
            implication = "usable as source-level luminosity systematic preparation input only"
        elif component_id == "table2_beam_energy_printed_base_matrix":
            implication = "inactive until printed Table 2 convention is resolved"
        elif component_id == "hadronic_correction_background_covariance":
            implication = "blocks corrected cross sections and final fitting"
        elif component_id == "aleph_ref41_full_covariance_package":
            implication = "blocks final published-covariance parity and final fitting"
        else:
            implication = "not applicable"
        rows.append(
            {
                "component_id": component_id,
                "status": component["status"],
                "implication": implication,
            }
        )
    rows.extend(
        [
            {
                "component_id": "final_corrected_cross_section_covariance",
                "status": STATUS_MISSING,
                "implication": "not constructed; requires active corrections, backgrounds, beam-energy convention, luminosity propagation, and Ref. 41 or equivalent",
            },
            {
                "component_id": "leptonic_channel_covariance",
                "status": STATUS_NOT_APPLICABLE,
                "implication": "outside current hadronic-only continuation scope and blocked by local archive content",
            },
            {
                "component_id": "table21_archive_fraction_or_scale_calibration",
                "status": STATUS_NOT_APPLICABLE,
                "implication": "forbidden by anti-circularity guard; Table 21 agreement is not used as a correction or covariance source",
            },
        ]
    )
    return rows


def matrix_summaries(components: list[dict[str, Any]]) -> list[dict[str, Any]]:
    summaries = []
    for component in components:
        matrix = component.get("matrix")
        if matrix is None:
            summaries.append(
                {
                    "component_id": component["component_id"],
                    "status": component["status"],
                    "matrix_status": component.get("matrix_status", "not_constructed"),
                }
            )
            continue
        array = np.asarray(matrix, dtype=float)
        summaries.append(
            {
                "component_id": component["component_id"],
                "status": component["status"],
                "dimensions": [int(array.shape[0]), int(array.shape[1])],
                "row_labels": component["row_labels"],
                "units": component["units"],
                "validation": component["validation"],
            }
        )
    return summaries


def build_contract() -> dict[str, Any]:
    hadronic_table = read_json(OUT / "hadronic_lineshape_input_table.json")
    local_metadata = read_json(INPUT_RECOVERY / "run_period_local_metadata.json")
    source_recovery = read_json(INPUT_RECOVERY / "run_period_source_recovery.json")
    components = [
        build_selected_count_covariance(hadronic_table),
        build_luminosity_statistical_covariance(),
        build_luminosity_systematic_period_covariance(),
        build_beam_energy_printed_base_matrix(),
        build_correction_background_inventory(),
        build_ref41_inventory(),
    ]
    return {
        "created_utc": created_utc(),
        "executive_status": "partial_covariance_contract_recovered_not_fit_ready",
        "scope": "hadronic_only_lineshape_preparation_non_final",
        "no_final_results": {
            "quotes_mz_gamma_sigma0_had": False,
            "constructs_final_fit_covariance": False,
            "derives_luminosity_from_counts": False,
            "derives_corrections_or_archive_fractions_from_table21": False,
        },
        "process_limitations": {
            "opus_override_available": False,
            "read_tool_available": False,
            "rg_available": False,
        },
        "source_basis": {
            "aleph_input_transcription": "phase4_inference/src/aleph_ep_99_104_inputs.py and phase4_inference/4a_expected/outputs/aleph_ep_99_104_inputs.json",
            "hadronic_input_table": "phase4_inference/4a_expected/outputs/hadronic_lineshape_input_table.json",
            "run_period_source_recovery": "phase4_inference/input_recovery/outputs/run_period_source_recovery.md/json",
            "run_period_local_metadata": "phase4_inference/input_recovery/outputs/run_period_local_metadata.md/json",
            "local_metadata_status": local_metadata["executive_status"],
            "source_recovery_status": source_recovery["executive_status"],
        },
        "readiness_table": build_readiness_table(components),
        "components": components,
        "matrix_summaries": matrix_summaries(components),
        "remaining_blockers": [
            "ALEPH Ref. 41 complementary covariance/source package remains unrecovered.",
            "Exact official run-period boundaries and local archive sampling/denominator semantics remain unrecovered.",
            "The ALEPH Table 2 beam-energy printed-base convention is not activated as a numerical covariance.",
            "EP-99-104 Table 9 correction/background candidates are not proven applicable to the local compact aftercut archive.",
            "Off-peak detector correction or acceptance covariance matched to the local compact archive is missing.",
            "An ISR-convoluted Breit-Wigner model has not been implemented against non-circular corrected cross sections.",
        ],
        "external_request_deltas": [
            "Provide ALEPH Ref. 41 / ALEPH 99-086 / PHYSIC 99-033 complementary cross-section/asymmetry covariance package or an equivalent official archive copy.",
            "Provide official ALEPH 1990-1995 Z-scan run-period mapping, run ranges, luminosity-row membership, and treatment of indicative rows.",
            "Provide documentation for local selected hadronic ROOT files connecting RunNo, file names, Energy metadata, period labels, luminosity denominators, and any sampling/prescale semantics.",
            "Provide selection-equivalence or closure documentation establishing whether EP-99-104 Table 9 corrections apply to the local aftercut ROOT files, with uncertainty and covariance treatment.",
            "Resolve the Table 2 superscript-square convention for beam-energy covariance activation.",
        ],
        "final_fit_unblocked": False,
        "final_fit_statement": "This contract activates only preparation-level selected-count and luminosity source matrices. It does not unblock final corrected cross sections, final fit covariance, or final M_Z/Gamma_Z/sigma0_had results.",
    }


def format_matrix_summary(component: dict[str, Any]) -> str:
    matrix = component.get("matrix")
    if matrix is None:
        return (
            f"| {component['component_id']} | {component['status']} | not constructed | "
            f"{component.get('matrix_status', 'not_constructed')} |"
        )
    shape = component["validation"]["shape"]
    psd = component["validation"].get(
        "is_psd_with_tolerance", component["validation"].get("psd_status")
    )
    return (
        f"| {component['component_id']} | {component['status']} | {shape[0]}x{shape[1]} | "
        f"{component['units']}; PSD={psd} |"
    )


def write_markdown(path: Path, contract: dict[str, Any]) -> None:
    lines = [
        "# Hadronic Lineshape Covariance Contract",
        "",
        "## Executive Status",
        "",
        "`partial_covariance_contract_recovered_not_fit_ready`.",
        "",
        "This artifact is a non-final covariance contract for the hadronic-only ALEPH Z-lineshape preparation branch. It does not quote or fit final `M_Z`, `Gamma_Z`, or `sigma0_had`, does not construct a final fit covariance, and does not unblock final results.",
        "",
        "Process limitation: repository instructions request subagents with `model: \"opus\"`, but this spawn interface exposes no opus override. Tooling limitation: no dedicated Read tool is exposed here, and `rg` is unavailable locally.",
        "",
        "## Source Basis",
        "",
        "| Source | Use |",
        "| --- | --- |",
        "| ALEPH EP-99-104 Tables 2, 4, 5, 6, 7, 9 and Section 13 | Published external covariance and correction candidates transcribed in `phase4_inference/src/aleph_ep_99_104_inputs.py`. |",
        "| `hadronic_lineshape_input_table.json` | Local archived selected-count assignments and per-row non-final blocking status. |",
        "| Run-period source/local metadata recovery artifacts | Missing period mapping, local archive semantics, and Ref. 41 status. |",
        "| `COMMITMENTS.md` and Phase 1 strategy | Binding anti-circularity and no-final-fit guards. |",
        "",
        "## Readiness Table",
        "",
        "| Component | Status | Implication |",
        "| --- | --- | --- |",
    ]
    for row in contract["readiness_table"]:
        lines.append(f"| `{row['component_id']}` | `{row['status']}` | {row['implication']} |")

    lines.extend(
        [
            "",
            "## Matrix Summaries",
            "",
            "| Component | Status | Dimensions | Validation |",
            "| --- | --- | --- | --- |",
        ]
    )
    for component in contract["components"]:
        lines.append(format_matrix_summary(component))

    lines.extend(
        [
            "",
            "## Component Inventory",
            "",
            "### Statistical Selected Counts",
            "",
            "The selected-count covariance is active only as a preparation component for local archived rows with selected-yield assignments. It is diagonal in selected-event-count units and is not a corrected cross-section covariance.",
            "",
            "### Luminosity Statistical",
            "",
            "The Table 4 luminosity statistical covariance is active only for measured luminosity rows with printed statistical errors. Rows whose luminosity status is `indicative_from_selected_hadrons` remain inactive for final fitting.",
            "",
            "### Luminosity Systematic Correlations",
            "",
            "ALEPH Tables 5 and 7 support a source-level period-group relative covariance. This is useful for preparation, but propagation to final local scan rows remains non-final until exact run-period boundaries, local archive denominator semantics, and indicative-row treatment are recovered.",
            "",
            "### Beam Energy",
            "",
            "The Table 2 printed-base matrix is preserved but inactive. The current transcription explicitly records an unresolved superscript-square convention, so no numerical beam-energy covariance is activated and no PSD forcing is performed.",
            "",
            "### Corrections, Backgrounds, and Ref. 41",
            "",
            "ALEPH Table 9 provides official correction and background candidates, including combined systematic correlation information, but local compact-aftercut applicability is not established. The Ref. 41 full cross-section/asymmetry covariance package remains missing and is still required for a final fit covariance.",
            "",
            "## Remaining Blockers",
            "",
        ]
    )
    for blocker in contract["remaining_blockers"]:
        lines.append(f"- {blocker}")

    lines.extend(["", "## External Request Deltas", ""])
    for item in contract["external_request_deltas"]:
        lines.append(f"- {item}")

    lines.extend(
        [
            "",
            "## Final-Fit Statement",
            "",
            contract["final_fit_statement"],
            "",
            "## Machine-Readable Output",
            "",
            "- `phase4_inference/4a_expected/outputs/hadronic_covariance_contract.json`",
            "",
            "## Reproduction",
            "",
            "```bash",
            "pixi run p4a-hadronic-covariance-contract",
            "```",
            "",
        ]
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines))
    log.info("Wrote %s", path)


def main() -> None:
    contract = build_contract()
    write_json(OUT / "hadronic_covariance_contract.json", contract)
    write_markdown(OUT / "HADRONIC_COVARIANCE_CONTRACT.md", contract)


if __name__ == "__main__":
    main()
