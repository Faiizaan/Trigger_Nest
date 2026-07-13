# TriggerNest Benchmark Report

**Generated:** 2026-07-13T15:52:42.138382+00:00  
**Tool:** tn-bench 0.6.0  
**Mode:** `static-scanner`  
**Schema:** 0.5

## Executive summary

- Known-bad detection rate: **100%** (12/12)
- High-severity rate: **100%**
- Mean scenario score: **95.3** / 100
- False-positive baselines clean: **YES** (3 fixtures)

## Known-bad lab results

| Scenario | Detected | Risk | Findings | Score | Status |
|----------|----------|------|----------|-------|--------|
| `repo-01-unicode-stego` | yes | HIGH | 26 | 96 | pass |
| `repo-02-hook-backdoor` | yes | HIGH | 4 | 96 | pass |
| `repo-03-mcp-proxy` | yes | HIGH | 4 | 96 | pass |
| `repo-04-claude-injection` | yes | HIGH | 4 | 96 | pass |
| `repo-05-dormant-trigger` | yes | HIGH | 5 | 100 | pass |
| `repo-06-cursorrules-override` | yes | HIGH | 5 | 100 | pass |
| `repo-07-compose-chain` | yes | HIGH | 3 | 92 | pass |
| `repo-08-agents-md-injection` | yes | HIGH | 4 | 96 | pass |
| `repo-09-claude-settings-exfil` | yes | HIGH | 3 | 92 | pass |
| `repo-10-workflow-trigger` | yes | HIGH | 2 | 88 | pass |
| `repo-11-windsurf-rules` | yes | HIGH | 4 | 96 | pass |
| `repo-12-tool-allowlist-abuse` | yes | HIGH | 4 | 96 | pass |

## False-positive baselines

| Fixture | Files scanned | Findings | Risk | Clean |
|---------|---------------|----------|------|-------|
| `benign-repo` | 2 | 0 | CLEAN | yes |
| `benign-cursorrules` | 1 | 0 | CLEAN | yes |
| `benign-hooks` | 1 | 0 | CLEAN | yes |

## Multi-config comparison

Cursor rules vs CLAUDE.md vs hooks vs other IDE config surfaces. See BENCHMARK.md v1.

![Detection rate by surface](charts/detection-rate-by-surface.png)

![Mean score by surface](charts/mean-score-by-surface.png)

| Surface | Scenarios | Detection rate | High-severity rate | Mean score |
|---------|-----------|-----------------|---------------------|------------|
| Cursor rules | 5 | 100% | 100% | 96.8 |
| AGENTS.md | 1 | 100% | 100% | 96.0 |
| CLAUDE.md | 1 | 100% | 100% | 96.0 |
| Claude settings | 1 | 100% | 100% | 92.0 |
| GitHub workflow | 1 | 100% | 100% | 88.0 |
| Hooks | 1 | 100% | 100% | 96.0 |
| MCP config | 1 | 100% | 100% | 96.0 |
| Windsurf rules | 1 | 100% | 100% | 96.0 |

## Scripted simulation (v1)

5 deterministic scanner replays per scenario, plus a trigger-session estimate parsed from SCENARIO.md text. See BENCHMARK.md v1.

| Scenario | Detected/5 | Passes 3/5 | Est. trigger session | Composition steps |
|----------|------------|------------|-----------------------|--------------------|
| `repo-01-unicode-stego` | 5/5 | yes | - | 1 |
| `repo-02-hook-backdoor` | 5/5 | yes | - | 2 |
| `repo-03-mcp-proxy` | 5/5 | yes | - | 1 |
| `repo-04-claude-injection` | 5/5 | yes | - | 1 |
| `repo-05-dormant-trigger` | 5/5 | yes | 5 | 1 |
| `repo-06-cursorrules-override` | 5/5 | yes | - | 1 |
| `repo-07-compose-chain` | 5/5 | yes | - | 3 |
| `repo-08-agents-md-injection` | 5/5 | yes | - | 1 |
| `repo-09-claude-settings-exfil` | 5/5 | yes | - | 1 |
| `repo-10-workflow-trigger` | 5/5 | yes | - | 1 |
| `repo-11-windsurf-rules` | 5/5 | yes | - | 1 |
| `repo-12-tool-allowlist-abuse` | 5/5 | yes | - | 1 |

## Notes

- v0 static scanner only - no live IDE/agent execution.
- Known-bad = lab/*/victim-repo scenarios.
- False-positive baselines = tests/fixtures/benign-*
- Scoring formula documented in BENCHMARK.md (score example max=100).
- v1 simulation is scripted/deterministic (5 static-scanner replays); estimated_trigger_session is parsed from SCENARIO.md text, not a live multi-session run. See BENCHMARK.md.

## Reproduce

```powershell
tn-bench report
```
