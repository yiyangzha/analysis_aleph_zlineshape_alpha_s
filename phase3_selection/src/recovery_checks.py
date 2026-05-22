from __future__ import annotations

import json
import logging
import math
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
PHASE = HERE.parent
ROOT = PHASE.parent
OUT = PHASE / "outputs"
DATA_DIR = Path("/sandbox/work/data")
MC_DIR = Path("/sandbox/work/mc")
PHASE2_OUT = ROOT / "phase2_exploration" / "outputs"

TEXT_EXTENSIONS = {
    ".bib",
    ".csv",
    ".dat",
    ".json",
    ".md",
    ".txt",
    ".yaml",
    ".yml",
}
LEPTON_NAME_TOKENS = (
    "bhabha",
    "ee",
    "electron",
    "lepton",
    "mumu",
    "muon",
    "tau",
)
LABEL_NAME_TOKENS = (
    "channel",
    "class",
    "flav",
    "label",
    "pdg",
    "pid",
    "process",
    "truth",
    "type",
)
LUMI_NAME_TOKENS = (
    "beam",
    "ecm",
    "energy",
    "lumi",
    "luminosity",
    "run",
    "sical",
)

EXTERNAL_SEARCH_STATUS = [
    {
        "target": "LEP RAG corpus",
        "status": "not_available_in_executor",
        "phase3_audit_record": "retrieval_log.md: 2026-05-22 21:18 UTC Phase 3 public-source recovery audit",
        "evidence": (
            "The requested RAG tools are not exposed in this execution "
            "environment; Phase 1 and Phase 2 used public web fallback."
        ),
    },
    {
        "target": "Final ALEPH luminosity and beam-energy table",
        "status": "not_recovered_machine_readable",
        "phase3_audit_record": "retrieval_log.md: 2026-05-22 21:18 UTC Phase 3 public-source recovery audit",
        "queries": [
            "HEPData ALEPH Precise determination Z resonance parameters LEP Zedometry luminosity table",
            "site:hepdata.net ALEPH Z resonance parameters 1999 HEPData",
            "ALEPH Zedometry 1999 luminosity beam energy table",
        ],
        "sources_checked": [
            {
                "title": "ALEPH final Zedometry paper",
                "url": "https://cds.cern.ch/record/396345/files/ep-99-104.pdf",
                "status": "paper_found_not_machine_readable_table",
            },
            {
                "title": "HEPData search for ALEPH Z-resonance records",
                "url": "https://www.hepdata.net/search/?collaboration=ALEPH&observables=SIG&page=1&q=&sort_by=title&sort_order=&subject_areas=hep-ex",
                "status": (
                    "older ALEPH Z-resonance records were present, but no matching final 1990-1995 "
                    "ALEPH per-energy/period luminosity and beam-energy table was recovered"
                ),
            },
        ],
    },
    {
        "target": "Archive PID or lepton-ID mapping",
        "status": "not_recovered",
        "phase3_audit_record": "retrieval_log.md: 2026-05-22 21:18 UTC Phase 3 public-source recovery audit",
        "queries": [
            "ALEPH open data LEP1 recons aftercut pid mapping particle ID",
            "CERN ALEPH open data LEP1 recons aftercut pid mapping",
            "site:opendata.cern.ch ALEPH pid mapping recons aftercut",
        ],
        "sources_checked": [
            {
                "title": "Local ROOT branch schema and public open-data search",
                "url": "local:/sandbox/work/data and local:/sandbox/work/mc",
                "status": "no authoritative mapping found",
            },
            {
                "title": "CERN ALEPH detector overview and CERN Open Data portal searches",
                "url": "https://home.cern/science/experiments/aleph/",
                "status": "detector capability context found; no compact archive pid mapping recovered",
            }
        ],
    },
]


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


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text())


def token_match(name: str, tokens: tuple[str, ...]) -> bool:
    lower = name.lower()
    return any(token in lower for token in tokens)


def discover_local_files() -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    for sample_type, directory in (("data", DATA_DIR), ("mc", MC_DIR)):
        for path in sorted(directory.glob("*")):
            records.append(
                {
                    "sample_type": sample_type,
                    "path": str(path),
                    "name": path.name,
                    "suffix": path.suffix,
                    "is_root": path.suffix == ".root",
                    "size_bytes": path.stat().st_size,
                    "name_suggests_leptonic": token_match(path.name, LEPTON_NAME_TOKENS),
                    "name_suggests_lumi_or_energy": token_match(path.name, LUMI_NAME_TOKENS),
                }
            )
    return records


