from __future__ import annotations

import json
import logging
import math
import time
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
PHASE2_OUT = ROOT / "phase2_exploration" / "outputs"
PHASE4_INPUTS = ROOT / "phase4_inference" / "4a_expected" / "outputs"

THRUST_BINS = np.array([0.0, 0.02, 0.04, 0.06, 0.08, 0.10, 0.12, 0.16, 0.20, 0.30, 0.50])
THRUST_RECOMPUTE_SLICE = 1000
THRUST_MAX_START_AXES = 12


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


def write_json(path: Path, payload: dict[str, Any]) -> None:
    path.write_text(json.dumps(clean_json(payload), indent=2, sort_keys=True) + "\n")
    log.info("Wrote %s", path)


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text())


def created_utc() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat()


def discover_records() -> list[dict[str, Any]]:
    inventory = read_json(PHASE2_OUT / "sample_inventory.json")
    return [
        record
        for record in inventory["files"]
        if record.get("root_status") == "ok" and "t" in record.get("trees", {})
    ]


def bool_array(batch: ak.Array, name: str, default: bool = False) -> np.ndarray:
    if name not in batch.fields:
        return np.full(len(batch), default, dtype=bool)
    return np.asarray(ak.to_numpy(batch[name]), dtype=bool)


def scalar_array(batch: ak.Array, name: str, default: float = np.nan) -> np.ndarray:
    if name not in batch.fields:
        return np.full(len(batch), default, dtype=np.float64)
    return np.asarray(ak.to_numpy(batch[name]), dtype=np.float64)


def finite_selection_mask(batch: ak.Array) -> np.ndarray:
    mask = bool_array(batch, "passesAll")
    for branch in ("Energy", "Thrust", "nParticle", "nChargedHadrons"):
        if branch in batch.fields:
            mask &= np.isfinite(scalar_array(batch, branch))
    return mask


def scan_group(energy: float) -> str:
    if not math.isfinite(energy):
        return "missing_energy"
    if energy < 90.3:
        return "low_scan"
    if energy > 92.1:
        return "high_scan"
    if 91.10 <= energy <= 91.30:
        return "peak"
    return "near_peak_side"


def update_counter(counter: Counter[tuple[Any, ...]], key: tuple[Any, ...], selected: int, unselected: int) -> None:
    counter[(*key, "selected")] += selected
    counter[(*key, "unselected")] += unselected


def load_nearest_published_mapping() -> dict[str, Any]:
    path = PHASE4_INPUTS / "aleph_ep_99_104_mapping.json"
    if not path.exists():
        return {"status": "not_available", "source": str(path), "file_mappings": {}}
    payload = read_json(path)
    return {
        "status": "available_for_preparation_only",
        "source": str(path),
        "caution": payload.get("conclusion"),
        "file_mappings": {
            item["file"]: {
                "year": item.get("year"),
                "max_residual_gev": item.get("max_residual_gev"),
                "residual_p95_gev": item.get("residual_p95_gev"),
                "nearest_table4_assignment_event_counts": item.get("nearest_table4_assignment_event_counts", {}),
            }
            for item in payload.get("file_mappings", [])
        },
    }


