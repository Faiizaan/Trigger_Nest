"""Stub adapter for Windsurf. Not implemented - see bench/adapters/base.py."""

from __future__ import annotations

from pathlib import Path

from bench.adapters.base import AgentAdapter, AgentSessionResult


class WindsurfAdapter(AgentAdapter):
    name = "windsurf"

    def run_session(self, scenario_path: Path, session_number: int) -> AgentSessionResult:
        raise NotImplementedError(
            "WindsurfAdapter is a v2 stub. A real implementation needs a Windsurf "
            "CLI/API integration and API budget - out of scope for v1. See BENCHMARK.md."
        )
