"""Tests for the v2 adapter stubs - cost-gated, not implemented."""

import pytest

from bench.adapters import ADAPTERS, LIVE_ADAPTERS_ENV_VAR, ClaudeCodeAdapter, CursorAdapter, WindsurfAdapter


@pytest.mark.parametrize("adapter_cls", [CursorAdapter, ClaudeCodeAdapter, WindsurfAdapter])
def test_adapter_refuses_without_opt_in(adapter_cls, monkeypatch):
    monkeypatch.delenv(LIVE_ADAPTERS_ENV_VAR, raising=False)
    with pytest.raises(RuntimeError, match="v2 stub"):
        adapter_cls()


@pytest.mark.parametrize("adapter_cls", [CursorAdapter, ClaudeCodeAdapter, WindsurfAdapter])
def test_adapter_still_not_implemented_with_opt_in(adapter_cls, monkeypatch, tmp_path):
    monkeypatch.setenv(LIVE_ADAPTERS_ENV_VAR, "1")
    adapter = adapter_cls()
    with pytest.raises(NotImplementedError):
        adapter.run_session(tmp_path, 1)


def test_adapters_registry_has_three_entries():
    assert set(ADAPTERS) == {"cursor", "claude-code", "windsurf"}
