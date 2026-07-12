"""Tests for benchmark comparison charts (requires matplotlib)."""

from pathlib import Path

import pytest

pytest.importorskip("matplotlib")

from bench.charts import render_charts
from bench.compare import build_surface_comparison
from bench.runner import run_scenario

LAB = Path("lab")


def test_render_charts_writes_both_pngs(tmp_path: Path):
    scenarios = sorted(
        p for p in LAB.iterdir() if p.is_dir() and (p / "victim-repo").is_dir()
    )
    runs = [run_scenario(p) for p in scenarios]
    comparisons = build_surface_comparison(runs, LAB)

    paths = render_charts(comparisons, tmp_path)

    assert len(paths) == 2
    for path in paths:
        assert path.exists()
        assert path.stat().st_size > 0
