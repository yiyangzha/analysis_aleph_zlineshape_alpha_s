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

    diagnostics = json.loads(DIAGNOSTICS.read_text())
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
    ]
    missing = [phrase for phrase in required_phrases if phrase not in artifact]
    if missing:
        raise RuntimeError(f"Artifact is missing required blocked-status phrase(s): {missing}")

    log.info("Phase 4a forbidden-result consistency check passed")


if __name__ == "__main__":
    main()
