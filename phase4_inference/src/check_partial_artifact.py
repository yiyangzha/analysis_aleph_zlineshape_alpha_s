from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Any

import numpy as np
from rich.logging import RichHandler

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    handlers=[RichHandler(rich_tracebacks=True)],
)
log = logging.getLogger(__name__)

HERE = Path(__file__).resolve().parent
PHASE4 = HERE.parent
OUT = PHASE4 / "4b_partial" / "outputs"
RESULTS = OUT / "results"
FIG = OUT / "figures"
ARRAYS = OUT / "arrays"

REQUIRED_JSON = [
    "partial_split_manifest.json",
    "partial_hadronic_yields.json",
    "partial_thrust_data_result.json",
    "partial_validation_comparisons.json",
    "partial_covariance_diagnostics.json",
    "partial_input_provenance.json",
    "partial_commitment_status.json",
    "blinding_guard.json",
]
REQUIRED_FIGURES = [
    "partial_split_fraction_by_file",
    "partial_hadronic_yields_by_scan_group",
    "partial_detector_thrust_data_mc_ratio",
    "partial_corrected_thrust_vs_expected",
    "partial_corrected_thrust_pulls",
    "partial_covariance_correlation",
    "partial_lineshape_readiness",
]
FORBIDDEN_KEY_PARTS = [
    "inference_observed",
    "observed_full",
    "local_r_l_result",
    "local_n_nu_result",
    "r_l_alpha_s_result",
    "count_derived_luminosity",
]


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text())


def walk_keys(obj: Any, prefix: str = "") -> list[str]:
    keys: list[str] = []
    if isinstance(obj, dict):
        for key, value in obj.items():
            full = f"{prefix}.{key}" if prefix else str(key)
            keys.append(full)
            keys.extend(walk_keys(value, full))
    elif isinstance(obj, list):
        for index, value in enumerate(obj):
            keys.extend(walk_keys(value, f"{prefix}[{index}]"))
    return keys


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def main() -> None:
    for name in REQUIRED_JSON:
        path = RESULTS / name
        require(path.exists(), f"Missing required JSON: {path}")
        payload = read_json(path)
        forbidden = [
            key
            for key in walk_keys(payload)
            if any(part in key.lower() for part in FORBIDDEN_KEY_PARTS)
        ]
        require(not forbidden, f"Forbidden full-data/local result key(s) in {path}: {forbidden}")

    split = read_json(RESULTS / "partial_split_manifest.json")
    guard = read_json(RESULTS / "blinding_guard.json")
    comparisons = read_json(RESULTS / "partial_validation_comparisons.json")
    covariance = read_json(RESULTS / "partial_covariance_diagnostics.json")

    require(split["partial_data_seed"] == 2026052304, "Unexpected Phase 4b split seed")
    require(abs(split["partial_fraction"] - 0.10) < 1e-12, "Unexpected Phase 4b split fraction")
    require(split["full_unblinding_performed"] is False, "Split manifest claims full unblinding")
    require(guard["full_unblinding_performed"] is False, "Blinding guard claims full unblinding")
    require(guard["phase4c_approval_required"] is True, "Phase 4c approval guard is not set")
    require(len(split["selected_key_digest_blake2b16"]) == 32, "Selected-key digest is missing or malformed")

    frac = split["totals"]["partial_entry_fraction"]
    require(0.095 <= frac <= 0.105, f"Partial entry fraction outside broad 10 percent check: {frac}")
    require(comparisons["full_covariance_chi2_vs_phase4a_truth"]["status"] == "computed", "Primary chi2 was not computed")
    require(
        covariance["diagnostics"]["total_diagnostic_covariance_reduced_drop_last_bin"]["is_psd_with_tolerance"] is True,
        "Reduced total diagnostic covariance is not PSD within tolerance",
    )

    arrays_path = ARRAYS / "partial_thrust_arrays.npz"
    require(arrays_path.exists(), f"Missing arrays file: {arrays_path}")
    arrays = np.load(arrays_path)
    require("corrected_partial_density" in arrays.files, "Arrays file lacks corrected_partial_density")
    require(np.all(np.isfinite(arrays["corrected_partial_density"])), "Corrected partial density contains non-finite values")

    captions = read_json(OUT / "figure_captions.json")
    for name in REQUIRED_FIGURES:
        require((FIG / f"{name}.pdf").exists(), f"Missing PDF figure: {name}")
        require((FIG / f"{name}.png").exists(), f"Missing PNG figure: {name}")
        caption = captions.get(name, "")
        sentence_count = caption.count(".")
        require(sentence_count >= 2, f"Caption for {name} is too short")

    artifact = OUT / "INFERENCE_PARTIAL.md"
    require(artifact.exists(), f"Missing artifact: {artifact}")
    text = artifact.read_text()
    require("not a final observed result" in text.lower(), "Artifact does not clearly distinguish 10 percent diagnostics")
    require("count-derived luminosity" in text.lower(), "Artifact lacks count-derived luminosity guard")
    log.info("Phase 4b partial artifact checks passed")


if __name__ == "__main__":
    main()
