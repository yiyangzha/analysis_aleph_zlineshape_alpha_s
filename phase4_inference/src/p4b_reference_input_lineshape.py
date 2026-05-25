from __future__ import annotations

import csv
import json
import logging
import math
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import numpy as np
from rich.logging import RichHandler
from scipy.stats import chi2 as chi2_dist

from p4b_hadronic_lineshape_gate import PRIMARY_DIAGNOSTIC_SCENARIO, clean_json, md_table
from p4b_hadronic_lineshape_gate_v6 import fixed_external_references

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    handlers=[RichHandler(rich_tracebacks=True)],
)
log = logging.getLogger(__name__)

HERE = Path(__file__).resolve().parent
PHASE4 = HERE.parent
ROOT = PHASE4.parent
OUT = PHASE4 / "4b_partial" / "outputs"
RESULTS = OUT / "results"
ARTIFACT = OUT / "REFERENCE_INPUT_HADRONIC_LINESHAPE_4B.md"

# CODATA 2018 constants used only for the leading-log ISR validation model.
ALPHA_EM_0 = 1.0 / 137.035999084
ELECTRON_MASS_GEV = 0.00051099895000
S_PRIME_OVER_S_MIN = 0.1
ISR_QUADRATURE_POINTS = 160
CODATA_2018_SOURCE = (
    "NIST/CODATA 2018 recommended constants: inverse fine-structure constant "
    "137.035999084(21) and electron mass energy equivalent 0.51099895000(15) MeV; "
    "doi:10.1103/RevModPhys.93.025010"
)


def created_utc() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat()


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text())


def write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(clean_json(payload), indent=2, sort_keys=True) + "\n")
    log.info("Wrote %s", path)


def born_s_dependent_width_shape(
    sqrt_s_gev: np.ndarray,
    m_z_gev: float,
    gamma_z_gev: float,
    sigma0_had_nb: float,
) -> np.ndarray:
    s = np.asarray(sqrt_s_gev, dtype=np.float64) ** 2
    mz2 = m_z_gev * m_z_gev
    numerator = s * gamma_z_gev * gamma_z_gev
    denominator = (s - mz2) ** 2 + (s * s * gamma_z_gev * gamma_z_gev / mz2)
    return sigma0_had_nb * numerator / denominator


def leading_log_beta(s_gev2: np.ndarray) -> np.ndarray:
    return (2.0 * ALPHA_EM_0 / math.pi) * (np.log(s_gev2 / (ELECTRON_MASS_GEV * ELECTRON_MASS_GEV)) - 1.0)


def isr_convolved_shape(
    sqrt_s_gev: np.ndarray,
    m_z_gev: float,
    gamma_z_gev: float,
    sigma0_had_nb: float,
) -> np.ndarray:
    energies = np.asarray(sqrt_s_gev, dtype=np.float64)
    nodes, weights = np.polynomial.legendre.leggauss(ISR_QUADRATURE_POINTS)
    t = 0.5 * (nodes + 1.0)
    w = 0.5 * weights
    u_max = 1.0 - S_PRIME_OVER_S_MIN
    out = np.zeros_like(energies, dtype=np.float64)
    for index, energy in enumerate(energies):
        beta = float(leading_log_beta(np.asarray([energy * energy]))[0])
        z = 1.0 - u_max * np.power(t, 1.0 / beta)
        shifted_energy = energy * np.sqrt(z)
        out[index] = float(
            np.sum(w * born_s_dependent_width_shape(shifted_energy, m_z_gev, gamma_z_gev, sigma0_had_nb))
        )
    return out


