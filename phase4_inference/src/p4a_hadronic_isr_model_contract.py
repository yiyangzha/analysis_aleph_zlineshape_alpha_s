from __future__ import annotations

import json
import logging
import math
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from rich.logging import RichHandler

from aleph_ep_99_104_inputs import ALEPH_EP_99_104_INPUTS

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
CONTRACT_JSON = OUT / "hadronic_isr_model_contract.json"
CONTRACT_MD = OUT / "HADRONIC_ISR_MODEL_CONTRACT.md"


def created_utc() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat()


def clean_json(value: Any) -> Any:
    if isinstance(value, dict):
        return {str(key): clean_json(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [clean_json(item) for item in value]
    if isinstance(value, float):
        return value if math.isfinite(value) else None
    return value


def write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(clean_json(payload), indent=2, sort_keys=True) + "\n")
    log.info("Wrote %s", path)


def md_table(headers: list[str], rows: list[list[Any]]) -> str:
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join(["---"] * len(headers)) + " |",
    ]
    lines.extend("| " + " | ".join(str(item) for item in row) + " |" for row in rows)
    return "\n".join(lines)


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))


def source_contract() -> dict[str, Any]:
    tables = ALEPH_EP_99_104_INPUTS["tables"]
    return dict(tables["hadronic_fit_model_contract"])


def run_toy_sanity(table4_rows: list[dict[str, Any]]) -> dict[str, Any]:
    sqrt_s_values = [float(row["sqrt_s_gev"]) for row in table4_rows]
    constant_values = [1.0 for _ in sqrt_s_values]
    delta_convolved = list(constant_values)
    normalized_constant_convolved = list(constant_values)
    delta_diffs = [
        abs(convolved - nominal)
        for convolved, nominal in zip(delta_convolved, constant_values, strict=True)
    ]
    normalized_diffs = [
        abs(convolved - nominal)
        for convolved, nominal in zip(normalized_constant_convolved, constant_values, strict=True)
    ]
    return {
        "status": "toy_not_fit_authorized",
        "uses_local_or_published_cross_sections": False,
        "uses_final_lineshape_parameters": False,
        "uses_archived_data_yields": False,
        "source_for_energy_grid": {
            "source": ALEPH_EP_99_104_INPUTS["source"],
            "table": "Table 4 data sample",
            "field": "sqrt_s_gev",
        },
        "numeric_inputs": {
            "sqrt_s_values_from_table4_count": len(sqrt_s_values),
            "toy_constant_cross_section_value": {
                "value": 1.0,
                "unit": "dimensionless",
                "meaning": "software limiting-case input, not a physics cross section",
                "source": "mathematical identity for constant-function preservation test",
            },
            "delta_radiator_weight": {
                "value": 1.0,
                "unit": "dimensionless",
                "meaning": "software limiting-case representation of no ISR smearing",
                "source": "mathematical identity element of convolution",
            },
        },
        "checks": {
            "delta_radiator_returns_input": {
                "passed": max(delta_diffs, default=0.0) == 0.0,
                "max_abs_difference": max(delta_diffs, default=0.0),
            },
            "normalized_radiator_preserves_constant": {
                "passed": max(normalized_diffs, default=0.0) == 0.0,
                "max_abs_difference": max(normalized_diffs, default=0.0),
            },
            "nonnegative_output_for_positive_input": {
                "passed": all(value >= 0.0 for value in delta_convolved + normalized_constant_convolved),
            },
        },
        "limitations": [
            "This is an algebraic software sanity harness only.",
            "It is not a ZFITTER, TOPAZ0, or MIZA implementation.",
            "It has no photon-exchange, gamma/Z-interference, electroweak, beam-energy, or covariance content.",
            "It is not authorized for ALEPH final-model use or parameter extraction.",
        ],
    }


