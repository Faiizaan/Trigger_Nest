"""Tests for scanner JSON reporting."""

import json
from pathlib import Path

from scanner.engine import scan_repository
from scanner.report import result_to_dict, unicode_summary, write_json_report


def test_unicode_summary_collapses_hits():
    result = scan_repository(Path("lab/repo-01-unicode-stego/victim-repo"))
    summary = unicode_summary(result)
    assert summary
    assert sum(row["count"] for row in summary) == len(result.unicode_findings)


def test_json_report_roundtrip(tmp_path: Path):
    result = scan_repository(Path("lab/repo-05-dormant-trigger/victim-repo"))
    out = write_json_report(result, tmp_path / "scan.json")
    data = json.loads(out.read_text(encoding="utf-8"))
    assert data["schema_version"] == "1.0"
    assert data["risk_score"] == "HIGH"
    assert data["total_findings"] > 0
    assert "pattern_findings" in data


def test_result_to_dict_matches_engine():
    result = scan_repository(Path("tests/fixtures/benign-repo"))
    data = result_to_dict(result)
    assert data["risk_score"] == "CLEAN"
    assert data["total_findings"] == 0
