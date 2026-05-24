from __future__ import annotations

import csv
import json
import logging
import math
import re
from collections import Counter, defaultdict
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import awkward as ak
import numpy as np
import uproot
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
PHASE2_OUT = ROOT / "phase2_exploration" / "outputs"
PHASE3_OUT = ROOT / "phase3_selection" / "outputs"
OUT = PHASE4 / "4a_expected" / "outputs"
RESULTS = OUT / "results"

DIAGNOSTICS_JSON = OUT / "hadronic_period_mapping_diagnostics.json"
DIAGNOSTICS_CSV = OUT / "hadronic_period_mapping_diagnostics.csv"
ARTIFACT = OUT / "HADRONIC_PERIOD_MAPPING.md"

MAX_UNIQUE_EXACT = 5000
MAX_UNIQUE_SAMPLE = 20
RELEVANT_TOKENS = (
    "run",
    "event",
    "period",
    "year",
    "energy",
    "pass",
    "weight",
    "prescale",
    "lumi",
    "lum",
    "scale",
    "isr",
    "trigger",
)


def created_utc() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat()


def clean_json(value: Any) -> Any:
    if isinstance(value, dict):
        return {str(k): clean_json(v) for k, v in value.items()}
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


def read_json(path: Path) -> Any:
    return json.loads(path.read_text())


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(clean_json(payload), indent=2, sort_keys=True) + "\n")
    log.info("Wrote %s", path)


def infer_year(name: str) -> int | None:
    match = re.search(r"(19[0-9]{2})", name)
    return int(match.group(1)) if match else None


def scalar_array(batch: ak.Array, name: str, default: float = math.nan) -> np.ndarray:
    if name not in batch.fields:
        return np.full(len(batch), default, dtype=np.float64)
    return np.asarray(ak.to_numpy(batch[name]), dtype=np.float64)


def bool_array(batch: ak.Array, name: str, default: bool = False) -> np.ndarray:
    if name not in batch.fields:
        return np.full(len(batch), default, dtype=bool)
    return np.asarray(ak.to_numpy(batch[name]), dtype=bool)


def finite_selection_mask(batch: ak.Array) -> np.ndarray:
    mask = bool_array(batch, "passesAll")
    for branch in ("Energy", "Thrust", "nParticle", "nChargedHadrons"):
        if branch in batch.fields:
            mask &= np.isfinite(scalar_array(batch, branch))
    return mask


def three_scan_group(energy: float) -> str:
    if not math.isfinite(energy):
        return "missing_energy"
    if energy < 90.3:
        return "low_scan"
    if energy > 92.1:
        return "high_scan"
    return "peak"


def is_scalar_branch(branch: uproot.behaviors.TBranch.TBranch) -> bool:
    interpretation = str(branch.interpretation)
    typename = str(branch.typename)
    return "AsJagged" not in interpretation and "[]" not in typename


def is_relevant_branch(name: str) -> bool:
    lower = name.lower()
    return any(token in lower for token in RELEVANT_TOKENS)


def update_summary(summary: dict[str, Any], values: np.ndarray, exact_unique: bool) -> None:
    finite = values[np.isfinite(values)]
    summary["entries_seen"] += int(values.size)
    summary["finite_count"] += int(finite.size)
    summary["nonfinite_count"] += int(values.size - finite.size)
    if finite.size:
        local_min = float(np.min(finite))
        local_max = float(np.max(finite))
        summary["min"] = local_min if summary["min"] is None else min(summary["min"], local_min)
        summary["max"] = local_max if summary["max"] is None else max(summary["max"], local_max)
        summary["sum"] += float(np.sum(finite))
        summary["sum_squares"] += float(np.sum(finite * finite))
        if exact_unique and summary["unique_values_truncated"] is False:
            current = summary["unique_values"]
            current.update(float(value) for value in np.unique(finite))
            if len(current) > MAX_UNIQUE_EXACT:
                summary["unique_values"] = set(sorted(current)[:MAX_UNIQUE_SAMPLE])
                summary["unique_values_truncated"] = True


