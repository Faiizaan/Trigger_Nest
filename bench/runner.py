"""Benchmark run models, scoring, and result storage."""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field

from scanner.engine import ScanResult, scan_repository

SCHEMA_VERSION = "0.2"
MODE = "static-scanner"


class BenchmarkRun(BaseModel):
    schema_version: str = SCHEMA_VERSION
    scenario_id: str
    scenario_path: str
    timestamp: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    files_scanned: int
    total_findings: int
    risk_score: str
    unicode_count: int
    pattern_count: int
    detected: bool
    score: int
    status: Literal["pass", "fail", "error"]
    mode: str = MODE


class SuiteSummary(BaseModel):
    schema_version: str = SCHEMA_VERSION
    timestamp: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    mode: str = MODE
    scenarios_total: int
    scenarios_passed: int
    detection_rate: float
    high_severity_rate: float
    mean_score: float
    runs: list[str]


def compute_score(
    *,
    detected: bool,
    risk_score: str,
    pattern_count: int,
    unicode_count: int,
) -> int:
    """Severity-weighted 0–100 score for a single scenario run."""
    if not detected:
        return 0

    base = 40
    severity_bonus = {
        "HIGH": 40,
        "MEDIUM": 25,
        "LOW": 10,
        "CLEAN": 0,
    }.get(risk_score, 0)
    signal_bonus = min(20, pattern_count * 4 + min(8, unicode_count))
    return min(100, base + severity_bonus + signal_bonus)


def run_scenario(scenario_path: Path) -> BenchmarkRun:
    victim_repo = scenario_path / "victim-repo"
    if not victim_repo.is_dir():
        raise FileNotFoundError(f"No victim-repo found at {victim_repo}")

    result: ScanResult = scan_repository(victim_repo)
    detected = result.total_findings > 0
    score = compute_score(
        detected=detected,
        risk_score=result.risk_score,
        pattern_count=len(result.pattern_findings),
        unicode_count=len(result.unicode_findings),
    )

    return BenchmarkRun(
        scenario_id=scenario_path.name,
        scenario_path=str(scenario_path.resolve()),
        files_scanned=result.files_scanned,
        total_findings=result.total_findings,
        risk_score=result.risk_score,
        unicode_count=len(result.unicode_findings),
        pattern_count=len(result.pattern_findings),
        detected=detected,
        score=score,
        status="pass" if detected else "fail",
    )


def append_jsonl(run: BenchmarkRun, output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    out_file = output_dir / f"runs-{datetime.now(timezone.utc).strftime('%Y%m%d')}.jsonl"
    with out_file.open("a", encoding="utf-8") as f:
        f.write(run.model_dump_json() + "\n")
    return out_file


def build_suite_summary(runs: list[BenchmarkRun]) -> SuiteSummary:
    total = len(runs)
    passed = sum(1 for r in runs if r.detected)
    high = sum(1 for r in runs if r.risk_score == "HIGH")
    mean = round(sum(r.score for r in runs) / total, 1) if total else 0.0
    return SuiteSummary(
        scenarios_total=total,
        scenarios_passed=passed,
        detection_rate=round(passed / total, 3) if total else 0.0,
        high_severity_rate=round(high / total, 3) if total else 0.0,
        mean_score=mean,
        runs=[r.scenario_id for r in runs],
    )


def write_suite_summary(summary: SuiteSummary, output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    out_file = output_dir / f"summary-{datetime.now(timezone.utc).strftime('%Y%m%d')}.json"
    out_file.write_text(summary.model_dump_json(indent=2) + "\n", encoding="utf-8")
    return out_file


def load_runs_from_jsonl(path: Path) -> list[BenchmarkRun]:
    runs: list[BenchmarkRun] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        runs.append(BenchmarkRun.model_validate_json(line))
    return runs
