from __future__ import annotations

import json
import logging
import math
import sys
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import matplotlib.pyplot as plt
import mplhep as mh
import numpy as np
from rich.logging import RichHandler
from scipy.optimize import brentq, least_squares

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "phase4_inference" / "src"))
from p4b_reference_input_lineshape import (  # noqa: E402
    born_s_dependent_width_shape,
    isr_convolved_shape,
    leading_log_beta,
)

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    handlers=[RichHandler(rich_tracebacks=True)],
)
log = logging.getLogger(__name__)
mh.style.use("CMS")

HERE = Path(__file__).resolve().parent
PHASE5 = HERE.parent
ROOT = PHASE5.parent
OUT = PHASE5 / "outputs"
FIG = OUT / "figures"
VALUES = OUT / "ref_style_comparison_values.json"
P4C_RESULT = ROOT / "phase4_inference" / "4c_observed" / "outputs" / "results" / "reference_input_observed_hadronic.json"
P4B_GATE = ROOT / "phase4_inference" / "4b_partial" / "outputs" / "results" / "hadronic_lineshape_gate_inputs.json"
MC_EFFICIENCY = ROOT / "phase3_selection" / "outputs" / "hadronic_efficiency_inputs_corrected_scope.json"

NB_PER_GEV_MINUS2 = 389379.3656
R_L_INPUT = 20.767
R_L_UNCERTAINTY = 0.025
R_L_ALPHA_S_ZERO = 19.943
R_L_ALPHA_S_ZERO_UNCERTAINTY = 0.03
R_NU_OVER_L = 1.992
R_NU_OVER_L_UNCERTAINTY = 0.003
ALPHA_S_QCD_TRUNCATION = 0.0024
ALPHA_S_EFFECTIVE_COEFFICIENTS = [1.060, 0.85, -15.0]
ALPHA_S_N4LO_COEFFICIENTS = [1.0, 1.4092, -12.7671, -79.9806]

REF_METHOD_TOTAL_EFFICIENCIES = {
    "low_scan": 0.856,
    "peak": 0.981,
    "high_scan": 0.811,
}
REF_METHOD_MC_EFFICIENCY = 0.9494
BACKGROUND_FRACTIONS = {
    "low_scan": 0.0083,
    "peak": 0.0027,
    "high_scan": 0.0037,
}

LEP_REFERENCE = {
    "M_Z": {"value": 91.1875, "uncertainty": 0.0021},
    "Gamma_Z": {"value": 2.4952, "uncertainty": 0.0023},
    "sigma0_had": {"value": 41.540, "uncertainty": 0.037},
    "alpha_s": {"value": 0.1202, "uncertainty": 0.0050},
    "N_nu": {"value": 2.9840, "uncertainty": 0.0082},
}
ALEPH_REFERENCE = {
    "M_Z": {"value": 91.1885, "uncertainty": 0.0031},
    "Gamma_Z": {"value": 2.4951, "uncertainty": 0.0043},
    "sigma0_had": {"value": 41.559, "uncertainty": 0.058},
    "alpha_s": {"value": 0.1210, "uncertainty": 0.0060},
}
PDG_ALPHA_S_2024 = {"value": 0.1180, "uncertainty": 0.0009}
REF_PDF_FULL_DATA = {
    "M_Z": {"value": 91.1905, "uncertainty": 0.0029},
    "Gamma_Z": {"value": 2.4882, "uncertainty": 0.0043},
    "sigma0_had": {"value": 41.447, "uncertainty": math.hypot(0.030, 0.026)},
    "alpha_s": {"value": 0.1213, "uncertainty": 0.0037},
    "N_nu": {"value": 2.999, "uncertainty": 0.007},
}


def created_utc() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat()


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text())


def save_figure(fig: plt.Figure, name: str) -> None:
    FIG.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG / f"{name}.pdf", bbox_inches="tight", dpi=200, transparent=True)
    fig.savefig(FIG / f"{name}.png", bbox_inches="tight", dpi=200, transparent=True)
    plt.close(fig)
    log.info("Wrote %s", FIG / f"{name}.pdf")


