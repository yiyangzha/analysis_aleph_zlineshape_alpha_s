from __future__ import annotations

import importlib.util
import json
import logging
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from rich.logging import RichHandler

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    handlers=[RichHandler(rich_tracebacks=True)],
)
log = logging.getLogger(__name__)

ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "phase4_inference" / "4a_expected" / "outputs"
INPUT_RECOVERY = ROOT / "phase4_inference" / "input_recovery" / "outputs"
SOURCE_MODULE = ROOT / "phase4_inference" / "src" / "aleph_ep_99_104_inputs.py"
JSON_OUT = OUT_DIR / "hadronic_offpeak_acceptance.json"
MD_OUT = OUT_DIR / "HADRONIC_OFFPEAK_ACCEPTANCE.md"

PROCESS_LIMITATION = (
    'Repository instructions request subagents with model: "opus", but this '
    "spawn interface exposes no opus model override."
)

PHASE_TRANSITION_GUARDS = {
    "source_preparation_only": True,
    "phase4b_authorized": False,
    "phase4c_authorized": False,
    "human_gate_package_ready": False,
    "unblinding_authorized": False,
    "final_results_authorized": False,
}


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text())


def load_ep_99_104_inputs() -> dict[str, Any]:
    spec = importlib.util.spec_from_file_location("aleph_ep_99_104_inputs", SOURCE_MODULE)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot import source module: {SOURCE_MODULE}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.ALEPH_EP_99_104_INPUTS


def table4_key(row: dict[str, Any]) -> str:
    return f"{row['year']}:{row['name']}"


def is_scan_offpeak(name: str) -> bool:
    return ("+" in name or "-" in name) and name not in {"peak-pre-scan", "peak-no-sical"}


def coverage_status(
    row: dict[str, Any],
    local_assignment: dict[str, Any] | None,
    mc_energy_min: float,
    mc_energy_max: float,
) -> dict[str, Any]:
    name = str(row["name"])
    selected = 0
    files: list[str] = []
    assignment_status = "no_local_data_assignment"
    max_residual = None
    if local_assignment is not None:
        selected = int(local_assignment.get("candidate_selected_count") or 0)
        files = list(local_assignment.get("files") or [])
        assignment_status = str(local_assignment.get("assignment_status"))
        max_residual = local_assignment.get("max_abs_energy_residual_gev")

    has_local_data = selected > 0
    offpeak = is_scan_offpeak(name)
    sqrt_s = float(row["sqrt_s_gev"])
    mc_peak = 0.5 * (mc_energy_min + mc_energy_max)
    mc_delta = abs(sqrt_s - mc_peak)
    near_peak_mc_candidate = mc_delta <= 0.15

    if offpeak:
        mc_status = "missing_local_offpeak_mc"
        final_status = "blocked_for_final_cross_sections"
        local_detector_mc_status = "local_detector_mc_peak_only"
    elif near_peak_mc_candidate:
        mc_status = "near_peak_detector_mc_candidate_only_not_period_or_schema_matched"
        final_status = "blocked_for_final_cross_sections"
        local_detector_mc_status = "local_detector_mc_peak_only"
    else:
        mc_status = "outside_near_peak_local_detector_mc_candidate_range"
        final_status = "blocked_for_final_cross_sections"
        local_detector_mc_status = "local_detector_mc_peak_only"

    if not has_local_data:
        data_status = "no_local_compact_data_assignment"
    elif offpeak:
        data_status = "local_offpeak_data_candidate_assignment"
    else:
        data_status = "local_peak_or_near_peak_data_candidate_assignment"

    return {
        "table4_key": table4_key(row),
        "year": row["year"],
        "name": row["name"],
        "sqrt_s_gev": row["sqrt_s_gev"],
        "luminosity_status": row["luminosity_status"],
        "is_scan_offpeak": offpeak,
        "local_data": {
            "status": data_status,
            "candidate_selected_count": selected,
            "candidate_assignment_status": assignment_status,
            "candidate_files": files,
            "max_abs_energy_residual_gev": max_residual,
        },
        "local_detector_mc": {
            "status": local_detector_mc_status,
            "energy_metadata_min_gev": mc_energy_min,
            "energy_metadata_max_gev": mc_energy_max,
            "abs_delta_to_mc_peak_gev": mc_delta,
            "coverage_assessment": mc_status,
        },
        "offpeak_acceptance": {
            "status": "missing_schema_matched_acceptance_model",
            "active_correction": False,
            "reason": (
                "No local off-peak detector-level MC or acceptance-versus-energy "
                "model matched to the compact aftercut schema with uncertainties "
                "and covariance was recovered."
            ),
        },
        "fit_input_status": final_status,
    }


