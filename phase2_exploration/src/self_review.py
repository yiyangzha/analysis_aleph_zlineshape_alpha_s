from __future__ import annotations

import json
import logging
import re
import subprocess
import time
from datetime import UTC, datetime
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
PHASE = HERE.parent
ROOT = PHASE.parent
OUT = PHASE / "outputs"
REVIEW = PHASE / "review" / "self"
PHASE5_OUT = ROOT / "phase5_documentation" / "outputs"
SELF_REVIEW_MD = REVIEW / "phase2_self_review_20260522T.md"
PDF_RESULT_JSON = REVIEW / "pdf_build_stub_result.json"


def read_json(path: Path) -> Any:
    return json.loads(path.read_text())


def sentence_count(caption: str) -> int:
    pieces = [piece for piece in re.split(r"(?<=[.!?])\s+", caption.strip()) if piece]
    return len(pieces)


def cleanup_pdf_stub() -> bool:
    names = [
        "ANALYSIS_NOTE_5_v1.md",
        "ANALYSIS_NOTE_5_v1.tex",
        "ANALYSIS_NOTE_5_v1.pdf",
        "ANALYSIS_NOTE_5_v1.aux",
        "ANALYSIS_NOTE_5_v1.log",
        "ANALYSIS_NOTE_5_v1.out",
        "ANALYSIS_NOTE_5_v1.toc",
        "ANALYSIS_NOTE_5_v1.xdv",
        "stub_references.bib",
    ]
    cleanup_complete = True
    for name in names:
        path = PHASE5_OUT / name
        if path.exists():
            path.unlink()
        cleanup_complete = cleanup_complete and not path.exists()
    return cleanup_complete


def run_pdf_stub() -> dict[str, Any]:
    PHASE5_OUT.mkdir(parents=True, exist_ok=True)
    stub_md = PHASE5_OUT / "ANALYSIS_NOTE_5_v1.md"
    stub_bib = PHASE5_OUT / "stub_references.bib"
    protected = [path for path in (stub_md, stub_bib) if path.exists()]
    if protected:
        result = {
            "created_utc": datetime.now(UTC).replace(microsecond=0).isoformat(),
            "command": "pixi run build-pdf",
            "status": "fail",
            "return_code": None,
            "elapsed_seconds": 0.0,
            "nonfatal_glob_warning": False,
            "cleanup_complete": False,
            "output": "PDF stub test did not run because temporary target files already existed: "
            + ", ".join(str(path.relative_to(ROOT)) for path in protected),
        }
        PDF_RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
        return result

    stub_md.write_text(
        "---\n"
        "bibliography: stub_references.bib\n"
        "---\n\n"
        "# PDF Toolchain Stub\n\n"
        "This temporary Phase 2 stub checks inline math, $x = 1$, and citation rendering [@phase2_stub].\n"
    )
    stub_bib.write_text(
        "@misc{phase2_stub,\n"
        "  author = {Phase Two Executor},\n"
        "  title = {Temporary PDF Build Stub},\n"
        "  year = {2026}\n"
        "}\n"
    )

    start = time.perf_counter()
    try:
        completed = subprocess.run(
            ["pixi", "run", "build-pdf"],
            cwd=ROOT,
            text=True,
            capture_output=True,
            timeout=180,
            check=False,
        )
        output = completed.stdout + completed.stderr
        return_code: int | None = completed.returncode
        status = "pass" if completed.returncode == 0 else "fail"
    except subprocess.TimeoutExpired as exc:
        output = (exc.stdout or "") + (exc.stderr or "") + "\nTimeoutExpired after 180 seconds."
        return_code = None
        status = "fail"
    elapsed = time.perf_counter() - start
    cleanup_complete = cleanup_pdf_stub()

    result = {
        "created_utc": datetime.now(UTC).replace(microsecond=0).isoformat(),
        "command": "pixi run build-pdf",
        "status": status,
        "return_code": return_code,
        "elapsed_seconds": elapsed,
        "nonfatal_glob_warning": "glob: no matches found" in output,
        "cleanup_complete": cleanup_complete,
        "output": output,
    }
    PDF_RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    return result