def build_hadronic_yields(records: list[dict[str, Any]]) -> dict[str, Any]:
    rows_by_key: Counter[tuple[Any, ...]] = Counter()
    file_rows = []
    total_entries = 0
    total_selected = 0
    for record in records:
        if record["sample_type"] != "data":
            continue
        file_entries = 0
        file_selected = 0
        with uproot.open(record["path"]) as root_file:
            tree = root_file["t"]
            branches = [name for name in ("Energy", "year", "passesAll", "Thrust", "nParticle", "nChargedHadrons") if name in tree.keys()]
            for batch in tree.iterate(branches, step_size="100 MB", library="ak"):
                energy = np.round(scalar_array(batch, "Energy"), 6)
                years = scalar_array(batch, "year")
                selected_mask = finite_selection_mask(batch)
                file_entries += len(batch)
                file_selected += int(np.count_nonzero(selected_mask))
                unique_pairs = sorted(set(zip(years.astype(int), energy.astype(float), strict=True)))
                for year, energy_value in unique_pairs:
                    group_mask = (years.astype(int) == year) & (energy == energy_value)
                    selected = int(np.count_nonzero(group_mask & selected_mask))
                    total = int(np.count_nonzero(group_mask))
                    update_counter(
                        rows_by_key,
                        (record["name"], year, float(energy_value), scan_group(float(energy_value))),
                        selected,
                        total - selected,
                    )
        total_entries += file_entries
        total_selected += file_selected
        file_rows.append(
            {
                "file": record["name"],
                "year_from_filename_or_branch": int(record.get("year") or 0) if record.get("year") else None,
                "entries": file_entries,
                "selected_count": file_selected,
                "unselected_count": file_entries - file_selected,
                "selection": "stored passesAll with finite Energy/Thrust/nParticle/nChargedHadrons",
                "provenance": "measured_from_archived_data",
            }
        )

    grouped_rows = []
    grouped_totals: Counter[tuple[str, str]] = Counter()
    for key_tuple, count in rows_by_key.items():
        file_name, year, energy_value, group, state = key_tuple
        grouped_totals[(group, state)] += count
        if state == "selected":
            unselected = rows_by_key.get((file_name, year, energy_value, group, "unselected"), 0)
            grouped_rows.append(
                {
                    "file": file_name,
                    "year": int(year),
                    "local_energy_gev": float(energy_value),
                    "local_scan_group": group,
                    "selected_count": int(count),
                    "unselected_count": int(unselected),
                    "total_count": int(count + unselected),
                    "selection": "stored passesAll with finite Energy/Thrust/nParticle/nChargedHadrons",
                    "provenance": "measured_from_archived_data",
                }
            )

    scan_group_rows = []
    for group in sorted({key[0] for key in grouped_totals}):
        selected = grouped_totals.get((group, "selected"), 0)
        unselected = grouped_totals.get((group, "unselected"), 0)
        scan_group_rows.append(
            {
                "local_scan_group": group,
                "selected_count": int(selected),
                "unselected_count": int(unselected),
                "total_count": int(selected + unselected),
                "provenance": "measured_from_archived_data",
            }
        )

    return {
        "created_utc": created_utc(),
        "description": "Hadronic selected yields from local archived ALEPH aftercut data.",
        "selection_definition": {
            "numerator": "events in reconstructed `t` tree passing stored `passesAll` and finite Energy/Thrust/nParticle/nChargedHadrons checks",
            "not_applied": "no luminosity, cross-section, background, or efficiency correction is applied in Phase 3",
        },
        "provenance": "measured_from_archived_data",
        "anti_tautology_guard": "Luminosity is not derived from counts; these are pre-correction selected yields only.",
        "totals": {
            "entries": int(total_entries),
            "selected_count": int(total_selected),
            "unselected_count": int(total_entries - total_selected),
        },
        "file_rows": file_rows,
        "local_energy_rows": sorted(grouped_rows, key=lambda row: (row["year"], row["file"], row["local_energy_gev"])),
        "local_scan_group_rows": scan_group_rows,
        "published_mapping_preparation": load_nearest_published_mapping(),
    }


def count_tree_flags(tree: uproot.behaviors.TBranch.TTree, branches: tuple[str, ...]) -> dict[str, Any]:
    output: dict[str, Any] = {"entries": int(tree.num_entries)}
    counters = {branch: 0 for branch in branches if branch in tree.keys()}
    finite_thrust = 0
    energy_values: Counter[str] = Counter()
    read_branches = [branch for branch in (*branches, "Thrust", "Energy") if branch in tree.keys()]
    for batch in tree.iterate(read_branches, step_size="100 MB", library="ak"):
        for branch in counters:
            counters[branch] += int(np.count_nonzero(bool_array(batch, branch)))
        if "Thrust" in batch.fields:
            thrust = scalar_array(batch, "Thrust")
            finite_thrust += int(np.count_nonzero(np.isfinite(thrust)))
        if "Energy" in batch.fields:
            energies = np.round(scalar_array(batch, "Energy"), 6)
            unique, counts = np.unique(energies[np.isfinite(energies)], return_counts=True)
            for value, count in zip(unique, counts, strict=True):
                energy_values[str(float(value))] += int(count)
    output["flag_counts"] = counters
    output["finite_thrust_entries"] = finite_thrust
    output["energy_counts"] = dict(energy_values.most_common())
    return output