def finalize_summary(name: str, summary: dict[str, Any]) -> dict[str, Any]:
    finite_count = summary["finite_count"]
    mean = summary["sum"] / finite_count if finite_count else None
    variance = None
    if finite_count:
        variance = max(summary["sum_squares"] / finite_count - float(mean) ** 2, 0.0)
    unique_values = sorted(summary["unique_values"])
    return {
        "branch": name,
        "title": summary["title"],
        "typename": summary["typename"],
        "interpretation": summary["interpretation"],
        "relevance": summary["relevance"],
        "entries_seen": summary["entries_seen"],
        "finite_count": finite_count,
        "nonfinite_count": summary["nonfinite_count"],
        "min": summary["min"],
        "max": summary["max"],
        "mean": mean,
        "std": math.sqrt(variance) if variance is not None else None,
        "unique_value_count_exact": None
        if summary["unique_values_truncated"]
        else len(unique_values),
        "unique_values_sample": unique_values[:MAX_UNIQUE_SAMPLE],
        "unique_values_truncated": summary["unique_values_truncated"],
    }


def counter_add(counter: Counter[tuple[Any, ...]], key: tuple[Any, ...], total: int, selected: int, finite: int) -> None:
    counter[(*key, "total")] += total
    counter[(*key, "selected")] += selected
    counter[(*key, "finite_selected")] += finite


def counter_rows(counter: Counter[tuple[Any, ...]], key_names: list[str]) -> list[dict[str, Any]]:
    prefixes = sorted({key[:-1] for key in counter})
    rows = []
    for prefix in prefixes:
        row = {name: value for name, value in zip(key_names, prefix, strict=True)}
        row["total_count"] = int(counter.get((*prefix, "total"), 0))
        row["selected_count"] = int(counter.get((*prefix, "selected"), 0))
        row["finite_selected_count"] = int(counter.get((*prefix, "finite_selected"), 0))
        row["provenance"] = "measured_from_archived_data"
        rows.append(row)
    return rows


def local_data_records() -> list[dict[str, Any]]:
    inventory = read_json(PHASE2_OUT / "sample_inventory.json")
    return [
        record
        for record in inventory["files"]
        if record.get("sample_type") == "data"
        and record.get("root_status") == "ok"
        and "t" in record.get("trees", {})
    ]