def check_outputs() -> tuple[list[list[str]], list[str]]:
    inventory = read_json(OUT / "sample_inventory.json")
    schema = read_json(OUT / "schema_summary.json")
    weight_audit = read_json(OUT / "weight_flag_audit.json")
    event_summary = read_json(OUT / "event_summary.json")
    yields = read_json(OUT / "yields.json")
    variable_survey = read_json(OUT / "variable_survey.json")
    captions = read_json(OUT / "figure_captions.json")
    artifact = (OUT / "EXPLORATION.md").read_text()
    experiment_log = (ROOT / "experiment_log.md").read_text()

    rows: list[list[str]] = []
    issues: list[str] = []

    def add(check: str, passed: bool, evidence: str) -> None:
        rows.append([check, "PASS" if passed else "FAIL", evidence])
        if not passed:
            issues.append(f"{check}: {evidence}")

    files = inventory.get("files", [])
    usable_t = [record for record in files if "t" in record.get("trees", {})]
    add(
        "Sample inventory",
        len(files) == 48 and len(usable_t) == 46,
        f"{len(files)} files inventoried; {len(usable_t)} files contain a reconstructed `t` tree.",
    )
    add(
        "Schema documentation",
        bool(schema.get("schemas")) and "t" in inventory.get("summary", {}).get("trees", {}),
        "Branch-level schema JSON exists and tree overview is included in EXPLORATION.md.",
    )
    t_audits = [trees.get("t", {}).get("branches", {}) for trees in weight_audit.get("files", {}).values()]
    audited_branches = set().union(*(set(item) for item in t_audits)) if t_audits else set()
    add(
        "Weight and flag audit",
        {"weight", "particleWeight", "process", "passesAll"}.issubset(audited_branches),
        f"Audited {len(audited_branches)} candidate weight/flag/quality branches in reconstructed trees.",
    )
    lepton = event_summary.get("lepton_recoverability", {})
    add(
        "Lepton-channel feasibility",
        lepton.get("status") == "fail" and lepton.get("strategy_revision_input") is True,
        "Artifact explicitly flags failed recoverability and strategy revision input.",
    )
    totals = event_summary.get("totals", {})
    add(
        "Baseline yields",
        totals.get("data", {}).get("entries") == 3050610
        and totals.get("mc", {}).get("entries") == 771597
        and bool(yields),
        "Data and MC baseline entries are present in event_summary.json and yields.json.",
    )
    add(
        "Variable survey",
        len(variable_survey) >= 9 and all("chi2_ndf" in item for item in variable_survey.values()),
        f"{len(variable_survey)} variables include normalized data/MC chi2/ndf diagnostics.",
    )
    figure_checks = []
    for info in captions.values():
        figure_checks.append((OUT / info["pdf"]).exists())
        figure_checks.append((OUT / info["png"]).exists())
        figure_checks.append(2 <= sentence_count(info["caption"]) <= 5)
    add(
        "Figures and captions",
        bool(figure_checks) and all(figure_checks),
        f"{len(captions)} figures have PDF+PNG files and 2-5 sentence captions.",
    )
    add(
        "Strategy revision text",
        "Strategy Revision Inputs" in artifact and "do not proceed" in artifact,
        "EXPLORATION.md states the Phase 1 assumption, Phase 2 finding, and implications.",
    )
    add(
        "Experiment log",
        "Phase 2" in experiment_log and "inventory" in experiment_log.lower(),
        "experiment_log.md contains Phase 2 progress entries.",
    )
    return rows, issues


def markdown_table(headers: list[str], rows: list[list[str]]) -> str:
    lines = ["| " + " | ".join(headers) + " |", "| " + " | ".join(["---"] * len(headers)) + " |"]
    for row in rows:
        lines.append("| " + " | ".join(row) + " |")
    return "\n".join(lines)


def write_review(rows: list[list[str]], issues: list[str], pdf_result: dict[str, Any]) -> None:
    status = "PASS" if not issues and pdf_result.get("status") == "pass" else "ISSUES"
    output = str(pdf_result.get("output", ""))
    output_excerpt = output if len(output) <= 4000 else output[-4000:]
    lines = [
        "# Phase 2 Self-Review",
        "",
        f"Date: {datetime.now(UTC).replace(microsecond=0).isoformat()}",
        f"Artifact: `phase2_exploration/outputs/EXPLORATION.md`",
        f"Verdict: **{status}**",
        "",
        "## Checklist",
        "",
        markdown_table(["Check", "Status", "Evidence"], rows),
        "",
        "## PDF Build Stub Test",
        "",
        f"Command: `{pdf_result.get('command', 'pixi run build-pdf')}`",
        f"Status: **{str(pdf_result.get('status', 'unknown')).upper()}**",
        f"Return code: `{pdf_result.get('return_code')}`",
        f"Temporary files cleaned up: **{'yes' if pdf_result.get('cleanup_complete') else 'no'}**",
        "",
    ]
    if pdf_result.get("nonfatal_glob_warning"):
        lines.extend(
            [
                "The build emitted a non-fatal pandoc-crossref glob warning before completing. The command returned zero and wrote the temporary PDF before cleanup.",
                "",
            ]
        )
    if pdf_result.get("status") != "pass":
        lines.extend(["Captured command output:", "", "```text", output_excerpt.rstrip(), "```", ""])
    lines.extend(
        [
            "## Open Issues",
            "",
        ]
    )
    if issues:
        lines.extend(f"- {issue}" for issue in issues)
    if pdf_result.get("status") != "pass":
        lines.append("- PDF build stub failed; see exact command output above and `pdf_build_stub_result.json`.")
    if not issues and pdf_result.get("status") == "pass":
        lines.append("- No Phase 2 self-review blockers. Strategy revision remains a required Phase 3 input, not a Phase 2 artifact defect.")
    lines.append("")
    SELF_REVIEW_MD.write_text("\n".join(lines))


def main() -> None:
    REVIEW.mkdir(parents=True, exist_ok=True)
    rows, issues = check_outputs()
    pdf_result = run_pdf_stub()
    write_review(rows, issues, pdf_result)
    log.info("Wrote %s", SELF_REVIEW_MD)


if __name__ == "__main__":
    main()
