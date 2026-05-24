from __future__ import annotations

import argparse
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
OUT = PHASE / "outputs"

REQUIRED_JSONS = {
    "phase3_regression_branch_semantics_from_4a.json": ["stratified_recompute", "no_tuning_guard"],
    "phase3_regression_selection_flags_from_4a.json": ["selected_counts", "flag_combo_counts", "no_tuning_guard"],
    "phase3_regression_composition_from_4a.json": ["file_rows", "year_rows", "scan_group_rows", "exact_energy_rows"],
    "phase3_regression_detector_tau_ratios_from_4a.json": ["tau_bins", "comparisons", "used_for_tuning", "no_tuning_guard"],
    "phase3_regression_event_shape_diagnostics_from_4a.json": ["partitions", "no_tuning_guard"],
    "phase3_regression_d19_status_from_4a.json": ["d19_status", "no_tuning_guard", "phase4_status"],
    "phase3_regression_figure_captions_from_4a.json": [],
}
VALID_D19_STATUSES = {
    "supported_for_phase4a",
    "supported_only_with_restricted_conditions",
    "unsupported_downscope_required",
}


def read_json(name: str) -> dict[str, Any]:
    path = OUT / name
    if not path.exists():
        raise SystemExit(f"Missing required output: {path}")
    return json.loads(path.read_text())


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(message)


def check_required_jsons() -> dict[str, dict[str, Any]]:
    payloads = {}
    for name, keys in REQUIRED_JSONS.items():
        payload = read_json(name)
        for key in keys:
            require(key in payload, f"{name} is missing key `{key}`")
        payloads[name] = payload
    return payloads


def check_detector_tau(payload: dict[str, Any]) -> None:
    require(payload.get("used_for_tuning") is False, "Detector tau JSON must set used_for_tuning=false")
    bins = payload["tau_bins"]
    require(bins == [0.0, 0.02, 0.04, 0.06, 0.08, 0.1, 0.12, 0.16, 0.2, 0.3, 0.5], "Tau bins changed")
    nominal = payload["comparisons"]["archive_passes_all"]["Thrust"]
    for partition in ("peak", "1994_near_peak"):
        item = nominal[partition]
        for key in ("chi2_ndf", "p_value", "tail_0p16_0p30_ratios", "predeclared_gate"):
            require(key in item, f"Nominal {partition} comparison missing `{key}`")


def check_d19(payload: dict[str, Any], downstream_gate: bool) -> None:
    status = payload["d19_status"]
    require(status in VALID_D19_STATUSES, f"Invalid D19 status: {status}")
    guard = payload["no_tuning_guard"]
    for phrase in ("10 percent data", "not used to tune", "selection", "branch choice", "binning"):
        require(phrase in guard, f"D19 no-tuning guard missing phrase `{phrase}`")
    if downstream_gate and status == "unsupported_downscope_required":
        raise SystemExit("D19 unsupported_downscope_required: downstream Phase 4 rerun is blocked by the Phase 3 gate")


def check_figures(captions: dict[str, Any]) -> None:
    require(len(captions) >= 5, "Expected at least five regression figure captions")
    for key, item in captions.items():
        for extension_key in ("pdf", "png"):
            path = OUT / item[extension_key]
            require(path.exists(), f"Missing figure for {key}: {path}")
        caption = item.get("caption", "")
        require(len([sentence for sentence in caption.split(".") if sentence.strip()]) >= 2, f"Caption too short for {key}")


def check_artifact() -> None:
    output = OUT / "SELECTION_PHASE3_REGRESSION_FROM_4A.md"
    require(output.exists(), f"Missing artifact: {output}")
    text = output.read_text()
    require("Final D19 status" in text, "Artifact missing final D19 status")
    require("No-Tuning Guard" in text, "Artifact missing no-tuning section")
    require("SELECTION.md" in text and "SELECTION_CORRECTED_SCOPE.md" in text, "Artifact must state it is non-destructive")
    require("D19-based Phase 4b human-gate approval and Phase 4c thrust remain blocked" in text, "Artifact missing downstream D19 block statement")
    require("does not block the hadronic lineshape continuation branch" in text, "Artifact missing hadronic continuation scope split")
    require((OUT / "SELECTION.md").exists(), "Original SELECTION.md missing")
    require((OUT / "SELECTION_CORRECTED_SCOPE.md").exists(), "Original SELECTION_CORRECTED_SCOPE.md missing")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--downstream-gate",
        action="store_true",
        help="Fail if D19 status blocks downstream Phase 4 reruns.",
    )
    args = parser.parse_args()
    payloads = check_required_jsons()
    check_detector_tau(payloads["phase3_regression_detector_tau_ratios_from_4a.json"])
    check_d19(payloads["phase3_regression_d19_status_from_4a.json"], downstream_gate=args.downstream_gate)
    check_figures(payloads["phase3_regression_figure_captions_from_4a.json"])
    check_artifact()
    log.info("Phase 3 regression checks passed")


if __name__ == "__main__":
    main()
