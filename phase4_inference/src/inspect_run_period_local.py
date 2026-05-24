from __future__ import annotations

import importlib.util
import json
import logging
import math
import re
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

import numpy as np
import uproot
from rich.logging import RichHandler

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    handlers=[RichHandler(rich_tracebacks=True)],
)
log = logging.getLogger(__name__)

HERE = Path(__file__).resolve().parent
PHASE = HERE.parent
ANALYSIS = PHASE.parent
OUT = PHASE / "input_recovery" / "outputs"
DATA_DIR = Path("/sandbox/work/data")
MC_DIR = Path("/sandbox/work/mc")

CANDIDATE_TERMS = (
    "run",
    "event",
    "year",
    "energy",
    "lumi",
    "period",
    "fill",
    "prescale",
    "sample",
    "sub",
    "weight",
    "process",
    "ismc",
    "pass",
    "trigger",
    "selection",
    "accept",
    "ncharged",
    "nparticle",
)

SCALAR_PASS_BRANCHES = (
    "passesNTupleAfterCut",
    "passesTotalChgEnergyMin",
    "passesNTrkMin",
    "passesSTheta",
    "passesMissP",
    "passesISR",
    "passesWW",
    "passesNeuNch",
    "passesAll",
    "passesLEP1TwoPC",
)

LOCAL_SEMANTIC_BLOCKERS = [
    "No branch or ROOT metadata object names an official ALEPH Table 4 period label.",
    "No local file contains ALEPH Table 4 run boundaries; local RunNo ranges cannot be compared to an official range table.",
    "No branch or ROOT metadata object provides an integrated-luminosity denominator, luminosity block, or per-period luminosity status.",
    "No branch or ROOT metadata object provides prescale, archive sampling fraction, or compact-subsample contract semantics.",
    "Local MC files carry reconstructed Energy metadata only at the local peak value and do not provide off-peak detector-level coverage.",
]


def clean_json(value: Any) -> Any:
    if isinstance(value, dict):
        return {str(k): clean_json(v) for k, v in value.items()}
    if isinstance(value, (list, tuple, set)):
        return [clean_json(v) for v in value]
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