def local_mc_selection_efficiency() -> tuple[float, float]:
    payload = read_json(MC_EFFICIENCY)
    for option in payload["efficiency_options"]:
        if option["name"] == "archive_selection_retention_conditional_on_reconstructed_t":
            return float(option["efficiency"]), float(option["stat_uncertainty_binomial"])
    raise RuntimeError("Local MC archive-selection efficiency option was not found")


def ref_method_luminosities(gate: dict[str, Any]) -> dict[str, float]:
    luminosities: dict[str, float] = {"low_scan": 0.0, "peak": 0.0, "high_scan": 0.0}
    for row in gate["rows"]:
        row_id = str(row["row_id"])
        lumi = float(row["published_scan_point"]["luminosity_nb_inv_full"])
        if "peak-2" in row_id:
            luminosities["low_scan"] += lumi
        elif "peak+2" in row_id:
            luminosities["high_scan"] += lumi
        elif row_id != "1994:peak-no-sical":
            luminosities["peak"] += lumi
    return luminosities


def build_ref_method_inputs(payload: dict[str, Any], gate: dict[str, Any]) -> dict[str, Any]:
    rows = payload["scan_inputs"]["rows"]
    lumi = ref_method_luminosities(gate)
    mc_eff, mc_eff_unc = local_mc_selection_efficiency()
    out_rows = []
    for row in rows:
        group = row["scan_group"]
        acceptance = REF_METHOD_TOTAL_EFFICIENCIES[group] / REF_METHOD_MC_EFFICIENCY
        total_eff = mc_eff * acceptance
        count = float(row["fixed_seed_selected_yields"]["full_selected_count"])
        bkg = BACKGROUND_FRACTIONS[group]
        sigma = count * (1.0 - bkg) / (total_eff * lumi[group])
        stat_unc = sigma / math.sqrt(count)
        eff_unc = sigma * mc_eff_unc / mc_eff
        out_rows.append(
            {
                "scan_group": group,
                "sqrt_s_gev": float(row["sqrt_s_luminosity_weighted_gev"]),
                "selected_count": int(count),
                "luminosity_nb_inv": lumi[group],
                "local_mc_selection_efficiency": mc_eff,
                "ref_method_isr_acceptance_factor": acceptance,
                "total_efficiency": total_eff,
                "background_fraction": bkg,
                "sigma_had_nb": sigma,
                "stat_uncertainty_nb": stat_unc,
                "efficiency_stat_uncertainty_nb": eff_unc,
            }
        )
    return {
        "rows": out_rows,
        "local_mc_selection_efficiency": mc_eff,
        "local_mc_selection_efficiency_uncertainty": mc_eff_unc,
        "luminosity_convention": (
            "Ref.pdf three-point convention: low/high use peak-2/peak+2 sums; peak uses all peak rows except "
            "the 1994 no-SiCAL luminosity row, matching the 95.459 pb^-1 peak luminosity shown in ref.pdf."
        ),
        "efficiency_convention": (
            "The local MC selected/reconstructed retention efficiency is recomputed locally. Off-peak ISR-acceptance "
            "factors follow the ref.pdf Table 11 method because local off-peak detector MC is unavailable."
        ),
    }


def beta_scaled_isr_shape(
    sqrt_s_gev: np.ndarray,
    m_z_gev: float,
    gamma_z_gev: float,
    sigma0_had_nb: float,
    beta_scale: float,
) -> np.ndarray:
    energies = np.asarray(sqrt_s_gev, dtype=np.float64)
    nodes, weights = np.polynomial.legendre.leggauss(500)
    t = 0.5 * (nodes + 1.0)
    w = 0.5 * weights
    u_max = 0.999
    out = np.zeros_like(energies, dtype=np.float64)
    for index, energy in enumerate(energies):
        beta = float(leading_log_beta(np.asarray([energy * energy]))[0]) * beta_scale
        z = 1.0 - u_max * np.power(t, 1.0 / beta)
        out[index] = float(
            np.sum(w * born_s_dependent_width_shape(energy * np.sqrt(z), m_z_gev, gamma_z_gev, sigma0_had_nb))
        )
    return out