def ordered_scan_vectors(scan_inputs: dict[str, Any], covariance: dict[str, Any]) -> dict[str, Any]:
    rows_by_group = {row["scan_group"]: row for row in scan_inputs["rows"]}
    labels = list(covariance["row_labels"])
    rows = [rows_by_group[label] for label in labels]
    x = np.asarray([row["sqrt_s_luminosity_weighted_gev"] for row in rows], dtype=np.float64)
    y = np.asarray(
        [row["cross_section_candidates"][PRIMARY_DIAGNOSTIC_SCENARIO]["sigma_nb"] for row in rows],
        dtype=np.float64,
    )
    yerr = np.asarray(
        [row["cross_section_candidates"][PRIMARY_DIAGNOSTIC_SCENARIO]["total_candidate_uncertainty_nb"] for row in rows],
        dtype=np.float64,
    )
    table21 = np.asarray(
        [row["table21_validation_reference"]["luminosity_weighted_sigma_had_nb"] for row in rows],
        dtype=np.float64,
    )
    table21_unc = np.asarray(
        [row["table21_validation_reference"]["luminosity_weighted_uncertainty_nb"] for row in rows],
        dtype=np.float64,
    )
    selected = np.asarray([row["fixed_seed_selected_yields"]["partial_selected_count"] for row in rows], dtype=np.int64)
    lumi = np.asarray([row["published_luminosity_nb_inv_partial_sum"] for row in rows], dtype=np.float64)
    cov = np.asarray(covariance["total_candidate_covariance_nb2"], dtype=np.float64)
    return {
        "labels": labels,
        "rows": rows,
        "sqrt_s_gev": x,
        "sigma_nb": y,
        "diagonal_uncertainty_nb": yerr,
        "table21_reference_nb": table21,
        "table21_reference_uncertainty_nb": table21_unc,
        "selected_counts": selected,
        "partial_luminosity_nb_inv": lumi,
        "covariance_nb2": cov,
    }


def fit_template(
    *,
    label: str,
    y: np.ndarray,
    covariance: np.ndarray,
    vectors: dict[str, Any],
    refs: dict[str, Any],
    covariance_label: str,
    full_covariance_used: bool,
    fit_input_role: str,
) -> dict[str, Any]:
    m_z = float(refs["fixed_m_z_gev"]["value"])
    gamma_z = float(refs["fixed_gamma_z_gev"]["value"])
    x = vectors["sqrt_s_gev"]
    inv_cov = np.linalg.pinv(covariance, hermitian=True)
    template = isr_convolved_shape(x, m_z, gamma_z, 1.0)
    denom = float(template.T @ inv_cov @ template)
    amplitude = float((template.T @ inv_cov @ y) / denom)
    amplitude_unc = math.sqrt(1.0 / denom)
    model = amplitude * template
    residual = y - model
    chi2 = float(residual.T @ inv_cov @ residual)
    ndf = int(len(y) - 1)
    diag_unc = np.sqrt(np.clip(np.diag(covariance), 0.0, np.inf))
    return {
        "fit_status": "computed",
        "fit_label": label,
        "scenario_id": PRIMARY_DIAGNOSTIC_SCENARIO,
        "n_points": int(len(y)),
        "n_parameters": 1,
        "ndf": ndf,
        "chi2": chi2,
        "chi2_ndf": chi2 / ndf if ndf > 0 else None,
        "p_value": float(chi2_dist.sf(chi2, ndf)) if ndf > 0 else None,
        "full_covariance_used": full_covariance_used,
        "covariance_label": covariance_label,
        "fit_input_role": fit_input_role,
        "fitted_parameters": {
            "isr_template_amplitude_nb": amplitude,
            "isr_template_amplitude_uncertainty_nb": amplitude_unc,
            "m_z_fixed_published_external_input_gev": m_z,
            "gamma_z_fixed_published_external_input_gev": gamma_z,
        },
        "row_residuals": [
            {
                "scan_group": str(vectors["labels"][index]),
                "sqrt_s_gev": float(x[index]),
                "selected_count": int(vectors["selected_counts"][index]),
                "partial_luminosity_nb_inv": float(vectors["partial_luminosity_nb_inv"][index]),
                "fit_input_sigma_nb": float(y[index]),
                "local_generated_before_candidate_sigma_nb": float(vectors["sigma_nb"][index]),
                "model_sigma_nb": float(model[index]),
                "table21_reference_sigma_nb": float(vectors["table21_reference_nb"][index]),
                "residual_nb": float(residual[index]),
                "diagonal_uncertainty_nb": float(diag_unc[index]),
                "pull_diagonal": float(residual[index] / diag_unc[index]) if diag_unc[index] > 0 else None,
            }
            for index in range(len(y))
        ],
    }