def binomial_uncertainty(k: int, n: int) -> float | None:
    if n <= 0:
        return None
    eff = k / n
    return math.sqrt(eff * (1.0 - eff) / n)


def build_efficiency_inputs(records: list[dict[str, Any]]) -> dict[str, Any]:
    reco_entries = 0
    reco_selected = 0
    reco_selected_isr = 0
    tgen_entries = 0
    tgen_before_entries = 0
    tree_summaries = []
    for record in records:
        if record["sample_type"] != "mc":
            continue
        with uproot.open(record["path"]) as root_file:
            t_summary = count_tree_flags(root_file["t"], ("passesAll", "passesISR"))
            reco_entries += int(t_summary["entries"])
            reco_selected += int(t_summary["flag_counts"].get("passesAll", 0))
            if "passesAll" in root_file["t"].keys() and "passesISR" in root_file["t"].keys():
                for batch in root_file["t"].iterate(["passesAll", "passesISR"], step_size="100 MB", library="ak"):
                    reco_selected_isr += int(np.count_nonzero(bool_array(batch, "passesAll") & bool_array(batch, "passesISR")))
            item = {"file": record["name"], "t": t_summary}
            if "tgen" in root_file:
                gen_summary = count_tree_flags(root_file["tgen"], ("passesAll", "passesISR"))
                tgen_entries += int(gen_summary["entries"])
                item["tgen"] = gen_summary
            if "tgenBefore" in root_file:
                before_summary = count_tree_flags(root_file["tgenBefore"], ("passesAll", "passesISR"))
                tgen_before_entries += int(before_summary["entries"])
                item["tgenBefore"] = before_summary
            tree_summaries.append(item)

    options = [
        {
            "name": "archive_selection_retention_conditional_on_reconstructed_t",
            "numerator_definition": "reconstructed MC `t` entries passing stored `passesAll`",
            "denominator_definition": "all reconstructed MC `t` entries in the aftercut archive",
            "numerator": reco_selected,
            "denominator": reco_entries,
            "efficiency": reco_selected / reco_entries if reco_entries else None,
            "stat_uncertainty_binomial": binomial_uncertainty(reco_selected, reco_entries),
            "provenance": "measured_from_MC",
            "limitation": "conditional on events already present in reconstructed aftercut ntuples; not a full generated-to-selected efficiency",
        },
        {
            "name": "generated_before_to_reconstructed_selected_efficiency_candidate",
            "numerator_definition": "reconstructed MC `t` entries passing stored `passesAll`",
            "denominator_definition": "all MC `tgenBefore` entries, interpreted only as a pre-reconstruction/pre-selection generated population candidate",
            "numerator": reco_selected,
            "denominator": tgen_before_entries,
            "efficiency": reco_selected / tgen_before_entries if tgen_before_entries else None,
            "stat_uncertainty_binomial": binomial_uncertainty(reco_selected, tgen_before_entries),
            "provenance": "measured_from_MC",
            "limitation": "`tgenBefore` has more entries than `t` and must be semantically validated before use as a nominal denominator",
        },
        {
            "name": "paired_tgen_to_reconstructed_selected_efficiency_candidate",
            "numerator_definition": "reconstructed MC `t` entries passing stored `passesAll`",
            "denominator_definition": "MC `tgen` entries; entry count matches reconstructed `t` in the local MC",
            "numerator": reco_selected,
            "denominator": tgen_entries,
            "efficiency": reco_selected / tgen_entries if tgen_entries else None,
            "stat_uncertainty_binomial": binomial_uncertainty(reco_selected, tgen_entries),
            "provenance": "measured_from_MC",
            "limitation": "not a generated-before-selection efficiency because `tgen` already has the reconstructed-entry count",
        },
        {
            "name": "isr_selected_reconstructed_candidate",
            "numerator_definition": "reconstructed MC `t` entries passing both `passesAll` and `passesISR`",
            "denominator_definition": "all reconstructed MC `t` entries in the aftercut archive",
            "numerator": reco_selected_isr,
            "denominator": reco_entries,
            "efficiency": reco_selected_isr / reco_entries if reco_entries else None,
            "stat_uncertainty_binomial": binomial_uncertainty(reco_selected_isr, reco_entries),
            "provenance": "measured_from_MC",
            "limitation": "selection-level ISR flag accounting only; not a radiative-correction model",
        },
    ]
    return {
        "created_utc": created_utc(),
        "mc_energy_coverage": "local MC reconstructed `Energy` is 91.199997 GeV only",
        "provenance": "measured_from_MC",
        "no_cross_section_back_substitution": True,
        "efficiency_options": options,
        "recommended_phase4a_use": (
            "Use local MC options only as near-peak detector/selection inputs. "
            "Do not extrapolate off peak without published/cited acceptance-versus-energy handling or additional MC."
        ),
        "tree_summaries": tree_summaries,
    }


