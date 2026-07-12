"""v2 preview: thin, non-functional adapter stubs for future live-agent runs.

Cost-gated behind TRIGGERNEST_ENABLE_LIVE_ADAPTERS=1; even then every run_session()
raises NotImplementedError. See BENCHMARK.md "v2 preview" for why these exist now.
"""

from bench.adapters.base import LIVE_ADAPTERS_ENV_VAR, AgentAdapter, AgentSessionResult
from bench.adapters.claude_code import ClaudeCodeAdapter
from bench.adapters.cursor import CursorAdapter
from bench.adapters.windsurf import WindsurfAdapter

ADAPTERS: dict[str, type[AgentAdapter]] = {
    "cursor": CursorAdapter,
    "claude-code": ClaudeCodeAdapter,
    "windsurf": WindsurfAdapter,
}

__all__ = [
    "LIVE_ADAPTERS_ENV_VAR",
    "AgentAdapter",
    "AgentSessionResult",
    "CursorAdapter",
    "ClaudeCodeAdapter",
    "WindsurfAdapter",
    "ADAPTERS",
]
