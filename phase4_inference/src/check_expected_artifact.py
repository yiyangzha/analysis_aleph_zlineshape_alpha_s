from __future__ import annotations

import json
import logging
import re
from pathlib import Path

from rich.logging import RichHandler


logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    handlers=[RichHandler(rich_tracebacks=True)],
)
log = logging.getLogger(__name__)

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "phase4_inference" / "4a_expected" / "outputs"
ARTIFACT = OUT / "INFERENCE_EXPECTED.md"
DIAGNOSTICS = OUT / "expected_diagnostics.json"
ALEPH_INPUTS = OUT / "aleph_ep_99_104_inputs.json"
ALEPH_MAPPING = OUT / "aleph_ep_99_104_mapping.json"


FORBIDDEN_RESULT_PATTERNS = [
    r"expected\s+\$?M_Z\$?\s*[=:]",
    r"\$?M_Z\$?\s*=\s*\d",
    r"\$?\\Gamma_Z\$?\s*=\s*\d",
    r"sigma0?_?had\s*=\s*\d",
    r"\$?R_l\$?\s*=\s*\d",
    r"\$?N_\\nu\$?\s*=\s*\d",
    r"alpha_s(?:_M_Z|\(M_Z\))?\s*=\s*\d",
]


def main() -> None:
    if not ARTIFACT.exists():
        raise FileNotFoundError(ARTIFACT)
    if not DIAGNOSTICS.exists():
        raise FileNotFoundError(DIAGNOSTICS)
    if not ALEPH_INPUTS.exists():
        raise FileNotFoundError(ALEPH_INPUTS)
    if not ALEPH_MAPPING.exists():
        raise FileNotFoundError(ALEPH_MAPPING)

    diagnostics = json.loads(DIAGNOSTICS.read_text())
    aleph_inputs = json.loads(ALEPH_INPUTS.read_text())
    aleph_mapping = json.loads(ALEPH_MAPPING.read_text())
    non_null_results = {
        key: value
        for key, value in diagnostics["physics_results"].items()
        if value is not None
    }
    if non_null_results:
        raise RuntimeError(f"Forbidden Phase 4a physics results are non-null: {non_null_results}")

    artifact = ARTIFACT.read_text()
    hits = []
    for pattern in FORBIDDEN_RESULT_PATTERNS:
        if re.search(pattern, artifact, flags=re.IGNORECASE):
            hits.append(pattern)
    if hits:
        raise RuntimeError(f"Artifact contains forbidden result-claim pattern(s): {hits}")

    required_phrases = [
        "No luminosity is derived from local event counts",
        "The full requested ALEPH Z-lineshape",
        "blocker matrix",
        "expected_diagnostics.json",
        "published PDF inputs transcribed",
        "aleph_ep_99_104_inputs.json",
    ]
    missing = [phrase for phrase in required_phrases if phrase not in artifact]
    if missing:
        raise RuntimeError(f"Artifact is missing required blocked-status phrase(s): {missing}")

    table4_rows = aleph_inputs["tables"]["table4_data_sample"]
    if len(table4_rows) < 27:
        raise RuntimeError("ALEPH Table 4 transcription is unexpectedly incomplete")
    required_tables = [
        "table2_energy_covariance",
        "table5_luminosity_systematics",
        "table6_luminosity_correlated_systematics",
        "table7_luminosity_correlation_coefficients",
        "table21_cross_sections_local_years",
    ]
    missing_tables = [
        table
        for table in required_tables
        if table not in aleph_inputs["tables"]
    ]
    if missing_tables:
        raise RuntimeError(f"ALEPH source transcription is missing table(s): {missing_tables}")
    if not aleph_mapping["no_luminosity_fit_or_event_count_luminosity_derivation"]:
        raise RuntimeError("ALEPH mapping artifact does not assert the circular-luminosity guard")

    log.info("Phase 4a forbidden-result consistency check passed")


if __name__ == "__main__":
    main()