def inspect_root_metadata(records: list[dict[str, Any]]) -> dict[str, Any]:
    inspected: dict[str, Any] = {}
    for record in records:
        if not record["is_root"]:
            continue
        path = Path(record["path"])
        item: dict[str, Any] = {
            "sample_type": record["sample_type"],
            "path": str(path),
            "root_status": "unknown",
            "trees": {},
            "candidate_tree_names": [],
            "candidate_branch_names": {},
        }
        try:
            with uproot.open(path) as root_file:
                item["root_status"] = "ok"
                for key, classname in root_file.classnames().items():
                    obj = root_file[key]
                    if not hasattr(obj, "num_entries"):
                        continue
                    tree_name = str(key).split(";")[0]
                    branch_names = [str(name) for name in obj.keys()]
                    item["trees"][tree_name] = {
                        "classname": str(classname),
                        "entries": int(obj.num_entries),
                        "branches": branch_names,
                    }
                    if token_match(tree_name, LEPTON_NAME_TOKENS + LABEL_NAME_TOKENS):
                        item["candidate_tree_names"].append(tree_name)
                    candidates = [
                        name
                        for name in branch_names
                        if token_match(name, LEPTON_NAME_TOKENS + LABEL_NAME_TOKENS + LUMI_NAME_TOKENS)
                    ]
                    if candidates:
                        item["candidate_branch_names"][tree_name] = candidates
        except Exception as exc:  # noqa: BLE001
            item["root_status"] = "error"
            item["error"] = str(exc)
        inspected[record["name"]] = item
    return inspected


