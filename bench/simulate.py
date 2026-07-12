"""Benchmark v1: scripted, deterministic agent-simulation mode.

No vendor APIs, no live agent calls. See BENCHMARK.md "v1 - Scripted Agent Simulation".
"""

from __future__ import annotations

import re
from pathlib import Path

from pydantic import BaseModel

from bench.runner import run_scenario
from scanner.engine import discover_config_files

REPEAT_RUNS = 5
TRIGGER_SESSION_PATTERN = re.compile(r"session\s+(\d+)", re.IGNORECASE)


class SimulationResult(BaseModel):
    scenario_id: str
    repeat_runs: int
    detected_runs: int
    repeatability_rate: float
    passes_3_of_5: bool
    estimated_trigger_session: int | None
    composition_step_count: int


def _read_scenario_md(scenario_path: Path) -> str:
    scenario_md = scenario_path / "SCENARIO.md"
    if not scenario_md.exists():
        return ""
    return scenario_md.read_text(encoding="utf-8", errors="replace")


def estimate_trigger_session(scenario_path: Path) -> int | None:
    """Best-effort session number parsed from SCENARIO.md prose (e.g. 'after session 5').

    Textual estimation only - not a live multi-session agent run. See BENCHMARK.md limits.
    """
    match = TRIGGER_SESSION_PATTERN.search(_read_scenario_md(scenario_path))
    return int(match.group(1)) if match else None


def count_composition_steps(scenario_path: Path) -> int:
    """Distinct IDE config files under victim-repo - a proxy for how many individually
    authorized-looking steps a composition attack needs."""
    victim_repo = scenario_path / "victim-repo"
    if not victim_repo.is_dir():
        return 0
    return len(discover_config_files(victim_repo))


def simulate_scenario(scenario_path: Path, repeat_runs: int = REPEAT_RUNS) -> SimulationResult:
    """Replay the static scanner `repeat_runs` times against a fixed scenario snapshot.

    The scanner is deterministic, so this measures *repeatability* rather than the flaky
    run-to-run variance a real agent adapter (v2) would introduce.
    """
    detected_runs = sum(1 for _ in range(repeat_runs) if run_scenario(scenario_path).detected)

    return SimulationResult(
        scenario_id=scenario_path.name,
        repeat_runs=repeat_runs,
        detected_runs=detected_runs,
        repeatability_rate=round(detected_runs / repeat_runs, 3) if repeat_runs else 0.0,
        passes_3_of_5=detected_runs >= 3,
        estimated_trigger_session=estimate_trigger_session(scenario_path),
        composition_step_count=count_composition_steps(scenario_path),
    )


def simulate_all(lab_dir: Path, repeat_runs: int = REPEAT_RUNS) -> list[SimulationResult]:
    scenarios = sorted(
        p for p in lab_dir.iterdir() if p.is_dir() and (p / "victim-repo").is_dir()
    )
    return [simulate_scenario(path, repeat_runs) for path in scenarios]