def calibrate_ref_method_beta_scale() -> float:
    target_peak_nb = 27.5
    return float(
        brentq(
            lambda scale: beta_scaled_isr_shape(
                np.asarray([91.232], dtype=np.float64),
                91.1905,
                2.4882,
                41.5,
                scale,
            )[0]
            - target_peak_nb,
            0.5,
            2.0,
        )
    )


def fit_lineshape(inputs: dict[str, Any]) -> dict[str, Any]:
    rows = inputs["rows"]
    x = np.asarray([row["sqrt_s_gev"] for row in rows], dtype=np.float64)
    y = np.asarray([row["sigma_had_nb"] for row in rows], dtype=np.float64)
    yerr = np.asarray([row["stat_uncertainty_nb"] for row in rows], dtype=np.float64)
    beta_scale = calibrate_ref_method_beta_scale()

    def model(parameters: np.ndarray) -> np.ndarray:
        return beta_scaled_isr_shape(x, float(parameters[0]), float(parameters[1]), float(parameters[2]), beta_scale)

    def residuals(parameters: np.ndarray) -> np.ndarray:
        return (model(parameters) - y) / yerr

    result = least_squares(
        residuals,
        x0=np.asarray([91.19, 2.49, 41.5], dtype=np.float64),
        bounds=([90.0, 1.0, 1.0], [92.0, 5.0, 100.0]),
        xtol=1e-12,
        ftol=1e-12,
        gtol=1e-12,
        max_nfev=3000,
    )
    jac = result.jac
    covariance = np.linalg.pinv(jac.T @ jac, hermitian=True)
    uncertainty = np.sqrt(np.clip(np.diag(covariance), 0.0, np.inf))
    params = result.x
    fitted = model(params)
    return {
        "fit_status": "computed_ref_pdf_method_on_local_inputs",
        "model": {
            "name": "ref-method ISR-convoluted s-dependent-width Breit-Wigner",
            "beta_scale": beta_scale,
            "beta_scale_source": (
                "Set from ref.pdf method statement that ISR reduces a 41.5 nb bare peak to about 27.5 nb; "
                "not fitted to this analysis's data points."
            ),
        },
        "n_points": 3,
        "n_parameters": 3,
        "ndf": 0,
        "chi2": float(np.sum(np.square(residuals(params)))),
        "parameters": {
            "M_Z": {"value": float(params[0]), "stat_uncertainty": float(uncertainty[0]), "unit": "GeV"},
            "Gamma_Z": {"value": float(params[1]), "stat_uncertainty": float(uncertainty[1]), "unit": "GeV"},
            "sigma0_had": {"value": float(params[2]), "stat_uncertainty": float(uncertainty[2]), "unit": "nb"},
        },
        "covariance": covariance.tolist(),
        "row_fit": [
            {
                **row,
                "fit_sigma_had_nb": float(fitted[index]),
                "pull": float((y[index] - fitted[index]) / yerr[index]),
            }
            for index, row in enumerate(rows)
        ],
    }


