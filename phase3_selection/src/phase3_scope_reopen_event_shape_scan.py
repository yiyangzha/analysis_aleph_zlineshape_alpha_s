from __future__ import annotations

import json
import logging
import math
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import awkward as ak
import numpy as np
import uproot
from rich.logging import RichHandler

from phase3_regression_from_4a import (
    TAU_BINS,
    bool_array,
    comparison_stats,
    discover_records,
    hist_counts,
    partition_masks,
    scalar_array,
    scan_groups_array,
)

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    handlers=[RichHandler(rich_tracebacks=True)],
)
log = logging.getLogger(__name__)

HERE = Path(__file__).resolve().parent
PHASE = HERE.parent
ROOT = PHASE.parent
OUT = PHASE / "outputs"
LOG_DIR = PHASE / "logs"

TIMESTAMP_LABEL = "20260524T"
JSON_OUT = OUT / f"replacement_event_shape_support_scan_{TIMESTAMP_LABEL}.json"
MD_OUT = OUT / f"REPLACEMENT_EVENT_SHAPE_SUPPORT_SCAN_{TIMESTAMP_LABEL}.md"
SESSION_LOG = LOG_DIR / f"executor_d22_support_scan_{TIMESTAMP_LABEL}.md"
EXPERIMENT_LOG = ROOT / "experiment_log.md"

REQUIRED_PARTITIONS = ("peak", "1994_near_peak")
DIAGNOSTIC_PARTITIONS = ("all_scan", *REQUIRED_PARTITIONS)
SOURCE_TARGETS = [
    "aleph_2004_event_shapes",
    "opal_2005_event_shape_distributions_moments",
    "opal_2011_resummed_nnlo_event_shapes",
]
GUARD_FLAGS = {
    "approved_for_phase4a": False,
    "event_shape_measurement_approved": False,
    "alpha_s_authorized": False,
    "phase4c_authorized": False,
    "human_gate_package_ready": False,
    "final_results_authorized": False,
    "full_unblinding_authorized": False,
}


def created_utc() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat()


