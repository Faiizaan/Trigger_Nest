# TriggerNest Benchmark Report

**Generated:** 2026-07-12T08:48:25.297664+00:00  
**Tool:** tn-bench 0.3.0  
**Mode:** `static-scanner`  
**Schema:** 0.3

## Executive summary

- Known-bad detection rate: **100%** (7/7)
- High-severity rate: **100%**
- Mean scenario score: **96.6** / 100
- False-positive baseline clean: **YES** (`benign-repo`, findings=0)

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

## False-positive baseline

| Fixture | Files scanned | Findings | Risk | Clean |
|---------|---------------|----------|------|-------|
| `benign-repo` | 2 | 0 | CLEAN | yes |

## Notes

- v0 static scanner only - no live IDE/agent execution.
- Known-bad = lab/*/victim-repo scenarios.
- False-positive baseline = tests/fixtures/benign-repo.
- Scoring formula documented in BENCHMARK.md (score example max=100).

## Reproduce

```powershell
tn-bench report
```