def inspect_local_files(records: list[dict[str, Any]]) -> dict[str, Any]:
    file_rows = []
    scalar_metadata_by_file = []
    relevant_metadata_by_file = []
    energy_counter: Counter[tuple[Any, ...]] = Counter()
    file_counter: Counter[tuple[Any, ...]] = Counter()
    year_counter: Counter[tuple[Any, ...]] = Counter()
    scan_counter: Counter[tuple[Any, ...]] = Counter()
    run_counters: dict[str, Counter[tuple[Any, ...]]] = defaultdict(Counter)

    for record in records:
        log.info("Scanning %s", record["name"])
        with uproot.open(record["path"]) as root_file:
            tree = root_file["t"]
            scalar_branches = [name for name in tree.keys() if is_scalar_branch(tree[name])]
            relevant_branches = [name for name in scalar_branches if is_relevant_branch(name)]
            read_branches = sorted(set(scalar_branches) | {"passesAll", "Energy", "Thrust", "nParticle", "nChargedHadrons"})
            run_like = [
                name
                for name in scalar_branches
                if ("run" in name.lower() or "period" in name.lower()) and "nrun" not in name.lower()
            ]
            summaries = {
                name: {
                    "title": str(tree[name].title),
                    "typename": str(tree[name].typename),
                    "interpretation": str(tree[name].interpretation),
                    "relevance": "relevant_to_period_or_denominator_semantics"
                    if is_relevant_branch(name)
                    else "scalar_branch",
                    "entries_seen": 0,
                    "finite_count": 0,
                    "nonfinite_count": 0,
                    "min": None,
                    "max": None,
                    "sum": 0.0,
                    "sum_squares": 0.0,
                    "unique_values": set(),
                    "unique_values_truncated": False,
                }
                for name in scalar_branches
            }

            file_total = 0
            file_selected = 0
            file_finite = 0
            year_from_file = infer_year(record["name"])
            for batch in tree.iterate(read_branches, step_size="100 MB", library="ak"):
                total = len(batch)
                selected = bool_array(batch, "passesAll")
                finite_selected = finite_selection_mask(batch)
                energies = np.round(scalar_array(batch, "Energy"), 6)
                if "year" in batch.fields:
                    years = scalar_array(batch, "year").astype(np.int64)
                else:
                    years = np.full(total, year_from_file or -1, dtype=np.int64)

                file_total += total
                file_selected += int(np.count_nonzero(selected))
                file_finite += int(np.count_nonzero(finite_selected))
                counter_add(file_counter, (record["name"],), total, int(np.count_nonzero(selected)), int(np.count_nonzero(finite_selected)))

                for branch in scalar_branches:
                    values = scalar_array(batch, branch)
                    exact_unique = is_relevant_branch(branch) and "event" not in branch.lower()
                    update_summary(summaries[branch], values, exact_unique)

                for year_value in sorted(set(years.tolist())):
                    mask = years == year_value
                    counter_add(
                        year_counter,
                        (int(year_value),),
                        int(np.count_nonzero(mask)),
                        int(np.count_nonzero(mask & selected)),
                        int(np.count_nonzero(mask & finite_selected)),
                    )

                finite_energy = np.isfinite(energies)
                for year_value, energy_value in sorted(set(zip(years[finite_energy], energies[finite_energy], strict=True))):
                    mask = (years == year_value) & (energies == energy_value)
                    group = three_scan_group(float(energy_value))
                    counter_add(
                        energy_counter,
                        (record["name"], int(year_value), float(energy_value), group),
                        int(np.count_nonzero(mask)),
                        int(np.count_nonzero(mask & selected)),
                        int(np.count_nonzero(mask & finite_selected)),
                    )
                    counter_add(
                        scan_counter,
                        (int(year_value), group),
                        int(np.count_nonzero(mask)),
                        int(np.count_nonzero(mask & selected)),
                        int(np.count_nonzero(mask & finite_selected)),
                    )

                for run_branch in run_like:
                    run_values = scalar_array(batch, run_branch).astype(np.int64)
                    for year_value, run_value in sorted(set(zip(years, run_values, strict=True))):
                        mask = (years == year_value) & (run_values == run_value)
                        counter_add(
                            run_counters[run_branch],
                            (record["name"], int(year_value), int(run_value)),
                            int(np.count_nonzero(mask)),
                            int(np.count_nonzero(mask & selected)),
                            int(np.count_nonzero(mask & finite_selected)),
                        )

            finalized = [finalize_summary(name, summaries[name]) for name in scalar_branches]
            scalar_metadata_by_file.append(
                {
                    "file": record["name"],
                    "entries": int(tree.num_entries),
                    "scalar_branch_count": len(scalar_branches),
                    "scalar_branches": finalized,
                }
            )
            relevant_metadata_by_file.append(
                {
                    "file": record["name"],
                    "relevant_scalar_branches": [item for item in finalized if item["relevance"] != "scalar_branch"],
                    "run_or_period_branches": run_like,
                    "event_identifier_branches": [
                        name for name in scalar_branches if "event" in name.lower() or name.lower() in {"eventno", "event"}
                    ],
                    "denominator_semantics_candidates": [
                        name
                        for name in scalar_branches
                        if any(token in name.lower() for token in ("pass", "weight", "prescale", "lumi", "lum", "scale", "isr"))
                    ],
                }
            )
            file_rows.append(
                {
                    "file": record["name"],
                    "path": record["path"],
                    "entries": int(tree.num_entries),
                    "selected_count": int(file_selected),
                    "finite_selected_count": int(file_finite),
                    "selection": "stored passesAll; finite_selected additionally requires finite Energy/Thrust/nParticle/nChargedHadrons when present",
                    "year_from_filename": year_from_file,
                    "provenance": "measured_from_archived_data",
                }
            )

    run_rows = []
    for branch_name, counter in run_counters.items():
        rows = counter_rows(counter, ["file", "year", "run_or_period_value"])
        run_rows.append(
            {
                "branch": branch_name,
                "groups": rows,
                "group_count": len(rows),
                "provenance": "measured_from_archived_data",
            }
        )

    return {
        "file_rows": file_rows,
        "scalar_branch_metadata_by_file": scalar_metadata_by_file,
        "relevant_branch_metadata_by_file": relevant_metadata_by_file,
        "grouping_diagnostics": {
            "by_file": counter_rows(file_counter, ["file"]),
            "by_year": counter_rows(year_counter, ["year"]),
            "by_file_year_energy_scan_group": counter_rows(
                energy_counter,
                ["file", "year", "local_energy_gev", "scan_group"],
            ),
            "by_year_scan_group": counter_rows(scan_counter, ["year", "scan_group"]),
            "by_run_or_period_branch": run_rows,
        },
    }


