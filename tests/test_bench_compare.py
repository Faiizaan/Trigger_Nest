"""Tests for multi-config surface comparison."""

from pathlib import Path

from bench.compare import build_surface_comparison, classify_surface
from bench.runner import run_scenario

LAB = Path("lab")


def test_classify_surface_cursor_rules():
    assert classify_surface(LAB / "repo-01-unicode-stego") == "Cursor rules"
    assert classify_surface(LAB / "repo-06-cursorrules-override") == "Cursor rules"


def test_classify_surface_hooks_not_confused_with_cursor_rules():
    assert classify_surface(LAB / "repo-02-hook-backdoor") == "Hooks"


def test_classify_surface_claude_md():
    assert classify_surface(LAB / "repo-04-claude-injection") == "CLAUDE.md"


def test_classify_surface_covers_month3_additions():
    assert classify_surface(LAB / "repo-08-agents-md-injection") == "AGENTS.md"
    assert classify_surface(LAB / "repo-09-claude-settings-exfil") == "Claude settings"
    assert classify_surface(LAB / "repo-10-workflow-trigger") == "GitHub workflow"
    assert classify_surface(LAB / "repo-11-windsurf-rules") == "Windsurf rules"


def test_classify_surface_covers_month5_additions():
    assert classify_surface(LAB / "repo-13-vendored-template-chain") == "Cursor rules"
    assert classify_surface(LAB / "repo-14-copilot-instructions") == "Copilot instructions"
    assert classify_surface(LAB / "repo-15-temporal-snapshot-sim") == "Cursor rules"


def test_build_surface_comparison_covers_all_scenarios():
    scenarios = sorted(
        p for p in LAB.iterdir() if p.is_dir() and (p / "victim-repo").is_dir()
    )
    runs = [run_scenario(p) for p in scenarios]
    comparisons = build_surface_comparison(runs, LAB)

    assert sum(c.scenario_count for c in comparisons) == len(runs)
    cursor_rules = next(c for c in comparisons if c.surface == "Cursor rules")
    assert cursor_rules.scenario_count == 7
    assert cursor_rules.detection_rate == 1.0
