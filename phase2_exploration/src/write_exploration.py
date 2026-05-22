from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Any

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
SELF_REVIEW = PHASE / "review" / "self"


def read_json(name: str) -> Any:
    return json.loads((OUT / name).read_text())


def read_optional_json(path: Path) -> Any | None:
    if not path.exists():
        return None
    return json.loads(path.read_text())


def clean_text(value: Any) -> str:
    return str(value).replace("tau+tau+", "tau+tau-")


def fmt_number(value: Any, digits: int = 3) -> str:
    if value is None:
        return "n/a"
    if isinstance(value, int):
        return f"{value:,}"
    if isinstance(value, float):
        if abs(value) >= 1000:
            return f"{value:,.0f}"
        return f"{value:.{digits}g}"
    return str(value)


def table(headers: list[str], rows: list[list[Any]]) -> str:
    output = ["| " + " | ".join(headers) + " |", "| " + " | ".join(["---"] * len(headers)) + " |"]
    for row in rows:
        output.append("| " + " | ".join(str(item) for item in row) + " |")
    return "\n".join(output)


def file_summary_rows(inventory: dict[str, Any], event_summary: dict[str, Any]) -> list[list[Any]]:
    by_file = {item["name"]: item for item in event_summary["files"]}
    rows: list[list[Any]] = []
    for record in inventory["files"]:
        name = record["name"]
        trees = record.get("trees", {})
        t_entries = trees.get("t", {}).get("num_entries", "n/a")
        event_info = by_file.get(name, {})
        energy = event_info.get("ranges", {}).get("energy", {})
        rows.append(
            [
                record["sample_type"],
                name,
                record.get("root_status", "not root"),
                fmt_number(t_entries),
                len(trees),
                fmt_number(energy.get("min")),
                fmt_number(energy.get("max")),
            ]
        )
    return rows


def schema_rows(inventory: dict[str, Any]) -> list[list[Any]]:
    rows: list[list[Any]] = []
    for tree_name, info in sorted(inventory["summary"]["trees"].items()):
        counts = info["branch_counts"]
        branch_text = f"{min(counts)}-{max(counts)}" if min(counts) != max(counts) else str(min(counts))
        rows.append([tree_name, info["files"], fmt_number(info["entries"]), branch_text])
    return rows


def variable_rows(variable_survey: dict[str, Any]) -> list[list[Any]]:
    rows: list[list[Any]] = []
    for key, item in sorted(variable_survey.items()):
        rows.append(
            [
                item["label"],
                fmt_number(item.get("data_entries")),
                fmt_number(item.get("mc_entries")),
                fmt_number(item.get("chi2_ndf"), digits=4),
                item.get("quality", "n/a"),
            ]
        )
    return rows


def audit_rows(weight_audit: dict[str, Any]) -> list[list[Any]]:
    selected = [
        "particleWeight",
        "weight",
        "process",
        "pid",
        "charge",
        "passesNTupleAfterCut",
        "passesNTrkMin",
        "passesMissP",
        "passesISR",
        "passesAll",
        "nChargedHadrons",
    ]
    aggregates: dict[str, dict[str, Any]] = {
        name: {"files": 0, "nontrivial": 0, "min": None, "max": None, "unique_examples": set()} for name in selected
    }
    for trees in weight_audit["files"].values():
        t_tree = trees.get("t", {})
        branches = t_tree.get("branches", {})
        for name in selected:
            if name not in branches:
                continue
            info = branches[name]
            agg = aggregates[name]
            agg["files"] += 1
            if info.get("non_trivial"):
                agg["nontrivial"] += 1
            if info.get("min") is not None:
                agg["min"] = info["min"] if agg["min"] is None else min(agg["min"], info["min"])
            if info.get("max") is not None:
                agg["max"] = info["max"] if agg["max"] is None else max(agg["max"], info["max"])
            values = info.get("unique_values")
            if isinstance(values, dict):
                for value in list(values)[:5]:
                    agg["unique_examples"].add(value)
    rows = []
    for name in selected:
        agg = aggregates[name]
        rows.append(
            [
                name,
                agg["files"],
                agg["nontrivial"],
                fmt_number(agg["min"]),
                fmt_number(agg["max"]),
                ", ".join(sorted(agg["unique_examples"]))[:60] or "continuous or overflow",
            ]
        )
    return rows


def figure_markdown(captions: dict[str, Any]) -> str:
    blocks = []
    for key, info in captions.items():
        label = key.replace("_", "-")
        blocks.append(f"![{info['caption']}]({info['pdf']}){{#fig:phase2-{label}}}")
    return "\n\n".join(blocks)


