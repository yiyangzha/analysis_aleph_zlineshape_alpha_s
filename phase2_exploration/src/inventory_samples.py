from __future__ import annotations

import json
import logging
import math
import multiprocessing
import os
import time
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import awkward as ak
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
OUT = PHASE / "outputs"
DATA_DIR = Path("/sandbox/work/data")
MC_DIR = Path("/sandbox/work/mc")

AUDIT_PATTERNS = (
    "weight",
    "flag",
    "quality",
    "status",
    "truth",
    "true",
    "mc",
    "process",
    "accept",
)
AUDIT_EXACT = {
    "bflag",
    "charge",
    "energy",
    "eventno",
    "highpurity",
    "ismc",
    "artificaccepteffcorrection",
    "misschargedp",
    "misschargedphi",
    "misschargedpt",
    "misschargedtheta",
    "missp",
    "missphi",
    "misspt",
    "misstheta",
    "nchargedhadrons",
    "nchargedhadrons_gt0p4",
    "nchargedhadrons_gt0p4thrust",
    "nchargedhadronshp",
    "nchargedhadronshp_corrected",
    "nparticle",
    "particleweight",
    "pid",
    "process",
    "pwflag",
    "runno",
    "subdir",
    "uniqueid",
    "weight",
    "year",
}
UNIQUE_LIMIT = 512