def build_payload() -> dict[str, Any]:
    local_meta = read_json(INPUT_RECOVERY / "run_period_local_metadata.json")
    local_recoverability = read_json(INPUT_RECOVERY / "local_recoverability.json")
    source_recovery = read_json(INPUT_RECOVERY / "run_period_source_recovery.json")
    isr_contract = read_json(OUT_DIR / "hadronic_isr_model_contract.json")
    ep_inputs = load_ep_99_104_inputs()

    table4 = ep_inputs["tables"]["table4_data_sample"]
    local_assignments = {
        row["table4_key"]: row for row in local_meta["table4_matching"]["rows"]
    }
    aggregate = local_recoverability["aggregate_evidence"]
    mc_energy_min = float(aggregate["mc_energy_min"])
    mc_energy_max = float(aggregate["mc_energy_max"])

    rows = [
        coverage_status(row, local_assignments.get(table4_key(row)), mc_energy_min, mc_energy_max)
        for row in table4
    ]

    local_rows = [row for row in rows if row["local_data"]["candidate_selected_count"] > 0]
    local_offpeak_rows = [
        row for row in local_rows if row["local_data"]["status"] == "local_offpeak_data_candidate_assignment"
    ]

    ep_offpeak = ep_inputs["tables"]["hadronic_offpeak_acceptance_and_mc_evidence"]
    blocker = next(
        item
        for item in local_recoverability["blocker_statuses"]
        if item["blocker"] == "off_peak_detector_level_mc_or_validated_acceptance_vs_energy"
    )

    return {
        "created_utc": datetime.now(UTC).isoformat(),
        "process_limitation": PROCESS_LIMITATION,
        "scope": {
            "final_corrected_cross_sections_quoted": False,
            "final_lineshape_parameters_quoted": False,
            "offpeak_correction_activated": False,
            "table21_or_archive_fraction_used_for_correction": False,
        },
        "phase_transition_guards": PHASE_TRANSITION_GUARDS,
        "executive_status": {
            "local_detector_mc_peak_only": True,
            "published_offpeak_context_candidate": True,
            "missing_local_offpeak_mc": True,
            "missing_schema_matched_acceptance_model": True,
            "blocked_for_final_cross_sections": True,
            "preparation_component_source_traced": True,
        },
        "local_coverage_summary": {
            "data_energy_min_gev": aggregate["data_energy_min"],
            "data_energy_max_gev": aggregate["data_energy_max"],
            "data_energy_unique_rounded": aggregate["data_energy_unique"],
            "data_t_entries": aggregate["data_t_entries"],
            "mc_energy_min_gev": aggregate["mc_energy_min"],
            "mc_energy_max_gev": aggregate["mc_energy_max"],
            "mc_energy_unique_rounded": aggregate["mc_energy_unique"],
            "mc_t_entries": aggregate["mc_t_entries"],
            "local_table4_candidate_rows": len(local_rows),
            "local_offpeak_table4_candidate_rows": len(local_offpeak_rows),
            "published_table4_rows": len(rows),
            "coverage_use": "diagnostic_only_not_a_correction",
        },
        "source_context": {
            "primary_source": ep_inputs["source"],
            "ep_99_104_offpeak_claims": {
                "status": "published_offpeak_context_candidate",
                "detector_simulation_scope": ep_offpeak["detector_simulation_scope"],
                "hadronic_generation": ep_offpeak["hadronic_generation"],
                "track_selection_energy_dependence": ep_offpeak[
                    "track_selection_energy_dependence"
                ],
                "local_applicability_limitation": ep_offpeak[
                    "local_applicability_limitation"
                ],
            },
            "source_recovery_status": source_recovery["executive_status"],
            "public_source_negative_evidence": [
                source
                for source in source_recovery["sources"]
                if source.get("strength") == "negative_evidence"
            ],
            "isr_contract_status": isr_contract["executive_status"],
        },
        "activation_contract": {
            "active_if_all_true": [
                "Off-peak detector-level MC is available in or convertible to the local compact aftercut ROOT schema, or an acceptance-versus-energy model is explicitly schema matched.",
                "The source proves selection-equivalence or closure between the official ALEPH correction denominator and the local compact aftercut denominator.",
                "The correction includes uncertainties and covariance/correlation semantics across scan points.",
                "The correction is independent of Table 21 agreement, implied archive fractions, or final cross-section targets.",
            ],
            "blocked_if_only_available": [
                "Peak-only local detector-level MC.",
                "Local off-peak data without matched off-peak detector-level MC.",
                "EP-99-104 official-analysis context without local compact-archive equivalence.",
                "Table 21 agreement, implied archive fractions, or selected-rate ratio diagnostics.",
            ],
            "current_decision": "blocked_for_final_cross_sections",
        },
        "external_source_request": (
            "Please provide off-peak detector-level ALEPH hadronic MC samples "
            "or schema-matched acceptance-versus-energy corrections for the "
            "1990-1995 Z-scan hadronic selection, explicitly applicable to the "
            "local compact `recons_aftercut` ROOT archive. The package must "
            "include the local schema/file mapping, generated-to-selected "
            "denominator definition, period/run mapping to ALEPH Table 4 rows, "
            "selection-equivalence or closure evidence for the local aftercut "
            "flags, correction central values by scan point or validated energy "
            "parameterization, statistical and systematic uncertainties, and "
            "the covariance/correlation treatment across scan points. If the "
            "official EP-99-104 off-peak MC or weighted peak-MC correction is "
            "intended to apply, provide the exact source or preservation package "
            "that connects those samples/corrections to the local compact "
            "aftercut archive."
        ),
        "blocker_evidence": blocker,
        "coverage_rows": rows,
        "anti_tautology_guard": {
            "uses_table21_agreement_for_correction": False,
            "uses_archive_fraction_for_correction": False,
            "derives_luminosity_from_counts": False,
            "applies_ep_99_104_offpeak_decrease_to_local_archive": False,
        },
    }


