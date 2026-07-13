"""Tests for Sigma bridge exports."""

import uuid
from pathlib import Path

from bridge.sigma import export_scenario, rules_from_scan
from scanner.engine import scan_repository


def _rule_ids(docs: list[dict]) -> set[str]:
    return {d["detection"]["selection"]["triggernest.rule_id"] for d in docs}


def test_rules_from_scan_repo01():
    result = scan_repository(Path("lab/repo-01-unicode-stego/victim-repo"))
    docs = rules_from_scan(result, scenario_id="repo-01-unicode-stego")
    assert docs
    rule_ids = _rule_ids(docs)
    assert "exfil-url" in rule_ids or "unicode-invisible" in rule_ids


def test_sigma_id_is_a_valid_uuid():
    result = scan_repository(Path("lab/repo-01-unicode-stego/victim-repo"))
    docs = rules_from_scan(result, scenario_id="repo-01-unicode-stego")
    for doc in docs:
        uuid.UUID(doc["id"])  # raises ValueError if not a valid UUID


def test_sigma_id_is_stable_across_scenarios():
    """Same rule_id must get the same id everywhere - not a new "duplicate" rule
    per lab scenario that happens to trigger it."""
    docs_01 = rules_from_scan(
        scan_repository(Path("lab/repo-01-unicode-stego/victim-repo")),
        scenario_id="repo-01-unicode-stego",
    )
    docs_04 = rules_from_scan(
        scan_repository(Path("lab/repo-04-claude-injection/victim-repo")),
        scenario_id="repo-04-claude-injection",
    )
    by_rule_01 = {d["detection"]["selection"]["triggernest.rule_id"]: d["id"] for d in docs_01}
    by_rule_04 = {d["detection"]["selection"]["triggernest.rule_id"]: d["id"] for d in docs_04}

    shared = set(by_rule_01) & set(by_rule_04)
    assert "exfil-url" in shared
    for rule_id in shared:
        assert by_rule_01[rule_id] == by_rule_04[rule_id]


def test_export_scenario_writes_files(tmp_path: Path):
    written = export_scenario(Path("lab/repo-05-dormant-trigger"), tmp_path)
    assert written
    assert (tmp_path / "README.md").exists()
    assert all(p.suffix == ".yml" for p in written)


def test_export_scenario_filenames_are_readable_rule_ids(tmp_path: Path):
    written = export_scenario(Path("lab/repo-01-unicode-stego"), tmp_path)
    stems = {p.stem for p in written}
    assert "exfil-url" in stems
