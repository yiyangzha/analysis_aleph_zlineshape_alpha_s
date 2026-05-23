from __future__ import annotations

import json
import logging
import math
import re
from collections import Counter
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
PHASE = HERE.parents[1]
ANALYSIS = PHASE.parent
OUT = PHASE / "input_recovery" / "outputs"
DATA_DIR = Path("/sandbox/work/data")
MC_DIR = Path("/sandbox/work/mc")
WORK_DIR = Path("/sandbox/work")

TEXT_SUFFIXES = {
    ".bib",
    ".cfg",
    ".csv",
    ".dat",
    ".html",
    ".ini",
    ".json",
    ".log",
    ".md",
    ".tex",
    ".txt",
    ".xml",
    ".yaml",
    ".yml",
}
DOC_TERMS = (
    "aleph",
    "bhabha",
    "beam",
    "channel",
    "class",
    "electron",
    "energy",
    "generator",
    "label",
    "lepton",
    "lumi",
    "luminosity",
    "muon",
    "period",
    "pid",
    "process",
    "run",
    "schema",
    "tau",
    "truth",
)
CLASSIFICATION_BRANCH_TERMS = (
    "charge",
    "energy",
    "flag",
    "ismc",
    "ncharged",
    "nparticle",
    "passes",
    "pid",
    "pmag",
    "process",
    "pt",
    "runno",
    "subdir",
    "weight",
    "year",
)
LOW_MULT_BRANCHES = (
    "nChargedHadrons",
    "nChargedHadronsHP",
    "nChargedHadronsHP_Corrected",
    "nChargedHadrons_GT0p4",
    "nChargedHadrons_GT0p4Thrust",
    "nParticle",
)
FLAG_BRANCHES = (
    "passesNTupleAfterCut",
    "passesAll",
    "passesTotalChgEnergyMin",
    "passesNTrkMin",
    "passesSTheta",
    "passesMissP",
    "passesISR",
    "passesWW",
    "passesNeuNch",
    "passesLEP1TwoPC",
)
SCALAR_SUMMARY_BRANCHES = (
    "Energy",
    "RunNo",
    "bFlag",
    "isMC",
    "process",
    "subDir",
    "year",
    *LOW_MULT_BRANCHES,
    *FLAG_BRANCHES,
)
VECTOR_SUMMARY_BRANCHES = ("charge", "pid", "pmag", "pt")