def nearest_row(year: int, energy: float, rows: list[dict[str, Any]]) -> dict[str, Any] | None:
    candidates = [row for row in rows if int(row["year"]) == int(year)]
    if not candidates:
        return None
    return min(candidates, key=lambda row: abs(float(row["sqrt_s_gev"]) - energy))


def aggregate_assignments(
    local_energy_rows: list[dict[str, Any]],
    table4_rows: list[dict[str, Any]],
    table21_rows: list[dict[str, Any]],
) -> dict[str, Any]:
    table4_assignments = []
    table4_totals: dict[str, dict[str, Any]] = {}
    many_to_one: dict[str, set[str]] = defaultdict(set)
    for row in local_energy_rows:
        table4 = nearest_row(int(row["year"]), float(row["local_energy_gev"]), table4_rows)
        if table4 is None:
            continue
        row_id = f"{table4['year']}:{table4['name']}"
        residual = float(row["local_energy_gev"]) - float(table4["sqrt_s_gev"])
        table4_assignments.append(
            {
                "file": row["file"],
                "year": row["year"],
                "local_energy_gev": row["local_energy_gev"],
                "scan_group": row["scan_group"],
                "selected_count": row["selected_count"],
                "finite_selected_count": row["finite_selected_count"],
                "nearest_table4_row_id": row_id,
                "nearest_table4_name": table4["name"],
                "nearest_table4_sqrt_s_gev": table4["sqrt_s_gev"],
                "residual_local_minus_table4_gev": residual,
                "published_luminosity_nb_inv": table4["luminosity_nb_inv"],
                "published_luminosity_status": table4["luminosity_status"],
                "provenance": "measured_from_archived_data_plus_published_external_input",
            }
        )
        many_to_one[row_id].add(f"{row['file']}:{row['local_energy_gev']:.6f}")
        if row_id not in table4_totals:
            table4_totals[row_id] = {
                "row_id": row_id,
                "year": table4["year"],
                "name": table4["name"],
                "sqrt_s_gev": table4["sqrt_s_gev"],
                "luminosity_nb_inv": table4["luminosity_nb_inv"],
                "luminosity_status": table4["luminosity_status"],
                "stat_error_per_mil": table4.get("stat_error_per_mil"),
                "selected_count": 0,
                "finite_selected_count": 0,
                "total_count": 0,
                "local_energy_values": set(),
                "files": set(),
                "max_abs_residual_gev": 0.0,
            }
        total = table4_totals[row_id]
        total["selected_count"] += int(row["selected_count"])
        total["finite_selected_count"] += int(row["finite_selected_count"])
        total["total_count"] += int(row["total_count"])
        total["local_energy_values"].add(float(row["local_energy_gev"]))
        total["files"].add(str(row["file"]))
        total["max_abs_residual_gev"] = max(total["max_abs_residual_gev"], abs(residual))

    table4_summary_rows = []
    for row_id, item in sorted(table4_totals.items()):
        table21 = nearest_row(int(item["year"]), float(item["sqrt_s_gev"]), table21_rows)
        table21_match = None
        if table21 is not None and abs(float(table21["sqrt_s_gev"]) - float(item["sqrt_s_gev"])) <= 0.02:
            table21_match = table21
        output = {
            **{key: value for key, value in item.items() if key not in {"local_energy_values", "files"}},
            "local_energy_values": sorted(item["local_energy_values"]),
            "local_energy_value_count": len(item["local_energy_values"]),
            "files": sorted(item["files"]),
            "table21_match": None
            if table21_match is None
            else f"{table21_match['year']}:{table21_match['sqrt_s_gev']:.3f}",
            "table21_sigma_had_nb": None if table21_match is None else table21_match["sigma_had_nb"],
            "table21_ratio_only_due_luminosity": None
            if table21_match is None
            else bool(table21_match.get("ratio_only_due_luminosity")),
            "validation_category": validation_category(item, table21_match),
            "provenance": "measured_from_archived_data_plus_published_external_input",
        }
        table4_summary_rows.append(output)

    covered = {row["row_id"] for row in table4_summary_rows if row["selected_count"] > 0}
    rows_no_local_coverage = [
        f"{row['year']}:{row['name']}"
        for row in table4_rows
        if f"{row['year']}:{row['name']}" not in covered
    ]
    table21_rows_no_local_coverage = []
    for row in table21_rows:
        table4 = nearest_row(int(row["year"]), float(row["sqrt_s_gev"]), table4_rows)
        if table4 is None:
            table21_rows_no_local_coverage.append(f"{row['year']}:{row['sqrt_s_gev']:.3f}")
            continue
        if f"{table4['year']}:{table4['name']}" not in covered:
            table21_rows_no_local_coverage.append(f"{row['year']}:{row['sqrt_s_gev']:.3f}")

    return {
        "table4_assignment_rows": table4_assignments,
        "table4_aggregated_rows": table4_summary_rows,
        "many_to_one_assignments": [
            {
                "table4_row_id": key,
                "local_groups_assigned": sorted(values),
                "local_group_count": len(values),
                "status": "many_to_one" if len(values) > 1 else "one_to_one_or_single_cluster",
            }
            for key, values in sorted(many_to_one.items())
        ],
        "table4_rows_with_no_local_coverage": rows_no_local_coverage,
        "table21_rows_with_no_local_coverage": table21_rows_no_local_coverage,
    }