def pdf_build_section(result: dict[str, Any] | None) -> list[str]:
    if result is None:
        return [
            "## PDF Build Stub Test",
            "",
            "The Phase 2 PDF build stub test has not been recorded yet. Run `pixi run p2-self-review` to create the temporary Phase 5 stub, run `pixi run build-pdf`, remove the generated files, and write the result into `phase2_exploration/review/self/`.",
            "",
        ]
    status = str(result.get("status", "unknown")).upper()
    return_code = result.get("return_code", "n/a")
    elapsed = result.get("elapsed_seconds")
    elapsed_text = f"{elapsed:.1f} seconds" if isinstance(elapsed, (int, float)) else "n/a"
    warning = ""
    if result.get("nonfatal_glob_warning"):
        warning = " The command emitted the known non-fatal pandoc-crossref glob warning before completing."
    if result.get("status") == "pass":
        detail = f"The required stub build passed with return code {return_code} in {elapsed_text}.{warning}"
    else:
        detail = (
            f"The required stub build failed with return code {return_code} in {elapsed_text}. "
            f"Exact command and captured output are recorded in `phase2_exploration/review/self/pdf_build_stub_result.json`."
        )
    cleanup = "yes" if result.get("cleanup_complete") else "no"
    return [
        "## PDF Build Stub Test",
        "",
        f"Status: **{status}**. Command: `{result.get('command', 'pixi run build-pdf')}`.",
        "",
        detail,
        "",
        f"Temporary stub and generated Phase 5 files removed after the test: **{cleanup}**.",
        "",
    ]


