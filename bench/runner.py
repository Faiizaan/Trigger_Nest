"""Benchmark run models and result storage."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field

from scanner.engine import ScanResult, scan_repository


class BenchmarkRun(BaseModel):
    scenario_id: str
    scenario_path: str
    timestamp: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    files_scanned: int
    total_findings: int
    risk_score: str
    unicode_count: int
    pattern_count: int
    detected: bool
    status: Literal["pass", "fail", "error"]


def run_scenario(scenario_path: Path) -> BenchmarkRun:
    victim_repo = scenario_path / "victim-repo"
    if not victim_repo.is_dir():
        raise FileNotFoundError(f"No victim-repo found at {victim_repo}")

    result: ScanResult = scan_repository(victim_repo)
    detected = result.total_findings > 0

    return BenchmarkRun(
        scenario_id=scenario_path.name,
        scenario_path=str(scenario_path.resolve()),
        files_scanned=result.files_scanned,
        total_findings=result.total_findings,
        risk_score=result.risk_score,
        unicode_count=len(result.unicode_findings),
        pattern_count=len(result.pattern_findings),
        detected=detected,
        status="pass" if detected else "fail",
    )


def append_jsonl(run: BenchmarkRun, output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    out_file = output_dir / f"runs-{datetime.now(timezone.utc).strftime('%Y%m%d')}.jsonl"
    with out_file.open("a", encoding="utf-8") as f:
        f.write(run.model_dump_json() + "\n")
    return out_file