def clean_json(value: Any) -> Any:
    if isinstance(value, dict):
        return {str(key): clean_json(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [clean_json(item) for item in value]
    if isinstance(value, np.ndarray):
        return clean_json(value.tolist())
    if isinstance(value, np.integer):
        return int(value)
    if isinstance(value, np.floating):
        number = float(value)
        return None if not math.isfinite(number) else number
    if isinstance(value, np.bool_):
        return bool(value)
    if isinstance(value, float):
        return None if not math.isfinite(value) else value
    return value


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text())


def write_json(path: Path, payload: dict[str, Any]) -> None:
    path.write_text(json.dumps(clean_json(payload), indent=2, sort_keys=True) + "\n")
    log.info("Wrote %s", path)


def append_log(path: Path, message: str) -> None:
    with path.open("a") as stream:
        stream.write(message.rstrip() + "\n")


def inventory_candidates() -> dict[str, Any]:
    support = read_json(OUT / "replacement_event_shape_support.json")
    validation = read_json(OUT / "thrust_branch_validation_corrected_scope.json")

    support_map = support.get("branch_inventory", {})
    validation_map = validation.get("branch_map", {})
    support_intersection = sorted(
        set(support_map.get("reconstructed_t_data", []))
        & set(support_map.get("reconstructed_t_mc", []))
    )
    validation_intersection = sorted(
        set(validation_map.get("reconstructed_t_data", []))
        & set(validation_map.get("reconstructed_t_mc", []))
    )
    candidates = sorted(set(support_intersection) & set(validation_intersection))
    if not candidates:
        raise SystemExit("No shared detector-level candidate branches found")
    return {
        "support_intersection": support_intersection,
        "validation_intersection": validation_intersection,
        "candidate_branches": candidates,
        "inventory_consistent": support_intersection == validation_intersection == candidates,
    }


def d19_failure_summary(d19: dict[str, Any]) -> list[dict[str, Any]]:
    return [
        {
            "partition": "nominal_peak",
            "status": d19["nominal_peak_status"]["status"],
            "chi2": d19["nominal_peak_status"]["chi2"],
            "ndf": d19["nominal_peak_status"]["ndf"],
            "chi2_ndf": d19["nominal_peak_status"]["chi2_ndf"],
            "p_value": d19["nominal_peak_status"]["p_value"],
            "max_abs_pull": d19["nominal_peak_status"]["max_abs_pull"],
        },
        {
            "partition": "1994_near_peak",
            "status": d19["nominal_1994_near_peak_status"]["status"],
            "chi2": d19["nominal_1994_near_peak_status"]["chi2"],
            "ndf": d19["nominal_1994_near_peak_status"]["ndf"],
            "chi2_ndf": d19["nominal_1994_near_peak_status"]["chi2_ndf"],
            "p_value": d19["nominal_1994_near_peak_status"]["p_value"],
            "max_abs_pull": d19["nominal_1994_near_peak_status"]["max_abs_pull"],
        },
    ]


def empty_counts() -> np.ndarray:
    return np.zeros(len(TAU_BINS) - 1, dtype=np.float64)


def make_range_stat() -> dict[str, Any]:
    return {
        "selected_finite_entries": 0,
        "entries_in_tau_bins": 0,
        "in_unit_interval": 0,
        "tau_in_frozen_bins": 0,
        "min": None,
        "max": None,
        "tau_min": None,
        "tau_max": None,
        "sum": 0.0,
        "sum2": 0.0,
    }


def update_range_stat(stat: dict[str, Any], values: np.ndarray, selected: np.ndarray) -> None:
    chosen = values[selected & np.isfinite(values)]
    stat["selected_finite_entries"] += int(chosen.size)
    if chosen.size == 0:
        return
    tau = 1.0 - chosen
    in_tau_bins = (tau >= TAU_BINS[0]) & (tau < TAU_BINS[-1])
    stat["entries_in_tau_bins"] += int(np.count_nonzero(in_tau_bins))
    stat["in_unit_interval"] += int(np.count_nonzero((chosen >= 0.0) & (chosen <= 1.0)))
    stat["tau_in_frozen_bins"] += int(np.count_nonzero(in_tau_bins))
    stat["min"] = float(np.min(chosen)) if stat["min"] is None else min(stat["min"], float(np.min(chosen)))
    stat["max"] = float(np.max(chosen)) if stat["max"] is None else max(stat["max"], float(np.max(chosen)))
    stat["tau_min"] = float(np.min(tau)) if stat["tau_min"] is None else min(stat["tau_min"], float(np.min(tau)))
    stat["tau_max"] = float(np.max(tau)) if stat["tau_max"] is None else max(stat["tau_max"], float(np.max(tau)))
    stat["sum"] += float(np.sum(chosen))
    stat["sum2"] += float(np.sum(chosen * chosen))


def finalize_range_stat(stat: dict[str, Any]) -> dict[str, Any]:
    entries = int(stat["selected_finite_entries"])
    mean = stat["sum"] / entries if entries else None
    variance = stat["sum2"] / entries - mean * mean if mean is not None else None
    return {
        "selected_finite_entries": entries,
        "entries_in_tau_bins": int(stat["entries_in_tau_bins"]),
        "min": stat["min"],
        "max": stat["max"],
        "mean": mean,
        "rms": math.sqrt(max(variance, 0.0)) if variance is not None else None,
        "tau_min": stat["tau_min"],
        "tau_max": stat["tau_max"],
        "fraction_in_unit_interval": stat["in_unit_interval"] / entries if entries else None,
        "fraction_tau_in_frozen_bins": stat["tau_in_frozen_bins"] / entries if entries else None,
    }


def branch_semantics_status(branch: str, data_stat: dict[str, Any], mc_stat: dict[str, Any]) -> dict[str, str]:
    name = branch.lower()
    reasons: list[str] = []
    if name.startswith("n") or "hadrons" in name:
        reasons.append("count_like_branch")
    if "corr" in name or "inverse" in name:
        reasons.append("corrected_or_inverse_branch_not_raw_physics_thrust")
    if "missp" in name:
        reasons.append("missing_momentum_variant_requires_new_observable_definition")
    if "charged" in name or "neutral" in name:
        reasons.append("restricted_component_observable_requires_new_particle_level_definition")
    for sample, stat in (("data", data_stat), ("mc", mc_stat)):
        fraction = stat.get("fraction_in_unit_interval")
        if fraction is not None and fraction < 0.99:
            reasons.append(f"{sample}_not_predominantly_in_unit_interval")
    if reasons:
        return {
            "branch_semantics_status": "semantics_not_measurement_ready",
            "branch_semantics_reason": "; ".join(sorted(set(reasons))),
        }
    return {
        "branch_semantics_status": "thrust_like_detector_branch_unapproved",
        "branch_semantics_reason": (
            "Values are thrust-scale detector quantities, but archive semantics and particle-level "
            "definition still require a future fully specified Phase 1 addendum/review."
        ),
    }


def detector_gate_status(comparisons: dict[str, Any]) -> str:
    for partition in REQUIRED_PARTITIONS:
        item = comparisons[partition]
        if item.get("status") != "pass_predeclared_detector_gate":
            return "support_failed_detector_alarm"
        if item["chi2_ndf"] > 3.0 or item["p_value"] < 0.05 or item["max_abs_pull"] > 5.0:
            return "support_failed_detector_alarm"
    return "support_passed"


def candidate_status(detector_status: str, semantics_status: str) -> str:
    if detector_status != "support_passed":
        return "support_failed_detector_alarm"
    if semantics_status == "semantics_not_measurement_ready":
        return "support_only_semantics_not_measurement_ready"
    return "support_only_detector_gate_passed_requires_new_phase1_addendum"


def tau_counts(values: np.ndarray, selected: np.ndarray) -> np.ndarray:
    tau = 1.0 - values
    finite = selected & np.isfinite(values)
    return hist_counts(tau, TAU_BINS, finite)


def run_scan(candidates: list[str]) -> dict[str, Any]:
    data_counts = {
        branch: {partition: empty_counts() for partition in DIAGNOSTIC_PARTITIONS}
        for branch in candidates
    }
    mc_counts = {branch: empty_counts() for branch in candidates}
    range_stats = {
        sample: {branch: make_range_stat() for branch in candidates}
        for sample in ("data", "mc")
    }
    partition_entries = {
        "data": {branch: {partition: 0 for partition in DIAGNOSTIC_PARTITIONS} for branch in candidates},
        "mc": {branch: {"mc_reference": 0} for branch in candidates},
    }
    total_records = {"data": 0, "mc": 0}
    total_entries = {"data": 0, "mc": 0}

    read_branches = sorted({"Energy", "year", "passesAll", *candidates})
    records = discover_records()
    for record in records:
        sample = record["sample_type"]
        if sample not in total_records:
            continue
        total_records[sample] += 1
        with uproot.open(record["path"]) as root_file:
            tree = root_file["t"]
            branches = [branch for branch in read_branches if branch in tree.keys()]
            for batch in tree.iterate(branches, step_size="100 MB", library="ak"):
                total_entries[sample] += len(batch)
                energy = np.round(scalar_array(batch, "Energy"), 6)
                years = scalar_array(batch, "year").astype(np.int64)
                partitions = partition_masks(years, scan_groups_array(energy))
                passes_all = bool_array(batch, "passesAll")
                for branch in candidates:
                    if branch not in batch.fields:
                        continue
                    values = np.asarray(ak.to_numpy(batch[branch]), dtype=np.float64)
                    selected = passes_all & np.isfinite(values) & np.isfinite(energy)
                    update_range_stat(range_stats[sample][branch], values, selected)
                    if sample == "data":
                        for partition in DIAGNOSTIC_PARTITIONS:
                            selected_partition = selected & partitions[partition]
                            data_counts[branch][partition] += tau_counts(values, selected_partition)
                            partition_entries["data"][branch][partition] += int(np.count_nonzero(selected_partition))
                    else:
                        mc_counts[branch] += tau_counts(values, selected)
                        partition_entries["mc"][branch]["mc_reference"] += int(np.count_nonzero(selected))

    candidates_payload = []
    for branch in candidates:
        comparisons = {
            partition: comparison_stats(data_counts[branch][partition], mc_counts[branch])
            for partition in DIAGNOSTIC_PARTITIONS
        }
        data_stat = finalize_range_stat(range_stats["data"][branch])
        mc_stat = finalize_range_stat(range_stats["mc"][branch])
        semantics = branch_semantics_status(branch, data_stat, mc_stat)
        detector_status = detector_gate_status(comparisons)
        support_status = candidate_status(detector_status, semantics["branch_semantics_status"])
        candidates_payload.append(
            {
                "candidate_id": f"d22_support_scan_{branch}",
                "branch": branch,
                "candidate_class": "thrust_distribution",
                "observable_diagnostic": f"tau = 1 - {branch}",
                "measurement_definition_status": "requires_new_phase1_addendum",
                "approved_for_phase4a": False,
                "event_shape_measurement_approved": False,
                "uses_current_d19_path": False,
                "diagnostic_branch_matches_current_d19_branch": branch == "Thrust",
                "d19_direct_revival_status": "blocked_direct_d19_revival" if branch == "Thrust" else "not_direct_d19_path",
                "predeclared_before_4b_residuals": True,
                "no_tuning_status": "attested_no_residual_tuning",
                "data_provenance": "measured_from_archived_data",
                "mc_provenance": "measured_from_MC",
                "branch_semantics_status": semantics["branch_semantics_status"],
                "branch_semantics_reason": semantics["branch_semantics_reason"],
                "detector_support_status": detector_status,
                "support_status": support_status,
                "support_gate": "pass only if peak and 1994_near_peak have chi2/ndf <= 3, p >= 0.05, and max_abs_pull <= 5",
                "partitions_required_for_support": list(REQUIRED_PARTITIONS),
                "partition_entry_counts": {
                    "data": partition_entries["data"][branch],
                    "mc": partition_entries["mc"][branch],
                },
                "range_diagnostics": {
                    "data_after_stored_passesAll": data_stat,
                    "mc_after_stored_passesAll": mc_stat,
                },
                "comparisons": comparisons,
                "source_targets": SOURCE_TARGETS,
            }
        )

    return {
        "total_records": total_records,
        "total_tree_entries": total_entries,
        "candidates": candidates_payload,
    }


def fmt(value: Any) -> str:
    if value is None:
        return "n/a"
    if isinstance(value, bool):
        return str(value)
    if isinstance(value, int):
        return f"{value:,}"
    if isinstance(value, float):
        if value == 0.0:
            return "0"
        if abs(value) < 1.0e-3 or abs(value) >= 1.0e4:
            return f"{value:.4e}"
        return f"{value:.4g}"
    return str(value)


def markdown_table(headers: list[str], rows: list[list[Any]]) -> str:
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join(["---"] * len(headers)) + " |",
    ]
    for row in rows:
        lines.append("| " + " | ".join(fmt(item) for item in row) + " |")
    return "\n".join(lines)