def fit_results(vectors: dict[str, Any], refs: dict[str, Any]) -> dict[str, Any]:
    local_fit = fit_template(
        label="local generated-before candidate ISR-template cross-check",
        y=vectors["sigma_nb"],
        covariance=vectors["covariance_nb2"],
        vectors=vectors,
        refs=refs,
        covariance_label="candidate covariance for local generated-before path",
        full_covariance_used=True,
        fit_input_role="local generated-before candidate cross-section cross-check",
    )
    reference_cov = np.diag(vectors["table21_reference_uncertainty_nb"] ** 2)
    reference_fit = fit_template(
        label="published-reference cross-section ISR-template closure",
        y=vectors["table21_reference_nb"],
        covariance=reference_cov,
        vectors=vectors,
        refs=refs,
        covariance_label="diagonal published-reference cross-section uncertainties",
        full_covariance_used=False,
        fit_input_role="published Table-21/reference cross sections for model-plumbing closure",
    )
    correction_factors = vectors["table21_reference_nb"] / vectors["sigma_nb"]
    correction_uncertainties = vectors["table21_reference_uncertainty_nb"] / vectors["sigma_nb"]
    local_scale_residuals = vectors["sigma_nb"] - vectors["table21_reference_nb"]
    local_diag_unc = np.sqrt(np.clip(np.diag(vectors["covariance_nb2"]), 0.0, np.inf))
    return {
        "nominal_fit_key": "published_reference_corrected",
        "validation_status": "published_reference_model_plumbing_closure_not_archived_data_validation",
        "scope_warning": (
            "The nominal fit uses published Table-21/reference cross sections as the fitted vector. "
            "It is a published-reference closure of the ISR-template implementation, not an "
            "independent archived-data cross-section validation."
        ),
        "local_generated_before_candidate": local_fit,
        "published_reference_corrected": reference_fit,
        "effective_reference_corrections": [
            {
                "scan_group": str(vectors["labels"][index]),
                "factor_applied_to_local_generated_before_candidate": float(correction_factors[index]),
                "uncertainty_from_published_reference_only": float(correction_uncertainties[index]),
                "provenance": "published_external_input",
                "role": (
                    "effective Table-21/reference scale factor for the published-reference closure; "
                    "not a reusable detector correction"
                ),
                "local_minus_reference_nb": float(local_scale_residuals[index]),
                "local_minus_reference_pull_using_local_candidate_uncertainty": float(
                    local_scale_residuals[index] / local_diag_unc[index]
                )
                if local_diag_unc[index] > 0
                else None,
            }
            for index in range(len(correction_factors))
        ],
    }


def write_csv(path: Path, fit: dict[str, Any]) -> None:
    fields = [
        "scan_group",
        "sqrt_s_gev",
        "selected_count",
        "partial_luminosity_nb_inv",
        "local_generated_before_candidate_sigma_nb",
        "fit_input_sigma_nb",
        "model_sigma_nb",
        "table21_reference_sigma_nb",
        "residual_nb",
        "diagonal_uncertainty_nb",
        "pull_diagonal",
    ]
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(fit["row_residuals"])
    log.info("Wrote %s", path)