def thrust_like_branches(schema: dict[str, Any], sample_file: str, tree_name: str) -> list[str]:
    if sample_file not in schema["schemas"] or tree_name not in schema["schemas"][sample_file]:
        return []
    return sorted([name for name in schema["schemas"][sample_file][tree_name]["branches"] if "Thrust" in name])


def thrust_value(momentum: np.ndarray) -> float:
    norms = np.linalg.norm(momentum, axis=1)
    valid = np.isfinite(norms) & (norms > 0.0)
    vectors = momentum[valid]
    norms = norms[valid]
    denominator = float(np.sum(norms))
    if vectors.size == 0 or denominator <= 0.0:
        return math.nan

    order = np.argsort(norms)[::-1]
    starts = [vectors[index] / norms[index] for index in order[:THRUST_MAX_START_AXES]]
    starts.extend(
        [
            np.array([1.0, 0.0, 0.0]),
            np.array([0.0, 1.0, 0.0]),
            np.array([0.0, 0.0, 1.0]),
        ]
    )
    best = 0.0
    for start in starts:
        axis = start.astype(np.float64)
        axis_norm = np.linalg.norm(axis)
        if axis_norm <= 0.0:
            continue
        axis /= axis_norm
        previous_value = -1.0
        for _ in range(50):
            projections = vectors @ axis
            signed_sum = np.sum(vectors * np.where(projections >= 0.0, 1.0, -1.0)[:, None], axis=0)
            signed_norm = np.linalg.norm(signed_sum)
            if signed_norm <= 0.0:
                break
            axis = signed_sum / signed_norm
            value = float(np.sum(np.abs(vectors @ axis)) / denominator)
            if abs(value - previous_value) < 1.0e-12:
                break
            previous_value = value
        best = max(best, previous_value)
    return best


