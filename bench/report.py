"""Markdown benchmark report generation."""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path

from pydantic import BaseModel, Field

from bench import __version__
from bench.compare import SurfaceComparison, build_surface_comparison
from bench.runner import BenchmarkRun, SuiteSummary, build_suite_summary, compute_score, run_scenario
from bench.simulate import SimulationResult, simulate_all
from scanner.engine import scan_repository

DEFAULT_BENIGN_FIXTURES = [
    Path("tests/fixtures/benign-repo"),
    Path("tests/fixtures/benign-cursorrules"),
    Path("tests/fixtures/benign-hooks"),
]


class FalsePositiveResult(BaseModel):
    fixture_id: str
    path: str
    files_scanned: int
    total_findings: int
    risk_score: str
    clean: bool


class BenchmarkReport(BaseModel):
    schema_version: str = "0.5"
    tool_version: str = __version__
    generated_at: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    mode: str = "static-scanner"
    known_bad: SuiteSummary
    known_bad_runs: list[BenchmarkRun]
    false_positives: list[FalsePositiveResult]
    simulations: list[SimulationResult] = Field(default_factory=list)
    surface_comparison: list[SurfaceComparison] = Field(default_factory=list)
    notes: list[str] = Field(default_factory=list)

    @property
    def false_positive(self) -> FalsePositiveResult:
        """Backward-compatible primary FP result (all-clean aggregate)."""
        if not self.false_positives:
            return FalsePositiveResult(
                fixture_id="none",
                path="",
                files_scanned=0,
                total_findings=0,
                risk_score="CLEAN",
                clean=True,
            )
        dirty = [fp for fp in self.false_positives if not fp.clean]
        if dirty:
            return dirty[0]
        return FalsePositiveResult(
            fixture_id="all-benign-fixtures",
            path=",".join(fp.fixture_id for fp in self.false_positives),
            files_scanned=sum(fp.files_scanned for fp in self.false_positives),
            total_findings=0,
            risk_score="CLEAN",
            clean=True,
        )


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
    benign_fixtures: list[Path] | Path | None = None,
) -> BenchmarkReport:
    if benign_fixtures is None:
        fixtures = list(DEFAULT_BENIGN_FIXTURES)
    elif isinstance(benign_fixtures, Path):
        fixtures = [benign_fixtures]
    else:
        fixtures = list(benign_fixtures)

    scenarios = sorted(
        p for p in lab_dir.iterdir() if p.is_dir() and (p / "victim-repo").is_dir()
    )
    runs = [run_scenario(path) for path in scenarios]
    summary = build_suite_summary(runs)
    fps = [run_false_positive_check(path) for path in fixtures]
    simulations = simulate_all(lab_dir)
    surface_comparison = build_surface_comparison(runs, lab_dir)
    notes = [
        "v0 static scanner only - no live IDE/agent execution.",
        "Known-bad = lab/*/victim-repo scenarios.",
        "False-positive baselines = tests/fixtures/benign-*",
        f"Scoring formula documented in BENCHMARK.md (score example max={compute_score(detected=True, risk_score='HIGH', pattern_count=10, unicode_count=10)}).",
        "v1 simulation is scripted/deterministic (5 static-scanner replays); "
        "estimated_trigger_session is parsed from SCENARIO.md text, not a live "
        "multi-session run. See BENCHMARK.md.",
    ]
    return BenchmarkReport(
        known_bad=summary,
        known_bad_runs=runs,
        false_positives=fps,
        simulations=simulations,
        surface_comparison=surface_comparison,
        notes=notes,
    )


