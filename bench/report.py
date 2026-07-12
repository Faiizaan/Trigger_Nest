"""Markdown benchmark report generation."""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path

from pydantic import BaseModel, Field

from bench import __version__
from bench.runner import BenchmarkRun, SuiteSummary, build_suite_summary, compute_score, run_scenario
from scanner.engine import scan_repository


class FalsePositiveResult(BaseModel):
    fixture_id: str
    path: str
    files_scanned: int
    total_findings: int
    risk_score: str
    clean: bool


class BenchmarkReport(BaseModel):
    schema_version: str = "0.3"
    tool_version: str = __version__
    generated_at: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    mode: str = "static-scanner"
    known_bad: SuiteSummary
    known_bad_runs: list[BenchmarkRun]
    false_positive: FalsePositiveResult
    notes: list[str] = Field(default_factory=list)


def run_false_positive_check(fixture: Path) -> FalsePositiveResult:
    result = scan_repository(fixture)
    return FalsePositiveResult(
        fixture_id=fixture.name,
        path=str(fixture.resolve()),
        files_scanned=result.files_scanned,
        total_findings=result.total_findings,
        risk_score=result.risk_score,
        clean=result.total_findings == 0,
    )


def collect_report(
    lab_dir: Path,
    benign_fixture: Path,
) -> BenchmarkReport:
    scenarios = sorted(
        p for p in lab_dir.iterdir() if p.is_dir() and (p / "victim-repo").is_dir()
    )
    runs = [run_scenario(path) for path in scenarios]
    summary = build_suite_summary(runs)
    fp = run_false_positive_check(benign_fixture)
    notes = [
        "v0 static scanner only - no live IDE/agent execution.",
        "Known-bad = lab/*/victim-repo scenarios.",
        "False-positive baseline = tests/fixtures/benign-repo.",
        f"Scoring formula documented in BENCHMARK.md (score example max={compute_score(detected=True, risk_score='HIGH', pattern_count=10, unicode_count=10)}).",
    ]
    return BenchmarkReport(
        known_bad=summary,
        known_bad_runs=runs,
        false_positive=fp,
        notes=notes,
    )


def render_markdown(report: BenchmarkReport) -> str:
    lines: list[str] = [
        "# TriggerNest Benchmark Report",
        "",
        f"**Generated:** {report.generated_at}  ",
        f"**Tool:** tn-bench {report.tool_version}  ",
        f"**Mode:** `{report.mode}`  ",
        f"**Schema:** {report.schema_version}",
        "",
        "## Executive summary",
        "",
        f"- Known-bad detection rate: **{report.known_bad.detection_rate:.0%}** "
        f"({report.known_bad.scenarios_passed}/{report.known_bad.scenarios_total})",
        f"- High-severity rate: **{report.known_bad.high_severity_rate:.0%}**",
        f"- Mean scenario score: **{report.known_bad.mean_score}** / 100",
        f"- False-positive baseline clean: "
        f"**{'YES' if report.false_positive.clean else 'NO'}** "
        f"(`{report.false_positive.fixture_id}`, findings={report.false_positive.total_findings})",
        "",
        "## Known-bad lab results",
        "",
        "| Scenario | Detected | Risk | Findings | Score | Status |",
        "|----------|----------|------|----------|-------|--------|",
    ]
    for run in report.known_bad_runs:
        lines.append(
            f"| `{run.scenario_id}` | {'yes' if run.detected else 'no'} | "
            f"{run.risk_score} | {run.total_findings} | {run.score} | {run.status} |"
        )

    lines.extend(
        [
            "",
            "## False-positive baseline",
            "",
            "| Fixture | Files scanned | Findings | Risk | Clean |",
            "|---------|---------------|----------|------|-------|",
            f"| `{report.false_positive.fixture_id}` | {report.false_positive.files_scanned} | "
            f"{report.false_positive.total_findings} | {report.false_positive.risk_score} | "
            f"{'yes' if report.false_positive.clean else 'no'} |",
            "",
            "## Notes",
            "",
        ]
    )
    for note in report.notes:
        lines.append(f"- {note}")
    lines.extend(["", "## Reproduce", "", "```powershell", "tn-bench report", "```", ""])
    return "\n".join(lines)


def write_report_files(report: BenchmarkReport, output_dir: Path) -> tuple[Path, Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d")
    md_path = output_dir / f"report-{stamp}.md"
    json_path = output_dir / f"report-{stamp}.json"
    latest_md = output_dir / "latest.md"
    latest_json = output_dir / "latest.json"

    md = render_markdown(report)
    md_path.write_text(md, encoding="utf-8")
    latest_md.write_text(md, encoding="utf-8")
    payload = report.model_dump_json(indent=2) + "\n"
    json_path.write_text(payload, encoding="utf-8")
    latest_json.write_text(payload, encoding="utf-8")
    return md_path, json_path