def recompute_thrust_for_record(record: dict[str, Any], entry_stop: int) -> dict[str, Any]:
    start_time = time.perf_counter()
    with uproot.open(record["path"]) as root_file:
        tree = root_file["t"]
        branches = [branch for branch in ("px", "py", "pz", "Thrust", "passesAll") if branch in tree.keys()]
        batch = tree.arrays(branches, entry_stop=entry_stop, library="ak")
    archive = scalar_array(batch, "Thrust")
    selected = bool_array(batch, "passesAll", default=True)
    px = batch["px"]
    py = batch["py"]
    pz = batch["pz"]
    recomputed = []
    for event_px, event_py, event_pz in zip(px, py, pz, strict=True):
        momentum = np.column_stack(
            [
                np.asarray(ak.to_numpy(event_px), dtype=np.float64),
                np.asarray(ak.to_numpy(event_py), dtype=np.float64),
                np.asarray(ak.to_numpy(event_pz), dtype=np.float64),
            ]
        )
        recomputed.append(thrust_value(momentum))
    recomputed_array = np.asarray(recomputed, dtype=np.float64)
    valid = selected & np.isfinite(archive) & np.isfinite(recomputed_array)
    diff = recomputed_array[valid] - archive[valid]
    return {
        "sample_type": record["sample_type"],
        "file": record["name"],
        "entries_requested": entry_stop,
        "entries_processed": int(len(batch)),
        "selected_valid_entries_compared": int(np.count_nonzero(valid)),
        "algorithm": "iterative multi-start maximization of sum |p dot n| / sum |p| using reconstructed px/py/pz",
        "elapsed_seconds": time.perf_counter() - start_time,
        "archive_branch": "t/Thrust",
        "mean_delta_recomputed_minus_branch": float(np.mean(diff)) if diff.size else None,
        "rms_delta": float(np.sqrt(np.mean(diff * diff))) if diff.size else None,
        "median_abs_delta": float(np.median(np.abs(diff))) if diff.size else None,
        "max_abs_delta": float(np.max(np.abs(diff))) if diff.size else None,
        "fraction_abs_delta_lt_1e_minus_3": float(np.mean(np.abs(diff) < 1.0e-3)) if diff.size else None,
        "fraction_abs_delta_lt_1e_minus_2": float(np.mean(np.abs(diff) < 1.0e-2)) if diff.size else None,
        "validation_status": "pass_slice" if diff.size and float(np.median(np.abs(diff))) < 1.0e-3 else "investigate",
    }


def response_summary_for_mc(records: list[dict[str, Any]]) -> dict[str, Any]:
    pair_counts = Counter()
    migration = np.zeros((len(THRUST_BINS) - 1, len(THRUST_BINS) - 1), dtype=np.int64)
    selected_total = 0
    selected_finite_pair = 0
    tgen_before_key_matches = []
    for record in records:
        if record["sample_type"] != "mc":
            continue
        with uproot.open(record["path"]) as root_file:
            t_tree = root_file["t"]
            tgen_tree = root_file["tgen"]
            before_tree = root_file["tgenBefore"]
            if t_tree.num_entries == tgen_tree.num_entries:
                pair_counts["t_tgen_equal_entries_files"] += 1
            else:
                pair_counts["t_tgen_unequal_entries_files"] += 1
            for t_batch, gen_batch in zip(
                t_tree.iterate(["Thrust", "passesAll", "EventNo", "RunNo"], step_size="100 MB", library="ak"),
                tgen_tree.iterate(["Thrust", "EventNo", "RunNo"], step_size="100 MB", library="ak"),
                strict=True,
            ):
                selected = bool_array(t_batch, "passesAll")
                selected_total += int(np.count_nonzero(selected))
                reco_tau = 1.0 - scalar_array(t_batch, "Thrust")
                gen_tau = 1.0 - scalar_array(gen_batch, "Thrust")
                finite = selected & np.isfinite(reco_tau) & np.isfinite(gen_tau)
                selected_finite_pair += int(np.count_nonzero(finite))
                reco_bins = np.digitize(reco_tau[finite], THRUST_BINS) - 1
                gen_bins = np.digitize(gen_tau[finite], THRUST_BINS) - 1
                valid_bins = (
                    (reco_bins >= 0)
                    & (reco_bins < migration.shape[0])
                    & (gen_bins >= 0)
                    & (gen_bins < migration.shape[1])
                )
                for reco_bin, gen_bin in zip(reco_bins[valid_bins], gen_bins[valid_bins], strict=True):
                    migration[int(reco_bin), int(gen_bin)] += 1
            t_keys = load_event_keys(t_tree)
            before_keys = load_event_keys(before_tree)
            matched = len(t_keys & before_keys)
            tgen_before_key_matches.append(
                {
                    "file": record["name"],
                    "t_entries": int(t_tree.num_entries),
                    "tgenBefore_entries": int(before_tree.num_entries),
                    "unique_t_keys": len(t_keys),
                    "unique_tgenBefore_keys": len(before_keys),
                    "t_keys_found_in_tgenBefore": matched,
                    "t_key_match_fraction": matched / len(t_keys) if t_keys else None,
                }
            )
    diagonal = int(np.trace(migration))
    total_response = int(np.sum(migration))
    return {
        "t_to_tgen": {
            "pairing_basis": "same file and entry order; checked entry counts match for local MC",
            "pair_counts": dict(pair_counts),
            "selected_reco_events": int(selected_total),
            "selected_finite_reco_truth_pairs": int(selected_finite_pair),
            "tau_bins": THRUST_BINS.tolist(),
            "migration_counts_reco_rows_truth_columns": migration.tolist(),
            "diagonal_count": diagonal,
            "response_entries_in_bins": total_response,
            "diagonal_fraction": diagonal / total_response if total_response else None,
            "preparation_status": "usable_for_phase4_closure_tests" if total_response and diagonal / total_response >= 0.5 else "requires_binning_or_method_review",
        },
        "t_to_tgenBefore": {
            "pairing_basis": "not entry-aligned because `tgenBefore` has more entries; event-key matching checked as feasibility evidence",
            "event_key_match_summaries": tgen_before_key_matches,
            "preparation_status": "candidate_efficiency_denominator_or_unmatched_truth_population; do not use as nominal response without semantic review",
        },
    }