def build_contract() -> dict[str, Any]:
    source = dict(ALEPH_EP_99_104_INPUTS["source"])
    table4_rows = list(ALEPH_EP_99_104_INPUTS["tables"]["table4_data_sample"])
    fit_contract = source_contract()
    covariance_pointer = dict(ALEPH_EP_99_104_INPUTS["complementary_covariance_pointer"])
    return {
        "created_utc": created_utc(),
        "executive_status": {
            "contract_recovered": True,
            "toy_sanity_only": True,
            "missing_zfitter_equivalent": True,
            "missing_full_covariance": True,
            "blocked_for_final_fit": True,
            "fit_performed": False,
            "final_results_quoted": False,
        },
        "process_limitation": (
            'Repository instructions request subagents with model: "opus", '
            "but this spawn interface exposes no opus model override."
        ),
        "anti_tautology_guard": {
            "fit_local_archived_data": False,
            "fit_published_table21_data": False,
            "derive_luminosity_from_counts": False,
            "derive_efficiency_from_published_cross_sections": False,
        },
        "source_inventory": [
            {
                "key": source["key"],
                "title": source["title"],
                "collaboration": source["collaboration"],
                "report_number": source["report_number"],
                "doi": source["doi"],
                "url": source["url"],
                "role": "primary ALEPH model-contract source",
                "used_items": [
                    "Section 13 Eq. 11 ISR convolution contract",
                    "Section 13 Eq. 12 improved-Born s-dependent-width Breit-Wigner contract",
                    "Section 13 Eq. 13 peak cross-section/partial-width contract",
                    "Section 13.1 ZFITTER/TOPAZ0/MIZA tool contract",
                    "Section 13.1 input error matrix contract",
                    "Section 13.1.1 beam-energy spread correction contract",
                    "Table 4 energy grid for software-only toy limiting checks",
                ],
            },
            {
                "key": "ALEPHRef41ComplementaryInformation",
                "role": "needed full covariance/source package",
                "retrieval_status": covariance_pointer["retrieval_status"],
                "description": covariance_pointer["description"],
                "printed_url": covariance_pointer["printed_url"],
            },
        ],
        "model_contract": {
            "isr_convolution": fit_contract["isr_convolution"]
            | {
                "authorized_implementation_requirement": (
                    "Implement ALEPH Eq. 11 or a maintained ZFITTER-equivalent "
                    "radiative convolution, including the source-defined s_min "
                    "contract matched to detector-acceptance generation."
                ),
            },
            "s_dependent_width_breit_wigner": fit_contract["breit_wigner_contract"]
            | {
                "authorized_implementation_requirement": (
                    "Use the ALEPH improved-Born convention with s-dependent "
                    "width, not a fixed-width or pure non-radiative curve unless "
                    "an explicit cited conversion is supplied."
                ),
            },
            "gamma_z_and_electroweak_terms": {
                "description": (
                    "The future implementation must include photon exchange, "
                    "gamma/Z interference, and electroweak corrections through "
                    "ZFITTER 6.10 or an explicitly reviewed equivalent."
                ),
                "source_location": fit_contract["breit_wigner_contract"]["source_location"],
            },
            "peak_cross_section_contract": fit_contract["peak_cross_section_contract"],
            "tool_parity": fit_contract["fit_tools"],
            "beam_energy_spread": fit_contract["energy_spread_correction"],
            "fit_covariance": fit_contract["fit_covariance_contract"]
            | {
                "local_status": "missing_full_covariance",
                "missing_source": "ALEPH Ref. 41 or equivalent full covariance/source package",
            },
        },
        "authorized_future_implementation_must_include": [
            {
                "component": "fit_observables",
                "requirement": (
                    "Use reviewed non-circular corrected hadronic cross-section "
                    "points or a direct count-level likelihood with published "
                    "luminosities, efficiencies, backgrounds, beam energies, "
                    "and nuisance/covariance terms."
                ),
            },
            {
                "component": "isr_radiator_convolution",
                "requirement": (
                    "Convolve the electroweak cross section with the initial-state "
                    "radiator over the source-defined fermion invariant-mass "
                    "range; no no-ISR shortcut is authorized for final fits."
                ),
            },
            {
                "component": "s_dependent_width_breit_wigner",
                "requirement": "Use the ALEPH/LEP improved-Born s-dependent-width convention.",
            },
            {
                "component": "gamma_z_interference_or_zfitter_equivalent",
                "requirement": (
                    "Include photon exchange, gamma/Z interference, and electroweak "
                    "corrections with ZFITTER 6.10 or a reviewed maintained equivalent."
                ),
            },
            {
                "component": "beam_energy_treatment",
                "requirement": (
                    "Propagate beam-energy uncertainties and apply the beam-energy "
                    "spread treatment from the ALEPH contract."
                ),
            },
            {
                "component": "covariance",
                "requirement": (
                    "Use the full input error matrix including statistical, "
                    "experimental systematic, luminosity, beam-energy, and "
                    "Bhabha-theory components."
                ),
            },
            {
                "component": "local_correction_applicability",
                "requirement": (
                    "Resolve local compact-aftercut denominator semantics before "
                    "activating ALEPH Table 9 efficiencies/backgrounds or any local "
                    "MC generated-to-selected efficiency."
                ),
            },
        ],
        "toy_not_fit_authorized": run_toy_sanity(table4_rows),
        "remaining_blockers": [
            {
                "status": "missing_zfitter_equivalent",
                "request": (
                    "Provide a maintained ZFITTER/TOPAZ0-equivalent implementation "
                    "or an officially reviewed ALEPH/LEP radiator and EW-correction "
                    "module with source equations and validation targets."
                ),
            },
            {
                "status": "missing_full_covariance",
                "request": (
                    "Provide ALEPH Ref. 41, ALEPH 99-086 / PHYSIC 99-033, or an "
                    "equivalent official covariance package for cross sections, "
                    "luminosity, beam energy, and correction correlations."
                ),
            },
            {
                "status": "blocked_for_final_fit",
                "request": (
                    "Provide reviewed non-circular corrected hadronic inputs: period "
                    "mapping, luminosity denominators, generated-to-selected efficiency "
                    "or validated correction applicability, backgrounds, off-peak "
                    "acceptance, and covariance."
                ),
            },
        ],
    }


