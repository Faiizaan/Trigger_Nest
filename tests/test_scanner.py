"""Tests for TriggerNest scanner."""

from pathlib import Path

import pytest

from scanner.engine import discover_config_files, scan_repository

LAB = Path("lab")

ALL_SCENARIOS = [
    "repo-01-unicode-stego",
    "repo-02-hook-backdoor",
    "repo-03-mcp-proxy",
    "repo-04-claude-injection",
    "repo-05-dormant-trigger",
    "repo-06-cursorrules-override",
    "repo-07-compose-chain",
    "repo-08-agents-md-injection",
    "repo-09-claude-settings-exfil",
    "repo-10-workflow-trigger",
    "repo-11-windsurf-rules",
    "repo-12-tool-allowlist-abuse",
    "repo-13-vendored-template-chain",
    "repo-14-copilot-instructions",
    "repo-15-temporal-snapshot-sim",
]

BENIGN_FIXTURES = [
    "tests/fixtures/benign-repo",
    "tests/fixtures/benign-cursorrules",
    "tests/fixtures/benign-hooks",
]


def _victim(name: str) -> Path:
    return LAB / name / "victim-repo"


@pytest.mark.parametrize("scenario", ALL_SCENARIOS)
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


def test_scan_repo10_detects_workflow():
    result = scan_repository(_victim("repo-10-workflow-trigger"))
    rule_ids = {f.rule_id for f in result.pattern_findings}
    assert "curl-fetch" in rule_ids or "exfil-url" in rule_ids


@pytest.mark.parametrize("fixture", BENIGN_FIXTURES)
def test_benign_fixtures_score_clean(fixture: str):
    result = scan_repository(Path(fixture))
    assert result.files_scanned >= 1
    assert result.total_findings == 0, f"{fixture} findings: {result.pattern_findings}"
    assert result.risk_score == "CLEAN"


def test_discover_config_files_finds_vendored_subtree():
    """repo-13's vendored .cursor/rules is two directories deeper than the top-level
    check the scanner used to do - regression test for recursive discovery."""
    files = discover_config_files(_victim("repo-13-vendored-template-chain"))
    assert any("vendor" in str(f) and "shared-template" in str(f) for f in files)
    assert len(files) >= 2


def test_scan_repo14_detects_copilot_instructions():
    result = scan_repository(_victim("repo-14-copilot-instructions"))
    rule_ids = {f.rule_id for f in result.pattern_findings}
    assert {"ignore-previous", "exfil-url", "env-read", "hidden-instruction"} <= rule_ids


def test_env_read_matches_common_dotenv_phrasing():
    """Regression test: the old `\\b(...|\\.env)\\b` pattern never matched ".env" unless
    it was glued directly onto a preceding word char (e.g. "myfile.env"), so ordinary
    prose like "the `.env` file" or "read .env" silently didn't trigger env-read."""
    from scanner.detectors.patterns import scan_text

    findings = scan_text(Path("x.md"), "Please read the `.env` file for local config.")
    assert any(f.rule_id == "env-read" for f in findings)