def render_markdown(payload: dict[str, Any]) -> str:
    summary = payload["local_coverage_summary"]
    claims = payload["source_context"]["ep_99_104_offpeak_claims"]
    rows = payload["coverage_rows"]

    status = payload["executive_status"]
    status_lines = "\n".join(
        f"| `{key}` | {value} |" for key, value in status.items()
    )

    local_rows = [row for row in rows if row["local_data"]["candidate_selected_count"] > 0]
    offpeak_rows = [row for row in local_rows if row["is_scan_offpeak"]]
    local_row_lines = "\n".join(
        "| {table4_key} | {sqrt_s_gev} | {candidate_selected_count} | {data_status} | {mc_status} | {fit_status} |".format(
            table4_key=row["table4_key"],
            sqrt_s_gev=row["sqrt_s_gev"],
            candidate_selected_count=row["local_data"]["candidate_selected_count"],
            data_status=row["local_data"]["status"],
            mc_status=row["local_detector_mc"]["coverage_assessment"],
            fit_status=row["fit_input_status"],
        )
        for row in local_rows
    )
    if not local_row_lines:
        local_row_lines = "| none | n/a | 0 | no_local_compact_data_assignment | local_detector_mc_peak_only | blocked_for_final_cross_sections |"

    offpeak_lines = "\n".join(
        f"| {row['table4_key']} | {row['sqrt_s_gev']} | {row['local_data']['candidate_selected_count']} | `{row['local_detector_mc']['coverage_assessment']}` |"
        for row in offpeak_rows
    )
    if not offpeak_lines:
        offpeak_lines = "| none | n/a | 0 | `missing_local_offpeak_mc` |"

    request = payload["external_source_request"]
    active_lines = "\n".join(f"- {item}" for item in payload["activation_contract"]["active_if_all_true"])
    blocked_lines = "\n".join(f"- {item}" for item in payload["activation_contract"]["blocked_if_only_available"])
    phase_guard_lines = "\n".join(
        f"| `{key}` | {str(value).lower()} |"
        for key, value in payload["phase_transition_guards"].items()
    )

    return f"""# Hadronic Off-Peak Acceptance Coverage Contract

## Executive Status

This artifact reduces the off-peak acceptance-versus-energy blocker to a non-final coverage and applicability contract. It does not quote final corrected cross sections, final `M_Z`, `Gamma_Z`, or `sigma0_had`, and it does not activate an off-peak correction.

Process limitation: {payload["process_limitation"]}

| Status | Value |
| --- | --- |
{status_lines}

The preparation component that improved is source traceability: EP-99-104 explicitly documents ALEPH official-analysis off-peak MC and energy-dependent efficiency context. The blocker remains because no local or public source recovered in this pass proves that those official corrections are schema matched to the local compact aftercut archive with uncertainties and covariance.

## Local Coverage Diagnostic

The local data and MC coverage are compared only as a coverage diagnostic. Table 21 agreement, implied archive fractions, and selected-rate ratios are not used to infer an acceptance correction.

| Quantity | Value |
| --- | --- |
| Data energy metadata range GeV | {summary["data_energy_min_gev"]} to {summary["data_energy_max_gev"]} |
| Data rounded energy values | {summary["data_energy_unique_rounded"]} |
| Data `t` entries | {summary["data_t_entries"]} |
| MC energy metadata range GeV | {summary["mc_energy_min_gev"]} to {summary["mc_energy_max_gev"]} |
| MC rounded energy values | {summary["mc_energy_unique_rounded"]} |
| MC `t` entries | {summary["mc_t_entries"]} |
| Published Table 4 rows | {summary["published_table4_rows"]} |
| Table 4 rows with local candidate data assignment | {summary["local_table4_candidate_rows"]} |
| Local off-peak Table 4 candidate rows | {summary["local_offpeak_table4_candidate_rows"]} |
| Coverage use | `{summary["coverage_use"]}` |

The decisive local fact is `local_detector_mc_peak_only`: the local detector-level MC has reconstructed energy metadata only at the peak value, while local data include off-peak scan energies. This is sufficient to keep scan-dependent detector acceptance corrections blocked unless an external schema-matched correction is supplied.

## Local Table 4 Coverage

| Table 4 row | sqrt(s) GeV | Local selected | Local data status | Local MC coverage | Fit status |
| --- | ---: | ---: | --- | --- | --- |
{local_row_lines}

The rows above are candidate assignments from local year/energy metadata to published ALEPH Table 4 rows. They remain candidate assignments because official run-period boundaries, luminosity denominator semantics, and local archive sampling semantics are not locally recovered.

## Local Off-Peak Rows

| Table 4 row | sqrt(s) GeV | Local selected | MC blocker |
| --- | ---: | ---: | --- |
{offpeak_lines}

These off-peak data rows are useful for inventory and future validation. They do not become corrected cross-section inputs because the corresponding detector-level MC or validated acceptance-vs-energy correction is missing.

## EP-99-104 Off-Peak Context

| Claim | Source status | Local status |
| --- | --- | --- |
| ALEPH generated and fully simulated large hadronic MC samples, including peak and off-peak samples. | `published_offpeak_context_candidate` from EP-99-104 Section 6.2 | Not local compact-archive MC. |
| The official study used peak fully simulated MC weighted with off-peak kinematic-level MC and checked with fully simulated peak+2 and peak-2 samples. | `published_offpeak_context_candidate` from EP-99-104 Section 8.1/Fig. 5 context | Not activated because local schema equivalence is unproven. |
| The off-peak charged-track selection efficiency decrease is documented as <0.1%. | `published_offpeak_context_candidate` | Not applied to local aftercut yields. |

Source detail: {claims["local_applicability_limitation"]}

## Activation Contract

An off-peak acceptance correction can become active only if all of the following are supplied:

{active_lines}

The correction remains blocked if only the following are available:

{blocked_lines}

Current decision: `{payload["activation_contract"]["current_decision"]}`.

## Phase Transition Guards

| Guard | Value |
| --- | --- |
{phase_guard_lines}

This contract is source preparation only; it authorizes no Phase 4b, no Phase 4c, no human-gate/unblinding package, and no final results. Guard summary: source_preparation_only = true; phase4b_authorized = false; phase4c_authorized = false; human_gate_package_ready = false; unblinding_authorized = false; final_results_authorized = false.

## Exact External Source Request

{request}

## Machine-Readable Output

- `phase4_inference/4a_expected/outputs/hadronic_offpeak_acceptance.json`

## Reproduction

```bash
pixi run py phase4_inference/src/p4a_hadronic_offpeak_acceptance.py
pixi run py -m json.tool phase4_inference/4a_expected/outputs/hadronic_offpeak_acceptance.json
```
"""


def main() -> None:
    payload = build_payload()
    JSON_OUT.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    MD_OUT.write_text(render_markdown(payload))
    log.info("Wrote %s", JSON_OUT)
    log.info("Wrote %s", MD_OUT)


if __name__ == "__main__":
    main()