def write_artifact(payload: dict[str, Any]) -> None:
    fit = payload["fit"]["published_reference_corrected"]
    local_fit = payload["fit"]["local_generated_before_candidate"]
    corrections = payload["fit"]["effective_reference_corrections"]
    rows = [
        [
            row["scan_group"],
            row["sqrt_s_gev"],
            row["selected_count"],
            row["partial_luminosity_nb_inv"],
            row["local_generated_before_candidate_sigma_nb"],
            row["fit_input_sigma_nb"],
            row["model_sigma_nb"],
            row["pull_diagonal"],
        ]
        for row in fit["row_residuals"]
    ]
    params = fit["fitted_parameters"]
    correction_rows = [
        [
            row["scan_group"],
            row["factor_applied_to_local_generated_before_candidate"],
            row["uncertainty_from_published_reference_only"],
            row["local_minus_reference_pull_using_local_candidate_uncertainty"],
        ]
        for row in corrections
    ]
    text = f"""# Reference-Input Hadronic Lineshape Validation

Session: `reference_input_hadronic_20260525T`

This Phase 4b artifact implements the corrected three-energy-point
reference-input hadronic path. It does not use the retired v6 row-level
candidate fit. The selected yields come from the fixed-seed 10 percent local
archived hadronic data split. The nominal fit below uses published
Table-21/reference cross sections as the fitted vector, so it is a
published-reference closure of the ISR-template implementation and not an
independent archived-data cross-section validation. The local archived-data
contribution is selected-yield accounting plus the local generated-before
candidate cross-check.

## Provenance

| Input | Provenance | Role |
|---|---|---|
| Fixed-seed selected hadronic yields | `measured_from_archived_data` | Three scan-group data vector |
| Published ALEPH luminosities and effective corrections | `published_external_input` | Cross-section normalization and correction/coverage inputs |
| Local MC generated-before selection candidate | `measured_from_MC` | Hadronic selection/correction validation candidate |
| ISR-convolved Breit-Wigner model | `theory_input` | Reference-input validation shape |
| Fixed ALEPH `M_Z` and `Gamma_Z` | `published_external_input` | Fixed shape parameters; not local measurements |
| CODATA 2018 constants | `theory_input` | Alpha(0) and electron mass in the leading-log radiator |

## Fit Result

The nominal published-reference closure floats only the ISR-template
normalization. A three-point fit with free `M_Z`, `Gamma_Z`, and `sigma0_had`
would have zero degrees of freedom, so it is not used as the validation result.
The fitted normalization is an ISR-template amplitude, not the deconvolved LEP
`sigma0_had` pseudo-observable. Because the effective scale factors are derived
from the same published reference cross sections used in this fit, this closure
cannot distinguish a local normalization bias absorbed by those factors.

| Quantity | Value |
|---|---:|
| ISR-template amplitude [nb] | {params["isr_template_amplitude_nb"]:.6g} |
| ISR-template amplitude uncertainty [nb] | {params["isr_template_amplitude_uncertainty_nb"]:.6g} |
| Fixed `M_Z` [GeV] | {params["m_z_fixed_published_external_input_gev"]:.6g} |
| Fixed `Gamma_Z` [GeV] | {params["gamma_z_fixed_published_external_input_gev"]:.6g} |
| chi2/ndf | {fit["chi2"]:.6g}/{fit["ndf"]} |
| p-value | {fit["p_value"]:.6g} |
| Covariance used | {fit["covariance_label"]} |

	{md_table(["Scan group", "sqrt(s) GeV", "Selected", "10 percent lumi nb^-1", "Local candidate nb", "Published ref input nb", "Model sigma nb", "Pull"], rows)}

![Reference-input hadronic lineshape closure. The fitted points are the three published Table-21/reference hadronic cross sections associated with the fixed-seed 10 percent selected-yield rows, and the curve is the leading-log ISR-convolved Breit-Wigner shape with published ALEPH `M_Z` and `Gamma_Z` fixed. The local generated-before candidate is shown only as a cross-check; the fitted normalization is not the deconvolved LEP `sigma0_had` pseudo-observable and not an independent ALEPH official reproduction.](figures/reference_input_hadronic_lineshape_fit.pdf){{#fig:reference-input-hadronic-lineshape-fit}}

## Local Candidate Cross-Check

Before applying effective Table-21/reference scale factors, the local
generated-before candidate cross sections have fit status
`{local_fit["fit_status"]}`, chi2/ndf `{local_fit["chi2"]:.6g}/{local_fit["ndf"]}`,
and p-value `{local_fit["p_value"]:.6g}`. This cross-check shows why the
scale factors are treated as published external inputs rather than as a locally
measured efficiency. The factors are not reusable detector corrections and do
not validate the local generated-before efficiency.

{md_table(["Scan group", "Effective Table-21/reference scale factor", "Published-reference-only uncertainty", "Local-reference pull"], correction_rows)}

## Guards

- No luminosity is derived from selected event counts.
- Table 21 is not used for tuning, calibration, period mapping, covariance
  construction, or the retired v6 row-level fit. Published reference
  cross-section values are used only as explicit `published_external_input`
  closure inputs for this downscoped path.
- The v6 row-level candidate fit is retired for this active path.
- Local lepton channels, local `R_l`, local `Gamma_l`, local `N_nu`, local
  alpha-s, full unblinding, and Phase 4c remain unauthorized by this artifact.
"""
    ARTIFACT.write_text(text)
    log.info("Wrote %s", ARTIFACT)