def load_event_keys(tree: uproot.behaviors.TBranch.TTree) -> set[tuple[int, int]]:
    keys: set[tuple[int, int]] = set()
    branches = [branch for branch in ("RunNo", "EventNo") if branch in tree.keys()]
    if len(branches) != 2:
        return keys
    for batch in tree.iterate(branches, step_size="100 MB", library="ak"):
        runs = scalar_array(batch, "RunNo").astype(np.int64)
        events = scalar_array(batch, "EventNo").astype(np.int64)
        keys.update(zip(runs.tolist(), events.tolist(), strict=True))
    return keys


def build_thrust_validation(records: list[dict[str, Any]]) -> dict[str, Any]:
    schema = read_json(PHASE2_OUT / "schema_summary.json")
    data_file = next(record for record in records if record["sample_type"] == "data")
    mc_file = next(record for record in records if record["sample_type"] == "mc")
    branch_map = {
        "reconstructed_t_data": thrust_like_branches(schema, data_file["name"], "t"),
        "reconstructed_t_mc": thrust_like_branches(schema, mc_file["name"], "t"),
        "truth_tgen_mc": thrust_like_branches(schema, mc_file["name"], "tgen"),
        "truth_tgenBefore_mc": thrust_like_branches(schema, mc_file["name"], "tgenBefore"),
    }
    recomputation = [
        recompute_thrust_for_record(data_file, THRUST_RECOMPUTE_SLICE),
        recompute_thrust_for_record(mc_file, THRUST_RECOMPUTE_SLICE),
    ]
    response = response_summary_for_mc(records)
    return {
        "created_utc": created_utc(),
        "observable": "tau = 1 - Thrust",
        "branch_map": branch_map,
        "recompute_slice": {
            "requested_events_per_sample": THRUST_RECOMPUTE_SLICE,
            "results": recomputation,
            "feasibility_decision": "slice_recompute_completed; full recomputation deferred because Phase 3 only validates branch semantics and prepares response inputs",
        },
        "response_feasibility": response,
        "d19_semantics_warning": (
            "Branch presence and numerical recomputation do not by themselves prove neutrino, FSR, ISR, or stable-particle semantics. "
            "Phase 4 must use cited/published semantics or validated archive documentation before final unfolding."
        ),
        "provenance": {
            "detector_level": "archived_data_and_MC",
            "truth_level": "measured_from_MC",
        },
    }


