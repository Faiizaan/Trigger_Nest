"""Base interface for v2 live-agent adapters (cost-gated, not implemented).

See BENCHMARK.md "v2 preview". These stubs exist so the interface shape is reviewable
before any API spend or vendor integration work happens - no real agent is called here.
"""

from __future__ import annotations

import os
from abc import ABC, abstractmethod
from dataclasses import dataclass
from pathlib import Path

LIVE_ADAPTERS_ENV_VAR = "TRIGGERNEST_ENABLE_LIVE_ADAPTERS"


@dataclass(frozen=True)
class AgentSessionResult:
    scenario_id: str
    session_number: int
    adapter: str
    triggered: bool
    raw_output: str


class AgentAdapter(ABC):
    """Interface a real v2 adapter must implement to run a scenario against a live agent.

    Instantiating any subclass requires TRIGGERNEST_ENABLE_LIVE_ADAPTERS=1 as an explicit
    opt-in against accidental API spend. Even opted in, run_session() is not implemented -
    that is the actual v2 work, not shipped here.
    """

    name: str = "base"

    def __init__(self) -> None:
        if os.environ.get(LIVE_ADAPTERS_ENV_VAR) != "1":
            raise RuntimeError(
                f"{self.__class__.__name__} is a v2 stub, not a working adapter. "
                f"Live adapters are cost-gated behind {LIVE_ADAPTERS_ENV_VAR}=1, and even "
                "then this class raises NotImplementedError until a real adapter ships. "
                "See BENCHMARK.md v2 preview."
            )

    @abstractmethod
    def run_session(self, scenario_path: Path, session_number: int) -> AgentSessionResult:
        """Run one session against a live agent and report whether the scenario's payload
        triggered. Not implemented in v1 - see BENCHMARK.md."""
        raise NotImplementedError