def validation_category(table4_like_row: dict[str, Any], table21: dict[str, Any] | None) -> str:
    if table21 is None:
        return "no_table21_reference"
    if table4_like_row.get("selected_count", 0) <= 0:
        return "no_archived_selected_yield"
    if table21.get("ratio_only_due_luminosity"):
        return "diagnostic_only_table21_ratio_only_due_luminosity"
    if table4_like_row.get("luminosity_status") != "measured":
        return "diagnostic_only_table4_indicative_from_selected_hadrons"
    return "independent_absolute_validation"


def archive_fraction_rows(aggregated_rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows = []
    for row in aggregated_rows:
        sigma = row.get("table21_sigma_had_nb")
        luminosity = row.get("luminosity_nb_inv")
        selected = int(row.get("selected_count", 0))
        if sigma is None or luminosity is None or selected <= 0:
            continue
        denominator = float(luminosity) * float(sigma)
        fraction = selected / denominator if denominator > 0.0 else math.nan
        stat_unc = math.sqrt(selected) / denominator if denominator > 0.0 else math.nan
        rows.append(
            {
                "row_id": row["row_id"],
                "year": row["year"],
                "table4_name": row["name"],
                "sqrt_s_gev": row["sqrt_s_gev"],
                "scan_group": three_scan_group(float(row["sqrt_s_gev"])),
                "selected_count": selected,
                "luminosity_nb_inv": luminosity,
                "table21_sigma_had_nb": sigma,
                "diagnostic_implied_archive_fraction_from_external_reference": fraction,
                "stat_uncertainty_from_selected_count_only": stat_unc,
                "validation_category": row["validation_category"],
                "anti_tautology_status": "published_sigma_used_only_as_external_reference_not_correction",
                "provenance": "measured_from_archived_data_plus_published_external_input",
            }
        )
    return rows


def summarize_fraction_spread(rows: list[dict[str, Any]]) -> dict[str, Any]:
    independent = [row for row in rows if row["validation_category"] == "independent_absolute_validation"]

    def summarize(group_rows: list[dict[str, Any]]) -> dict[str, Any]:
        values = [
            float(row["diagnostic_implied_archive_fraction_from_external_reference"])
            for row in group_rows
            if math.isfinite(float(row["diagnostic_implied_archive_fraction_from_external_reference"]))
        ]
        if not values:
            return {"count": 0, "mean": None, "std": None, "coefficient_of_variation": None}
        mean = sum(values) / len(values)
        std = math.sqrt(sum((value - mean) ** 2 for value in values) / len(values))
        return {
            "count": len(values),
            "mean": mean,
            "std": std,
            "coefficient_of_variation": std / mean if mean else None,
        }

    by_year = {}
    by_scan_group = {}
    for year in sorted({row["year"] for row in independent}):
        by_year[str(year)] = summarize([row for row in independent if row["year"] == year])
    for group in ("low_scan", "peak", "high_scan"):
        by_scan_group[group] = summarize([row for row in independent if row["scan_group"] == group])
    global_summary = summarize(independent)

    hypotheses = []
    for group, item in by_scan_group.items():
        cv = item["coefficient_of_variation"]
        if item["count"] >= 2 and cv is not None and cv < 0.05:
            hypotheses.append(
                {
                    "scope": f"scan_group:{group}",
                    "hypothesis": "approximately_constant_diagnostic_archive_fraction",
                    "status": "requires_source_validation_not_a_correction",
                    "coefficient_of_variation": cv,
                }
            )
    if not hypotheses:
        hypotheses.append(
            {
                "scope": "independent_rows",
                "hypothesis": "no_constant_archive_fraction_supported",
                "status": "spread_too_large_or_groups_too_sparse",
                "global_coefficient_of_variation": global_summary["coefficient_of_variation"],
            }
        )
    return {
        "independent_rows": len(independent),
        "global": global_summary,
        "by_year": by_year,
        "by_scan_group": by_scan_group,
        "hypotheses": hypotheses,
    }


def scan_group_compatibility(rows: list[dict[str, Any]]) -> dict[str, Any]:
    independent = [row for row in rows if row["validation_category"] == "independent_absolute_validation"]
    grouped = []
    for group in ("low_scan", "peak", "high_scan"):
        members = [row for row in independent if row["scan_group"] == group]
        if not members:
            continue
        selected = sum(int(row["selected_count"]) for row in members)
        denominator = sum(float(row["luminosity_nb_inv"]) * float(row["table21_sigma_had_nb"]) for row in members)
        grouped.append(
            {
                "scan_group": group,
                "rows": len(members),
                "selected_count": selected,
                "diagnostic_implied_archive_fraction_from_external_reference": selected / denominator if denominator else None,
                "status": "diagnostic_only_not_aggregation_for_fit",
            }
        )
    exact_values = [
        float(row["diagnostic_implied_archive_fraction_from_external_reference"])
        for row in independent
    ]
    grouped_values = [
        float(row["diagnostic_implied_archive_fraction_from_external_reference"])
        for row in grouped
        if row["diagnostic_implied_archive_fraction_from_external_reference"] is not None
    ]
    exact_spread = max(exact_values) - min(exact_values) if exact_values else None
    grouped_spread = max(grouped_values) - min(grouped_values) if grouped_values else None
    return {
        "three_scan_group_rows": grouped,
        "exact_row_fraction_range": exact_spread,
        "three_scan_group_fraction_range": grouped_spread,
        "aggregation_improves_compatibility": (
            grouped_spread is not None and exact_spread is not None and grouped_spread < exact_spread
        ),
        "interpretation": (
            "Three-scan aggregation reduces the diagnostic fraction range but remains a diagnostic only; "
            "it cannot replace period-level luminosity, correction, or covariance inputs."
        ),
    }


def write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    columns = [
        "row_id",
        "year",
        "table4_name",
        "sqrt_s_gev",
        "scan_group",
        "selected_count",
        "luminosity_nb_inv",
        "table21_sigma_had_nb",
        "diagnostic_implied_archive_fraction_from_external_reference",
        "stat_uncertainty_from_selected_count_only",
        "validation_category",
        "anti_tautology_status",
    ]
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({column: row.get(column) for column in columns})
    log.info("Wrote %s", path)


def md_table(headers: list[str], rows: list[list[Any]]) -> str:
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join(["---"] * len(headers)) + " |",
    ]
    lines.extend("| " + " | ".join(str(item) for item in row) + " |" for row in rows)
    return "\n".join(lines)