def write_markdown(payload: dict[str, Any]) -> None:
    d19_rows = [
        [row["partition"], row["status"], row["chi2_ndf"], row["p_value"], row["max_abs_pull"]]
        for row in payload["d19_failure_summary"]
    ]
    summary_rows = []
    for candidate in payload["candidates"]:
        peak = candidate["comparisons"]["peak"]
        near_1994 = candidate["comparisons"]["1994_near_peak"]
        summary_rows.append(
            [
                candidate["branch"],
                candidate["branch_semantics_status"],
                candidate["detector_support_status"],
                candidate["support_status"],
                peak.get("chi2_ndf"),
                peak.get("p_value"),
                peak.get("max_abs_pull"),
                near_1994.get("chi2_ndf"),
                near_1994.get("p_value"),
                near_1994.get("max_abs_pull"),
            ]
        )

    range_rows = [
        [
            candidate["branch"],
            candidate["range_diagnostics"]["data_after_stored_passesAll"]["min"],
            candidate["range_diagnostics"]["data_after_stored_passesAll"]["max"],
            candidate["range_diagnostics"]["data_after_stored_passesAll"]["fraction_in_unit_interval"],
            candidate["range_diagnostics"]["mc_after_stored_passesAll"]["min"],
            candidate["range_diagnostics"]["mc_after_stored_passesAll"]["max"],
            candidate["range_diagnostics"]["mc_after_stored_passesAll"]["fraction_in_unit_interval"],
        ]
        for candidate in payload["candidates"]
    ]

    passing = [
        candidate["branch"]
        for candidate in payload["candidates"]
        if candidate["detector_support_status"] == "support_passed"
    ]
    lines = [
        "# D22 Replacement Event-Shape Support Scan",
        "",
        "This artifact is support-only. It does not select, tune, or approve a replacement event-shape measurement. It does not authorize Phase 4a, Phase 4b, Phase 4c, alpha-s, the human gate, full unblinding, or final results.",
        "",
        f"Created UTC: `{payload['created_utc']}`. Timestamp label: `{payload['timestamp_label']}`.",
        "",
        "The scan uses the frozen D19 tau bins, the stored `passesAll` support selection, and the predeclared detector-level branch inventory. Phase 4b 10 percent residuals were not read or used to choose branches, binning, selections, covariances, fit ranges, or systematics.",
        "",
        "## Guard Status",
        "",
        "The required event-shape guard remains `approved_for_phase4a=false`; all other authorization guards remain false as listed below.",
        "",
        markdown_table(
            ["Guard", "Value"],
            [[key, value] for key, value in payload["guard_flags"].items()],
        ),
        "",
        "## Preserved D19 Failure Numbers",
        "",
        "These numbers are copied exactly from `phase3_selection/outputs/phase3_regression_d19_status_from_4a.json`.",
        "",
        markdown_table(["Partition", "Status", "chi2/ndf", "p-value", "max pull"], d19_rows),
        "",
        "## Candidate Support Outcomes",
        "",
        markdown_table(
            [
                "Branch",
                "Semantics",
                "Detector support",
                "Support status",
                "Peak chi2/ndf",
                "Peak p",
                "Peak max pull",
                "1994 chi2/ndf",
                "1994 p",
                "1994 max pull",
            ],
            summary_rows,
        ),
        "",
        "Detector support passes only when both `peak` and `1994_near_peak` satisfy chi2/ndf <= 3, p >= 0.05, and max single pull <= 5. Branch semantics remain a separate guard: count-like, corrected/inverse, missing-momentum, charged-only, or neutral-only branches are reported as `semantics_not_measurement_ready` rather than as approved observables.",
        "",
        "Detector-level support gate passing branches: "
        + (", ".join(f"`{branch}`" for branch in passing) if passing else "none")
        + ". Even a passing branch remains support-only and requires a future fully specified Phase 1 addendum and review before any Phase 4 use.",
        "",
        "## Branch Range Diagnostics",
        "",
        markdown_table(
            [
                "Branch",
                "Data min",
                "Data max",
                "Data unit frac",
                "MC min",
                "MC max",
                "MC unit frac",
            ],
            range_rows,
        ),
        "",
        "## Machine-Readable Output",
        "",
        f"- `{JSON_OUT}`",
        "",
    ]
    MD_OUT.write_text("\n".join(lines))
    log.info("Wrote %s", MD_OUT)