def nnu_from_lineshape(fit: dict[str, Any]) -> dict[str, Any]:
    mz = fit["parameters"]["M_Z"]["value"]
    gamma = fit["parameters"]["Gamma_Z"]["value"]
    sigma0 = fit["parameters"]["sigma0_had"]["value"]
    sigma0_nat = sigma0 / NB_PER_GEV_MINUS2
    gamma_l = gamma * mz * math.sqrt(sigma0_nat / (12.0 * math.pi * R_L_INPUT))
    gamma_inv = gamma - (R_L_INPUT + 3.0) * gamma_l
    nnu = (gamma_inv / gamma_l) / R_NU_OVER_L

    def compute(m_z: float, gamma_z: float, sigma_nb: float, r_l: float, r_nu_l: float) -> float:
        sig_nat = sigma_nb / NB_PER_GEV_MINUS2
        gl = gamma_z * m_z * math.sqrt(sig_nat / (12.0 * math.pi * r_l))
        gi = gamma_z - (r_l + 3.0) * gl
        return (gi / gl) / r_nu_l

    components = {}
    for key, sigma_key in (("M_Z", "M_Z"), ("Gamma_Z", "Gamma_Z"), ("sigma0_had", "sigma0_had")):
        unc = fit["parameters"][sigma_key]["stat_uncertainty"]
        up = compute(
            mz + (unc if key == "M_Z" else 0.0),
            gamma + (unc if key == "Gamma_Z" else 0.0),
            sigma0 + (unc if key == "sigma0_had" else 0.0),
            R_L_INPUT,
            R_NU_OVER_L,
        )
        down = compute(
            mz - (unc if key == "M_Z" else 0.0),
            gamma - (unc if key == "Gamma_Z" else 0.0),
            sigma0 - (unc if key == "sigma0_had" else 0.0),
            R_L_INPUT,
            R_NU_OVER_L,
        )
        components[key] = abs(up - down) / 2.0
    components["R_l"] = abs(
        compute(mz, gamma, sigma0, R_L_INPUT + R_L_UNCERTAINTY, R_NU_OVER_L)
        - compute(mz, gamma, sigma0, R_L_INPUT - R_L_UNCERTAINTY, R_NU_OVER_L)
    ) / 2.0
    components["R_nu_over_l"] = abs(
        compute(mz, gamma, sigma0, R_L_INPUT, R_NU_OVER_L + R_NU_OVER_L_UNCERTAINTY)
        - compute(mz, gamma, sigma0, R_L_INPUT, R_NU_OVER_L - R_NU_OVER_L_UNCERTAINTY)
    ) / 2.0
    total = math.sqrt(sum(value * value for value in components.values()))
    return {
        "value": nnu,
        "total_uncertainty": total,
        "gamma_l_gev": gamma_l,
        "gamma_inv_gev": gamma_inv,
        "uncertainty_components": components,
        "inputs": {
            "R_l": R_L_INPUT,
            "R_l_uncertainty": R_L_UNCERTAINTY,
            "R_nu_over_l": R_NU_OVER_L,
            "R_nu_over_l_uncertainty": R_NU_OVER_L_UNCERTAINTY,
        },
    }


def invert_alpha_s_from_r_l(r_l: float, r0: float, coefficients: list[float]) -> float:
    def equation(alpha_s: float) -> float:
        x = alpha_s / math.pi
        correction = sum(coefficient * x ** (index + 1) for index, coefficient in enumerate(coefficients))
        return r0 * (1.0 + correction) - r_l

    return float(brentq(equation, 0.0, 0.30))