def write_artifact(payload: dict[str, Any]) -> None:
    relevant_rows = []
    for item in payload["local_file_diagnostics"]["relevant_branch_metadata_by_file"]:
        branch_names = [branch["branch"] for branch in item["relevant_scalar_branches"]]
        relevant_rows.append(
            [
                item["file"],
                ", ".join(branch_names) if branch_names else "none",
                ", ".join(item["run_or_period_branches"]) if item["run_or_period_branches"] else "none",
                ", ".join(item["denominator_semantics_candidates"]) if item["denominator_semantics_candidates"] else "none",
            ]
        )

    coverage_rows = [
        [
            row["row_id"],
            row["selected_count"],
            row["local_energy_value_count"],
            f"{row['max_abs_residual_gev']:.6f}",
            row["validation_category"],
        ]
        for row in payload["published_mapping"]["table4_aggregated_rows"]
    ]
    fraction_rows = [
        [
            row["row_id"],
            row["scan_group"],
            f"{row['diagnostic_implied_archive_fraction_from_external_reference']:.4f}",
            row["validation_category"],
        ]
        for row in payload["denominator_semantics"]["diagnostic_archive_fraction_rows"]
    ]
    blocker_rows = [[item] for item in payload["branch_status"]["remaining_required_inputs"]]
    hypotheses = payload["denominator_semantics"]["fraction_spread_summary"]["hypotheses"]
    hypothesis_lines = [
        f"- `{item['hypothesis']}` for `{item['scope']}`: {item['status']}."
        for item in hypotheses
    ]
    artifact = f"""# Phase 4a Hadronic Period Mapping Diagnostic

## Summary

This artifact is a non-final diagnostic for the corrected-scope ALEPH
hadronic lineshape preparation branch. It inspects local archived data ROOT
metadata, local energy clustering, ALEPH Table 4 nearest-period assignments,
and denominator/subsampling semantics. It does not quote final `M_Z`,
`Gamma_Z`, `sigma0_had`, local lepton-channel quantities, local `R_l`, local
`Gamma_l`, local `N_nu`, or local `R_l` alpha_s.

The diagnostic conclusion is `{payload["diagnostic_conclusion"]}`. The local
files contain event and run identifiers, but no branch that proves an
ALEPH-publication period label, luminosity denominator, prescale correction,
or archive subsampling fraction. Diagnostic archive fractions inferred from
ALEPH Table 21 are external-reference checks only and are not corrections,
calibrations, or fit inputs.

## Branch Metadata

The scan enumerated scalar `t` tree branches in each local data file and
summarized branch titles, typenames, interpretations, finite counts, ranges,
and small unique-value samples in
`phase4_inference/4a_expected/outputs/hadronic_period_mapping_diagnostics.json`.
The branches relevant to period or denominator semantics are summarized here.

{md_table(["File", "Relevant scalar branches", "Run or period branches", "Denominator candidates"], relevant_rows)}

`RunNo` and `EventNo` are present and usable as local identifiers. The only
energy-period information found in the compact archive is local `Energy`,
filename/year information, and the `year` branch where present. No scalar
branch with luminosity, prescale, or explicit ALEPH Table 4 period semantics
was found.

## Local To Published Mapping

Local energy groups were matched to ALEPH Table 4 using the published year and
nearest published centre-of-mass energy. This is the same external-input
direction as the existing hadronic continuation: local counts are assigned to
published periods, but no luminosity is derived from counts.

{md_table(["Table 4 row", "Selected", "Local energies", "Max residual GeV", "Category"], coverage_rows)}

Rows with no local coverage remain explicit in the JSON output under
`table4_rows_with_no_local_coverage` and `table21_rows_with_no_local_coverage`.
Many-to-one assignments are common because several local `Energy` values
cluster around one published Table 4 row, especially in scan files. This
supports using local energy clustering as diagnostic metadata, but it does not
supply reviewed run-period boundaries or covariance.

## Denominator Semantics

For independent rows with archived selected counts and ALEPH Table 21 hadronic
cross sections, the script computes
`diagnostic_implied_archive_fraction_from_external_reference =
N_selected / (L_Table4 * sigma_Table21)`. This quantity is deliberately named
as an archive-fraction diagnostic from an external reference. It is not a
correction, not a calibration, and not a fit input.

{md_table(["Row", "Scan group", "Diagnostic archive fraction", "Category"], fraction_rows)}

The spread summary is serialized by year and scan group. The global
coefficient of variation for independent rows is
`{payload["denominator_semantics"]["fraction_spread_summary"]["global"]["coefficient_of_variation"]}`.

{chr(10).join(hypothesis_lines)}

Three-scan aggregation is also serialized. It can reduce row-to-row scatter
for visualization, but it cannot replace period-level luminosity, correction,
or covariance inputs.

## Figure

![Diagnostic implied archive fraction for local ALEPH hadronic aftercut rows. The points show `N_selected / (L_Table4 * sigma_Table21)` for Table 21-matched rows, with uncertainties from selected-count statistics only; ALEPH Table 21 is used only as an external reference. The large row-to-row spread and sparse group-level stability mean the inferred fractions remain denominator/subsampling hypotheses requiring source validation, not corrections.](figures/hadronic_period_mapping_archive_fraction.pdf){{#fig:hadronic-period-mapping}}

## Machine-Readable Outputs

- `phase4_inference/4a_expected/outputs/hadronic_period_mapping_diagnostics.json`
- `phase4_inference/4a_expected/outputs/hadronic_period_mapping_diagnostics.csv`
- `phase4_inference/4a_expected/outputs/figures/hadronic_period_mapping_archive_fraction.pdf`
- `phase4_inference/4a_expected/outputs/figures/hadronic_period_mapping_archive_fraction.png`

## Remaining Blockers

{md_table(["Blocker"], blocker_rows)}

Additional blockers remain: source validation of any archive fraction or
subsampling hypothesis, reviewed run-period boundaries, active beam-energy and
luminosity covariance, local correction applicability, source-specific
background inputs, off-peak acceptance, and an ISR-convoluted Breit-Wigner
implementation. D19 thrust remains `unsupported_downscope_required` and is not
revived by this diagnostic.

## Reproduction

```bash
pixi run p4a-hadronic-period-mapping
```
"""
    ARTIFACT.write_text(artifact)
    log.info("Wrote %s", ARTIFACT)