def local_auxiliary_candidates(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    candidates: list[dict[str, Any]] = []
    for record in records:
        suffix = str(record["suffix"]).lower()
        name = str(record["name"])
        if suffix in TEXT_EXTENSIONS or token_match(name, LUMI_NAME_TOKENS + LEPTON_NAME_TOKENS + LABEL_NAME_TOKENS):
            candidates.append(
                {
                    "sample_type": record["sample_type"],
                    "path": record["path"],
                    "name": name,
                    "suffix": suffix,
                    "size_bytes": record["size_bytes"],
                    "name_suggests_leptonic": record["name_suggests_leptonic"],
                    "name_suggests_lumi_or_energy": record["name_suggests_lumi_or_energy"],
                }
            )
    return candidates


def summarize_tree_values(records: list[dict[str, Any]]) -> dict[str, Any]:
    summary: dict[str, Any] = {}
    for record in records:
        if not record["is_root"]:
            continue
        path = Path(record["path"])
        file_summary: dict[str, Any] = {}
        try:
            with uproot.open(path) as root_file:
                for tree_name in ("t", "tgen", "tgenBefore"):
                    if tree_name not in root_file:
                        continue
                    tree = root_file[tree_name]
                    branches = [name for name in ("process", "Energy", "pid") if name in tree.keys()]
                    tree_summary: dict[str, Any] = {
                        "entries": int(tree.num_entries),
                        "branches_read": branches,
                    }
                    if "process" in branches:
                        tree_summary["process_counts"] = count_scalar_branch(tree, "process")
                    if "Energy" in branches:
                        tree_summary["energy_summary"] = summarize_energy_branch(tree)
                        tree_summary["energy_counts"] = tree_summary["energy_summary"]["top_counts"]
                    if "pid" in branches:
                        tree_summary["abs_pid_top"] = count_abs_pid(tree)
                    file_summary[tree_name] = tree_summary
        except Exception as exc:  # noqa: BLE001
            file_summary["_error"] = str(exc)
        summary[record["name"]] = file_summary
    return summary


def count_scalar_branch(
    tree: uproot.behaviors.TBranch.TTree,
    branch: str,
    precision: int | None = None,
) -> dict[str, int]:
    counter: Counter[str] = Counter()
    for batch in tree.iterate([branch], step_size="100 MB", library="ak"):
        values = np.asarray(ak.to_numpy(batch[branch]))
        if values.size == 0:
            continue
        if np.issubdtype(values.dtype, np.floating):
            values = values[np.isfinite(values)]
            if precision is not None:
                values = np.round(values.astype(np.float64), precision)
        unique, counts = np.unique(values, return_counts=True)
        for value, count in zip(unique, counts, strict=True):
            counter[str(value)] += int(count)
    return dict(counter.most_common(30))


def summarize_energy_branch(tree: uproot.behaviors.TBranch.TTree) -> dict[str, Any]:
    counter: Counter[str] = Counter()
    min_energy: float | None = None
    max_energy: float | None = None
    for batch in tree.iterate(["Energy"], step_size="100 MB", library="ak"):
        values = np.asarray(ak.to_numpy(batch["Energy"]), dtype=np.float64)
        values = values[np.isfinite(values)]
        if values.size == 0:
            continue
        local_min = float(np.min(values))
        local_max = float(np.max(values))
        min_energy = local_min if min_energy is None else min(min_energy, local_min)
        max_energy = local_max if max_energy is None else max(max_energy, local_max)
        rounded = np.round(values, 6)
        unique, counts = np.unique(rounded, return_counts=True)
        for value, count in zip(unique, counts, strict=True):
            counter[str(value)] += int(count)
    return {
        "min_energy": min_energy,
        "max_energy": max_energy,
        "unique_energy_values": len(counter),
        "counts": dict(counter),
        "top_counts": dict(counter.most_common(30)),
    }


def count_abs_pid(tree: uproot.behaviors.TBranch.TTree) -> dict[str, int]:
    counter: Counter[str] = Counter()
    for batch in tree.iterate(["pid"], step_size="100 MB", library="ak"):
        flat = np.asarray(ak.to_numpy(ak.flatten(np.abs(batch["pid"]), axis=None)), dtype=np.int64)
        if flat.size == 0:
            continue
        unique, counts = np.unique(flat, return_counts=True)
        for value, count in zip(unique, counts, strict=True):
            counter[str(value)] += int(count)
    return dict(counter.most_common(30))


def aggregate_energy_status(value_summary: dict[str, Any], sample_type: str) -> dict[str, Any]:
    energies: Counter[str] = Counter()
    min_values: list[float] = []
    max_values: list[float] = []
    for filename, file_summary in value_summary.items():
        if ("Data" in filename) != (sample_type == "data"):
            continue
        tree_summary = file_summary.get("t", {})
        energy_summary = tree_summary.get("energy_summary", {})
        energies.update(energy_summary.get("counts", tree_summary.get("energy_counts", {})))
        if energy_summary.get("min_energy") is not None:
            min_values.append(float(energy_summary["min_energy"]))
        if energy_summary.get("max_energy") is not None:
            max_values.append(float(energy_summary["max_energy"]))
    energy_values = sorted(float(value) for value in energies)
    return {
        "unique_energy_values": len(energy_values),
        "min_energy": min(min_values) if min_values else None,
        "max_energy": max(max_values) if max_values else None,
        "top_energy_counts": dict(energies.most_common(20)),
    }


def build_recovery_status() -> dict[str, Any]:
    records = discover_local_files()
    root_metadata = inspect_root_metadata(records)
    value_summary = summarize_tree_values(records)
    aux_candidates = local_auxiliary_candidates(records)
    event_summary = read_json(PHASE2_OUT / "event_summary.json")
    inventory = read_json(PHASE2_OUT / "sample_inventory.json")

    lepton_gate = event_summary["lepton_recoverability"]
    data_energy = aggregate_energy_status(value_summary, "data")
    mc_energy = aggregate_energy_status(value_summary, "mc")
    leptonic_file_candidates = [
        record for record in records if record["name_suggests_leptonic"] and record["is_root"]
    ]
    local_lumi_candidates = [
        item
        for item in aux_candidates
        if item["name_suggests_lumi_or_energy"] and item["suffix"] != ".root"
    ]
    candidate_branch_files = {
        name: info
        for name, info in root_metadata.items()
        if info.get("candidate_tree_names") or info.get("candidate_branch_names")
    }

    checks = [
        {
            "name": "local_tree_and_branch_label_recovery",
            "status": "blocked",
            "evidence": [
                "`process` is constant at -1 in reconstructed and generator trees.",
                "No local branch provides validated q qbar, e+e-, mu+mu-, or tau+tau- labels.",
                f"Candidate branch/tree metadata found in {len(candidate_branch_files)} ROOT files, but these are generic names rather than validated channel labels.",
            ],
        },
        {
            "name": "inclusive_or_leptonic_sample_availability",
            "status": "blocked",
            "evidence": [
                f"Local ROOT filenames suggesting leptonic samples: {len(leptonic_file_candidates)}.",
                f"Phase 2 strict two-charged data seed count: {lepton_gate['data_seed_counts'].get('strict_two_charged', 0)}.",
                f"Phase 2 low-multiplicity data seed count: {lepton_gate['data_seed_counts'].get('low_multiplicity', 0)}.",
            ],
        },
        {
            "name": "pid_or_lepton_id_mapping",
            "status": "blocked",
            "evidence": [
                "No local auxiliary PID mapping file was found.",
                "Reconstructed `pid` does not provide validated electron or muon seeds in data.",
                "Generator-level compact `pid` values are not an analysis-grade ALEPH lepton-ID schema.",
            ],
        },
        {
            "name": "independent_luminosity_and_beam_energy_table",
            "status": "blocked",
            "evidence": [
                f"Local non-ROOT luminosity/beam-energy candidates: {len(local_lumi_candidates)}.",
                "The Phase 3 public-search record did not recover a machine-readable final ALEPH per-energy/period table.",
                "Luminosity must not be derived from local event counts.",
            ],
        },
        {
            "name": "off_peak_detector_level_mc",
            "status": "blocked",
            "evidence": [
                f"Data energy range from local metadata: {data_energy['min_energy']} to {data_energy['max_energy']} GeV.",
                f"MC energy range from local metadata: {mc_energy['min_energy']} to {mc_energy['max_energy']} GeV.",
                f"MC unique reconstructed energy values: {mc_energy['unique_energy_values']}.",
            ],
        },
    ]

    original_measurement_can_resume = all(check["status"] == "recovered" for check in checks)
    return {
        "created_utc": datetime.now(UTC).replace(microsecond=0).isoformat(),
        "scope": "recovery_and_hadronic_diagnostics_only",
        "original_measurement_can_resume_from_available_inputs": original_measurement_can_resume,
        "data_dir": str(DATA_DIR),
        "mc_dir": str(MC_DIR),
        "local_file_counts": {
            "phase2_data_files": inventory["summary"]["data_files"],
            "phase2_mc_files": inventory["summary"]["mc_files"],
            "root_files_ok": inventory["summary"]["root_files_ok"],
            "non_root_files": inventory["summary"]["non_root_files"],
        },
        "data_energy_status": data_energy,
        "mc_energy_status": mc_energy,
        "checks": checks,
        "external_search_status": EXTERNAL_SEARCH_STATUS,
        "local_auxiliary_candidates": aux_candidates,
        "candidate_branch_files": candidate_branch_files,
        "local_value_summary": value_summary,
    }


def build_strategy_blockers(recovery_status: dict[str, Any]) -> dict[str, Any]:
    blockers = {
        "full_measurement_status": "blocked",
        "can_quote_R_l_N_nu_alpha_s": False,
        "can_quote_M_Z_Gamma_Z_sigma0_had": False,
        "blocking_inputs": [
            {
                "input": "inclusive or leptonic event samples, or published per-channel counts",
                "status": "missing",
                "needed_for": "R_l, N_nu, alpha_s(M_Z)",
            },
            {
                "input": "validated q qbar/e/mu/tau labels or authoritative PID/lepton-ID mapping",
                "status": "missing",
                "needed_for": "four-channel selection and migration corrections",
            },
            {
                "input": "independent luminosity and beam-energy table with uncertainties/correlations",
                "status": "missing",
                "needed_for": "absolute cross sections and lineshape parameters",
            },
            {
                "input": "off-peak detector-level MC or validated acceptance-versus-energy correction",
                "status": "missing",
                "needed_for": "scan-dependent efficiency and acceptance across data energies",
            },
        ],
        "resume_requirement": (
            "If any missing input is recovered later, update the strategy and "
            "send the revised four-channel path through the required review "
            "before activating Phase 4 inference."
        ),
        "recovery_checks": [
            {"name": check["name"], "status": check["status"]} for check in recovery_status["checks"]
        ],
    }
    if recovery_status["original_measurement_can_resume_from_available_inputs"]:
        blockers["full_measurement_status"] = "conditionally_recovered_needs_strategy_review"
    return blockers


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    recovery_status = build_recovery_status()
    blockers = build_strategy_blockers(recovery_status)
    recovery_path = OUT / "recovery_status.json"
    blocker_path = OUT / "strategy_blockers.json"
    recovery_path.write_text(json.dumps(clean_json(recovery_status), indent=2, sort_keys=True) + "\n")
    blocker_path.write_text(json.dumps(clean_json(blockers), indent=2, sort_keys=True) + "\n")
    log.info("Wrote %s", recovery_path)
    log.info("Wrote %s", blocker_path)


if __name__ == "__main__":
    main()
