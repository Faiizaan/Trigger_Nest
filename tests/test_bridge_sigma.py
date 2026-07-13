"""Tests for Sigma bridge exports."""

from pathlib import Path

from bridge.sigma import export_scenario, rules_from_scan
from scanner.engine import scan_repository


def test_rules_from_scan_repo01():
    result = scan_repository(Path("lab/repo-01-unicode-stego/victim-repo"))
    docs = rules_from_scan(result, scenario_id="repo-01-unicode-stego")
    assert docs
    ids = {d["id"] for d in docs}
    assert any("exfil-url" in i or "unicode" in i for i in ids)


def test_export_scenario_writes_files(tmp_path: Path):
    written = export_scenario(Path("lab/repo-05-dormant-trigger"), tmp_path)
    assert written
    assert (tmp_path / "README.md").exists()
    assert all(p.suffix == ".yml" for p in written)