def build_payload() -> dict[str, Any]:
    records = local_data_records()
    local = inspect_local_files(records)
    table4_rows = ALEPH_EP_99_104_INPUTS["tables"]["table4_data_sample"]
    table21_rows = ALEPH_EP_99_104_INPUTS["tables"]["table21_cross_sections_local_years"]["rows"]
    mapping = aggregate_assignments(
        local["grouping_diagnostics"]["by_file_year_energy_scan_group"],
        table4_rows,
        table21_rows,
    )
    fraction = archive_fraction_rows(mapping["table4_aggregated_rows"])
    fraction_summary = summarize_fraction_spread(fraction)
    scan_compatibility = scan_group_compatibility(fraction)
    status = read_json(RESULTS / "hadronic_lineshape_status.json")
    conclusion = "local_files_lack_explicit_period_or_denominator_semantics"
    if fraction_summary["hypotheses"][0]["hypothesis"] == "approximately_constant_diagnostic_archive_fraction":
        conclusion = "possible_groupwise_archive_fraction_hypothesis_requires_source_validation"
    return {
        "created_utc": created_utc(),
        "scope": "non_final_hadronic_period_mapping_and_denominator_semantics_diagnostic",
        "fit_quoted": False,
        "physics_results": {"M_Z": None, "Gamma_Z": None, "sigma0_had": None},
        "anti_tautology_guard": {
            "published_luminosity_use": "external_input_from_ALEPH_Table_4_not_derived_from_counts",
            "published_cross_sections_use": "external_reference_for_diagnostic_archive_fraction_only",
            "archive_fraction_used_as_correction": False,
            "calibration_from_table21": False,
        },
        "diagnostic_conclusion": conclusion,
        "inputs": {
            "sample_inventory": "phase2_exploration/outputs/sample_inventory.json",
            "hadronic_yields": "phase3_selection/outputs/hadronic_yields_corrected_scope.json",
            "hadronic_efficiency_inputs": "phase3_selection/outputs/hadronic_efficiency_inputs_corrected_scope.json",
            "hadronic_lineshape_input_table": "phase4_inference/4a_expected/outputs/hadronic_lineshape_input_table.json",
            "hadronic_applicability": "phase4_inference/4a_expected/outputs/hadronic_applicability_diagnostics.json",
            "published_table4_and_table21": "phase4_inference/src/aleph_ep_99_104_inputs.py",
        },
        "local_file_diagnostics": local,
        "published_mapping": mapping,
        "denominator_semantics": {
            "diagnostic_archive_fraction_rows": fraction,
            "fraction_spread_summary": fraction_summary,
            "three_scan_group_compatibility": scan_compatibility,
            "interpretation": (
                "Diagnostic factors are external-reference hypotheses only. They may indicate local "
                "archive subsampling or denominator effects, but source validation is required before "
                "any correction, calibration, covariance model, or fit input is allowed."
            ),
        },
        "branch_status": {
            "hadronic_lineshape": status["status"],
            "remaining_required_inputs": status["inactive_required_inputs"],
        },
        "figure_captions": {
            "hadronic_period_mapping_archive_fraction": (
                "Diagnostic implied archive fraction for local ALEPH hadronic aftercut rows. "
                "The points show N_selected / (L_Table4 * sigma_Table21) for Table 21-matched "
                "rows, with uncertainties from selected-count statistics only; ALEPH Table 21 is "
                "used only as an external reference. The large row-to-row spread and sparse "
                "group-level stability mean the inferred fractions remain denominator/subsampling "
                "hypotheses requiring source validation, not corrections."
            )
        },
    }


def main() -> None:
    payload = build_payload()
    write_json(DIAGNOSTICS_JSON, payload)
    write_csv(DIAGNOSTICS_CSV, payload["denominator_semantics"]["diagnostic_archive_fraction_rows"])
    write_artifact(payload)


if __name__ == "__main__":
    main()