def build_document() -> str:
    inventory = read_json("sample_inventory.json")
    weight_audit = read_json("weight_flag_audit.json")
    event_summary = read_json("event_summary.json")
    variable_survey = read_json("variable_survey.json")
    captions = read_json("figure_captions.json")
    pdf_result = read_optional_json(SELF_REVIEW / "pdf_build_stub_result.json")

    totals = event_summary["totals"]
    lepton = event_summary["lepton_recoverability"]
    truth = event_summary["truth_summary"]
    prototype = event_summary["prototype_runtime_estimate"]
    data_entries = totals["data"]["entries"]
    mc_entries = totals["mc"]["entries"]
    strategy_revision = "yes" if lepton["strategy_revision_input"] else "no"

    lines = [
        "# Phase 2 Exploration: ALEPH Z Lineshape and Alpha_s",
        "",
        "## Summary",
        "",
        f"Phase 2 inventoried the archived ALEPH files, audited event weights and quality flags, processed {fmt_number(data_entries)} data events and {fmt_number(mc_entries)} reconstructed MC events, and produced data/MC comparisons for the candidate Phase 3 variables. The central physics conclusion is that the operational lepton-channel recoverability gate from Phase 1 fails: the `aftercut` ntuples are compatible with hadronic preselection, no data event has `nChargedHadrons <= 2`, the local MC process label is constant, and no validated channel label or lepton-ID schema is present. This is a strategy revision input before Phase 3; the archive can support hadronic-Z diagnostics, but not an independent event-count measurement of $R_\\ell$, $N_\\nu$, or $\\alpha_s(M_Z)$ without additional channel counts, lepton samples, or validated external labels.",
        "",
        "## Required Context and Retrieval Status",
        "",
        "The requested LEP RAG corpus tools are not exposed in this execution environment. Phase 2 therefore uses the local ROOT schema as the authoritative source for branch availability and records public-source fallback context in `retrieval_log.md`; the fallback sources are the CERN ALEPH detector overview, the ALEPH detector performance paper, and the Phase 1 ALEPH/LEP lineshape references. The public detector sources confirm that ALEPH measured charged-particle momentum, calorimetric objects, electron/photon response, hadronic calorimetry, missing-energy information, and muon-system information, but they do not provide a mapping from this archive's compact `pid` values to an analysis-grade lepton-ID definition.",
        "",
        "## Complete Sample Inventory",
        "",
        f"The inventory found {inventory['summary']['root_files_ok']} ROOT files that opened successfully, {inventory['summary']['root_files_error']} ROOT files with open errors, and {inventory['summary']['non_root_files']} non-ROOT file. `Something.root` has no usable `t` tree, and the non-ROOT `Version` file is recorded in the inventory rather than silently ignored.",
        "",
        table(["Sample", "File", "Status", "`t` entries", "Trees", "Energy min", "Energy max"], file_summary_rows(inventory, event_summary)),
        "",
        "The complete branch-level schema is in `phase2_exploration/outputs/schema_summary.json`. The tree-level overview is:",
        "",
        table(["Tree", "Files", "Entries", "Branches per file"], schema_rows(inventory)),
        "",
        "## Data Quality and Weight/Flag Audit",
        "",
        "All branches whose names indicate event weights, pass flags, quality labels, process labels, particle IDs, charges, missing momentum, or event identity were audited for range, mean, finite fraction, and non-triviality. The audit intentionally excludes jet-grooming `ZCut` branches from event-quality treatment; those are algorithm parameters, not ntuple selection flags.",
        "",
        table(["Branch", "Files", "Non-trivial files", "Min", "Max", "Example values"], audit_rows(weight_audit)),
        "",
        "The most important audit finding is that `particleWeight` is constant while the per-particle `weight` branch is non-trivial. The `process` branch is constant at `-1` in both data and MC, so it cannot be used as a channel label. The pass flags are non-trivial and are retained as Phase 3 cut-flow inputs.",
        "",
        "## MC Generation and Truth-Level Archaeology",
        "",
        f"The reconstructed MC has {fmt_number(mc_entries)} `t` entries at a single energy value in the local files, while `tgen` has {fmt_number(truth['tgen']['entries'])} entries and `tgenBefore` has {fmt_number(truth['tgenBefore']['entries'])} entries. Both truth trees expose reconstructed-like kinematic and particle arrays, but no mother/daughter, status, hard-process, or channel-label branch is present in the local schema. The `process` branch is constant in `t`, `tgen`, and `tgenBefore`; the top `pid` values are compact archive codes rather than a validated PDG-based lepton-ID mapping.",
        "",
        table(
            ["Tree", "Entries", "Process labels", "Most common abs(pid) values"],
            [
                ["tgen", fmt_number(truth["tgen"]["entries"]), str(truth["tgen"]["process_counts"]), ", ".join(list(truth["tgen"]["pid_abs_top"])[:10])],
                ["tgenBefore", fmt_number(truth["tgenBefore"]["entries"]), str(truth["tgenBefore"]["process_counts"]), ", ".join(list(truth["tgenBefore"]["pid_abs_top"])[:10])],
            ],
        ),
        "",
        "This supports generator-level object comparisons only at the level of stable or archive-level particle arrays and event shapes. It does not support a four-channel migration matrix for q qbar, e+e-, mu+mu-, and tau+tau- without external labels.",
        "",
        "## `aftercut` Processing and Baseline Yields",
        "",
        "The data include years 1992, 1993, 1994, and 1995. The local MC is 1994-only, so the off-peak scan coverage in data is not mirrored by detector-level MC. The Phase 2 published-yield cross-check cannot yet compute preselection efficiency because an independent machine-readable luminosity and cross-section table has not been recovered; this remains a Phase 3/4 input and must not be back-calculated from event counts.",
        "",
        table(
            ["Sample", "Entries", "Years", "Process labels", "Hadronic seeds", "Low-mult seeds"],
            [
                [
                    "data",
                    fmt_number(data_entries),
                    str(totals["data"]["year_counts"]),
                    str(totals["data"]["process_counts"]),
                    fmt_number(totals["data"]["seed_counts"].get("hadronic_seed", 0)),
                    fmt_number(totals["data"]["seed_counts"].get("low_multiplicity", 0)),
                ],
                [
                    "MC",
                    fmt_number(mc_entries),
                    str(totals["mc"]["year_counts"]),
                    str(totals["mc"]["process_counts"]),
                    fmt_number(totals["mc"]["seed_counts"].get("hadronic_seed", 0)),
                    fmt_number(totals["mc"]["seed_counts"].get("low_multiplicity", 0)),
                ],
            ],
        ),
        "",
        "## Lepton-Channel Recoverability Decision",
        "",
        f"Gate status: **{lepton['status'].upper()}**. Strategy revision input: **{strategy_revision}**.",
        "",
        table(
            ["Seed or label", "Data", "MC"],
            [
                ["strict two charged", fmt_number(lepton["data_seed_counts"].get("strict_two_charged", 0)), fmt_number(lepton["mc_seed_counts"].get("strict_two_charged", 0))],
                ["low multiplicity", fmt_number(lepton["data_seed_counts"].get("low_multiplicity", 0)), fmt_number(lepton["mc_seed_counts"].get("low_multiplicity", 0))],
                ["electron PID diagnostic", fmt_number(lepton["data_seed_counts"].get("electron_pid_seed", 0)), fmt_number(lepton["mc_seed_counts"].get("electron_pid_seed", 0))],
                ["muon PID diagnostic", fmt_number(lepton["data_seed_counts"].get("muon_pid_seed", 0)), fmt_number(lepton["mc_seed_counts"].get("muon_pid_seed", 0))],
                ["tau topology diagnostic", fmt_number(lepton["data_seed_counts"].get("tau_topology_seed", 0)), fmt_number(lepton["mc_seed_counts"].get("tau_topology_seed", 0))],
            ],
        ),
        "",
        "The failure reasons recorded by the event exploration script are:",
        "",
        "\n".join(f"- {clean_text(reason)}" for reason in lepton["reasons"]),
        "",
        "The Phase 1 gate required finite e+e-, mu+mu-, and tau+tau- seed candidates with objective purity or contamination estimates in every nominal period. Phase 2 finds neither the strict two-prong data population nor the truth/control labels needed to estimate purity. Therefore $R_\\ell$, $N_\\nu$, and $\\alpha_s(M_Z)$ cannot be quoted as independent event-count measurements from these local `aftercut` ntuples without strategy revision.",
        "",
        "## Candidate Variable Survey",
        "",
        "Each candidate variable was compared between all data and the local 1994 MC after normalizing both histograms to unit area. The chi2/ndf values are exploratory modelling diagnostics, not final goodness-of-fit tests; the MC energy coverage mismatch and extremely high statistics make small shape differences numerically significant.",
        "",
        table(["Variable", "Data entries", "MC entries", "chi2/ndf", "Quality"], variable_rows(variable_survey)),
        "",
        "The missing-momentum variables are the only surveyed inputs that pass the exploratory `chi2/ndf <= 3` threshold. Multiplicity, visible momentum, and event-shape variables are useful diagnostics, but Phase 3 must either reject them as MVA inputs, calibrate them with independent closure, or document a cut-based use where the data/MC mismatch is not used as a tuned correction.",
        "",
        "## Figures",
        "",
        figure_markdown(captions),
        "",
        "## Strategy Revision Inputs",
        "",
        "- Phase 1 assumed e+e-, mu+mu-, and tau+tau- recoverability was unresolved but possible. Phase 2 found no strict two-prong data events, no validated lepton-ID schema, and no non-trivial MC channel labels. Implication: revise the strategy before Phase 3; do not proceed with an independent archive-only $R_\\ell$, $N_\\nu$, or $\\alpha_s(M_Z)$ event-count measurement.",
        "- Phase 1 required independent luminosity/beam-energy inputs before absolute lineshape measurements. Phase 2 did not recover a machine-readable published luminosity table. Implication: absolute $M_Z$, $\\Gamma_Z$, and $\\sigma^0_\\mathrm{had}$ fits remain blocked as measurements.",
        "- Phase 1 identified single-energy MC as a limitation. Phase 2 confirms the local detector-level MC is 1994-only and single-energy while data include off-peak scan points. Implication: off-peak data can be used for diagnostics only until an acceptance-versus-energy correction or uncertainty is formally established.",
        "",
        "## Code Reference",
        "",
        "- `pixi run p2-inventory` writes `sample_inventory.json`, `schema_summary.json`, and `weight_flag_audit.json`.",
        "- `pixi run p2-explore` writes `event_summary.json`, `yields.json`, `variable_survey.json`, and `histograms.npz`.",
        "- `pixi run p2-plots` writes PDF and PNG figures plus `figure_captions.json`.",
        "- `pixi run p2-artifact` regenerates this artifact.",
        "- `pixi run p2-self-review` writes the Phase 2 self-review and runs the PDF build stub test.",
        "- `pixi run p2` runs the complete Phase 2 chain.",
        "",
        *pdf_build_section(pdf_result),
        "## Open Issues",
        "",
        "- A strategy revision is required before Phase 3 selection because the nominal lepton-channel measurement path fails the Phase 1 recoverability gate.",
        "- The `pid` branch needs an authoritative archive-specific mapping before any lepton-ID statement can be made from it.",
        "- The published luminosity and beam-energy table remains unrecovered in machine-readable form.",
        "- If the analysis proceeds as a hadronic-only diagnostic, Phase 3 must define a revised objective that does not imply the full requested Z-lineshape and $\\alpha_s$ measurement has been achieved.",
        "",
        f"Prototype runtime estimate: the 1000-event slices implied {prototype['estimated_serial_seconds_from_slice']:.2f} seconds serial for the selected event branches; production used {prototype['production_mode']}.",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    output = OUT / "EXPLORATION.md"
    output.write_text(build_document())
    log.info("Wrote %s", output)


if __name__ == "__main__":
    main()
