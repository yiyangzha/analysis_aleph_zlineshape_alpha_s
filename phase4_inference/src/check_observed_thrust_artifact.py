from __future__ import annotations

import json
import logging
import math
from pathlib import Path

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
OUT = PHASE4 / "4c_observed" / "outputs"
RESULTS = OUT / "results"
FIG = OUT / "figures"

REQUIRED_FIGURES = [
    "observed_thrust_unfolded_distribution",
    "observed_thrust_unfolding_method_shift",
    "observed_thrust_alpha_s_context",
]
ALLOWED_PROVENANCE = {
    "measured_from_archived_data",
    "measured_from_MC",
    "published_external_input",
    "theory_input",
}


def read_json(path: Path) -> dict:
    return json.loads(path.read_text())


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def main() -> None:
    path = RESULTS / "observed_thrust_result.json"
    require(path.exists(), f"Missing {path}")
    payload = read_json(path)
    require((OUT / "arrays" / "observed_thrust_arrays.npz").exists(), "Missing observed thrust arrays")
    captions = read_json(OUT / "figure_captions.json")
    for name in REQUIRED_FIGURES:
        require((FIG / f"{name}.pdf").exists(), f"Missing PDF figure {name}")
        require((FIG / f"{name}.png").exists(), f"Missing PNG figure {name}")
        require(captions.get(name, "").count(".") >= 2, f"Caption too short for {name}")

    scope = payload["scope"]
    require(scope["hadronic_thrust_unfolding"] is True, "Hadronic thrust unfolding is not active")
    require(scope["thrust_alpha_s_template_measurement"] is True, "Thrust alpha_s is not active")
    require(scope["independent_four_channel_reproduction"] is False, "Payload claims four-channel reproduction")
    require(scope["independent_local_R_l_or_lepton_measurement"] is False, "Payload claims local R_l/lepton measurement")

    provenance = set(payload["input_provenance"].values())
    require(provenance.issubset(ALLOWED_PROVENANCE), f"Unexpected provenance labels: {provenance - ALLOWED_PROVENANCE}")
    alpha_s = payload["alpha_s_M_Z_from_thrust"]
    require(alpha_s["status"] == "quoted_as_hadronic_thrust_template_measurement_not_NNLO_NLLA", "Unexpected alpha_s status")
    require(math.isfinite(float(alpha_s["value"])), "Non-finite alpha_s value")
    require(0.05 < float(alpha_s["value"]) < 0.25, "Alpha_s value outside sanity range")
    require(float(alpha_s["total_uncertainty"]) > 0.0, "Alpha_s uncertainty is non-positive")

    primary = payload["partitions"][payload["primary_partition"]]
    for key in ["raw_detector_selected_tau_counts", "ibu_unfolded_density", "total_covariance_density"]:
        require(key in primary, f"Missing primary partition field {key}")
    density = np.asarray(primary["ibu_unfolded_density"], dtype=np.float64)
    widths = np.asarray(payload["bin_widths_tau"], dtype=np.float64)
    require(np.all(np.isfinite(density)), "Unfolded density contains non-finite values")
    require(abs(float(np.sum(density * widths)) - 1.0) < 1.0e-8, "Unfolded density is not unit-normalized")
    covariance = np.asarray(primary["total_covariance_density"], dtype=np.float64)
    require(covariance.shape == (len(density), len(density)), "Covariance shape mismatch")
    require(np.min(np.linalg.eigvalsh(0.5 * (covariance + covariance.T))) > -1.0e-8, "Covariance is not PSD")
    log.info("Phase 4c observed thrust artifact checks passed")


if __name__ == "__main__":
    main()