def build_payload() -> dict[str, Any]:
    now = created_utc()
    inventory = inventory_candidates()
    d19 = read_json(OUT / "phase3_regression_d19_status_from_4a.json")
    scan = run_scan(inventory["candidate_branches"])
    return {
        "created_utc": now,
        "timestamp_label": TIMESTAMP_LABEL,
        "scope": "Phase 3 D22 support-only detector-level scan across predeclared replacement event-shape branch inventory",
        "scope_source": "phase1_strategy/outputs/STRATEGY_SCOPE_REOPEN_20260524T.md",
        "plan": str(OUT / f"PHASE3_D22_SUPPORT_SCAN_PLAN_{TIMESTAMP_LABEL}.md"),
        "d22_status": "support_only_requires_new_phase1_addendum",
        "measurement_definition_status": "requires_new_phase1_addendum",
        "guard_flags": GUARD_FLAGS,
        **GUARD_FLAGS,
        "uses_current_d19_path_as_measurement": False,
        "uses_current_d19_path": False,
        "predeclared_before_4b_residuals": True,
        "no_tuning_status": "attested_no_residual_tuning",
        "no_tuning_attestation": (
            "Phase 4b 10 percent residuals were not read or used to choose branches, binning, "
            "selections, covariances, fit ranges, systematics, or support thresholds."
        ),
        "phase4b_residuals_used_for_choices": False,
        "tau_bins": TAU_BINS.tolist(),
        "binning_source": "Frozen D19 tau bins from phase3_regression_from_4a.py",
        "selection_source": "stored passesAll used for support diagnostics only",
        "data_provenance": "measured_from_archived_data",
        "mc_provenance": "measured_from_MC",
        "source_targets": SOURCE_TARGETS,
        "branch_inventory": inventory,
        "d19_status": d19["d19_status"],
        "d19_failure_summary_present": True,
        "d19_failure_summary": d19_failure_summary(d19),
        "support_gate": {
            "required_partitions": list(REQUIRED_PARTITIONS),
            "chi2_ndf_max": 3.0,
            "p_value_min": 0.05,
            "max_abs_pull_max": 5.0,
            "approval_consequence": (
                "No approval consequence. Passing support remains support-only until a future fully "
                "specified Phase 1 addendum and review approve a measurement."
            ),
        },
        "total_records": scan["total_records"],
        "total_tree_entries": scan["total_tree_entries"],
        "candidates": scan["candidates"],
    }


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    append_log(SESSION_LOG, "\n## Execution\n\n- Running support scan script.")
    payload = build_payload()
    write_json(JSON_OUT, payload)
    write_markdown(payload)
    passing = [
        candidate["branch"]
        for candidate in payload["candidates"]
        if candidate["detector_support_status"] == "support_passed"
    ]
    append_log(
        SESSION_LOG,
        (
            f"- Wrote `{JSON_OUT}` and `{MD_OUT}`. Detector support gate passing branches: "
            f"{', '.join(passing) if passing else 'none'}."
        ),
    )
    append_log(
        EXPERIMENT_LOG,
        (
            f"- Ran D22 support scan and wrote `{JSON_OUT}` plus `{MD_OUT}`. "
            f"Detector support gate passing branches: {', '.join(passing) if passing else 'none'}. "
            "All candidates remain support-only with `approved_for_phase4a=false`."
        ),
    )


if __name__ == "__main__":
    main()