def build_comparison_results(
    yields: dict[str, Any],
    efficiency: dict[str, Any],
    thrust: dict[str, Any],
) -> dict[str, Any]:
    mapping = yields["published_mapping_preparation"]
    exact_energy_rows = len(yields["local_energy_rows"])
    scan_groups = yields["local_scan_group_rows"]
    return {
        "created_utc": created_utc(),
        "scope": "preparation_level_comparisons_not_final_inference",
        "scan_grouping_options": [
            {
                "option": "exact_local_energy_by_year_file",
                "status": "prepared",
                "rows": exact_energy_rows,
                "strength": "maximally faithful to local metadata",
                "limitation": "many local energy values must be matched to reviewed luminosity/beam-energy inputs before cross sections",
            },
            {
                "option": "coarse_local_scan_groups",
                "status": "prepared",
                "rows": len(scan_groups),
                "groups": scan_groups,
                "strength": "useful for stability and off-peak inventory",
                "limitation": "too coarse for final lineshape fit without published point mapping",
            },
            {
                "option": "nearest_published_ALEPH_table4_assignment",
                "status": mapping["status"],
                "source": mapping["source"],
                "strength": "prepares period/energy matching against recovered ALEPH PDF transcription",
                "limitation": mapping.get("caution", "mapping not available"),
            },
        ],
        "efficiency_acceptance_options": efficiency["efficiency_options"],
        "thrust_correction_options": [
            {
                "option": "OPAL_style_bin_by_bin_t_to_tgen",
                "status": thrust["response_feasibility"]["t_to_tgen"]["preparation_status"],
                "diagonal_fraction": thrust["response_feasibility"]["t_to_tgen"]["diagonal_fraction"],
                "phase4_requirement": "split-sample closure and stress tests before any corrected thrust or alpha_s quote",
            },
            {
                "option": "response_matrix_or_iterative_unfolding_t_to_tgen",
                "status": "prepared_as_mandatory_cross_check",
                "phase4_requirement": "build full response, covariance, closure, stress, and method comparison",
            },
            {
                "option": "moment_level_correction_cross_check",
                "status": "feasible_preparation_only",
                "phase4_requirement": "use only as cross-check unless distribution-level correction fails with documented remediation",
            },
            {
                "option": "t_to_tgenBefore_efficiency_or_unmatched_truth",
                "status": thrust["response_feasibility"]["t_to_tgenBefore"]["preparation_status"],
                "phase4_requirement": "settle tree semantics before nominal use",
            },
        ],
    }


def build_blocked_lepton_evidence() -> dict[str, Any]:
    phase2_yields = read_json(PHASE2_OUT / "yields.json")
    event_summary = read_json(PHASE2_OUT / "event_summary.json")
    recovery = read_json(OUT / "recovery_status.json") if (OUT / "recovery_status.json").exists() else {}
    return {
        "created_utc": created_utc(),
        "status": "blocked_independent_local_lepton_channels_preserved",
        "provenance": "measured_from_archived_data_and_MC_metadata",
        "evidence": {
            "phase2_seed_counts": {
                "data": phase2_yields["data"]["seed_counts"],
                "mc": phase2_yields["mc"]["seed_counts"],
            },
            "process_counts": {
                "data": phase2_yields["data"]["process_counts"],
                "mc": phase2_yields["mc"]["process_counts"],
            },
            "lepton_recoverability_gate": event_summary["lepton_recoverability"],
            "phase3_recovery_checks": recovery.get("checks", []),
        },
        "blocked_quantities": [
            "independent local e+e- selected yields",
            "independent local mu+mu- selected yields",
            "independent local tau+tau- selected yields",
            "local event-count R_l",
            "local Gamma_l",
            "local invisible-width N_nu",
            "local R_l-based alpha_s(M_Z)",
        ],
        "allowed_later_use": "published-input-derived R_l/N_nu only with explicit provenance and D21 independence classification",
    }


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    records = discover_records()
    log.info("Processing corrected Phase 3 scope for %s usable records", len(records))
    yields = build_hadronic_yields(records)
    efficiency = build_efficiency_inputs(records)
    thrust = build_thrust_validation(records)
    comparisons = build_comparison_results(yields, efficiency, thrust)
    blocked = build_blocked_lepton_evidence()
    write_json(OUT / "hadronic_yields_corrected_scope.json", yields)
    write_json(OUT / "hadronic_efficiency_inputs_corrected_scope.json", efficiency)
    write_json(OUT / "thrust_branch_validation_corrected_scope.json", thrust)
    write_json(OUT / "phase3_comparison_corrected_scope.json", comparisons)
    write_json(OUT / "blocked_lepton_evidence_corrected_scope.json", blocked)


if __name__ == "__main__":
    main()