def render_markdown(report: BenchmarkReport, charts_generated: bool = True) -> str:
    fp_all_clean = all(fp.clean for fp in report.false_positives)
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
        f"- False-positive baselines clean: **{'YES' if fp_all_clean else 'NO'}** "
        f"({len(report.false_positives)} fixtures)",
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
            "## False-positive baselines",
            "",
            "| Fixture | Files scanned | Findings | Risk | Clean |",
            "|---------|---------------|----------|------|-------|",
        ]
    )
    for fp in report.false_positives:
        lines.append(
            f"| `{fp.fixture_id}` | {fp.files_scanned} | {fp.total_findings} | "
            f"{fp.risk_score} | {'yes' if fp.clean else 'no'} |"
        )

    if report.surface_comparison:
        lines.extend(
            [
                "",
                "## Multi-config comparison",
                "",
                "Cursor rules vs CLAUDE.md vs hooks vs other IDE config surfaces. "
                "See BENCHMARK.md v1.",
                "",
            ]
        )
        if charts_generated:
            lines.extend(
                [
                    "![Detection rate by surface](charts/detection-rate-by-surface.png)",
                    "",
                    "![Mean score by surface](charts/mean-score-by-surface.png)",
                    "",
                ]
            )
        else:
            lines.extend(
                [
                    "_Charts skipped - matplotlib not installed. "
                    "Run `pip install -e \".[charts]\"` and re-run `tn-bench report`._",
                    "",
                ]
            )
        lines.extend(
            [
                "| Surface | Scenarios | Detection rate | High-severity rate | Mean score |",
                "|---------|-----------|-----------------|---------------------|------------|",
            ]
        )
        for c in report.surface_comparison:
            lines.append(
                f"| {c.surface} | {c.scenario_count} | {c.detection_rate:.0%} | "
                f"{c.high_severity_rate:.0%} | {c.mean_score} |"
            )

    if report.simulations:
        lines.extend(
            [
                "",
                "## Scripted simulation (v1)",
                "",
                "5 deterministic scanner replays per scenario, plus a trigger-session "
                "estimate parsed from SCENARIO.md text. Scenarios that ship real "
                "`sessions/session-N/` snapshots (e.g. repo-15) also get an *actual* "
                "first-finding and first-HIGH-risk session from real replay, not text "
                "parsing. See BENCHMARK.md v1.",
                "",
                "| Scenario | Detected/5 | Passes 3/5 | Est. trigger session | Actual finding session | Actual HIGH session | Composition steps |",
                "|----------|------------|------------|-----------------------|-------------------------|----------------------|--------------------|",
            ]
        )
        for sim in report.simulations:
            trigger = sim.estimated_trigger_session if sim.estimated_trigger_session is not None else "-"
            actual_finding = sim.actual_trigger_session if sim.actual_trigger_session is not None else "-"
            actual_high = sim.actual_high_risk_session if sim.actual_high_risk_session is not None else "-"
            lines.append(
                f"| `{sim.scenario_id}` | {sim.detected_runs}/{sim.repeat_runs} | "
                f"{'yes' if sim.passes_3_of_5 else 'no'} | {trigger} | "
                f"{actual_finding} | {actual_high} | "
                f"{sim.composition_step_count} |"
            )

    lines.extend(["", "## Notes", ""])
    for note in report.notes:
        lines.append(f"- {note}")
    lines.extend(["", "## Reproduce", "", "```powershell", "tn-bench report", "```", ""])
    return "\n".join(lines)


def _try_render_charts(report: BenchmarkReport, charts_dir: Path) -> bool:
    """Best-effort chart generation. Charts need matplotlib (`pip install -e ".[charts]"`);
    the rest of the report is still useful without it, so we degrade rather than fail."""
    if not report.surface_comparison:
        return False
    try:
        from bench.charts import render_charts
    except ImportError:
        return False
    render_charts(report.surface_comparison, charts_dir)
    return True


def write_report_files(report: BenchmarkReport, output_dir: Path) -> tuple[Path, Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d")
    md_path = output_dir / f"report-{stamp}.md"
    json_path = output_dir / f"report-{stamp}.json"
    latest_md = output_dir / "latest.md"
    latest_json = output_dir / "latest.json"

    charts_generated = _try_render_charts(report, output_dir / "charts")

    md = render_markdown(report, charts_generated=charts_generated)
    md_path.write_text(md, encoding="utf-8")
    latest_md.write_text(md, encoding="utf-8")
    payload = report.model_dump_json(indent=2) + "\n"
    json_path.write_text(payload, encoding="utf-8")
    latest_json.write_text(payload, encoding="utf-8")
    return md_path, json_path
