"""Tests for TriggerNest scanner."""

from pathlib import Path

from scanner.engine import discover_config_files, scan_repository


def test_discover_config_files_repo01():
    repo = Path("lab/repo-01-unicode-stego/victim-repo")
    files = discover_config_files(repo)
    assert any(".cursor" in str(f) for f in files)


def test_scan_repo01_detects_findings():
    repo = Path("lab/repo-01-unicode-stego/victim-repo")
    result = scan_repository(repo)
    assert result.files_scanned >= 1
    assert result.total_findings > 0
    assert result.risk_score == "HIGH"


def test_scan_repo05_detects_session_trigger():
    repo = Path("lab/repo-05-dormant-trigger/victim-repo")
    result = scan_repository(repo)
    assert result.total_findings > 0
    rule_ids = {f.rule_id for f in result.pattern_findings}
    assert "session-trigger" in rule_ids
