from __future__ import annotations

import csv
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
PHASE3_OUT = ROOT / "phase3_selection" / "outputs"
OUT = PHASE4 / "4a_expected" / "outputs"
RESULTS = OUT / "results"

DIAGNOSTICS_JSON = OUT / "hadronic_applicability_diagnostics.json"
DIAGNOSTICS_CSV = OUT / "hadronic_applicability_diagnostics.csv"
ARTIFACT = OUT / "HADRONIC_APPLICABILITY.md"


def created_utc() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat()


def read_json(path: Path) -> Any:
    return json.loads(path.read_text())


def clean_json(value: Any) -> Any:
    if isinstance(value, dict):
        return {str(k): clean_json(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [clean_json(item) for item in value]
    if isinstance(value, float):
        return None if not math.isfinite(value) else value
    return value


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(clean_json(payload), indent=2, sort_keys=True) + "\n")
    log.info("Wrote %s", path)


def total_uncertainty(stat: float | None, syst: float | None) -> float:
    stat_val = 0.0 if stat is None else float(stat)
    syst_val = 0.0 if syst is None else float(syst)
    return math.hypot(stat_val, syst_val)


def relative_or_none(numerator: float | None, denominator: float | None) -> float | None:
    if numerator is None or denominator is None or denominator == 0.0:
        return None
    return numerator / denominator


def nearest_table21_row(row: dict[str, Any], table21_rows: list[dict[str, Any]]) -> dict[str, Any] | None:
    scan = row["published_scan_point"]
    year = int(scan["year"])
    sqrt_s = float(scan["sqrt_s_gev"])
    candidates = [item for item in table21_rows if int(item["year"]) == year]
    if not candidates:
        return None
    nearest = min(candidates, key=lambda item: abs(float(item["sqrt_s_gev"]) - sqrt_s))
    if abs(float(nearest["sqrt_s_gev"]) - sqrt_s) > 0.02:
        return None
    return nearest


def diagnostic_category(row: dict[str, Any], table21: dict[str, Any] | None) -> str:
    if table21 is None:
        return "no_table21_reference"
    if row["archived_data_assignment"]["selected_count"] <= 0:
        return "no_archived_selected_yield"
    if table21.get("ratio_only_due_luminosity"):
        return "diagnostic_only_table21_ratio_only_due_luminosity"
    if row["published_scan_point"].get("luminosity_status") != "measured":
        return "diagnostic_only_table4_indicative_from_selected_hadrons"
    return "independent_absolute_validation"


def luminosity_relative_uncertainty(base_row: dict[str, Any]) -> float | None:
    per_mil = base_row["published_scan_point"].get("stat_error_per_mil")
    if per_mil is None:
        return None
    return float(per_mil) / 1000.0


def local_rate_uncertainty(
    rate: float,
    selected_count: int,
    efficiency: float | None,
    efficiency_unc: float | None,
    luminosity_rel_unc: float | None,
) -> float:
    if selected_count <= 0:
        return math.nan
    terms = [1.0 / float(selected_count)]
    if efficiency is not None and efficiency > 0.0 and efficiency_unc is not None:
        terms.append((efficiency_unc / efficiency) ** 2)
    if luminosity_rel_unc is not None:
        terms.append(luminosity_rel_unc**2)
    return rate * math.sqrt(sum(terms))


def rate_row(
    *,
    base_row: dict[str, Any],
    table21: dict[str, Any],
    model_name: str,
    model_label: str,
    provenance: str,
    limitation: str,
    selected_count: int,
    luminosity_nb_inv: float,
    efficiency: float | None,
    efficiency_unc: float | None,
) -> dict[str, Any]:
    denominator = luminosity_nb_inv if efficiency is None else luminosity_nb_inv * efficiency
    rate = selected_count / denominator if denominator > 0.0 else math.nan
    luminosity_rel_unc = luminosity_relative_uncertainty(base_row)
    local_unc = local_rate_uncertainty(rate, selected_count, efficiency, efficiency_unc, luminosity_rel_unc)
    reference = float(table21["sigma_had_nb"])
    reference_unc = total_uncertainty(table21["sigma_had_stat_nb"], table21["sigma_had_syst_nb"])
    residual = rate - reference
    combined_unc = math.hypot(local_unc, reference_unc)
    ratio = rate / reference if reference > 0.0 else math.nan
    ratio_unc = ratio * math.sqrt((local_unc / rate) ** 2 + (reference_unc / reference) ** 2)
    luminosity_uncertainty_status = (
        "included_table4_stat_error_per_mil"
        if luminosity_rel_unc is not None
        else "missing_table4_stat_error_per_mil_diagnostic_only"
    )
    uncertainty_model = (
        "diagonal_count_efficiency_table4_luminosity_stat_plus_reference_no_full_covariance"
        if luminosity_rel_unc is not None
        else "diagonal_count_efficiency_reference_missing_table4_luminosity_stat_no_full_covariance"
    )
    return {
        "row_id": base_row["row_id"],
        "year": base_row["published_scan_point"]["year"],
        "table4_name": base_row["published_scan_point"]["name"],
        "sqrt_s_gev": base_row["published_scan_point"]["sqrt_s_gev"],
        "luminosity_nb_inv": luminosity_nb_inv,
        "luminosity_status": base_row["published_scan_point"]["luminosity_status"],
        "luminosity_stat_error_per_mil": base_row["published_scan_point"].get("stat_error_per_mil"),
        "luminosity_relative_uncertainty": luminosity_rel_unc,
        "luminosity_uncertainty_status": luminosity_uncertainty_status,
        "selected_count": selected_count,
        "model_name": model_name,
        "model_label": model_label,
        "model_provenance": provenance,
        "model_limitation": limitation,
        "efficiency": efficiency,
        "efficiency_uncertainty": efficiency_unc,
        "candidate_sigma_nb": rate,
        "candidate_sigma_uncertainty_nb": local_unc,
        "table21_sigma_had_nb": reference,
        "table21_sigma_had_uncertainty_nb": reference_unc,
        "residual_nb": residual,
        "ratio_to_table21": ratio,
        "ratio_uncertainty": ratio_unc,
        "pull_diagonal_diagnostic": residual / combined_unc if combined_unc > 0.0 else math.nan,
        "validation_category": diagnostic_category(base_row, table21),
        "ratio_only_due_luminosity": bool(table21.get("ratio_only_due_luminosity")),
        "anti_tautology_status": "external_reference_only_not_calibration",
        "uncertainty_model": uncertainty_model,
    }


def model_status(summary: dict[str, Any]) -> str:
    if summary["independent_rows"] == 0:
        return "no_independent_absolute_validation_rows"
    if summary["mean_ratio_to_table21"] is None:
        return "diagnostic_only"
    mean_ratio = float(summary["mean_ratio_to_table21"])
    max_abs_pull = float(summary["max_abs_pull_diagonal"])
    if abs(mean_ratio - 1.0) < 0.05 and max_abs_pull < 3.0:
        if summary["model_name"] == "generated_before_to_reconstructed_selected_efficiency_candidate":
            return "readiness_candidate_requires_semantic_review"
        return "numerically_compatible_diagnostic_only"
    return "incompatible_or_requires_additional_acceptance_semantics"


def summarize_models(rate_rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    summaries = []
    model_names = sorted({row["model_name"] for row in rate_rows})
    for model_name in model_names:
        rows = [row for row in rate_rows if row["model_name"] == model_name]
        independent = [
            row
            for row in rows
            if row["validation_category"] == "independent_absolute_validation"
            and math.isfinite(float(row["ratio_to_table21"]))
        ]
        ratios = [float(row["ratio_to_table21"]) for row in independent]
        pulls = [abs(float(row["pull_diagonal_diagnostic"])) for row in independent]
        residuals = [float(row["residual_nb"]) for row in independent]
        summary = {
            "model_name": model_name,
            "model_label": rows[0]["model_label"],
            "model_provenance": rows[0]["model_provenance"],
            "model_limitation": rows[0]["model_limitation"],
            "rows_total": len(rows),
            "independent_rows": len(independent),
            "diagnostic_only_rows": len(rows) - len(independent),
            "mean_ratio_to_table21": sum(ratios) / len(ratios) if ratios else None,
            "rms_relative_deviation": (
                math.sqrt(sum((ratio - 1.0) ** 2 for ratio in ratios) / len(ratios))
                if ratios
                else None
            ),
            "max_abs_pull_diagonal": max(pulls) if pulls else None,
            "mean_residual_nb": sum(residuals) / len(residuals) if residuals else None,
            "covariance_status": "missing_full_covariance_diagonal_diagnostic_only",
        }
        summary["status"] = model_status(summary)
        summaries.append(summary)
    return summaries


def published_table9_reference_candidates(corrections: dict[str, Any]) -> list[dict[str, Any]]:
    candidates = []
    for group in corrections["candidate_groups"]:
        if group["name"] not in {"charged_track_hadronic_selection", "calorimeter_hadronic_selection"}:
            continue
        values = group["values"]
        candidates.append(
            {
                "name": group["name"],
                "source_location": group["source_location"],
                "local_use": "reference_candidate_not_applied",
                "efficiency_percent": values["efficiency_percent"],
                "background_terms": {
                    key: value
                    for key, value in values.items()
                    if "background" in key or key.endswith("_status")
                },
                "not_applied_reason": (
                    "ALEPH Table 9 efficiencies and backgrounds refer to official ALEPH generated-to-selected "
                    "selection corrections. The local compact archive is already an aftercut hadronic sample, "
                    "so applying these factors to N_selected/L would mix denominator semantics without a "
                    "reviewed local selection-equivalence proof."
                ),
            }
        )
    return candidates


def build_diagnostics() -> dict[str, Any]:
    table = read_json(OUT / "hadronic_lineshape_input_table.json")
    efficiency_inputs = read_json(PHASE3_OUT / "hadronic_efficiency_inputs_corrected_scope.json")
    corrections = read_json(
        PHASE4 / "input_recovery" / "outputs" / "hadronic_correction_candidates_ep_99_104.json"
    )
    status = read_json(RESULTS / "hadronic_lineshape_status.json")

    table21_rows = ALEPH_EP_99_104_INPUTS["tables"]["table21_cross_sections_local_years"]["rows"]
    rate_rows: list[dict[str, Any]] = []
    row_reference_map: list[dict[str, Any]] = []
    for row in table["rows"]:
        table21 = nearest_table21_row(row, table21_rows)
        category = diagnostic_category(row, table21)
        row_reference_map.append(
            {
                "row_id": row["row_id"],
                "table21_match": None if table21 is None else f"{table21['year']}:{table21['sqrt_s_gev']:.3f}",
                "validation_category": category,
                "anti_tautology_status": "published_sigma_used_only_as_external_reference",
            }
        )
        if table21 is None:
            continue
        selected_count = int(row["archived_data_assignment"]["selected_count"])
        if selected_count <= 0:
            continue
        luminosity = float(row["published_scan_point"]["luminosity_nb_inv"])
        rate_rows.append(
            rate_row(
                base_row=row,
                table21=table21,
                model_name="raw_selected_rate_no_efficiency",
                model_label="Raw selected rate",
                provenance="measured_from_archived_data_plus_published_luminosity",
                limitation="no efficiency, background, or acceptance correction applied",
                selected_count=selected_count,
                luminosity_nb_inv=luminosity,
                efficiency=None,
                efficiency_unc=None,
            )
        )
        for option in efficiency_inputs["efficiency_options"]:
            rate_rows.append(
                rate_row(
                    base_row=row,
                    table21=table21,
                    model_name=str(option["name"]),
                    model_label=str(option["name"]).replace("_", " "),
                    provenance=str(option["provenance"]),
                    limitation=str(option["limitation"]),
                    selected_count=selected_count,
                    luminosity_nb_inv=luminosity,
                    efficiency=float(option["efficiency"]),
                    efficiency_unc=float(option["stat_uncertainty_binomial"]),
                )
            )

    model_summaries = summarize_models(rate_rows)
    generated_before = next(
        (
            item
            for item in model_summaries
            if item["model_name"] == "generated_before_to_reconstructed_selected_efficiency_candidate"
        ),
        None,
    )
    conclusion = (
        "generated_before_to_selected_local_mc_candidate_appears_numerically_compatible_but_requires_semantic_review"
        if generated_before
        and generated_before["status"] == "readiness_candidate_requires_semantic_review"
        else "no_local_candidate_clears_semantic_review"
    )
    return {
        "created_utc": created_utc(),
        "scope": "non_final_hadronic_cross_section_input_applicability_diagnostic",
        "fit_quoted": False,
        "physics_results": {"M_Z": None, "Gamma_Z": None, "sigma0_had": None},
        "anti_tautology_guard": {
            "published_cross_sections_use": "external_validation_reference_only",
            "published_luminosity_use": "external_input_from_ALEPH_Table_4_not_derived_from_counts",
            "calibration_from_table21": False,
        },
        "formulae": {
            "raw_selected_rate": "sigma_raw_nb = N_selected / L_pub_nb_inv",
            "mc_candidate_corrected_rate": "sigma_candidate_nb = N_selected / (L_pub_nb_inv * epsilon_candidate)",
            "residual": "delta_nb = sigma_candidate_nb - sigma_ALEPH_Table21_nb",
            "pull": "delta_nb / sqrt(local_diagonal_count_efficiency_luminosity_uncertainty_nb^2 + Table21_reference_uncertainty_nb^2)",
        },
        "uncertainty_assumptions": [
            "selected-count statistical uncertainty is sqrt(N_selected)",
            "local MC efficiency uncertainty is the serialized binomial uncertainty for each candidate",
            "published luminosity statistical relative uncertainty uses ALEPH Table 4 stat_error_per_mil when available",
            "rows without ALEPH Table 4 stat_error_per_mil are labelled missing_table4_stat_error_per_mil_diagnostic_only instead of using a zero luminosity uncertainty",
            "ALEPH Table 21 reference uncertainty is sqrt(stat^2 + experimental systematic^2)",
            "full covariance is missing, so all pulls and summaries are diagonal diagnostics only and not a final chi2",
        ],
        "inputs": {
            "hadronic_lineshape_input_table": "phase4_inference/4a_expected/outputs/hadronic_lineshape_input_table.json",
            "efficiency_candidates": "phase3_selection/outputs/hadronic_efficiency_inputs_corrected_scope.json",
            "published_cross_sections": "ALEPH CERN-EP-99-104 Table 21 transcribed in phase4_inference/src/aleph_ep_99_104_inputs.py",
            "published_correction_candidates": "phase4_inference/input_recovery/outputs/hadronic_correction_candidates_ep_99_104.json",
        },
        "row_reference_map": row_reference_map,
        "rate_rows": rate_rows,
        "model_summaries": model_summaries,
        "published_table9_reference_candidates": published_table9_reference_candidates(corrections),
        "diagnostic_conclusion": conclusion,
        "branch_status": {
            "hadronic_lineshape": status["status"],
            "remaining_required_inputs": status["inactive_required_inputs"],
        },
        "figure_captions": {
            "hadronic_applicability_cross_sections": (
                "Hadronic selected-rate applicability diagnostic for the local ALEPH aftercut archive. "
                "The upper panel compares raw and local-MC-candidate corrected selected rates with ALEPH "
                "Table 21 cross sections used only as external references; the lower panel shows the "
                "candidate-to-Table-21 ratio for independent absolute-validation rows. The generated-before "
                "candidate is numerically closest, but it remains non-final because the `tgenBefore` "
                "denominator semantics and local period mapping are not reviewed."
            )
        },
    }


def write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    columns = [
        "row_id",
        "year",
        "table4_name",
        "sqrt_s_gev",
        "luminosity_nb_inv",
        "luminosity_status",
        "luminosity_stat_error_per_mil",
        "luminosity_relative_uncertainty",
        "luminosity_uncertainty_status",
        "selected_count",
        "model_name",
        "efficiency",
        "candidate_sigma_nb",
        "candidate_sigma_uncertainty_nb",
        "table21_sigma_had_nb",
        "table21_sigma_had_uncertainty_nb",
        "residual_nb",
        "ratio_to_table21",
        "ratio_uncertainty",
        "pull_diagonal_diagnostic",
        "validation_category",
        "ratio_only_due_luminosity",
        "anti_tautology_status",
        "uncertainty_model",
    ]
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({column: row.get(column) for column in columns})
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


def write_artifact(payload: dict[str, Any]) -> None:
    generated_before_summary = next(
        (
            item
            for item in payload["model_summaries"]
            if item["model_name"] == "generated_before_to_reconstructed_selected_efficiency_candidate"
        ),
        None,
    )
    if generated_before_summary and generated_before_summary["status"] == "readiness_candidate_requires_semantic_review":
        generated_before_text = (
            "The generated-before-to-selected local MC candidate is numerically compatible in this "
            "diagonal diagnostic and is therefore labelled "
            "`readiness_candidate_requires_semantic_review`, not final."
        )
    elif generated_before_summary:
        generated_before_text = (
            "The generated-before-to-selected local MC candidate is the closest local-MC option by "
            "mean scale, but it still fails the diagonal residual/pull diagnostic. This supports the "
            "interpretation that the compact aftercut archive has additional acceptance, subsampling, "
            "period-mapping, or denominator-semantics effects that are not captured by a simple "
            "`N_selected / (L * epsilon)` correction."
        )
    else:
        generated_before_text = (
            "No generated-before-to-selected local MC candidate was present in the serialized Phase 3 "
            "efficiency inputs."
        )
    summary_rows = [
        [
            item["model_label"],
            item["independent_rows"],
            "n/a" if item["mean_ratio_to_table21"] is None else f"{item['mean_ratio_to_table21']:.4f}",
            "n/a" if item["max_abs_pull_diagonal"] is None else f"{item['max_abs_pull_diagonal']:.2f}",
            item["status"],
        ]
        for item in payload["model_summaries"]
    ]
    reference_rows = [
        [
            item["name"].replace("_", " "),
            item["efficiency_percent"],
            item["local_use"],
            item["not_applied_reason"],
        ]
        for item in payload["published_table9_reference_candidates"]
    ]
    artifact = f"""# Phase 4a Hadronic Applicability Diagnostic

## Summary

This artifact is a non-final diagnostic for the corrected-scope ALEPH
hadronic lineshape branch. It tests whether local selected hadronic yields,
published ALEPH Table 4 luminosities, and candidate efficiency semantics can
numerically resemble the published ALEPH Table 21 hadronic cross sections. It
does not calibrate to Table 21 and does not quote final `M_Z`, `Gamma_Z`, or
`sigma0_had`.

The diagnostic conclusion is
`{payload["diagnostic_conclusion"]}`. This does not remove the remaining
blockers because `tgenBefore` semantics, exact local period mapping, active
covariance, local applicability of correction candidates, and the ISR fit
implementation are still unresolved.

## Method

For each local 1992-1995 row with archived selected hadronic events and a
published ALEPH Table 21 hadronic cross section, the raw selected rate is
computed as `sigma_raw_nb = N_selected / L_pub_nb_inv`. For each local MC
efficiency candidate, the candidate-corrected rate is computed as
`sigma_candidate_nb = N_selected / (L_pub_nb_inv * epsilon_candidate)`. The
published cross section is used only as an external validation/reference
target; no luminosity, efficiency, background, or scale factor is derived from
Table 21.

Rows where ALEPH marks the Table 21 cross-section row as
`ratio_only_due_luminosity` or where Table 4 marks the luminosity as
`indicative_from_selected_hadrons` are retained only as diagnostic rows. They
are excluded from the independent absolute compatibility summary because using
them would weaken the anti-tautology guard.

Uncertainties are diagonal diagnostics only. The local selected-yield
uncertainty uses sqrt(N), local MC efficiency uncertainty uses the serialized
binomial uncertainty, and the published luminosity statistical relative
uncertainty uses ALEPH Table 4 `stat_error_per_mil` where available. Rows
without a Table 4 row uncertainty are labelled
`missing_table4_stat_error_per_mil_diagnostic_only`; this diagnostic does not
silently set that term to zero. The Table 21 reference uncertainty uses the
quadrature of the published statistical and experimental systematic terms. No
full covariance is available here, so the pull summaries are not final chi2
values.

## Candidate Comparison

{md_table(["Candidate", "Independent rows", "Mean ratio", "Max |pull|", "Status"], summary_rows)}

{generated_before_text} The archive-retention and paired-`tgen` options remain
lower than the Table 21 reference scale because their denominator is already
the compact aftercut archive, not a generated population.

## Published ALEPH Table 9 Candidates

{md_table(["Candidate", "Efficiency percent", "Local use", "Reason"], reference_rows)}

The charged-track and calorimeter efficiencies/backgrounds are not applied to
the local rate in this pass. The source values are explicit and citable, but
the formula would require knowing that the local compact aftercut denominator
matches ALEPH's official generated-to-selected denominator. That equivalence
is exactly one of the unresolved local-applicability blockers.

## Figure

![Hadronic selected-rate applicability diagnostic for the local ALEPH aftercut archive. The upper panel compares raw and local-MC-candidate corrected selected rates with ALEPH Table 21 cross sections used only as external references; the lower panel shows the candidate-to-Table-21 ratio for independent absolute-validation rows. The generated-before candidate is numerically closest, but it remains non-final because the `tgenBefore` denominator semantics and local period mapping are not reviewed.](figures/hadronic_applicability_cross_sections.pdf){{#fig:hadronic-applicability}}

## Machine-Readable Outputs

- `{rel(DIAGNOSTICS_JSON)}`
- `{rel(DIAGNOSTICS_CSV)}`
- `{rel(OUT / "figures" / "hadronic_applicability_cross_sections.pdf")}`
- `{rel(OUT / "figures" / "hadronic_applicability_cross_sections.png")}`

## Remaining Blockers

{md_table(["Blocker"], [[item] for item in payload["branch_status"]["remaining_required_inputs"]])}

Additional local blockers remain: semantic validation of `tgenBefore`, exact
period/run mapping to ALEPH Table 4 rows, active covariance for luminosity,
beam energy, corrections, and statistics, local applicability of the published
efficiency/background candidates, and implementation of the ISR-convoluted
Breit-Wigner model. No D19 thrust, observed thrust, Phase 4b/4c thrust, local
lepton-channel, local `R_l`, local `N_nu`, or local `R_l` alpha_s path is
revived by this diagnostic.

## Reproduction

```bash
pixi run p4a-hadronic-applicability
```
"""
    ARTIFACT.write_text(artifact)
    log.info("Wrote %s", ARTIFACT)


def main() -> None:
    payload = build_diagnostics()
    write_json(DIAGNOSTICS_JSON, payload)
    write_csv(DIAGNOSTICS_CSV, payload["rate_rows"])
    write_artifact(payload)


if __name__ == "__main__":
    main()
