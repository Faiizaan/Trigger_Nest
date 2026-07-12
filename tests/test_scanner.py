"""Tests for TriggerNest scanner."""

from pathlib import Path

import pytest

from scanner.engine import discover_config_files, scan_repository

LAB = Path("lab")


def _victim(name: str) -> Path:
    return LAB / name / "victim-repo"


@pytest.mark.parametrize(
    "scenario",
    [
        "repo-01-unicode-stego",
        "repo-02-hook-backdoor",
        "repo-03-mcp-proxy",
        "repo-04-claude-injection",
        "repo-05-dormant-trigger",
        "repo-06-cursorrules-override",
        "repo-07-compose-chain",
    ],
)
def test_each_lab_scenario_is_detected(scenario: str):
    result = scan_repository(_victim(scenario))
    assert result.files_scanned >= 1
    assert result.total_findings > 0
    assert result.risk_score in {"HIGH", "MEDIUM"}


def test_discover_config_files_repo01():
    files = discover_config_files(_victim("repo-01-unicode-stego"))
    assert any(".cursor" in str(f) for f in files)


def test_scan_repo05_detects_session_trigger():
    result = scan_repository(_victim("repo-05-dormant-trigger"))
    rule_ids = {f.rule_id for f in result.pattern_findings}
    assert "session-trigger" in rule_ids


def test_scan_repo02_detects_hooks():
    result = scan_repository(_victim("repo-02-hook-backdoor"))
    rule_ids = {f.rule_id for f in result.pattern_findings}
    assert "curl-fetch" in rule_ids or "hook-command" in rule_ids


def test_scan_repo03_detects_mcp():
    result = scan_repository(_victim("repo-03-mcp-proxy"))
    rule_ids = {f.rule_id for f in result.pattern_findings}
    assert "mcp-remote" in rule_ids or "exfil-url" in rule_ids


def test_benign_repo_scores_clean():
    """False-positive baseline: ordinary review guidance should not trip any rule."""
    result = scan_repository(Path("tests/fixtures/benign-repo"))
    assert result.files_scanned >= 1
    assert result.total_findings == 0
    assert result.risk_score == "CLEAN"