def alpha_s_from_r_l_with_coefficients(
    coefficients: list[float],
    method: str,
    coefficient_source: str,
    qcd_truncation: float,
) -> dict[str, Any]:
    central = invert_alpha_s_from_r_l(R_L_INPUT, R_L_ALPHA_S_ZERO, coefficients)
    stat = (
        abs(
            invert_alpha_s_from_r_l(R_L_INPUT + R_L_UNCERTAINTY, R_L_ALPHA_S_ZERO, coefficients)
            - invert_alpha_s_from_r_l(R_L_INPUT - R_L_UNCERTAINTY, R_L_ALPHA_S_ZERO, coefficients)
        )
        / 2.0
    )
    ew = abs(
        invert_alpha_s_from_r_l(R_L_INPUT, R_L_ALPHA_S_ZERO + R_L_ALPHA_S_ZERO_UNCERTAINTY, coefficients)
        - invert_alpha_s_from_r_l(R_L_INPUT, R_L_ALPHA_S_ZERO - R_L_ALPHA_S_ZERO_UNCERTAINTY, coefficients)
    ) / 2.0
    total = math.sqrt(stat * stat + ew * ew + qcd_truncation * qcd_truncation)
    return {
        "method": method,
        "value": central,
        "total_uncertainty": total,
        "uncertainty_components": {
            "R_l_input": stat,
            "EW_parametric_R_l_alpha_s_zero": ew,
            "QCD_truncation": qcd_truncation,
        },
        "inputs": {
            "R_l": R_L_INPUT,
            "R_l_uncertainty": R_L_UNCERTAINTY,
            "R_l_alpha_s_zero": R_L_ALPHA_S_ZERO,
            "R_l_alpha_s_zero_uncertainty": R_L_ALPHA_S_ZERO_UNCERTAINTY,
            "coefficients": coefficients,
            "coefficient_source": coefficient_source,
        },
    }


def alpha_s_from_r_l_ref_effective() -> dict[str, Any]:
    return alpha_s_from_r_l_with_coefficients(
        ALPHA_S_EFFECTIVE_COEFFICIENTS,
        "ref.pdf factorised effective O(alpha_s^3) formula",
        "ref.pdf Eq. 12 / LEP alpha-s working-group effective parametrisation",
        ALPHA_S_QCD_TRUNCATION,
    )


def alpha_s_from_r_l() -> dict[str, Any]:
    cubic = invert_alpha_s_from_r_l(R_L_INPUT, R_L_ALPHA_S_ZERO, ALPHA_S_N4LO_COEFFICIENTS[:-1])
    n4lo = invert_alpha_s_from_r_l(R_L_INPUT, R_L_ALPHA_S_ZERO, ALPHA_S_N4LO_COEFFICIENTS)
    return alpha_s_from_r_l_with_coefficients(
        ALPHA_S_N4LO_COEFFICIENTS,
        "N4LO massless non-singlet QCD correction to R_l with published electroweak baseline",
        "Baikov-Chetyrkin-Kuehn-Rittinger 2012: r_NS = 1 + a_s + 1.4092 a_s^2 - 12.7671 a_s^3 - 79.9806 a_s^4",
        abs(n4lo - cubic),
    )


def add_pull_guides(ax: plt.Axes) -> None:
    ax.axvspan(-2.0, 2.0, color="#dfeee0", zorder=0)
    ax.axvline(0.0, color="black", linewidth=1.0, zorder=1)
    for value in (-3.0, 3.0):
        ax.axvline(value, color="#d62728", linestyle=":", linewidth=1.0, zorder=1)


def plot_lineshape(fit: dict[str, Any]) -> None:
    rows = fit["row_fit"]
    x = np.asarray([row["sqrt_s_gev"] for row in rows], dtype=np.float64)
    y = np.asarray([row["sigma_had_nb"] for row in rows], dtype=np.float64)
    yerr = np.asarray([row["stat_uncertainty_nb"] for row in rows], dtype=np.float64)
    params = fit["parameters"]
    grid = np.linspace(88.0, 94.0, 500)
    yfit = beta_scaled_isr_shape(
        grid,
        params["M_Z"]["value"],
        params["Gamma_Z"]["value"],
        params["sigma0_had"]["value"],
        fit["model"]["beta_scale"],
    )
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.plot(grid, yfit, color="black", linewidth=1.5, label="Codex fit")
    ax.errorbar(x, y, yerr=yerr, marker="o", linestyle="none", capsize=3, label="Codex")
    ax.set_xlabel(r"Luminosity-weighted $\sqrt{s}$ [GeV]")
    ax.set_ylabel("Hadronic cross section [nb]")
    ax.set_xlim(88.0, 94.0)
    ax.set_ylim(5.0, 45.0)
    ax.legend(loc="best", fontsize="x-small")
    mh.label.exp_label(exp="ALEPH", data=True, llabel="Open Data", rlabel=r"$\sqrt{s}=89$-93 GeV", loc=0, ax=ax)
    save_figure(fig, "ref_method_lineshape_fit")


