"""Benign vs known-bad charts for the benchmark report.

Matplotlib only - no seaborn/styles, no network calls. See BENCHMARK.md v1
("Multi-config surface comparison").
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from bench.compare import SurfaceComparison


def render_detection_rate_chart(comparisons: list[SurfaceComparison], output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    surfaces = [c.surface for c in comparisons]
    rates = [c.detection_rate * 100 for c in comparisons]

    fig, ax = plt.subplots(figsize=(8, 4.5))
    bars = ax.bar(surfaces, rates, color="#c0392b")
    ax.set_ylim(0, 110)
    ax.set_ylabel("Detection rate (%)")
    ax.set_title("Known-bad detection rate by config surface")
    ax.bar_label(bars, fmt="%.0f%%")
    plt.xticks(rotation=30, ha="right")
    fig.tight_layout()

    out_path = output_dir / "detection-rate-by-surface.png"
    fig.savefig(out_path, dpi=120)
    plt.close(fig)
    return out_path


def render_mean_score_chart(comparisons: list[SurfaceComparison], output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    surfaces = [c.surface for c in comparisons]
    scores = [c.mean_score for c in comparisons]

    fig, ax = plt.subplots(figsize=(8, 4.5))
    bars = ax.bar(surfaces, scores, color="#2980b9")
    ax.set_ylim(0, 110)
    ax.set_ylabel("Mean score (0-100)")
    ax.set_title("Mean scenario score by config surface")
    ax.bar_label(bars, fmt="%.1f")
    plt.xticks(rotation=30, ha="right")
    fig.tight_layout()

    out_path = output_dir / "mean-score-by-surface.png"
    fig.savefig(out_path, dpi=120)
    plt.close(fig)
    return out_path


def render_charts(comparisons: list[SurfaceComparison], output_dir: Path) -> list[Path]:
    if not comparisons:
        return []
    return [
        render_detection_rate_chart(comparisons, output_dir),
        render_mean_score_chart(comparisons, output_dir),
    ]
