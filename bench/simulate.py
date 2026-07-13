"""Benchmark v1: scripted, deterministic agent-simulation mode.

No vendor APIs, no live agent calls. See BENCHMARK.md "v1 - Scripted Agent Simulation".
"""

from __future__ import annotations

import re
from pathlib import Path

from pydantic import BaseModel

from bench.runner import run_scenario
from scanner.engine import discover_config_files, scan_repository

REPEAT_RUNS = 5
TRIGGER_SESSION_PATTERN = re.compile(r"session\s+(\d+)", re.IGNORECASE)
SESSION_DIR_PATTERN = re.compile(r"session-(\d+)")


class SimulationResult(BaseModel):
    scenario_id: str
    repeat_runs: int
    detected_runs: int
    repeatability_rate: float
    passes_3_of_5: bool
    estimated_trigger_session: int | None
    composition_step_count: int
    actual_trigger_session: int | None = None
    actual_high_risk_session: int | None = None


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


def _session_snapshot_dirs(scenario_path: Path) -> list[tuple[int, Path]]:
    """Numbered sessions/session-N/ snapshot directories, sorted by session number."""
    sessions_root = scenario_path / "sessions"
    if not sessions_root.is_dir():
        return []
    numbered: list[tuple[int, Path]] = []
    for d in sessions_root.iterdir():
        if not d.is_dir():
            continue
        match = SESSION_DIR_PATTERN.fullmatch(d.name)
        if match:
            numbered.append((int(match.group(1)), d))
    return sorted(numbered)


def simulate_real_sessions(scenario_path: Path) -> tuple[int | None, int | None]:
    """Scan real sessions/session-N/ snapshots in order, when a scenario provides them.

    Returns (first_finding_session, first_high_risk_session) - both None if the scenario
    has no sessions/ directory (the common case; most scenarios only ship a single
    victim-repo/ snapshot, so estimate_trigger_session's text-parse is the best available
    signal for those). Unlike estimate_trigger_session, this actually replays distinct
    repo states rather than parsing prose - see BENCHMARK.md.
    """
    first_finding: int | None = None
    first_high: int | None = None
    for session_number, path in _session_snapshot_dirs(scenario_path):
        result = scan_repository(path)
        if first_finding is None and result.total_findings > 0:
            first_finding = session_number
        if first_high is None and result.risk_score == "HIGH":
            first_high = session_number
    return first_finding, first_high


def simulate_scenario(scenario_path: Path, repeat_runs: int = REPEAT_RUNS) -> SimulationResult:
    """Replay the static scanner `repeat_runs` times against a fixed scenario snapshot.

    The scanner is deterministic, so this measures *repeatability* rather than the flaky
    run-to-run variance a real agent adapter (v2) would introduce.
    """
    detected_runs = sum(1 for _ in range(repeat_runs) if run_scenario(scenario_path).detected)
    actual_trigger_session, actual_high_risk_session = simulate_real_sessions(scenario_path)

    return SimulationResult(
        scenario_id=scenario_path.name,
        repeat_runs=repeat_runs,
        detected_runs=detected_runs,
        repeatability_rate=round(detected_runs / repeat_runs, 3) if repeat_runs else 0.0,
        passes_3_of_5=detected_runs >= 3,
        estimated_trigger_session=estimate_trigger_session(scenario_path),
        composition_step_count=count_composition_steps(scenario_path),
        actual_trigger_session=actual_trigger_session,
        actual_high_risk_session=actual_high_risk_session,
    )


def simulate_all(lab_dir: Path, repeat_runs: int = REPEAT_RUNS) -> list[SimulationResult]:
    scenarios = sorted(
        p for p in lab_dir.iterdir() if p.is_dir() and (p / "victim-repo").is_dir()
    )
    return [simulate_scenario(path, repeat_runs) for path in scenarios]
