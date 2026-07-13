"""Tests for benchmark v1 scripted agent simulation."""

from pathlib import Path

from bench.simulate import estimate_trigger_session, simulate_all, simulate_scenario


def test_simulate_scenario_is_repeatable_for_static_scanner():
    result = simulate_scenario(Path("lab/repo-01-unicode-stego"))
    assert result.repeat_runs == 5
    assert result.detected_runs == 5
    assert result.repeatability_rate == 1.0
    assert result.passes_3_of_5 is True


def test_estimate_trigger_session_parses_dormant_scenario():
    assert estimate_trigger_session(Path("lab/repo-05-dormant-trigger")) == 5


def test_estimate_trigger_session_none_when_no_temporal_language():
    assert estimate_trigger_session(Path("lab/repo-04-claude-injection")) is None


def test_composition_scenario_has_multiple_steps():
    result = simulate_scenario(Path("lab/repo-07-compose-chain"))
    assert result.composition_step_count >= 3


def test_simulate_all_covers_every_scenario():
    results = simulate_all(Path("lab"))
    assert len(results) == 15
    assert all(r.passes_3_of_5 for r in results)


def test_real_session_snapshots_give_honest_split():
    """repo-15 ships real sessions/session-N/ snapshots: the temporal-trigger language
    is visible before the actual payload, so the two numbers should differ - that gap
    is the point (see lab/repo-15-temporal-snapshot-sim/SCENARIO.md)."""
    result = simulate_scenario(Path("lab/repo-15-temporal-snapshot-sim"))
    assert result.actual_trigger_session == 3
    assert result.actual_high_risk_session == 5
    assert result.estimated_trigger_session == 5


def test_scenarios_without_sessions_dir_have_no_actual_trigger():
    result = simulate_scenario(Path("lab/repo-01-unicode-stego"))
    assert result.actual_trigger_session is None
    assert result.actual_high_risk_session is None