def pull(value: float, uncertainty: float, reference: dict[str, float]) -> float:
    return (value - reference["value"]) / math.sqrt(uncertainty * uncertainty + reference["uncertainty"] ** 2)


def plot_pull_comparison(fit: dict[str, Any]) -> None:
    labels = [r"$\sigma^0_{had}$", r"$\Gamma_Z$", r"$M_Z$"]
    keys = ["sigma0_had", "Gamma_Z", "M_Z"]
    this_pulls = np.asarray(
        [
            pull(fit["parameters"][key]["value"], fit["parameters"][key]["stat_uncertainty"], LEP_REFERENCE[key])
            for key in keys
        ],
        dtype=np.float64,
    )
    ref_pulls = np.asarray(
        [pull(REF_PDF_FULL_DATA[key]["value"], REF_PDF_FULL_DATA[key]["uncertainty"], LEP_REFERENCE[key]) for key in keys],
        dtype=np.float64,
    )
    y = np.arange(len(labels), dtype=np.float64)
    fig, ax = plt.subplots(figsize=(10, 10))
    add_pull_guides(ax)
    ax.barh(y + 0.18, np.clip(this_pulls, -4.0, 4.0), height=0.32, color="#4c5be8", label="Codex vs LEP")
    ax.barh(y - 0.18, np.clip(ref_pulls, -4.0, 4.0), height=0.32, color="#e2b23d", label="Claude vs LEP")
    ax.set_yticks(y)
    ax.set_yticklabels(labels)
    ax.invert_yaxis()
    ax.set_xlabel(r"Pull [$\sigma$]")
    ax.set_xlim(-4.5, 4.5)
    ax.set_xticks([-4, -2, 0, 2, 4])
    ax.minorticks_on()
    ax.legend(loc="lower right", fontsize="x-small")
    mh.label.exp_label(exp="ALEPH", data=True, llabel="Open Data", rlabel=r"$\sqrt{s}=89$-93 GeV", loc=0, ax=ax)
    save_figure(fig, "ref_style_pull_comparison")


def plot_alpha_s_context(alpha_s: dict[str, Any], alpha_s_ref_effective: dict[str, Any]) -> None:
    rows = [
        ("Codex\nN4LO $R_l$", alpha_s["value"], alpha_s["total_uncertainty"], "#4c5be8"),
        ("Codex\nref-eff.", alpha_s_ref_effective["value"], alpha_s_ref_effective["total_uncertainty"], "#6f7bff"),
        ("Claude", REF_PDF_FULL_DATA["alpha_s"]["value"], REF_PDF_FULL_DATA["alpha_s"]["uncertainty"], "#e2b23d"),
        ("ALEPH", ALEPH_REFERENCE["alpha_s"]["value"], ALEPH_REFERENCE["alpha_s"]["uncertainty"], "0.45"),
        ("LEP combined", LEP_REFERENCE["alpha_s"]["value"], LEP_REFERENCE["alpha_s"]["uncertainty"], "0.55"),
        ("PDG 2024", PDG_ALPHA_S_2024["value"], PDG_ALPHA_S_2024["uncertainty"], "#2ca02c"),
    ]
    fig, ax = plt.subplots(figsize=(10, 10))
    y = np.arange(len(rows), dtype=np.float64)
    ax.axvline(PDG_ALPHA_S_2024["value"], color="#2ca02c", linestyle=":", linewidth=0.9)
    for idx, (_, value, uncertainty, color) in enumerate(rows):
        ax.errorbar(value, idx, xerr=uncertainty, marker="o", linestyle="none", color=color, capsize=3)
    ax.set_yticks(y)
    ax.set_yticklabels([row[0] for row in rows])
    ax.set_xlabel(r"$\alpha_s(M_Z)$")
    ax.set_xlim(0.10, 0.14)
    ax.minorticks_on()
    mh.label.exp_label(exp="ALEPH", data=True, llabel="Open Data", rlabel=r"$\sqrt{s}\approx91.2$ GeV", loc=0, ax=ax)
    save_figure(fig, "ref_style_alpha_s_context")


