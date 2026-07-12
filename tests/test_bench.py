"""Tests for benchmark scoring and suite summary."""

from pathlib import Path

from bench.runner import build_suite_summary, compute_score, run_scenario


def test_compute_score_miss_is_zero():
    assert compute_score(detected=False, risk_score="HIGH", pattern_count=10, unicode_count=10) == 0


def test_compute_score_high_detection():
    score = compute_score(detected=True, risk_score="HIGH", pattern_count=3, unicode_count=2)
    assert score == 40 + 40 + min(20, 3 * 4 + 2)


def test_run_scenario_includes_schema_and_score():
    run = run_scenario(Path("lab/repo-05-dormant-trigger"))
    assert run.schema_version == "0.2"
    assert run.detected is True
    assert run.score > 0
    assert run.mode == "static-scanner"


def test_suite_summary_rates():
    runs = [
        run_scenario(Path("lab/repo-01-unicode-stego")),
        run_scenario(Path("lab/repo-05-dormant-trigger")),
    ]
    summary = build_suite_summary(runs)
    assert summary.scenarios_total == 2
    assert summary.scenarios_passed == 2
    assert summary.detection_rate == 1.0
    assert 0 < summary.mean_score <= 100
