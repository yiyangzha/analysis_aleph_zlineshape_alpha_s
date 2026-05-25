from __future__ import annotations

import json
import logging
import math
from pathlib import Path
from typing import Any

from rich.logging import RichHandler

from p4b_hadronic_lineshape_gate import md_table

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    handlers=[RichHandler(rich_tracebacks=True)],
)
log = logging.getLogger(__name__)

HERE = Path(__file__).resolve().parent
PHASE4 = HERE.parent
ROOT = PHASE4.parent
OUT = PHASE4 / "4c_observed" / "outputs"
RESULTS = OUT / "results"
ARTIFACT = OUT / "INFERENCE_OBSERVED.md"


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text())


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))


def fmt(value: Any, precision: int = 5) -> str:
    if value is None:
        return "missing"
    if isinstance(value, float):
        if not math.isfinite(value):
            return "missing"
        if abs(value) >= 1000 or (abs(value) < 0.001 and value != 0.0):
            return f"{value:.3e}"
        return f"{value:.{precision}g}"
    return str(value)


def figure(name: str, captions: dict[str, str]) -> str:
    return f"![{captions[name]}](figures/{name}.pdf){{#fig:{name.replace('_', '-')}}}"


def main() -> None:
    payload = read_json(RESULTS / "reference_input_observed_hadronic.json")
    captions = read_json(OUT / "figure_captions.json")
    scan_inputs = payload["scan_inputs"]
    fit = payload["fit"]["published_reference_corrected"]
    local_fit = payload["fit"]["local_generated_before_candidate"]
    rows = scan_inputs["rows"]
    comparison_lookup = {
        (row["scan_group"], row["scenario_id"]): row for row in scan_inputs["table21_validation_comparisons"]
    }
    yield_rows = []
    candidate_rows = []
    for row in rows:
        yields = row["fixed_seed_selected_yields"]
        comparison = comparison_lookup[(row["scan_group"], scan_inputs["primary_diagnostic_scenario"])]
        candidate = row["cross_section_candidates"][scan_inputs["primary_diagnostic_scenario"]]
        yield_rows.append(
            [
                row["scan_group"],
                yields["full_selected_count"],
                yields["partial_selected_count"],
                yields["expected_partial_selected_from_full"],
                yields["partial_selected_pull_vs_full"],
                yields["full_over_partial_scaled_ratio"],
            ]
        )
        candidate_rows.append(
            [
                row["scan_group"],
                row["sqrt_s_luminosity_weighted_gev"],
                row["published_luminosity_nb_inv_full_sum"],
                candidate["sigma_nb"],
                comparison["table21_luminosity_weighted_sigma_had_nb"],
                comparison["pull_diagonal_validation_only"],
            ]
        )

    fit_rows = [
        ["published-reference closure chi2/ndf", f"{fmt(fit['chi2'])}/{fit['ndf']}"],
        ["published-reference closure p-value", fit["p_value"]],
        ["ISR-template amplitude nb", fit["fitted_parameters"]["isr_template_amplitude_nb"]],
        ["amplitude uncertainty nb", fit["fitted_parameters"]["isr_template_amplitude_uncertainty_nb"]],
        ["nominal covariance", fit["covariance_label"]],
        ["local generated-before cross-check chi2/ndf", f"{fmt(local_fit['chi2'])}/{local_fit['ndf']}"],
        ["local generated-before cross-check p-value", local_fit["p_value"]],
    ]

    text = f"""# Phase 4c Inference: Reference-Input Hadronic Full-Data Check

## Executive Summary

This Phase 4c artifact executes the human-approved full-data counterpart of
the Phase 4b reference-input hadronic path. The local full-data content is the
selected-yield accounting at three scan aggregates. The nominal lineshape fit
remains a published-reference cross-section/model-plumbing closure: it fits
published Table-21/reference cross sections with the ISR-convolved
Breit-Wigner template and fixed published ALEPH `M_Z` and `Gamma_Z`.

The strict independent ALEPH reproduction remains blocked. This artifact does
not quote final local `M_Z`, `Gamma_Z`, `sigma0_had`, local lepton-channel
quantities, local `R_l`, local `Gamma_l`, local `N_nu`, local alpha-s, D19
thrust, or final physics results.

## Authorization And Scope

The human-gate approval for this scope is recorded in
`{rel(ROOT / payload["human_gate_source"])}`. Full unblinding is limited to
the reference-input hadronic check described here; it is not a blanket
authorization for final results or strict independent reproduction.

{md_table(["Guard", "Value"], [[key, value] for key, value in payload["authorization"].items()])}

## Full-Data Selected Yields

The three scan aggregates reuse the reviewed scan grouping from Phase 4b. The
`peak` aggregate includes the near-peak side row, as in the approved
reference-input contract. The 10 percent selected-yield sample scales to the
full-data selected counts within the fixed-split binomial pulls shown below.

{md_table(["Scan group", "Full selected", "10 percent selected", "Expected 10 percent", "Split pull", "Full/scaled partial"], yield_rows)}

{figure("full_hadronic_yields_by_scan_group", captions)}

{figure("full_vs_partial_hadronic_yield_ratio", captions)}

## Local Candidate Cross-Check

The generated-before MC candidate is recomputed with the full selected yields
and full published ALEPH luminosities. It remains a cross-check only; it is
not promoted to a detector correction, final cross section, or independent
archive-derived validation.

{md_table(["Scan group", "sqrt(s) GeV", "Full lumi nb^-1", "Local candidate nb", "Table-21/reference nb", "Local-reference pull"], candidate_rows)}

## Published-Reference Closure Fit

The nominal fit is unchanged in interpretation from Phase 4b. It uses the
published Table-21/reference cross sections as the fitted vector with diagonal
published-reference uncertainties. Agreement of this fit checks the
ISR-template implementation against the published reference vector; it does
not validate the local generated-before candidate or an independent archived
data cross-section extraction.

{md_table(["Item", "Value"], fit_rows)}

{figure("reference_input_hadronic_lineshape_fit_full", captions)}

## Machine-Readable Outputs

- `{rel(RESULTS / "reference_input_observed_hadronic.json")}`: full-data
  reference-input payload, guards, fit, covariance, and selected-yield
  accounting.
- `{rel(RESULTS / "full_hadronic_scan_group_inputs.json")}`: full selected
  yields and local candidate cross-check inputs by scan group.
- `{rel(RESULTS / "full_hadronic_candidate_covariance.json")}`: candidate
  covariance for the local generated-before cross-check only.
- `{rel(RESULTS / "reference_input_observed_hadronic.csv")}`: compact review
  table.

## Residual Limitations

Strict independent reproduction still requires the missing local denominator
mapping, off-peak detector MC or acceptance, full local covariance, and local
lepton-channel information. The current result is therefore a reference-input
full-data check, not an official ALEPH reproduction or final physics result.

## Reproduction

```bash
pixi run p4c
pixi run lint-plots
```
"""
    ARTIFACT.write_text(text)
    log.info("Wrote %s", ARTIFACT)


if __name__ == "__main__":
    main()