def load_aleph_inputs() -> dict[str, Any]:
    path = HERE / "aleph_ep_99_104_inputs.py"
    spec = importlib.util.spec_from_file_location("aleph_ep_99_104_inputs", path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Could not load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.ALEPH_EP_99_104_INPUTS


def table4_rows(inputs: dict[str, Any]) -> list[dict[str, Any]]:
    rows = []
    for row in inputs["tables"]["table4_data_sample"]:
        key = f"{row['year']}:{row['name']}"
        rows.append({**row, "key": key})
    return rows


def discover_root_files() -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    for kind, root in (("data", DATA_DIR), ("mc", MC_DIR)):
        for path in sorted(root.rglob("*.root")):
            records.append(
                {
                    "kind": kind,
                    "path": str(path),
                    "name": path.name,
                    "size_bytes": path.stat().st_size,
                    "year_hint": infer_year(path.name),
                }
            )
    return records


def infer_year(name: str) -> int | None:
    match = re.search(r"(19[0-9]{2})", name)
    return int(match.group(1)) if match else None


def candidate_branch(name: str) -> bool:
    lower = name.lower()
    return any(term in lower for term in CANDIDATE_TERMS)


def summarize_file_schema(record: dict[str, Any]) -> dict[str, Any]:
    out = {**record, "root_status": "unknown", "keys": [], "trees": {}, "non_tree_objects": []}
    path = Path(record["path"])
    try:
        with uproot.open(path) as root_file:
            out["root_status"] = "ok"
            out["keys"] = [str(key) for key in root_file.keys()]
            classnames = {str(key): str(value) for key, value in root_file.classnames().items()}
            out["classnames"] = classnames
            for key, classname in root_file.classnames().items():
                obj = root_file[key]
                key_name = str(key)
                clean_name = key_name.split(";")[0]
                if not hasattr(obj, "num_entries"):
                    out["non_tree_objects"].append({"key": key_name, "classname": str(classname)})
                    continue
                branches = {}
                for branch_name in obj.keys():
                    branch = obj[branch_name]
                    branches[str(branch_name)] = {
                        "typename": str(getattr(branch, "typename", "")),
                        "title": str(getattr(branch, "title", "")),
                        "interpretation": str(branch.interpretation),
                    }
                candidate_branches = {
                    name: branches[name]
                    for name in sorted(branches)
                    if candidate_branch(name)
                }
                out["trees"][clean_name] = {
                    "key": key_name,
                    "classname": str(classname),
                    "entries": int(obj.num_entries),
                    "num_branches": len(branches),
                    "candidate_branches": candidate_branches,
                    "all_branch_names": sorted(branches),
                }
    except Exception as exc:  # noqa: BLE001
        out["root_status"] = "error"
        out["error"] = str(exc)
    return out


def nearest_table4_row(year: int, energy: float, rows_by_year: dict[int, list[dict[str, Any]]]) -> tuple[str, float] | None:
    candidates = rows_by_year.get(int(year), [])
    if not candidates:
        return None
    best = min(candidates, key=lambda row: abs(float(row["sqrt_s_gev"]) - energy))
    return str(best["key"]), abs(float(best["sqrt_s_gev"]) - energy)


def update_range(current: dict[str, Any], values: np.ndarray, prefix: str) -> None:
    if values.size == 0:
        return
    finite = values[np.isfinite(values)]
    if finite.size == 0:
        return
    min_key = f"{prefix}_min"
    max_key = f"{prefix}_max"
    local_min = float(np.min(finite))
    local_max = float(np.max(finite))
    current[min_key] = local_min if current.get(min_key) is None else min(current[min_key], local_min)
    current[max_key] = local_max if current.get(max_key) is None else max(current[max_key], local_max)


def summarize_t_tree_events(
    record: dict[str, Any],
    rows_by_year: dict[int, list[dict[str, Any]]],
) -> dict[str, Any]:
    path = Path(record["path"])
    summary: dict[str, Any] = {
        "file": record["name"],
        "kind": record["kind"],
        "path": str(path),
        "year_hint": record.get("year_hint"),
        "has_t_tree": False,
        "entries": 0,
        "selected_definition": "passesAll if present, otherwise all t entries",
        "selected_count": 0,
        "run_min": None,
        "run_max": None,
        "year_values": {},
        "energy_min": None,
        "energy_max": None,
        "energy_unique_rounded_count": 0,
        "pass_counts": {},
        "candidate_table4_assignments": {},
        "non_final": True,
    }
    try:
        with uproot.open(path) as root_file:
            if "t" not in root_file:
                return summary
            tree = root_file["t"]
            summary["has_t_tree"] = True
            summary["entries"] = int(tree.num_entries)
            branches = set(tree.keys())
            needed = [name for name in ("RunNo", "year", "Energy", "passesAll") if name in branches]
            needed.extend(
                name
                for name in SCALAR_PASS_BRANCHES
                if name in branches and name not in needed
            )
            if not needed:
                return summary

            run_values: set[int] = set()
            energy_values: Counter[str] = Counter()
            year_counts: Counter[str] = Counter()
            pass_counts: Counter[str] = Counter()
            assignments: dict[str, dict[str, Any]] = defaultdict(
                lambda: {
                    "selected_count": 0,
                    "entry_count": 0,
                    "run_min": None,
                    "run_max": None,
                    "unique_runs": set(),
                    "local_energy_values": set(),
                    "max_abs_energy_residual_gev": 0.0,
                    "files": set(),
                }
            )
            for batch in tree.iterate(needed, step_size="100 MB", library="np"):
                batch_size = len(next(iter(batch.values()))) if batch else 0
                selected = batch.get("passesAll", np.ones(batch_size, dtype=bool)).astype(bool)
                summary["selected_count"] += int(np.count_nonzero(selected))
                for name in needed:
                    if name.startswith("passes"):
                        pass_counts[name] += int(np.count_nonzero(batch[name].astype(bool)))
                if "RunNo" in batch:
                    runs = batch["RunNo"].astype(np.float64, copy=False)
                    update_range(summary, runs, "run")
                    finite_runs = runs[np.isfinite(runs)].astype(np.int64)
                    run_values.update(int(value) for value in np.unique(finite_runs))
                if "year" in batch:
                    years = batch["year"].astype(np.int64, copy=False)
                elif record.get("year_hint") is not None:
                    years = np.full(batch_size, int(record["year_hint"]), dtype=np.int64)
                else:
                    years = np.full(batch_size, -1, dtype=np.int64)
                year_unique, year_unique_counts = np.unique(years, return_counts=True)
                for year_value, count in zip(year_unique, year_unique_counts, strict=True):
                    year_counts[str(int(year_value))] += int(count)
                if "Energy" in batch:
                    energies = batch["Energy"].astype(np.float64, copy=False)
                    update_range(summary, energies, "energy")
                    rounded = np.round(energies, 6)
                    energy_unique, energy_counts_local = np.unique(rounded, return_counts=True)
                    for energy_value, count in zip(energy_unique, energy_counts_local, strict=True):
                        energy_values[f"{float(energy_value):.6f}"] += int(count)
                else:
                    energies = np.full(batch_size, np.nan, dtype=np.float64)

                if record["kind"] != "data" or "Energy" not in batch:
                    continue
                combo = np.stack([years[selected], np.round(energies[selected], 6)], axis=1)
                if combo.size == 0:
                    continue
                unique_combo, combo_counts = np.unique(combo, axis=0, return_counts=True)
                for (year_value, energy_value), count in zip(unique_combo, combo_counts, strict=True):
                    if int(year_value) < 0 or not math.isfinite(float(energy_value)):
                        continue
                    match = nearest_table4_row(int(year_value), float(energy_value), rows_by_year)
                    if match is None:
                        continue
                    table4_key, residual = match
                    item = assignments[table4_key]
                    item["selected_count"] += int(count)
                    item["entry_count"] += int(count)
                    item["local_energy_values"].add(f"{float(energy_value):.6f}")
                    item["max_abs_energy_residual_gev"] = max(
                        float(item["max_abs_energy_residual_gev"]), float(residual)
                    )
                    item["files"].add(record["name"])

                if "RunNo" in batch:
                    for table4_key, item in assignments.items():
                        item["files"].add(record["name"])
                    selected_years = years[selected]
                    selected_energies = np.round(energies[selected], 6)
                    selected_runs = batch["RunNo"][selected].astype(np.float64, copy=False)
                    for year_value, energy_value in np.unique(
                        np.stack([selected_years, selected_energies], axis=1), axis=0
                    ):
                        mask = (selected_years == int(year_value)) & (selected_energies == float(energy_value))
                        match = nearest_table4_row(int(year_value), float(energy_value), rows_by_year)
                        if match is None:
                            continue
                        table4_key, _ = match
                        item = assignments[table4_key]
                        local_runs = selected_runs[mask]
                        finite_runs = local_runs[np.isfinite(local_runs)]
                        if finite_runs.size:
                            run_min = int(np.min(finite_runs))
                            run_max = int(np.max(finite_runs))
                            item["run_min"] = run_min if item["run_min"] is None else min(item["run_min"], run_min)
                            item["run_max"] = run_max if item["run_max"] is None else max(item["run_max"], run_max)
                            item["unique_runs"].update(int(value) for value in np.unique(finite_runs.astype(np.int64)))

            summary["unique_run_count"] = len(run_values)
            summary["year_values"] = dict(sorted(year_counts.items()))
            summary["energy_unique_rounded_count"] = len(energy_values)
            summary["energy_top_values"] = dict(energy_values.most_common(12))
            summary["pass_counts"] = dict(sorted(pass_counts.items()))
            summary["candidate_table4_assignments"] = {
                key: {
                    **{k: v for k, v in value.items() if k not in {"unique_runs", "local_energy_values", "files"}},
                    "unique_run_count": len(value["unique_runs"]),
                    "local_energy_count": len(value["local_energy_values"]),
                    "local_energy_values_sample": sorted(value["local_energy_values"])[:12],
                    "files": sorted(value["files"]),
                    "assignment_method": "nearest same-year ALEPH Table 4 sqrt(s) using local Energy; diagnostic only",
                }
                for key, value in sorted(assignments.items())
            }
    except Exception as exc:  # noqa: BLE001
        summary["error"] = str(exc)
    return summary


def aggregate_candidate_fields(schema_records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    fields: dict[str, dict[str, Any]] = {}
    for record in schema_records:
        for tree_name, tree in record.get("trees", {}).items():
            for branch, meta in tree.get("candidate_branches", {}).items():
                item = fields.setdefault(
                    branch,
                    {
                        "branch": branch,
                        "present_in_files": set(),
                        "present_in_trees": set(),
                        "sample_kinds": set(),
                        "titles": set(),
                        "typenames": set(),
                        "semantic_assessment": "",
                    },
                )
                item["present_in_files"].add(record["name"])
                item["present_in_trees"].add(tree_name)
                item["sample_kinds"].add(record["kind"])
                if meta.get("title"):
                    item["titles"].add(meta["title"])
                if meta.get("typename"):
                    item["typenames"].add(meta["typename"])
    assessments = {
        "RunNo": "Local run identifier. Useful for provenance, but no local or transcribed official ALEPH Table 4 run-boundary table is available, so it does not establish official period labels.",
        "EventNo": "Local event identifier. Useful for deduplication/provenance, but it does not encode period, luminosity, prescale, or archive-fraction semantics.",
        "year": "Local year metadata. It narrows candidate Table 4 rows but does not split same-year periods or define luminosity denominators.",
        "Energy": "Local centre-of-mass energy metadata. It supports nearest-energy candidate matching to transcribed Table 4 rows, but the matching is diagnostic without official run/period boundaries.",
        "particleWeight": "Per-event scalar weight field. Local summaries do not identify it as an archive sampling, luminosity, or prescale correction.",
        "weight": "Per-particle vector weight field. It does not establish event-level period or luminosity semantics.",
        "process": "Local process field is not a usable channel/sample label in prior recovery; observed values do not encode official periods or subsampling.",
        "isMC": "Data/MC flag only. It does not establish period, luminosity, or subsample semantics.",
        "subDir": "Local production/subdirectory code candidate. No local source maps it to official ALEPH periods, luminosity rows, or archive sampling fractions.",
        "bFlag": "Local scalar flag candidate with no recovered source mapping to ALEPH periods, luminosity rows, or subsampling.",
    }
    for branch, item in fields.items():
        if branch in assessments:
            item["semantic_assessment"] = assessments[branch]
        elif branch.startswith("passes"):
            item["semantic_assessment"] = (
                "Local selection flag. It can define selected-event subsets inside the compact archive, "
                "but it does not establish official ALEPH luminosity denominators, period labels, or archive sampling fractions."
            )
        elif "accept" in branch.lower():
            item["semantic_assessment"] = (
                "Local acceptance flag/correction candidate. No recovered source ties it to official Table 4 periods or compact-archive sampling semantics."
            )
        elif branch.lower().startswith("ncharged") or branch == "nParticle":
            item["semantic_assessment"] = (
                "Event-content diagnostic. It supports hadronic-aftercut interpretation but does not provide period/luminosity/subsample semantics."
            )
        else:
            item["semantic_assessment"] = (
                "Candidate local metadata field, but no recovered source establishes official period, luminosity, or subsampling semantics."
            )
    return [
        {
            **item,
            "present_in_files": sorted(item["present_in_files"]),
            "present_in_trees": sorted(item["present_in_trees"]),
            "sample_kinds": sorted(item["sample_kinds"]),
            "titles": sorted(item["titles"])[:12],
            "typenames": sorted(item["typenames"]),
            "establishes_official_period_semantics": False,
            "establishes_luminosity_denominator": False,
            "establishes_prescale_or_archive_fraction": False,
        }
        for item in sorted(fields.values(), key=lambda x: x["branch"].lower())
    ]


def build_table4_matching(
    table4: list[dict[str, Any]],
    event_summaries: list[dict[str, Any]],
) -> dict[str, Any]:
    rows = {
        row["key"]: {
            "table4_key": row["key"],
            "year": row["year"],
            "name": row["name"],
            "sqrt_s_gev": row["sqrt_s_gev"],
            "luminosity_status": row["luminosity_status"],
            "candidate_selected_count": 0,
            "candidate_run_min": None,
            "candidate_run_max": None,
            "candidate_unique_run_count": 0,
            "candidate_local_energy_count": 0,
            "max_abs_energy_residual_gev": None,
            "files": set(),
            "official_run_boundaries_available_locally": False,
            "assignment_status": "no_local_selected_assignment",
        }
        for row in table4
    }
    for summary in event_summaries:
        if summary.get("kind") != "data":
            continue
        for key, assignment in summary.get("candidate_table4_assignments", {}).items():
            if key not in rows:
                continue
            row = rows[key]
            row["candidate_selected_count"] += int(assignment["selected_count"])
            run_min = assignment.get("run_min")
            run_max = assignment.get("run_max")
            if run_min is not None:
                row["candidate_run_min"] = run_min if row["candidate_run_min"] is None else min(row["candidate_run_min"], run_min)
            if run_max is not None:
                row["candidate_run_max"] = run_max if row["candidate_run_max"] is None else max(row["candidate_run_max"], run_max)
            row["candidate_unique_run_count"] += int(assignment["unique_run_count"])
            row["candidate_local_energy_count"] += int(assignment["local_energy_count"])
            residual = float(assignment["max_abs_energy_residual_gev"])
            row["max_abs_energy_residual_gev"] = (
                residual
                if row["max_abs_energy_residual_gev"] is None
                else max(float(row["max_abs_energy_residual_gev"]), residual)
            )
            row["files"].update(assignment["files"])
    for row in rows.values():
        if row["candidate_selected_count"] > 0:
            row["assignment_status"] = "nearest_energy_candidate_only_missing_official_run_boundaries"
        row["files"] = sorted(row["files"])
    assigned = [row for row in rows.values() if row["candidate_selected_count"] > 0]
    unassigned = [row for row in rows.values() if row["candidate_selected_count"] == 0]
    return {
        "method": "Local selected events are grouped by local year and Energy, then assigned to the nearest transcribed ALEPH Table 4 row in that year. This is diagnostic only.",
        "source_for_table4": "phase4_inference/src/aleph_ep_99_104_inputs.py, ALEPH_EP_99_104_INPUTS['tables']['table4_data_sample']",
        "can_match_runno_to_official_boundaries": False,
        "official_run_boundaries_source_available": False,
        "can_match_year_energy_to_candidate_table4_rows": True,
        "candidate_rows_with_local_selected_assignments": len(assigned),
        "table4_rows_without_local_selected_assignment": len(unassigned),
        "rows": list(rows.values()),
    }


def status_from_findings(candidate_fields: list[dict[str, Any]], table4_matching: dict[str, Any]) -> str:
    has_semantic_source = any(
        field["establishes_official_period_semantics"]
        or field["establishes_luminosity_denominator"]
        or field["establishes_prescale_or_archive_fraction"]
        for field in candidate_fields
    )
    if has_semantic_source and table4_matching["can_match_runno_to_official_boundaries"]:
        return "usable_source_found"
    return "local_metadata_insufficient"


def render_markdown(result: dict[str, Any]) -> str:
    table4_rows_render = [
        row for row in result["table4_matching"]["rows"] if row["candidate_selected_count"] > 0
    ]
    files_render = [
        summary for summary in result["event_summaries"] if summary.get("has_t_tree")
    ]
    field_render = [
        field for field in result["candidate_fields"]
        if field["branch"]
        in {
            "RunNo",
            "EventNo",
            "year",
            "Energy",
            "particleWeight",
            "weight",
            "process",
            "isMC",
            "subDir",
            "bFlag",
            "passesAll",
            "passesNTupleAfterCut",
            "passesISR",
            "passesLEP1TwoPC",
        }
    ]
    lines = [
        "# Local Run/Period Metadata Recovery",
        "",
        "## Executive Status",
        "",
        f"`{result['executive_status']}`",
        "",
        "The local ROOT archives contain useful provenance fields, including `RunNo`, `EventNo`, `year`, `Energy`, `passesAll`, data/MC flags, local selection flags, and MC generator/reconstruction trees. They do not contain a source that maps selected hadronic events to official ALEPH Table 4 period labels by run boundaries, nor do they contain luminosity denominators, prescale contracts, or archive sampling-fraction semantics. Nearest-energy matching to the transcribed Table 4 rows is possible as a diagnostic, but it remains candidate-only because the official period-boundary and subsample semantics are absent locally.",
        "",
        "No final cross sections, `M_Z`, `Gamma_Z`, `sigma0_had`, local lepton-channel quantity, local `R_l`, local `N_nu`, local `R_l` alpha_s, or D19 thrust result is derived or quoted here.",
        "",
        "## Source Basis",
        "",
        "| Source | Use |",
        "| --- | --- |",
    ]
    for source in result["source_basis"]:
        lines.append(f"| `{source['path']}` | {source['use']} |")
    lines.extend(
        [
            "",
            "Numeric values in this artifact come from local ROOT metadata under `/sandbox/work/data` and `/sandbox/work/mc`, or from the ALEPH Table 4 transcription in `phase4_inference/src/aleph_ep_99_104_inputs.py`.",
            "",
            "## Inventory",
            "",
            "| File | Kind | t entries | Selected definition | Selected count | Run range | Year values | Energy range GeV | Relevant fields |",
            "| --- | --- | ---: | --- | ---: | --- | --- | --- | --- |",
        ]
    )
    for summary in files_render:
        relevant = []
        schema = next((item for item in result["files"] if item["name"] == summary["file"]), {})
        t_tree = schema.get("trees", {}).get("t", {})
        for branch in ("RunNo", "EventNo", "year", "Energy", "particleWeight", "passesAll", "process", "isMC", "subDir", "bFlag"):
            if branch in t_tree.get("candidate_branches", {}):
                relevant.append(branch)
        run_range = (
            f"{int(summary['run_min'])}-{int(summary['run_max'])}"
            if summary.get("run_min") is not None and summary.get("run_max") is not None
            else "not present"
        )
        energy_range = (
            f"{summary['energy_min']:.6f}-{summary['energy_max']:.6f}"
            if summary.get("energy_min") is not None and summary.get("energy_max") is not None
            else "not present"
        )
        lines.append(
            f"| `{summary['file']}` | {summary['kind']} | {summary['entries']} | {summary['selected_definition']} | {summary['selected_count']} | {run_range} | `{summary['year_values']}` | {energy_range} | {', '.join(relevant) or 'none'} |"
        )
    lines.extend(
        [
            "",
            "The `selected_count` column is a non-final local archive count using `passesAll` where present. It is a diagnostic count only and is not used as a correction, luminosity derivation, or cross-section result.",
            "",
            "## Candidate Metadata Fields",
            "",
            "| Field | Present in | Assessment | Official period? | Luminosity? | Prescale/archive fraction? |",
            "| --- | --- | --- | --- | --- | --- |",
        ]
    )
    for field in field_render:
        present = ", ".join(field["sample_kinds"]) + f"; {len(field['present_in_files'])} files"
        lines.append(
            f"| `{field['branch']}` | {present} | {field['semantic_assessment']} | no | no | no |"
        )
    lines.extend(
        [
            "",
            "## Table 4 Matching Test",
            "",
            f"Matching method: {result['table4_matching']['method']}",
            "",
            "| Table 4 row | Local selected count | Candidate RunNo range | Local energy values | Max residual GeV | Status |",
            "| --- | ---: | --- | ---: | ---: | --- |",
        ]
    )
    for row in table4_rows_render:
        run_range = (
            f"{row['candidate_run_min']}-{row['candidate_run_max']}"
            if row["candidate_run_min"] is not None and row["candidate_run_max"] is not None
            else "not present"
        )
        residual = (
            f"{row['max_abs_energy_residual_gev']:.6f}"
            if row["max_abs_energy_residual_gev"] is not None
            else "n/a"
        )
        lines.append(
            f"| `{row['table4_key']}` | {row['candidate_selected_count']} | {run_range} | {row['candidate_local_energy_count']} | {residual} | {row['assignment_status']} |"
        )
    lines.extend(
        [
            "",
            "Result: local `year` and `Energy` can be nearest-matched to transcribed ALEPH Table 4 rows for candidate grouping. Local `RunNo` ranges can be reported for those candidate groups. However, no local or transcribed source supplies official ALEPH Table 4 run boundaries, so `RunNo` cannot validate the candidate grouping as official period membership.",
            "",
            "## Subsample And Luminosity Semantics",
            "",
            "| Question | Local answer | Status |",
            "| --- | --- | --- |",
            "| Official period labels in event data? | No branch or object found. | blocker remains |",
            "| Official run ranges for Table 4 rows? | No local boundary table found; transcribed Table 4 has period labels, energies, luminosities, and statuses but not run ranges. | blocker remains |",
            "| Luminosity denominators in local files? | No local luminosity branch/object found. Published luminosities remain external inputs only. | blocker remains |",
            "| Prescale/subsample semantics? | No prescale or archive-fraction branch/object found. | blocker remains |",
            "| Archive fraction correction? | Not established. Any count ratio or implied fraction remains diagnostic and must not be used as a correction. | blocker remains |",
            "| MC sample coverage? | Local MC files are peak-only by reconstructed `Energy`; no off-peak detector-level MC coverage is present. | blocker remains |",
            "",
            "## Non-Final Diagnostics",
            "",
            "The JSON output contains per-file schemas, relevant branch metadata, local selected counts, candidate Table 4 assignments, local energy residuals, and local `RunNo` ranges. These quantities are provenance diagnostics only. They are not cross sections, correction factors, luminosity estimates, prescale estimates, or archive-fraction corrections.",
            "",
            "## Remaining Blockers",
            "",
        ]
    )
    for blocker in result["blockers"]:
        lines.append(f"- {blocker}")
    lines.extend(
        [
            "",
            "## External Request",
            "",
            result["external_request"],
            "",
            "## Machine-Readable Output",
            "",
            "- `phase4_inference/input_recovery/outputs/run_period_local_metadata.json`",
            "",
            "## Reproduction",
            "",
            "```bash",
            "pixi run p4-run-period-local",
            "```",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    inputs = load_aleph_inputs()
    table4 = table4_rows(inputs)
    rows_by_year: dict[int, list[dict[str, Any]]] = defaultdict(list)
    for row in table4:
        rows_by_year[int(row["year"])].append(row)

    root_files = discover_root_files()
    log.info("Inspecting %s local ROOT files", len(root_files))
    schema_records = [summarize_file_schema(record) for record in root_files]
    log.info("Summarizing t-tree metadata for run/period diagnostics")
    event_summaries = [summarize_t_tree_events(record, rows_by_year) for record in root_files]
    candidate_fields = aggregate_candidate_fields(schema_records)
    table4_matching = build_table4_matching(table4, event_summaries)
    executive_status = status_from_findings(candidate_fields, table4_matching)
    result = {
        "executive_status": executive_status,
        "source_basis": [
            {"path": "prompt.md", "use": "Corrected hadronic-only scope and no-final-result guard."},
            {"path": "AGENTS.md", "use": "Process, pixi, provenance, and anti-circularity rules."},
            {"path": "phase4_inference/CLAUDE.md", "use": "Phase 4 inference and extraction requirements."},
            {"path": "phase4_inference/4a_expected/outputs/HADRONIC_CONTINUATION.md", "use": "Current hadronic lineshape blocker context."},
            {"path": "phase4_inference/4a_expected/outputs/HADRONIC_APPLICABILITY.md", "use": "Prior applicability diagnostic and semantic blockers."},
            {"path": "phase4_inference/4a_expected/outputs/HADRONIC_PERIOD_MAPPING.md", "use": "Prior nearest-energy period-mapping diagnostic."},
            {"path": "phase4_inference/input_recovery/outputs/source_recovery.md", "use": "External source recovery status."},
            {"path": "phase4_inference/input_recovery/outputs/local_recoverability.md", "use": "Prior local archive recoverability scan."},
            {"path": "phase4_inference/input_recovery/outputs/UNBLOCKING_REQUEST.md", "use": "Existing missing-input request."},
            {"path": "phase4_inference/src/aleph_ep_99_104_inputs.py", "use": "Transcribed ALEPH EP 99-104 Table 4 values used for candidate matching."},
            {"path": "COMMITMENTS.md", "use": "Binding anti-circularity and hadronic-branch commitments."},
            {"path": "/sandbox/work/data", "use": "Local ALEPH data ROOT metadata."},
            {"path": "/sandbox/work/mc", "use": "Local ALEPH MC ROOT metadata."},
        ],
        "files": schema_records,
        "event_summaries": event_summaries,
        "candidate_fields": candidate_fields,
        "table4_matching": table4_matching,
        "blockers": LOCAL_SEMANTIC_BLOCKERS,
        "external_request": (
            "Provide an authoritative ALEPH local-archive metadata source that maps local ROOT file names and `RunNo` values to official ALEPH Table 4 period labels and run ranges, including luminosity-row membership for split periods such as 1992 lcal/sical and 1994/1995 peak/pre-scan rows. "
            "The source must also state whether the compact aftercut ROOT files are complete selected samples or sampled/subprescaled archives, and if sampled, provide the official sampling fractions or event-selection contract with uncertainties. "
            "If this source is unavailable, provide official per-period selected hadronic counts, efficiencies, backgrounds, luminosity covariance, beam-energy covariance, and off-peak acceptance corrections sufficient for a non-circular hadronic lineshape fit."
        ),
        "limitations": [
            "The execution interface did not expose the required `model: \"opus\"` subagent override.",
            "No dedicated Read tool was exposed; complete-file local shell reads and pixi-backed scripts were used as fallback.",
            "`rg` is unavailable in this environment, so file discovery used `find` fallbacks.",
            "No LEP corpus/RAG interface was exposed in this session.",
        ],
    }
    result["markdown"] = render_markdown(result)
    json_path = OUT / "run_period_local_metadata.json"
    md_path = OUT / "run_period_local_metadata.md"
    json_path.write_text(json.dumps(clean_json({k: v for k, v in result.items() if k != "markdown"}), indent=2, sort_keys=True) + "\n")
    md_path.write_text(result["markdown"])
    log.info("Wrote %s", json_path)
    log.info("Wrote %s", md_path)


if __name__ == "__main__":
    main()