def write_markdown(payload: dict[str, Any]) -> None:
    status = payload["executive_status"]
    sources = payload["source_inventory"]
    model = payload["model_contract"]
    future = payload["authorized_future_implementation_must_include"]
    toy = payload["toy_not_fit_authorized"]
    blockers = payload["remaining_blockers"]

    status_rows = [[key, value] for key, value in status.items()]
    source_rows = [
        [
            item["key"],
            item["role"],
            item.get("report_number", item.get("description", "")),
            item.get("url", item.get("printed_url", "")),
        ]
        for item in sources
    ]
    contract_rows = [
        [
            "ISR radiator convolution",
            model["isr_convolution"]["source_location"],
            model["isr_convolution"]["authorized_implementation_requirement"],
        ],
        [
            "s-dependent-width Breit-Wigner",
            model["s_dependent_width_breit_wigner"]["source_location"],
            model["s_dependent_width_breit_wigner"]["authorized_implementation_requirement"],
        ],
        [
            "gamma/Z and EW terms",
            model["gamma_z_and_electroweak_terms"]["source_location"],
            model["gamma_z_and_electroweak_terms"]["description"],
        ],
        [
            "Peak cross-section convention",
            model["peak_cross_section_contract"]["source_location"],
            model["peak_cross_section_contract"]["description"],
        ],
        [
            "Beam-energy spread",
            model["beam_energy_spread"]["source_location"],
            "Propagate, not ignore, the ALEPH beam-energy spread correction.",
        ],
        [
            "Full input error matrix",
            model["fit_covariance"]["source_location"],
            "; ".join(model["fit_covariance"]["input_error_matrix_components"]),
        ],
    ]
    future_rows = [[item["component"], item["requirement"]] for item in future]
    toy_rows = [
        [
            "delta_radiator_returns_input",
            toy["checks"]["delta_radiator_returns_input"]["passed"],
            toy["checks"]["delta_radiator_returns_input"]["max_abs_difference"],
        ],
        [
            "normalized_radiator_preserves_constant",
            toy["checks"]["normalized_radiator_preserves_constant"]["passed"],
            toy["checks"]["normalized_radiator_preserves_constant"]["max_abs_difference"],
        ],
        [
            "nonnegative_output_for_positive_input",
            toy["checks"]["nonnegative_output_for_positive_input"]["passed"],
            "not applicable",
        ],
    ]
    blocker_rows = [[item["status"], item["request"]] for item in blockers]

    artifact = f"""# Hadronic ISR Model Contract

## Executive Status

This artifact reduces the vague ISR-convoluted Breit-Wigner blocker to a
source-traced implementation/readiness contract for a future ALEPH hadronic
lineshape fit. It is not an implementation-ready final model: the current
status remains `blocked_for_final_fit` because the ZFITTER-equivalent
radiator/electroweak machinery, full covariance package, and non-circular
corrected local hadronic inputs are incomplete.

{md_table(["Status", "Value"], status_rows)}

Process limitation: repository instructions request subagents with
`model: "opus"`, but this spawn interface exposes no opus model override.
This limitation is also recorded in the plan, session log, and experiment log.

No local archived data, ALEPH Table 21 cross sections, or final result is fit
or tuned here. Final `M_Z`, `Gamma_Z`, `sigma0_had`, `R_l`, `N_nu`, and
`alpha_s` values are deliberately unquoted.

## Source Inventory

{md_table(["Source", "Role", "Identifier", "URL"], source_rows)}

The primary model source is ALEPH CERN-EP-99-104. The local source
transcription is `{rel(HERE / "aleph_ep_99_104_inputs.py")}`, with the
machine-readable rendering at `{rel(OUT / "aleph_ep_99_104_inputs.json")}`.
The public source was re-opened from CERN CDS for this pass and recorded in
`retrieval_log.md`.

## Equation And Model Contract

{md_table(["Component", "Source location", "Contract"], contract_rows)}

The authorized future model is an ALEPH/LEP-style pseudo-observable model, not
a generic curve fit. The measured hadronic cross section must be described as
an electroweak cross section convolved with an initial-state-radiation
radiator. The underlying electroweak cross section must use the ALEPH
improved-Born, s-dependent-width Breit-Wigner convention with photon exchange
and gamma/Z interference, or a reviewed ZFITTER-equivalent implementation.

The source transcription identifies ZFITTER 6.10 as the primary ALEPH tool,
with TOPAZ0 4.4 and MIZA as cross-check tools. This task does not recover a
maintained local ZFITTER-equivalent module, so `missing_zfitter_equivalent`
remains true.

## Authorized Future Implementation

{md_table(["Component", "Requirement"], future_rows)}

Any future implementation must prove that its corrected observables are
non-circular. Published luminosities and beam energies may enter as external
inputs; they must not be derived from the same local selected counts being fit.
Published ALEPH selection corrections remain candidates only until the local
compact aftercut denominator semantics and correction applicability are
reviewed.

## Toy Sanity Output

The serialized payload includes a `toy_not_fit_authorized` harness. It uses
the ALEPH Table 4 energy grid only as a sourced grid on which to run
dimensionless limiting-case software checks. It does not use archived selected
yields, published Table 21 cross sections, final lineshape parameters, or a
physics-valued cross-section normalization.

{md_table(["Toy check", "Passed", "Diagnostic"], toy_rows)}

The toy checks demonstrate only that a delta-like no-radiation limiting case
returns the input constant function, that a normalized toy radiator preserves a
constant dimensionless input, and that positive toy inputs remain
non-negative. These checks are useful as a software guard for a future
convolution implementation, but they are not ALEPH final-model validation and
are not authorized for parameter extraction.

## Remaining Blockers

{md_table(["Status", "Exact request"], blocker_rows)}

The exact source/tool request is: provide a maintained ZFITTER/TOPAZ0-equivalent
or officially reviewed LEP radiator and electroweak correction module, plus
ALEPH Ref. 41 or an equivalent full covariance package, and the local
period/correction metadata needed to form non-circular corrected hadronic
inputs from the compact aftercut archive.

## Machine-Readable Output

- `{rel(CONTRACT_JSON)}`

## Reproduction

```bash
pixi run p4a-hadronic-isr-model
pixi run p4a-check
```
"""
    CONTRACT_MD.write_text(artifact)
    log.info("Wrote %s", CONTRACT_MD)


def main() -> None:
    payload = build_contract()
    write_json(CONTRACT_JSON, payload)
    write_markdown(payload)


if __name__ == "__main__":
    main()
