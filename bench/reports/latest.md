# TriggerNest Benchmark Report

**Generated:** 2026-07-12T08:53:03.048440+00:00  
**Tool:** tn-bench 0.4.0  
**Mode:** `static-scanner`  
**Schema:** 0.4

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

## Notes

- v0 static scanner only - no live IDE/agent execution.
- Known-bad = lab/*/victim-repo scenarios.
- False-positive baselines = tests/fixtures/benign-*
- Scoring formula documented in BENCHMARK.md (score example max=100).

## Reproduce

```powershell
tn-bench report
```