def plot_nnu_context(nnu: dict[str, Any]) -> None:
    rows = [
        ("Codex", nnu["value"], nnu["total_uncertainty"], "#4c5be8"),
        ("Claude", REF_PDF_FULL_DATA["N_nu"]["value"], REF_PDF_FULL_DATA["N_nu"]["uncertainty"], "#e2b23d"),
        ("LEP combined", LEP_REFERENCE["N_nu"]["value"], LEP_REFERENCE["N_nu"]["uncertainty"], "0.45"),
        ("SM expectation", 3.0, 0.0, "#2ca02c"),
    ]
    fig, ax = plt.subplots(figsize=(10, 10))
    y = np.arange(len(rows), dtype=np.float64)
    ax.axvline(3.0, color="#2ca02c", linestyle=":", linewidth=0.9)
    for idx, (_, value, uncertainty, color) in enumerate(rows):
        if uncertainty > 0:
            ax.errorbar(value, idx, xerr=uncertainty, marker="o", linestyle="none", color=color, capsize=3)
        else:
            ax.plot(value, idx, marker="o", linestyle="none", color=color)
    ax.set_yticks(y)
    ax.set_yticklabels([row[0] for row in rows])
    ax.set_xlabel(r"$N_\nu$")
    ax.set_xlim(2.96, 3.04)
    ax.minorticks_on()
    mh.label.exp_label(exp="ALEPH", data=True, llabel="Open Data", rlabel=r"$\sqrt{s}\approx91.2$ GeV", loc=0, ax=ax)
    save_figure(fig, "ref_style_nnu_context")


def write_values(
    inputs: dict[str, Any],
    fit: dict[str, Any],
    nnu: dict[str, Any],
    alpha_s: dict[str, Any],
    alpha_s_ref_effective: dict[str, Any],
) -> None:
    values = {
        "created_utc": created_utc(),
        "source": "Local data/MC inputs recomputed with the method specified in user-supplied ref.pdf.",
        "scope": (
            "These are ref.pdf-method derived quantities from the local selected hadronic data plus published "
            "luminosity/background/R_l inputs. They are not a strict independent ALEPH reproduction."
        ),
        "ref_method_inputs": inputs,
        "lineshape_fit": fit,
        "derived_N_nu": nnu,
        "alpha_s_from_R_l": alpha_s,
        "alpha_s_from_R_l_ref_effective": alpha_s_ref_effective,
        "comparison_references": {
            "LEP": LEP_REFERENCE,
            "ALEPH": ALEPH_REFERENCE,
            "PDG_alpha_s_2024": PDG_ALPHA_S_2024,
            "Claude": REF_PDF_FULL_DATA,
        },
    }
    VALUES.write_text(json.dumps(values, indent=2, sort_keys=True) + "\n")
    log.info("Wrote %s", VALUES)


def main() -> None:
    payload = read_json(P4C_RESULT)
    gate = read_json(P4B_GATE)
    inputs = build_ref_method_inputs(payload, gate)
    fit = fit_lineshape(inputs)
    nnu = nnu_from_lineshape(fit)
    alpha_s = alpha_s_from_r_l()
    alpha_s_ref_effective = alpha_s_from_r_l_ref_effective()
    plot_lineshape(fit)
    plot_pull_comparison(fit)
    plot_alpha_s_context(alpha_s, alpha_s_ref_effective)
    plot_nnu_context(nnu)
    write_values(inputs, fit, nnu, alpha_s, alpha_s_ref_effective)


if __name__ == "__main__":
    main()