def clean_json(value: Any) -> Any:
    if isinstance(value, dict):
        return {str(k): clean_json(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [clean_json(v) for v in value]
    if isinstance(value, np.integer):
        return int(value)
    if isinstance(value, np.floating):
        return None if not math.isfinite(float(value)) else float(value)
    if isinstance(value, np.bool_):
        return bool(value)
    if isinstance(value, float):
        return None if not math.isfinite(value) else value
    return value


class BranchAccumulator:
    def __init__(self, name: str, typename: str, interpretation: str) -> None:
        self.name = name
        self.typename = typename
        self.interpretation = interpretation
        self.events_seen = 0
        self.values_seen = 0
        self.finite_values = 0
        self.nan_or_inf_values = 0
        self.nonempty_events = 0
        self.min_value: float | None = None
        self.max_value: float | None = None
        self.sum_value = 0.0
        self.sum2_value = 0.0
        self.min_length: int | None = None
        self.max_length: int | None = None
        self.sum_length = 0
        self.unique_values: Counter[str] = Counter()
        self.unique_overflow = False
        self.numeric = True
        self.errors: list[str] = []

    def update(self, array: ak.Array) -> None:
        self.events_seen += len(array)
        self._update_lengths(array)
        try:
            flat = ak.flatten(array, axis=None)
            values = np.asarray(ak.to_numpy(flat))
        except Exception as exc:  # noqa: BLE001
            self.errors.append(f"flatten/to_numpy failed: {exc}")
            return

        if values.size == 0:
            return
        self.values_seen += int(values.size)

        if not np.issubdtype(values.dtype, np.number):
            self.numeric = False
            self._update_unique(values.astype(str))
            return

        numeric = values.astype(np.float64, copy=False)
        finite = np.isfinite(numeric)
        finite_values = numeric[finite]
        self.finite_values += int(finite_values.size)
        self.nan_or_inf_values += int(numeric.size - finite_values.size)
        if finite_values.size == 0:
            return

        batch_min = float(np.min(finite_values))
        batch_max = float(np.max(finite_values))
        self.min_value = batch_min if self.min_value is None else min(self.min_value, batch_min)
        self.max_value = batch_max if self.max_value is None else max(self.max_value, batch_max)
        self.sum_value += float(np.sum(finite_values))
        self.sum2_value += float(np.sum(finite_values * finite_values))

        lower = self.name.lower()
        is_discrete = np.issubdtype(values.dtype, np.integer) or np.issubdtype(values.dtype, np.bool_)
        is_energy_like = lower in {"energy", "ecms"} or "energy" in lower
        if is_discrete or is_energy_like:
            if is_energy_like:
                unique_source = np.char.mod("%.6g", finite_values)
            else:
                unique_source = finite_values.astype(np.int64).astype(str)
            self._update_unique(unique_source)

    def _update_lengths(self, array: ak.Array) -> None:
        try:
            lengths = np.asarray(ak.to_numpy(ak.num(array, axis=1)), dtype=np.int64)
        except Exception:  # scalar branch
            lengths = np.ones(len(array), dtype=np.int64)
        if lengths.size == 0:
            return
        self.nonempty_events += int(np.count_nonzero(lengths > 0))
        batch_min = int(np.min(lengths))
        batch_max = int(np.max(lengths))
        self.min_length = batch_min if self.min_length is None else min(self.min_length, batch_min)
        self.max_length = batch_max if self.max_length is None else max(self.max_length, batch_max)
        self.sum_length += int(np.sum(lengths))

    def _update_unique(self, values: np.ndarray) -> None:
        if self.unique_overflow:
            return
        self.unique_values.update(str(v) for v in values)
        if len(self.unique_values) > UNIQUE_LIMIT:
            self.unique_values = Counter()
            self.unique_overflow = True

    def as_dict(self) -> dict[str, Any]:
        mean = None
        std = None
        if self.finite_values:
            mean = self.sum_value / self.finite_values
            variance = max(self.sum2_value / self.finite_values - mean * mean, 0.0)
            std = math.sqrt(variance)
        mean_length = self.sum_length / self.events_seen if self.events_seen else None
        unique_values = None
        unique_count = None
        if not self.unique_overflow:
            unique_count = len(self.unique_values)
            unique_values = dict(sorted(self.unique_values.items(), key=lambda item: item[0]))
        return {
            "branch": self.name,
            "typename": self.typename,
            "interpretation": self.interpretation,
            "events_seen": self.events_seen,
            "values_seen": self.values_seen,
            "finite_values": self.finite_values,
            "nan_or_inf_values": self.nan_or_inf_values,
            "nonempty_events": self.nonempty_events,
            "min_length": self.min_length,
            "max_length": self.max_length,
            "mean_length": mean_length,
            "numeric": self.numeric,
            "min": self.min_value,
            "max": self.max_value,
            "mean": mean,
            "std": std,
            "unique_count": unique_count,
            "unique_values": unique_values,
            "unique_overflow": self.unique_overflow,
            "non_trivial": self._non_trivial(unique_count),
            "errors": self.errors,
        }

    def _non_trivial(self, unique_count: int | None) -> bool | None:
        if self.values_seen == 0:
            return None
        if unique_count is not None and unique_count > 0:
            return unique_count > 1
        if self.min_value is not None and self.max_value is not None:
            return not math.isclose(self.min_value, self.max_value, rel_tol=0.0, abs_tol=0.0)
        return None


def is_audit_branch(branch_name: str) -> bool:
    lower = branch_name.lower()
    if lower in AUDIT_EXACT:
        return True
    if lower.startswith("passes"):
        return True
    return any(pattern in lower for pattern in AUDIT_PATTERNS)


def discover_files() -> list[dict[str, Any]]:
    files: list[dict[str, Any]] = []
    for sample_type, directory in (("data", DATA_DIR), ("mc", MC_DIR)):
        for path in sorted(directory.glob("*")):
            files.append(
                {
                    "sample_type": sample_type,
                    "path": str(path),
                    "name": path.name,
                    "is_root": path.suffix == ".root",
                    "size_bytes": path.stat().st_size,
                }
            )
    return files


def branch_info(tree: uproot.behaviors.TBranch.TTree) -> dict[str, dict[str, str]]:
    info: dict[str, dict[str, str]] = {}
    for branch_name in tree.keys():
        branch = tree[branch_name]
        info[branch_name] = {
            "typename": str(getattr(branch, "typename", "")),
            "interpretation": str(branch.interpretation),
            "title": str(getattr(branch, "title", "")),
        }
    return info


def audit_tree_branches(
    tree: uproot.behaviors.TBranch.TTree,
    branches: dict[str, dict[str, str]],
) -> dict[str, Any]:
    audit_names = [name for name in branches if is_audit_branch(name)]
    summaries = {
        name: BranchAccumulator(
            name=name,
            typename=branches[name]["typename"],
            interpretation=branches[name]["interpretation"],
        )
        for name in audit_names
    }
    if not audit_names:
        return {}

    start = time.perf_counter()
    log.debug("Auditing %s candidate branches in tree %s", len(audit_names), tree.name)
    try:
        for batch in tree.iterate(audit_names, step_size="50 MB", library="ak"):
            for name in audit_names:
                summaries[name].update(batch[name])
    except Exception as exc:  # noqa: BLE001
        for summary in summaries.values():
            summary.errors.append(f"tree iterate failed: {exc}")
    elapsed = time.perf_counter() - start
    return {
        "elapsed_seconds": elapsed,
        "branches": {name: summary.as_dict() for name, summary in summaries.items()},
    }


def inspect_root_file(file_record: dict[str, Any]) -> dict[str, Any]:
    path = Path(file_record["path"])
    record = dict(file_record)
    if not file_record["is_root"]:
        record["root_status"] = "not_root"
        return record
    try:
        with uproot.open(path) as root_file:
            record["root_status"] = "ok"
            record["classnames"] = {str(k): str(v) for k, v in root_file.classnames().items()}
            record["keys"] = [str(k) for k in root_file.keys()]
            record["trees"] = {}
            for key, classname in root_file.classnames().items():
                obj = root_file[key]
                if not hasattr(obj, "num_entries"):
                    continue
                tree = obj
                branches = branch_info(tree)
                tree_name = str(key).split(";")[0]
                record["trees"][tree_name] = {
                    "key": str(key),
                    "classname": str(classname),
                    "num_entries": int(tree.num_entries),
                    "num_branches": len(branches),
                    "branches": branches,
                }
    except Exception as exc:  # noqa: BLE001
        record["root_status"] = "error"
        record["error"] = str(exc)
    return record


def audit_root_file(file_record: dict[str, Any]) -> dict[str, Any]:
    path = Path(file_record["path"])
    if not file_record["is_root"]:
        return {}
    audit_record: dict[str, Any] = {}
    try:
        with uproot.open(path) as root_file:
            for key, classname in root_file.classnames().items():
                obj = root_file[key]
                if not hasattr(obj, "num_entries"):
                    continue
                tree = obj
                branches = branch_info(tree)
                audit = audit_tree_branches(tree, branches)
                if audit:
                    tree_name = str(key).split(";")[0]
                    audit_record[tree_name] = {
                        "classname": str(classname),
                        **audit,
                    }
    except Exception as exc:  # noqa: BLE001
        audit_record["_error"] = str(exc)
    return audit_record


def inspect_and_audit_file(file_record: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
    return inspect_root_file(file_record), audit_root_file(file_record)


def summarize_inventory(records: list[dict[str, Any]]) -> dict[str, Any]:
    summary: dict[str, Any] = {
        "data_files": 0,
        "mc_files": 0,
        "root_files_ok": 0,
        "root_files_error": 0,
        "non_root_files": 0,
        "trees": {},
        "entries_by_sample_tree": {},
        "schema_groups": {},
    }
    schema_groups: dict[str, list[str]] = {}
    for record in records:
        if record["sample_type"] == "data":
            summary["data_files"] += 1
        else:
            summary["mc_files"] += 1
        if not record.get("is_root"):
            summary["non_root_files"] += 1
            continue
        if record.get("root_status") != "ok":
            summary["root_files_error"] += 1
            continue
        summary["root_files_ok"] += 1
        for tree_name, tree in record.get("trees", {}).items():
            summary["trees"].setdefault(tree_name, {"files": 0, "entries": 0, "branch_counts": []})
            summary["trees"][tree_name]["files"] += 1
            summary["trees"][tree_name]["entries"] += int(tree["num_entries"])
            summary["trees"][tree_name]["branch_counts"].append(int(tree["num_branches"]))
            sample_key = f"{record['sample_type']}:{tree_name}"
            summary["entries_by_sample_tree"][sample_key] = (
                summary["entries_by_sample_tree"].get(sample_key, 0) + int(tree["num_entries"])
            )
            branch_signature = tuple(sorted(tree["branches"].keys()))
            signature_key = f"{record['sample_type']}:{tree_name}:{hash(branch_signature)}"
            schema_groups.setdefault(signature_key, []).append(record["name"])
    summary["schema_groups"] = schema_groups
    return summary


def main() -> None:
    multiprocessing.set_start_method("forkserver", force=True)
    OUT.mkdir(parents=True, exist_ok=True)
    files = discover_files()
    log.info("Discovered %s files under data and MC directories", len(files))
    max_workers = max(1, min(4, os.cpu_count() or 1, len(files)))
    log.info("Inspecting and auditing files with %s worker processes", max_workers)
    with ProcessPoolExecutor(max_workers=max_workers) as executor:
        inspected = list(executor.map(inspect_and_audit_file, files))
    records = [record for record, _audit in inspected]
    audit_records = {
        original["name"]: audit
        for original, (_record, audit) in zip(files, inspected, strict=True)
        if original.get("is_root")
    }
    created_utc = datetime.now(UTC).replace(microsecond=0).isoformat()
    inventory = {
        "created_utc": created_utc,
        "data_dir": str(DATA_DIR),
        "mc_dir": str(MC_DIR),
        "files": records,
        "summary": summarize_inventory(records),
    }
    output = OUT / "sample_inventory.json"
    output.write_text(json.dumps(clean_json(inventory), indent=2, sort_keys=True) + "\n")
    log.info("Wrote %s", output)

    schema_summary = {
        "created_utc": created_utc,
        "schemas": {
            record["name"]: {
                tree_name: {
                    "num_entries": tree["num_entries"],
                    "num_branches": tree["num_branches"],
                    "branches": tree["branches"],
                }
                for tree_name, tree in record.get("trees", {}).items()
            }
            for record in records
            if record.get("root_status") == "ok"
        },
    }
    schema_output = OUT / "schema_summary.json"
    schema_output.write_text(json.dumps(clean_json(schema_summary), indent=2, sort_keys=True) + "\n")
    log.info("Wrote %s", schema_output)

    audit_summary = {
        "created_utc": created_utc,
        "audit_branch_policy": {
            "exact_names": sorted(AUDIT_EXACT),
            "substring_patterns": sorted(AUDIT_PATTERNS),
            "prefixes": ["passes"],
            "note": "The generic substring 'cut' is intentionally excluded because jet-grooming ZCut branches are not event quality cuts.",
        },
        "files": audit_records,
    }
    audit_output = OUT / "weight_flag_audit.json"
    audit_output.write_text(json.dumps(clean_json(audit_summary), indent=2, sort_keys=True) + "\n")
    log.info("Wrote %s", audit_output)


if __name__ == "__main__":
    main()
