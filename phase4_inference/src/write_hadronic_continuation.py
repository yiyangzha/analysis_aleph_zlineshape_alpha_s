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
PHASE4 = HERE.parent
ROOT = PHASE4.parent
OUT = PHASE4 / "4a_expected" / "outputs"
RESULTS = OUT / "results"
ARTIFACT = OUT / "HADRONIC_CONTINUATION.md"


def read_json(path: Path) -> Any:
    return json.loads(path.read_text())


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))


def md_table(headers: list[str], rows: list[list[Any]]) -> str:
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join(["---"] * len(headers)) + " |",
    ]
    lines.extend("| " + " | ".join(str(item) for item in row) + " |" for row in rows)
    return "\n".join(lines)


def main() -> None:
    table = read_json(OUT / "hadronic_lineshape_input_table.json")
    branch_status = read_json(RESULTS / "corrected_scope_branch_status.json")
    hadronic = read_json(RESULTS / "hadronic_lineshape_status.json")
    thrust = read_json(RESULTS / "d19_thrust_status.json")
    phase4c_had = read_json(RESULTS / "phase4c_hadronic_status.json")
    phase4c_thr = read_json(RESULTS / "phase4c_thrust_status.json")

    row_summary = [
        [
            row["row_id"],
            row["published_scan_point"]["sqrt_s_gev"],
            row["published_scan_point"]["luminosity_nb_inv"],
            row["published_scan_point"]["luminosity_status"],
            row["archived_data_assignment"]["selected_count"],
            row["mc_efficiency"]["status"],
            row["fit_input_status"],
        ]
        for row in table["rows"]
    ]
    blockers = hadronic["inactive_required_inputs"]
    candidates = hadronic["published_hadronic_correction_candidates"]
    candidate_rows = [
        [
            "Hadronic trigger",
            "paper page 9",
            ">99.999% combined efficiency; <0.001% uncertainty",
            "candidate only",
        ],
        [
            "Charged-track selection",
            "Sections 8.1 and Table 9, pages 23-26",
            "97.48% efficiency; tau 0.32%; two-photon 78±12 pb; total systematic 0.087%",
            "candidate only",
        ],
        [
            "Calorimeter selection",
            "Section 8.2 and Table 9, pages 26-28",
            "99.07% efficiency; tau 0.44%; two-photon 48±9 pb; Bhabha 23±8 pb; total systematic 0.116%",
            "candidate only",
        ],
        [
            "Combined hadronic selection",
            "Section 8.3 and Table 9, pages 26 and 28-29",
            "0.071% combined systematic; 96% event overlap; 68%/95% typical correlations",
            "candidate only",
        ],
        [
            "Off-peak MC/acceptance",
            "Sections 6.2 and 8.1, pages 12-13 and 23-24",
            "about 1,000,000 peak and 300,000 off-peak hadronic MC events; <0.1% off-peak efficiency decrease",
            "source evidence only",
        ],
        [
            "ISR-convoluted fit contract",
            "Section 13, pages 71-74",
            "radiator convolution, s-dependent-width Breit-Wigner, ZFITTER 6.10, full input error matrix",
            "not implemented",
        ],
    ]
    provenance_rows = [
        [item["name"], item["provenance"]]
        for item in hadronic["active_inputs"]
    ]
    if "theory_input" in table.get("provenance_classes", []) and not any(
        row[1] == "theory_input" for row in provenance_rows
    ):
        provenance_rows.append(["ISR-convoluted Breit-Wigner model requirement", "theory_input"])
    status_rows = [
        ["Fully independent four-channel reproduction", branch_status["independent_four_channel_status"]],
        ["Hadronic lineshape continuation", hadronic["status"]],
        ["Phase 4c hadronic", phase4c_had["phase4c_hadronic_status"]],
        ["D19 thrust", thrust["status"]],
        ["Phase 4c thrust", phase4c_thr["phase4c_thrust_status"]],
        ["Local R_l/Gamma_l/N_nu/R_l alpha_s", "blocked for current aftercut archive"],
        ["Published-input-derived R_l/N_nu", "external/reference-derived only"],
    ]

    artifact = f"""# Phase 4a Hadronic Lineshape Continuation Addendum

## Summary

This addendum corrects the downstream scope after the reviewed D19 regression.
The D19 status `unsupported_downscope_required` blocks the current thrust
alpha_s, observed thrust, D19-based Phase 4b approval, and Phase 4c thrust
paths. It does not block the hadronic archived-data lineshape preparation
branch. No physics result is quoted here: `M_Z`, `Gamma_Z`, `sigma0_had`,
local `R_l`, local `N_nu`, local `Gamma_l`, local `R_l` alpha_s, and full-data
results remain unquoted.

## Corrected Branch Status

{md_table(["Branch", "Status"], status_rows)}

The local e+e-, mu+mu-, and tau paths remain blocked by the archived
hadronic-aftercut ntuple content. Published-input-derived `R_l`, `N_nu`, and
alpha_s quantities may appear only as external/reference-derived quantities,
not as local archived-data measurements.

## Input Provenance

The continuation uses only the provenance classes required by the corrected
scope.

{md_table(["Input", "Provenance"], provenance_rows)}

The anti-tautology guard is unchanged: no luminosity is derived from archived
counts. Published ALEPH Table 4 luminosities and energies are external inputs,
not fit outputs and not count-derived quantities.

## Published ALEPH Correction Candidates

This pass recovered citable hadronic correction candidates from ALEPH
CERN-EP-99-104. They are serialized in
`{rel(OUT / "hadronic_lineshape_input_table.json")}` separately from the local
MC efficiency candidate. Their status is
`{candidates["status"]}`: none is activated as a final correction for the
local compact aftercut selection.

{md_table(["Candidate", "Source", "Recovered values", "Local status"], candidate_rows)}

The limitation is explicit in the machine-readable output:
{candidates["applicability_limitation"]} The recovered Section 13 fit contract
defines the future ISR-convoluted Breit-Wigner path, but this addendum still
does not implement or fit it.

## Hadronic Lineshape Data Product

The primary machine-readable product is
`{rel(OUT / "hadronic_lineshape_input_table.json")}`, with a CSV rendering at
`{rel(OUT / "hadronic_lineshape_input_table.csv")}`. It contains
{hadronic["input_table"]["rows"]} ALEPH Table 4 scan rows, of which
{hadronic["input_table"]["rows_with_archived_data_assignment"]} have archived
selected-yield assignments from the local data energy metadata. The rows with
no archived assignment are retained so missing coverage is explicit rather
than hidden by a global stop.

{md_table(["Row", "sqrt(s) GeV", "Luminosity nb^-1", "Luminosity status", "Archived selected", "MC efficiency status", "Fit input status"], row_summary)}

Every row serializes its own cross-section and fit blocking reasons. This is
deliberate: a non-circular cross-section cannot yet be quoted because the
required correction and covariance inputs are incomplete row by row.

## Remaining Non-Circular Input Gaps

{md_table(["Required input before final hadronic fit"], [[item] for item in blockers])}

The current MC efficiency value is a candidate measured from MC, but it is
conditional on events already present in reconstructed aftercut ntuples. It is
not a full generated-to-selected efficiency. The newly recovered published
ALEPH values are official correction candidates, but they are not yet
demonstrated to apply to the compact local aftercut selection. The published
ALEPH luminosity rows are available from the transcribed source module, but
exact local period mapping, reviewed background applicability, off-peak
acceptance, and active covariance remain unresolved before an ISR-convoluted
Breit-Wigner fit can quote `M_Z`, `Gamma_Z`, or `sigma0_had`.

## Machine-Readable Outputs

- `{rel(OUT / "hadronic_lineshape_input_table.json")}`
- `{rel(OUT / "hadronic_lineshape_input_table.csv")}`
- `{rel(RESULTS / "hadronic_lineshape_status.json")}`
- `{rel(RESULTS / "d19_thrust_status.json")}`
- `{rel(RESULTS / "phase4c_hadronic_status.json")}`
- `{rel(RESULTS / "phase4c_thrust_status.json")}`
- `{rel(RESULTS / "corrected_scope_branch_status.json")}`

## Reproduction

```bash
pixi run p4a-hadronic-continuation
pixi run p4a-hadronic-artifact
pixi run p4a-check
```
"""

    ARTIFACT.write_text(artifact)
    log.info("Wrote %s", ARTIFACT)


if __name__ == "__main__":
    main()
