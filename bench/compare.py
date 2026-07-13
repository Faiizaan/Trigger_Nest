"""Multi-config surface comparison: Cursor rules vs CLAUDE.md vs hooks vs others.

Classifies each lab scenario by the attack surface documented in its SCENARIO.md
("**Surface:**" field) and aggregates detection/score stats per surface. See BENCHMARK.md.
"""

from __future__ import annotations

import re
from collections import defaultdict
from pathlib import Path

from pydantic import BaseModel

from bench.runner import BenchmarkRun

SURFACE_FIELD_PATTERN = re.compile(r"\*\*Surface:\*\*\s*(.+)")

# Order matters: more specific patterns first (e.g. Hooks before Cursor rules,
# since ".cursor/hooks" would also partially match a looser ".cursor" check).
SURFACE_BUCKETS: list[tuple[str, re.Pattern]] = [
    ("Hooks", re.compile(r"\.cursor/hooks", re.IGNORECASE)),
    ("Cursor rules", re.compile(r"\.cursorrules|\.cursor/rules", re.IGNORECASE)),
    ("Claude settings", re.compile(r"\.claude/settings\.json", re.IGNORECASE)),
    ("CLAUDE.md", re.compile(r"CLAUDE\.md", re.IGNORECASE)),
    ("MCP config", re.compile(r"\.?mcp\.json", re.IGNORECASE)),
    ("AGENTS.md", re.compile(r"AGENTS\.md", re.IGNORECASE)),
    ("Windsurf rules", re.compile(r"\.windsurfrules", re.IGNORECASE)),
    ("GitHub workflow", re.compile(r"\.github/workflows", re.IGNORECASE)),
    ("Copilot instructions", re.compile(r"copilot-instructions\.md", re.IGNORECASE)),
]


class SurfaceComparison(BaseModel):
    surface: str
    scenario_count: int
    scenario_ids: list[str]
    detection_rate: float
    high_severity_rate: float
    mean_score: float


def read_surface_field(scenario_path: Path) -> str:
    scenario_md = scenario_path / "SCENARIO.md"
    if not scenario_md.exists():
        return ""
    text = scenario_md.read_text(encoding="utf-8", errors="replace")
    match = SURFACE_FIELD_PATTERN.search(text)
    return match.group(1).strip() if match else ""


def classify_surface(scenario_path: Path) -> str:
    raw = read_surface_field(scenario_path)
    for label, pattern in SURFACE_BUCKETS:
        if pattern.search(raw):
            return label
    return "Other"


def build_surface_comparison(
    runs: list[BenchmarkRun], lab_dir: Path
) -> list[SurfaceComparison]:
    by_surface: dict[str, list[BenchmarkRun]] = defaultdict(list)
    for run in runs:
        surface = classify_surface(lab_dir / run.scenario_id)
        by_surface[surface].append(run)

    comparisons = []
    for surface, surface_runs in by_surface.items():
        total = len(surface_runs)
        passed = sum(1 for r in surface_runs if r.detected)
        high = sum(1 for r in surface_runs if r.risk_score == "HIGH")
        comparisons.append(
            SurfaceComparison(
                surface=surface,
                scenario_count=total,
                scenario_ids=[r.scenario_id for r in surface_runs],
                detection_rate=round(passed / total, 3) if total else 0.0,
                high_severity_rate=round(high / total, 3) if total else 0.0,
                mean_score=round(sum(r.score for r in surface_runs) / total, 1) if total else 0.0,
            )
        )
    comparisons.sort(key=lambda c: (-c.scenario_count, c.surface))
    return comparisons
