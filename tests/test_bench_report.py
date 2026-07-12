"""Tests for markdown benchmark report."""

from pathlib import Path

from bench.report import collect_report, render_markdown, write_report_files


def test_collect_report_includes_fp_baseline(tmp_path: Path):
    report = collect_report(Path("lab"), Path("tests/fixtures/benign-repo"))
    assert report.known_bad.scenarios_total >= 7
    assert report.known_bad.detection_rate == 1.0
    assert report.false_positive.clean is True
    md = render_markdown(report)
    assert "Executive summary" in md
    assert "False-positive baseline" in md
    md_path, json_path = write_report_files(report, tmp_path)
    assert md_path.exists()
    assert json_path.exists()
    assert (tmp_path / "latest.md").exists()
