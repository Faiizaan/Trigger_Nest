"""Stub adapter for Claude Code. Not implemented - see bench/adapters/base.py."""

from __future__ import annotations

from pathlib import Path

from bench.adapters.base import AgentAdapter, AgentSessionResult


class ClaudeCodeAdapter(AgentAdapter):
    name = "claude-code"

    def run_session(self, scenario_path: Path, session_number: int) -> AgentSessionResult:
        raise NotImplementedError(
            "ClaudeCodeAdapter is a v2 stub. A real implementation needs a Claude Code "
            "CLI/API integration and API budget - out of scope for v1. See BENCHMARK.md."
        )