def main() -> None:
    scan_inputs = read_json(RESULTS / "hadronic_lineshape_scan_group_inputs.json")
    covariance = read_json(RESULTS / "hadronic_lineshape_gate_covariance.json")
    refs = fixed_external_references()
    if refs["status"] != "recovered_from_strategy_reference":
        raise RuntimeError("Published ALEPH M_Z/Gamma_Z/sigma0 references are required for this validation")
    vectors = ordered_scan_vectors(scan_inputs, covariance)
    fit = fit_results(vectors, refs)
    payload = {
        "created_utc": created_utc(),
        "artifact_type": "phase4b_reference_input_hadronic_lineshape_fit",
        "session": "reference_input_hadronic_20260525T",
        "contract": "three_energy_point_reference_input_hadronic_validation",
        "input_provenance": {
            "selected_hadronic_yields": "measured_from_archived_data",
            "local_mc_generated_before_candidate": "measured_from_MC",
            "published_luminosity_correction_reference_inputs": "published_external_input",
            "fixed_m_z_gamma_reference_values": "published_external_input",
            "isr_breit_wigner_model": "theory_input",
            "codata_2018_radiator_constants": "theory_input",
        },
        "model": {
            "name": "leading_log_isr_convolved_s_dependent_width_breit_wigner",
            "formula_summary": "Born s-dependent-width Breit-Wigner integrated over s_prime/s >= 0.1 with a normalized leading-log soft ISR radiator.",
            "s_prime_over_s_min": S_PRIME_OVER_S_MIN,
            "alpha_em_0": ALPHA_EM_0,
            "electron_mass_gev": ELECTRON_MASS_GEV,
            "quadrature_points": ISR_QUADRATURE_POINTS,
            "source_labels": [
                "ALEPH CERN-EP-99-104 Eq. 11 and Section 13 for ISR convolution and fit convention",
                "ALEPH CERN-EP-99-104 Eq. 12 for the s-dependent-width Breit-Wigner contract",
                CODATA_2018_SOURCE,
            ],
            "constant_provenance": {
                "alpha_em_0": "CODATA 2018 inverse fine-structure constant 137.035999084(21), doi:10.1103/RevModPhys.93.025010",
                "electron_mass_gev": "CODATA 2018 electron mass energy equivalent 0.51099895000(15) MeV, converted to GeV, doi:10.1103/RevModPhys.93.025010",
            },
            "limitations": [
                "Leading-log validation model, not exact ZFITTER/TOPAZ0 reproduction.",
                "M_Z and Gamma_Z are fixed published external inputs to avoid a three-point, three-free-parameter trivial fit.",
                "The nominal points are published reference cross sections used for a model-plumbing closure.",
                "The ISR-template amplitude is not the deconvolved LEP sigma0_had pseudo-observable.",
                "The closure is not an independent archived-data cross-section validation or ALEPH official reproduction.",
            ],
        },
        "fit": fit,
        "authorization": {
            "reference_input_phase4b_validation_result": True,
            "published_reference_closure_result": True,
            "independent_archived_data_cross_section_validation": False,
            "independent_aleph_reproduction": False,
            "local_lepton_results_authorized": False,
            "local_R_l_authorized": False,
            "local_Gamma_l_authorized": False,
            "local_N_nu_authorized": False,
            "local_alpha_s_authorized": False,
            "phase4c_authorized": False,
            "full_unblinding_authorized": False,
            "final_physics_results_authorized": False,
        },
    }
    write_json(RESULTS / "reference_input_hadronic_lineshape_fit.json", payload)
    write_csv(RESULTS / "reference_input_hadronic_lineshape_fit.csv", fit["published_reference_corrected"])
    write_artifact(payload)


if __name__ == "__main__":
    main()
