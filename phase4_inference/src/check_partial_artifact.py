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
    "partial_thrust_partition_diagnostics.json",
    "partial_input_provenance.json",
    "partial_commitment_status.json",
    "blinding_guard.json",
    "hadronic_phase4b_scope_status.json",
]
REQUIRED_FIGURES = [
    "partial_split_fraction_by_file",
    "partial_hadronic_yields_by_scan_group",
    "partial_detector_thrust_data_mc_ratio",
    "partial_corrected_thrust_vs_expected",
    "partial_corrected_thrust_pulls",
    "partial_all_scan_detector_thrust_data_mc_ratio",
    "partial_all_scan_corrected_thrust_vs_expected",
    "partial_all_scan_corrected_thrust_pulls",
    "partial_covariance_correlation",
    "partial_partition_chi2_summary",
    "partial_whitened_residuals_peak",
    "partial_whitened_residuals_all_scan",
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
    partitions = read_json(RESULTS / "partial_thrust_partition_diagnostics.json")
    commitments = read_json(RESULTS / "partial_commitment_status.json")
    hadronic_scope = read_json(RESULTS / "hadronic_phase4b_scope_status.json")

    require(split["partial_data_seed"] == 2026052304, "Unexpected Phase 4b split seed")
    require(abs(split["partial_fraction"] - 0.10) < 1e-12, "Unexpected Phase 4b split fraction")
    require(split["full_unblinding_performed"] is False, "Split manifest claims full unblinding")
    require(guard["full_unblinding_performed"] is False, "Blinding guard claims full unblinding")
    require(guard["phase4c_approval_required"] is True, "Phase 4c approval guard is not set")
    require(len(split["selected_key_digest_blake2b16"]) == 32, "Selected-key digest is missing or malformed")

    require(
        hadronic_scope["phase4b_executor_status"] == "blocked_status_only_not_human_gate_ready",
        "Hadronic Phase 4b scope status does not mark the package as status-only",
    )
    package = hadronic_scope["phase4b_current_package"]
    require(package["approval_ready"] is False, "Hadronic Phase 4b scope status claims approval readiness")
    require(package["human_gate_package_ready"] is False, "Hadronic Phase 4b scope status claims human-gate readiness")
    require(package["status_only"] is True, "Hadronic Phase 4b scope status is not status-only")
    global_guards = hadronic_scope["global_guards"]
    require(global_guards["fixed_seed_10_percent_only"] is True, "Hadronic status does not enforce 10 percent only")
    require(global_guards["full_unblinding_performed"] is False, "Hadronic status claims full unblinding")
    require(global_guards["phase4c_authorized"] is False, "Hadronic status authorizes Phase 4c")
    require(global_guards["human_gate_package_ready"] is False, "Hadronic status marks human gate ready")
    require(global_guards["final_results_authorized"] is False, "Hadronic status authorizes final results")
    require(global_guards["quotes_final_mz_gamma_sigma0_had"] is False, "Hadronic status quotes final lineshape values")
    require(global_guards["quotes_local_leptonic_results"] is False, "Hadronic status quotes local leptonic results")
    require(global_guards["quotes_local_r_l"] is False, "Hadronic status quotes local R_l")
    require(global_guards["quotes_local_n_nu"] is False, "Hadronic status quotes local N_nu")
    require(global_guards["quotes_alpha_s"] is False, "Hadronic status quotes alpha_s")
    require(global_guards["derives_luminosity_from_counts"] is False, "Hadronic status derives luminosity from counts")
    require(
        global_guards["uses_table21_or_archive_fraction_for_correction"] is False,
        "Hadronic status uses Table 21/archive fractions for correction",
    )
    hadronic_validation = hadronic_scope["hadronic_10_percent_validation"]
    require(hadronic_validation["valid"] is True, "Hadronic 10 percent split/yield validation is not valid")
    require(
        hadronic_validation["validation_type"] == "split_and_selected_yield_mechanics_only",
        "Hadronic validation is not limited to split/yield mechanics",
    )
    require(hadronic_validation["not_a_cross_section_or_fit"] is True, "Hadronic validation claims a cross-section or fit")
    require(
        hadronic_scope["branch_status"]["hadronic_lineshape"]["final_fit_authorized"] is False,
        "Hadronic branch authorizes a final fit",
    )
    require(
        hadronic_scope["branch_status"]["d19_thrust"]["status"] == "unsupported_downscope_required",
        "D19 status is not preserved in current hadronic status guard",
    )
    require(hadronic_scope["branch_status"]["d19_thrust"]["revived"] is False, "D19 thrust is marked revived")
    require(
        hadronic_scope["branch_status"]["local_lepton_channels"]["fabricated"] is False,
        "Local lepton channels are marked fabricated/active",
    )
    require(hadronic_scope["branch_status"]["local_r_l"]["fabricated"] is False, "Local R_l is marked fabricated/active")
    require(hadronic_scope["branch_status"]["local_n_nu"]["fabricated"] is False, "Local N_nu is marked fabricated/active")
    require(
        hadronic_scope["branch_status"]["alpha_s"]["r_l_alpha_s_fabricated"] is False,
        "R_l alpha_s is marked fabricated/active",
    )
    require(
        hadronic_scope["branch_status"]["alpha_s"]["thrust_alpha_s_revived"] is False,
        "Thrust alpha_s is marked revived",
    )
    require(
        len(hadronic_scope["remaining_blockers"]) >= 5,
        "Hadronic status does not carry the full blocker table",
    )

    frac = split["totals"]["partial_entry_fraction"]
    require(0.095 <= frac <= 0.105, f"Partial entry fraction outside broad 10 percent check: {frac}")
    require(comparisons["full_covariance_chi2_vs_phase4a_truth"]["status"] == "computed", "Primary chi2 was not computed")
    require(comparisons["primary_partition"] == "peak", "Primary thrust validation is not the D19 peak partition")
    require(comparisons["cross_check_partition"] == "all_scan", "Cross-check thrust partition is not all_scan")
    require("D19" in commitments, "Commitment status does not explicitly clear D19")
    require(
        commitments["D19"].startswith("unsupported_downscope_required"),
        "Commitment status does not carry the reviewed D19 unsupported downscope",
    )
    downstream_d19 = commitments.get("downstream_d19_downscope", {})
    require(
        downstream_d19.get("d19_status") == "unsupported_downscope_required",
        "Partial commitment status lacks the reviewed D19 downscope object",
    )
    require(
        commitments.get("phase4b_human_gate_status") == "blocked_by_phase3_d19_downscope",
        "Phase 4b human gate is not blocked by the Phase 3 D19 downscope",
    )
    require(
        commitments.get("phase4c_hadronic_status") == "not_authorized_until_phase4b_hadronic_gate",
        "Phase 4c hadronic status is not split from the D19 block",
    )
    require(
        commitments.get("phase4c_thrust_status") == "blocked_by_phase3_d19_downscope",
        "Phase 4c thrust is not blocked in partial commitment status",
    )
    require(partitions["primary_partition"] == "peak", "Partition diagnostics primary partition is not peak")
    require(partitions["cross_check_partition"] == "all_scan", "Partition diagnostics cross-check partition is not all_scan")
    require(
        partitions["partitions"]["all_scan"]["thrust"]["cross_check_only"] is True,
        "all_scan partition is not labelled cross-check only",
    )
    no_tuning = partitions["no_tuning_contract"]
    require(no_tuning["correction_factors_retuned_after_10_percent_data"] is False, "Correction factors were marked retuned")
    require(no_tuning["covariance_resized_after_10_percent_data"] is False, "Covariance was marked resized")
    require(no_tuning["systematic_sizes_changed_after_10_percent_data"] is False, "Systematic sizes were marked changed")
    require(no_tuning["binning_or_fit_range_changed_after_10_percent_data"] is False, "Binning or fit range was marked changed")
    require(
        covariance["diagnostics"]["total_diagnostic_covariance_reduced_drop_last_bin"]["is_psd_with_tolerance"] is True,
        "Reduced total diagnostic covariance is not PSD within tolerance",
    )

    arrays_path = ARRAYS / "partial_thrust_arrays.npz"
    require(arrays_path.exists(), f"Missing arrays file: {arrays_path}")
    arrays = np.load(arrays_path)
    require("corrected_partial_density" in arrays.files, "Arrays file lacks corrected_partial_density")
    require("partition_corrected_partial_density" in arrays.files, "Arrays file lacks partition corrected densities")
    require("partition_pulls_vs_phase4a_truth" in arrays.files, "Arrays file lacks partition pulls")
    require(np.all(np.isfinite(arrays["corrected_partial_density"])), "Corrected partial density contains non-finite values")
    require(arrays["partition_corrected_partial_density"].shape[0] == 7, "Arrays file does not contain all seven partitions")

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
    require("blocked/status-only hadronic-preparation package" in text.lower(), "Artifact lacks current status-only framing")
    require("count-derived luminosity" in text.lower(), "Artifact lacks count-derived luminosity guard")
    require("d19" in text.lower(), "Artifact does not document the D19 partition scope")
    require("unsupported_downscope_required" in text, "Artifact does not document the reviewed D19 downscope")
    require("not** ready for phase 4b human-gate approval" in text.lower(), "Artifact does not block human-gate approval")
    require("hadronic lineshape branch remains active" in text.lower(), "Artifact does not preserve hadronic continuation")
    require("status-only phase 4b package" in text.lower(), "Artifact does not instruct note writer to preserve status-only scope")
    require("all_scan" in text, "Artifact does not document the all_scan cross-check")
    log.info("Phase 4b partial artifact checks passed")


if __name__ == "__main__":
    main()