def clean_json(value: Any) -> Any:
    if isinstance(value, dict):
        return {str(k): clean_json(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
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


def read_json(path: Path) -> Any:
    return json.loads(path.read_text())


def discover_root_files() -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    for sample_type, directory in (("data", DATA_DIR), ("mc", MC_DIR)):
        for path in sorted(directory.rglob("*")):
            if path.is_file() and path.suffix == ".root":
                records.append(
                    {
                        "sample_type": sample_type,
                        "path": str(path),
                        "name": path.name,
                        "size_bytes": path.stat().st_size,
                    }
                )
    return records


def branch_metadata(tree: uproot.behaviors.TBranch.TTree) -> dict[str, Any]:
    branches: dict[str, Any] = {}
    for name in tree.keys():
        branch = tree[name]
        branches[str(name)] = {
            "typename": str(getattr(branch, "typename", "")),
            "interpretation": str(branch.interpretation),
            "title": str(getattr(branch, "title", "")),
        }
    return branches


def inventory_root_file(record: dict[str, Any]) -> dict[str, Any]:
    path = Path(record["path"])
    output = dict(record)
    output["root_status"] = "unknown"
    output["keys"] = []
    output["non_tree_objects"] = []
    output["trees"] = {}
    try:
        with uproot.open(path) as root_file:
            output["root_status"] = "ok"
            output["keys"] = [str(key) for key in root_file.keys()]
            output["classnames"] = {str(k): str(v) for k, v in root_file.classnames().items()}
            for key, classname in root_file.classnames().items():
                obj = root_file[key]
                key_name = str(key)
                clean_name = key_name.split(";")[0]
                if not hasattr(obj, "num_entries"):
                    output["non_tree_objects"].append({"key": key_name, "classname": str(classname)})
                    continue
                branches = branch_metadata(obj)
                output["trees"][clean_name] = {
                    "key": key_name,
                    "classname": str(classname),
                    "entries": int(obj.num_entries),
                    "num_branches": len(branches),
                    "branches": branches,
                    "classification_candidate_branches": [
                        name
                        for name in branches
                        if any(term in name.lower() for term in CLASSIFICATION_BRANCH_TERMS)
                    ],
                }
    except Exception as exc:  # noqa: BLE001
        output["root_status"] = "error"
        output["error"] = str(exc)
    return output


def scalar_values(array: ak.Array) -> np.ndarray:
    values = ak.to_numpy(array)
    return np.asarray(values)


def flatten_values(array: ak.Array) -> np.ndarray:
    flat = ak.flatten(array, axis=None)
    return np.asarray(ak.to_numpy(flat))


def update_counter(counter: Counter[str], values: np.ndarray, precision: int | None = None) -> None:
    if values.size == 0:
        return
    if np.issubdtype(values.dtype, np.floating):
        values = values[np.isfinite(values)]
        if precision is not None:
            values = np.round(values.astype(np.float64), precision)
    unique, counts = np.unique(values, return_counts=True)
    for value, count in zip(unique, counts, strict=True):
        counter[str(value)] += int(count)


def counter_dict(counter: Counter[str], limit: int = 40) -> dict[str, int]:
    return dict(counter.most_common(limit))


def summarize_scalar_branch(
    tree: uproot.behaviors.TBranch.TTree,
    branch: str,
) -> dict[str, Any]:
    counter: Counter[str] = Counter()
    total = 0
    finite_count = 0
    min_value: float | None = None
    max_value: float | None = None
    precision = 6 if "energy" in branch.lower() else None
    for batch in tree.iterate([branch], step_size="100 MB", library="ak"):
        values = scalar_values(batch[branch])
        total += int(values.size)
        if values.size == 0:
            continue
        if np.issubdtype(values.dtype, np.number):
            numeric = values.astype(np.float64, copy=False)
            finite = numeric[np.isfinite(numeric)]
            finite_count += int(finite.size)
            if finite.size:
                local_min = float(np.min(finite))
                local_max = float(np.max(finite))
                min_value = local_min if min_value is None else min(min_value, local_min)
                max_value = local_max if max_value is None else max(max_value, local_max)
        update_counter(counter, values, precision=precision)
    return {
        "values_seen": total,
        "finite_values": finite_count,
        "min": min_value,
        "max": max_value,
        "unique_count": len(counter),
        "top_counts": counter_dict(counter),
        "all_counts_if_small": dict(sorted(counter.items()))
        if len(counter) <= (1000 if "energy" in branch.lower() else 200)
        else None,
    }


def summarize_vector_branch(
    tree: uproot.behaviors.TBranch.TTree,
    branch: str,
) -> dict[str, Any]:
    counter: Counter[str] = Counter()
    events = 0
    values_seen = 0
    min_len: int | None = None
    max_len: int | None = None
    nonempty = 0
    for batch in tree.iterate([branch], step_size="100 MB", library="ak"):
        arr = batch[branch]
        events += len(arr)
        lengths = np.asarray(ak.to_numpy(ak.num(arr, axis=1)), dtype=np.int64)
        if lengths.size:
            local_min = int(np.min(lengths))
            local_max = int(np.max(lengths))
            min_len = local_min if min_len is None else min(min_len, local_min)
            max_len = local_max if max_len is None else max(max_len, local_max)
            nonempty += int(np.count_nonzero(lengths > 0))
        values = flatten_values(arr)
        values_seen += int(values.size)
        if branch == "pid" and np.issubdtype(values.dtype, np.number):
            values = np.abs(values.astype(np.int64, copy=False))
        update_counter(counter, values)
    return {
        "events_seen": events,
        "values_seen": values_seen,
        "nonempty_events": nonempty,
        "min_length": min_len,
        "max_length": max_len,
        "unique_count": len(counter),
        "top_counts": counter_dict(counter),
        "all_counts_if_small": dict(sorted(counter.items())) if len(counter) <= 200 else None,
    }


def summarize_low_multiplicity(
    tree: uproot.behaviors.TBranch.TTree,
    branch: str,
) -> dict[str, Any]:
    branches = [branch, *(flag for flag in FLAG_BRANCHES if flag in tree.keys())]
    total = 0
    counts = {"le_0": 0, "le_1": 0, "le_2": 0, "le_4": 0}
    pass_counts: dict[str, dict[str, int]] = {
        flag: {"total_pass": 0, "le_2_and_pass": 0, "le_4_and_pass": 0}
        for flag in branches
        if flag != branch
    }
    for batch in tree.iterate(branches, step_size="100 MB", library="ak"):
        values = scalar_values(batch[branch]).astype(np.float64, copy=False)
        finite = np.isfinite(values)
        values = values[finite]
        total += int(values.size)
        counts["le_0"] += int(np.count_nonzero(values <= 0))
        counts["le_1"] += int(np.count_nonzero(values <= 1))
        counts["le_2"] += int(np.count_nonzero(values <= 2))
        counts["le_4"] += int(np.count_nonzero(values <= 4))
        for flag in pass_counts:
            flags = scalar_values(batch[flag])[finite].astype(bool, copy=False)
            pass_counts[flag]["total_pass"] += int(np.count_nonzero(flags))
            pass_counts[flag]["le_2_and_pass"] += int(np.count_nonzero((values <= 2) & flags))
            pass_counts[flag]["le_4_and_pass"] += int(np.count_nonzero((values <= 4) & flags))
    return {"events_seen": total, **counts, "pass_flag_cross_counts": pass_counts}


def summarize_charge_topology(tree: uproot.behaviors.TBranch.TTree) -> dict[str, Any] | None:
    if "charge" not in tree.keys():
        return None
    needed = ["charge"]
    for optional in ("pmag", "pt", "Energy"):
        if optional in tree.keys():
            needed.append(optional)
    out = {
        "events_seen": 0,
        "events_with_le_2_nonzero_charge_particles": 0,
        "events_with_exactly_2_nonzero_charge_particles": 0,
        "events_with_exactly_2_nonzero_charge_particles_net_zero": 0,
        "events_with_exactly_2_nonzero_charge_particles_and_high_pmag_fraction": 0,
        "note": (
            "The charge topology is diagnostic only. It is not a validated "
            "e/mu/tau classifier without an authoritative ALEPH PID/lepton-ID mapping."
        ),
    }
    for batch in tree.iterate(needed, step_size="100 MB", library="ak"):
        charge = batch["charge"]
        charged = charge != 0
        nchg = ak.sum(charged, axis=1)
        net = ak.sum(charge, axis=1)
        events = len(charge)
        out["events_seen"] += events
        out["events_with_le_2_nonzero_charge_particles"] += int(ak.sum(nchg <= 2))
        exact2 = nchg == 2
        out["events_with_exactly_2_nonzero_charge_particles"] += int(ak.sum(exact2))
        out["events_with_exactly_2_nonzero_charge_particles_net_zero"] += int(ak.sum(exact2 & (net == 0)))
        if "pmag" in batch and "Energy" in batch:
            energy = batch["Energy"]
            leading = ak.max(ak.where(charged, batch["pmag"], -np.inf), axis=1)
            high = exact2 & (leading > 0.35 * energy)
            out["events_with_exactly_2_nonzero_charge_particles_and_high_pmag_fraction"] += int(ak.sum(high))
    return out


def inspect_tree_distributions(path: Path, tree_name: str) -> dict[str, Any]:
    out: dict[str, Any] = {}
    with uproot.open(path) as root_file:
        tree = root_file[tree_name]
        branches = set(tree.keys())
        out["entries"] = int(tree.num_entries)
        out["scalar_summaries"] = {}
        for branch in SCALAR_SUMMARY_BRANCHES:
            if branch not in branches:
                continue
            try:
                out["scalar_summaries"][branch] = summarize_scalar_branch(tree, branch)
            except Exception as exc:  # noqa: BLE001
                out["scalar_summaries"][branch] = {"error": str(exc)}
        out["vector_summaries"] = {}
        for branch in VECTOR_SUMMARY_BRANCHES:
            if branch not in branches:
                continue
            try:
                out["vector_summaries"][branch] = summarize_vector_branch(tree, branch)
            except Exception as exc:  # noqa: BLE001
                out["vector_summaries"][branch] = {"error": str(exc)}
        out["low_multiplicity"] = {}
        for branch in LOW_MULT_BRANCHES:
            if branch not in branches:
                continue
            try:
                out["low_multiplicity"][branch] = summarize_low_multiplicity(tree, branch)
            except Exception as exc:  # noqa: BLE001
                out["low_multiplicity"][branch] = {"error": str(exc)}
        try:
            out["charge_topology"] = summarize_charge_topology(tree)
        except Exception as exc:  # noqa: BLE001
            out["charge_topology"] = {"error": str(exc)}
    return out


def inspect_event_distributions(root_records: list[dict[str, Any]]) -> dict[str, Any]:
    summaries: dict[str, Any] = {}
    for record in root_records:
        if record.get("root_status") != "ok":
            continue
        path = Path(record["path"])
        file_summary: dict[str, Any] = {}
        for tree_name, tree in record.get("trees", {}).items():
            branch_names = set(tree["branches"])
            interesting = (
                tree_name in {"t", "tgen", "tgenBefore"}
                or bool(branch_names.intersection(LOW_MULT_BRANCHES))
                or "pid" in branch_names
                or "charge" in branch_names
                or any(name.startswith("passes") for name in branch_names)
            )
            if not interesting:
                continue
            log.info("Inspecting event-level distributions: %s:%s", record["name"], tree_name)
            try:
                file_summary[tree_name] = inspect_tree_distributions(path, tree_name)
            except Exception as exc:  # noqa: BLE001
                file_summary[tree_name] = {"error": str(exc)}
        summaries[record["name"]] = file_summary
    return summaries


def path_is_under(path: Path, parent: Path) -> bool:
    try:
        path.resolve().relative_to(parent.resolve())
        return True
    except ValueError:
        return False


def search_auxiliary_docs() -> dict[str, Any]:
    candidates: list[dict[str, Any]] = []
    external_candidates: list[dict[str, Any]] = []
    archive_side_candidates: list[dict[str, Any]] = []
    skipped_dirs = {".git", ".pixi", ".pixi-cache", "__pycache__"}
    term_re = re.compile("|".join(re.escape(term) for term in DOC_TERMS), re.IGNORECASE)
    for path in sorted(WORK_DIR.rglob("*")):
        if not path.is_file():
            continue
        if any(part in skipped_dirs for part in path.parts):
            continue
        if path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        size = path.stat().st_size
        if size > 5_000_000:
            continue
        rel = str(path)
        name_matches = sorted({term.lower() for term in DOC_TERMS if term.lower() in path.name.lower()})
        text_matches: list[str] = []
        snippets: list[str] = []
        try:
            text = path.read_text(errors="replace")
        except Exception as exc:  # noqa: BLE001
            candidates.append({"path": rel, "read_error": str(exc), "size_bytes": size})
            continue
        for match in term_re.finditer(text):
            term = match.group(0).lower()
            if term not in text_matches:
                text_matches.append(term)
            if len(snippets) < 3:
                start = max(match.start() - 80, 0)
                stop = min(match.end() + 80, len(text))
                snippet = " ".join(text[start:stop].split())
                snippets.append(snippet)
        if not name_matches and not text_matches:
            continue
        item = {
            "path": rel,
            "size_bytes": size,
            "in_analysis_repo": path_is_under(path, ANALYSIS),
            "in_jfc_framework_or_other_analysis": path_is_under(path, WORK_DIR / "jfc"),
            "name_matches": name_matches,
            "text_matches": text_matches,
            "snippets": snippets,
        }
        candidates.append(item)
        if not item["in_analysis_repo"]:
            external_candidates.append(item)
        if not item["in_jfc_framework_or_other_analysis"]:
            archive_side_candidates.append(item)
    return {
        "search_root": str(WORK_DIR),
        "terms": list(DOC_TERMS),
        "candidate_count": len(candidates),
        "external_candidate_count": len(external_candidates),
        "archive_side_candidate_count": len(archive_side_candidates),
        "external_candidates": external_candidates[:100],
        "archive_side_candidates": archive_side_candidates[:100],
        "analysis_repo_candidates_count": len(candidates) - len(external_candidates),
    }


def aggregate_status(inventory: list[dict[str, Any]], event_summaries: dict[str, Any]) -> dict[str, Any]:
    data_t_entries = 0
    mc_t_entries = 0
    data_energy_values: Counter[str] = Counter()
    mc_energy_values: Counter[str] = Counter()
    data_low_two = 0
    data_charge_exact2_net0 = 0
    mc_low_two = 0
    process_values: Counter[str] = Counter()
    data_pid_values: Counter[str] = Counter()
    mc_pid_values: Counter[str] = Counter()
    tree_counts: Counter[str] = Counter()
    non_tree_objects: list[dict[str, Any]] = []
    data_energy_min_values: list[float] = []
    data_energy_max_values: list[float] = []
    mc_energy_min_values: list[float] = []
    mc_energy_max_values: list[float] = []

    for record in inventory:
        for tree_name, tree in record.get("trees", {}).items():
            tree_counts[tree_name] += 1
            if tree_name == "t":
                if record["sample_type"] == "data":
                    data_t_entries += int(tree["entries"])
                else:
                    mc_t_entries += int(tree["entries"])
        for obj in record.get("non_tree_objects", []):
            non_tree_objects.append({"file": record["name"], **obj})

    for filename, file_summary in event_summaries.items():
        is_data = filename.startswith("LEP1Data")
        for tree_name, tree_summary in file_summary.items():
            if not isinstance(tree_summary, dict) or "error" in tree_summary:
                continue
            scalar = tree_summary.get("scalar_summaries", {})
            process = scalar.get("process", {}).get("all_counts_if_small")
            if process:
                process_values.update(process)
            energy_counts = scalar.get("Energy", {}).get("all_counts_if_small")
            energy_min = scalar.get("Energy", {}).get("min")
            energy_max = scalar.get("Energy", {}).get("max")
            if energy_min is not None and energy_max is not None:
                if is_data:
                    data_energy_min_values.append(float(energy_min))
                    data_energy_max_values.append(float(energy_max))
                else:
                    mc_energy_min_values.append(float(energy_min))
                    mc_energy_max_values.append(float(energy_max))
            if energy_counts:
                if is_data:
                    data_energy_values.update(energy_counts)
                else:
                    mc_energy_values.update(energy_counts)
            low = tree_summary.get("low_multiplicity", {}).get("nChargedHadrons", {})
            if low:
                if is_data:
                    data_low_two += int(low.get("le_2", 0))
                else:
                    mc_low_two += int(low.get("le_2", 0))
            charge = tree_summary.get("charge_topology") or {}
            if is_data:
                data_charge_exact2_net0 += int(
                    charge.get("events_with_exactly_2_nonzero_charge_particles_net_zero", 0)
                )
            pid_top = tree_summary.get("vector_summaries", {}).get("pid", {}).get("top_counts", {})
            if pid_top:
                if is_data:
                    data_pid_values.update(pid_top)
                else:
                    mc_pid_values.update(pid_top)

    return {
        "root_files": {
            "data": sum(1 for item in inventory if item["sample_type"] == "data"),
            "mc": sum(1 for item in inventory if item["sample_type"] == "mc"),
            "ok": sum(1 for item in inventory if item.get("root_status") == "ok"),
            "errors": sum(1 for item in inventory if item.get("root_status") == "error"),
        },
        "tree_presence_counts": dict(sorted(tree_counts.items())),
        "non_tree_objects": non_tree_objects,
        "data_t_entries": data_t_entries,
        "mc_t_entries": mc_t_entries,
        "data_energy_unique": len(data_energy_values),
        "data_energy_min": min(data_energy_min_values, default=None),
        "data_energy_max": max(data_energy_max_values, default=None),
        "mc_energy_unique": len(mc_energy_values),
        "mc_energy_min": min(mc_energy_min_values, default=None),
        "mc_energy_max": max(mc_energy_max_values, default=None),
        "data_nChargedHadrons_le_2_total": data_low_two,
        "mc_nChargedHadrons_le_2_total": mc_low_two,
        "data_exactly_two_nonzero_charge_net_zero_total": data_charge_exact2_net0,
        "process_top_values": counter_dict(process_values),
        "data_pid_top_values": counter_dict(data_pid_values),
        "mc_pid_top_values": counter_dict(mc_pid_values),
    }


def build_recoverability(
    inventory: list[dict[str, Any]],
    event_summaries: dict[str, Any],
    doc_search: dict[str, Any],
    aggregate: dict[str, Any],
) -> tuple[dict[str, Any], str]:
    blocker_matrix = read_json(ANALYSIS / "phase4_inference/4a_expected/outputs/blocker_matrix.json")
    prior_recovery = read_json(ANALYSIS / "phase3_selection/outputs/recovery_status.json")
    low_mult_evidence = {
        filename: summary.get("t", {}).get("low_multiplicity", {}).get("nChargedHadrons")
        for filename, summary in event_summaries.items()
        if summary.get("t", {}).get("low_multiplicity", {}).get("nChargedHadrons") is not None
    }
    charge_evidence = {
        filename: summary.get("t", {}).get("charge_topology")
        for filename, summary in event_summaries.items()
        if summary.get("t", {}).get("charge_topology") is not None
    }
    statuses = [
        {
            "blocker": "inclusive_or_leptonic_event_samples_or_published_counts",
            "status": "STILL BLOCKED",
            "evidence": [
                "No ROOT filenames under /sandbox/work/data or /sandbox/work/mc indicate e, mu, tau, Bhabha, or leptonic channel-specific samples.",
                f"Data `t` entries are {aggregate['data_t_entries']} aftercut records with hadronic-selection pass branches, not an inclusive preselection.",
                f"`nChargedHadrons <= 2` in data `t` totals {aggregate['data_nChargedHadrons_le_2_total']} across all data files.",
                f"Charge-only exactly two nonzero charged, net-zero topology totals {aggregate['data_exactly_two_nonzero_charge_net_zero_total']} diagnostic candidates, but without lepton-ID/PID mapping or selection definitions this is not a channel count.",
            ],
        },
        {
            "blocker": "validated_channel_labels_or_authoritative_pid_mapping",
            "status": "STILL BLOCKED",
            "evidence": [
                f"`process` top values are {aggregate['process_top_values']}; no q qbar/e/mu/tau event label values appear.",
                "The local documentation search found no external ALEPH compact-PID or lepton-ID mapping file.",
                "Observed `pid` values can be inventoried, but no authoritative local source maps them into validated e/mu/tau/hadronic categories or purity corrections.",
            ],
        },
        {
            "blocker": "independent_luminosity_and_beam_energy_table_with_covariance",
            "status": "PARTIAL",
            "evidence": [
                "Phase 4a already transcribed published ALEPH PDF inputs and nearest-mapped local Energy metadata.",
                "This local scan found no additional external local luminosity/beam-energy auxiliary file under /sandbox/work.",
                "The exact local period mapping and full covariance package remain absent locally.",
            ],
        },
        {
            "blocker": "off_peak_detector_level_mc_or_validated_acceptance_vs_energy",
            "status": "STILL BLOCKED",
            "evidence": [
                f"Data Energy metadata span {aggregate['data_energy_min']} to {aggregate['data_energy_max']} GeV with {aggregate['data_energy_unique']} rounded values.",
                f"MC reconstructed Energy metadata span {aggregate['mc_energy_min']} to {aggregate['mc_energy_max']} GeV with {aggregate['mc_energy_unique']} rounded values.",
                "No off-peak detector-level MC samples or local acceptance-versus-energy correction document were recovered.",
            ],
        },
        {
            "blocker": "exact_R_l_to_alpha_s_theory_contract",
            "status": "STILL BLOCKED",
            "evidence": [
                "This blocker is downstream of a valid R_l measurement.",
                "The local archive scan did not recover the missing four-channel counting inputs required before the theory contract can be activated.",
            ],
        },
    ]
    support = [
        {
            "target": "four-channel counting R_l",
            "status": "not_supported_by_current_local_inputs",
            "reason": "No inclusive/leptonic event samples or validated q qbar/e/mu/tau labels were recovered.",
        },
        {
            "target": "invisible-width N_nu",
            "status": "not_supported_by_current_local_inputs",
            "reason": "Requires valid visible widths/lineshape inputs; local archive still lacks lepton-channel counts and full covariance/mapping.",
        },
        {
            "target": "absolute lineshape",
            "status": "partially_supported_but_blocked",
            "reason": "Published ALEPH PDF inputs are partially transcribed from Phase 4a, but local period mapping/covariance and off-peak MC acceptance support remain incomplete.",
        },
        {
            "target": "off-peak acceptance corrections",
            "status": "not_supported_by_current_local_inputs",
            "reason": "MC files are only at the local 91.199997 GeV metadata value; no correction document was found locally.",
        },
    ]
    recoverability = {
        "created_utc": datetime.now(UTC).replace(microsecond=0).isoformat(),
        "blocker_matrix_input": blocker_matrix,
        "prior_phase3_recovery_summary_keys": sorted(prior_recovery.keys()),
        "aggregate_evidence": aggregate,
        "low_multiplicity_evidence_by_file": low_mult_evidence,
        "charge_topology_evidence_by_file": charge_evidence,
        "auxiliary_document_search": doc_search,
        "blocker_statuses": statuses,
        "measurement_support_estimate": support,
        "phase4b_advance": False,
    }
    markdown = render_markdown(recoverability)
    return recoverability, markdown


def render_markdown(recoverability: dict[str, Any]) -> str:
    aggregate = recoverability["aggregate_evidence"]
    statuses = recoverability["blocker_statuses"]
    support = recoverability["measurement_support_estimate"]
    lines = [
        "# Local Archive Recoverability",
        "",
        "## Executive Status",
        "",
        "This targeted recovery pass does not unblock Phase 4b. It found no additional local inclusive/leptonic samples, no authoritative compact-PID or channel-label mapping, and no off-peak detector-level MC. The luminosity/beam-energy blocker remains only partially recovered through the already-transcribed published ALEPH PDF inputs.",
        "",
        "No physics results are produced in this artifact.",
        "",
        "## Archive Inventory Summary",
        "",
        f"- ROOT files opened successfully: {aggregate['root_files']['ok']} of {aggregate['root_files']['data'] + aggregate['root_files']['mc']}",
        f"- Data `t` entries: {aggregate['data_t_entries']}",
        f"- MC `t` entries: {aggregate['mc_t_entries']}",
        f"- Data Energy metadata: {aggregate['data_energy_min']} to {aggregate['data_energy_max']} GeV across {aggregate['data_energy_unique']} rounded values",
        f"- MC Energy metadata: {aggregate['mc_energy_min']} to {aggregate['mc_energy_max']} GeV across {aggregate['mc_energy_unique']} rounded values",
        f"- Non-tree ROOT objects: {len(aggregate['non_tree_objects'])}",
        "",
        "## Event-Level Recovery Evidence",
        "",
        f"- Data `nChargedHadrons <= 2` total across `t`: {aggregate['data_nChargedHadrons_le_2_total']}",
        f"- MC `nChargedHadrons <= 2` total across `t`: {aggregate['mc_nChargedHadrons_le_2_total']}",
        f"- Data exactly-two nonzero-charge, net-zero diagnostic candidates: {aggregate['data_exactly_two_nonzero_charge_net_zero_total']}",
        f"- `process` top values: `{aggregate['process_top_values']}`",
        f"- Data abs/compact `pid` top values: `{aggregate['data_pid_top_values']}`",
        f"- MC abs/compact `pid` top values: `{aggregate['mc_pid_top_values']}`",
        "",
        "The charge-topology count is diagnostic only. It is not a lepton-channel count because the archive still lacks an authoritative ALEPH lepton-ID/PID mapping, selection definition, background estimate, efficiency, and covariance.",
        "",
        "## Auxiliary File Search",
        "",
        f"- Search root: `{recoverability['auxiliary_document_search']['search_root']}`",
        f"- External candidate files with relevant name/content terms: {recoverability['auxiliary_document_search']['external_candidate_count']}",
        f"- Archive-side candidate files outside `/sandbox/work/jfc`: {recoverability['auxiliary_document_search']['archive_side_candidate_count']}",
        f"- Analysis-repo candidate files with relevant terms: {recoverability['auxiliary_document_search']['analysis_repo_candidates_count']}",
        "",
    ]
    archive_side = recoverability["auxiliary_document_search"].get("archive_side_candidates", [])
    if archive_side:
        lines.extend(["Archive-side candidates inspected:", ""])
        for item in archive_side[:20]:
            lines.append(f"- `{item['path']}`: terms={item['text_matches'] or item['name_matches']}")
        lines.append("")
    else:
        lines.extend(["No archive-side auxiliary documentation candidate outside the JFC framework/analysis tree supplied a PID/channel/luminosity/MC-composition mapping.", ""])

    lines.extend(["## Blocker Status", ""])
    for item in statuses:
        lines.append(f"### {item['blocker']}: {item['status']}")
        lines.append("")
        for evidence in item["evidence"]:
            lines.append(f"- {evidence}")
        lines.append("")

    lines.extend(["## Measurement Support Estimate", ""])
    for item in support:
        lines.append(f"- {item['target']}: **{item['status']}** — {item['reason']}")
    lines.extend(["", "Phase 4b remains blocked and was not advanced.", ""])
    return "\n".join(lines)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    root_files = discover_root_files()
    log.info("Discovered %s ROOT files under data and MC targets", len(root_files))
    inventory = [inventory_root_file(record) for record in root_files]
    event_summaries = inspect_event_distributions(inventory)
    doc_search = search_auxiliary_docs()
    aggregate = aggregate_status(inventory, event_summaries)
    recoverability, markdown = build_recoverability(inventory, event_summaries, doc_search, aggregate)
    output = {
        "created_utc": recoverability["created_utc"],
        "data_dir": str(DATA_DIR),
        "mc_dir": str(MC_DIR),
        "root_inventory": inventory,
        "event_level_summaries": event_summaries,
        "auxiliary_document_search": doc_search,
        "aggregate_evidence": aggregate,
    }
    inventory_path = OUT / "local_archive_inventory.json"
    recoverability_json_path = OUT / "local_recoverability.json"
    recoverability_md_path = OUT / "local_recoverability.md"
    inventory_path.write_text(json.dumps(clean_json(output), indent=2, sort_keys=True) + "\n")
    recoverability_json_path.write_text(json.dumps(clean_json(recoverability), indent=2, sort_keys=True) + "\n")
    recoverability_md_path.write_text(markdown)
    log.info("Wrote %s", inventory_path)
    log.info("Wrote %s", recoverability_json_path)
    log.info("Wrote %s", recoverability_md_path)


if __name__ == "__main__":
    main()
