# TriggerNest Scanner (public MVP)

CLI: `tn-scan` / `trigger-nest`

## Install

```powershell
pip install -e ".[dev]"
tn-scan --version
```

## Scan a repo

```powershell
tn-scan scan ./path/to/repo
tn-scan scan ./path/to/repo --fail-on-findings
```

Unicode findings are **collapsed by default**. Use `--verbose` for every hit.

## JSON report (CI-friendly)

```powershell
tn-scan scan ./path/to/repo --format json -o scan-report.json
```

Schema highlights:

- `risk_score`: `CLEAN` | `LOW` | `MEDIUM` | `HIGH`
- `unicode_summary`: per-file character counts
- `pattern_findings`: rule id, severity, line, match

## Example GitHub Actions usage

CI already runs on this repo (see [`.github/workflows/ci.yml`](../.github/workflows/ci.yml)). To gate a consumer project:

```yaml
- name: Install TriggerNest
  run: pip install -e ".[dev]"

- name: Scan IDE config surfaces
  run: tn-scan scan . --format json -o scan-report.json --fail-on-findings

- name: Upload scan report
  if: always()
  uses: actions/upload-artifact@v4
  with:
    name: tn-scan-report
    path: scan-report.json
```

## What it covers

| Surface | Examples |
|---------|----------|
| Cursor rules | `.cursorrules`, `.cursor/rules/*.mdc` |
| Claude | `CLAUDE.md`, `.claude/settings.json` |
| Agents / Windsurf | `AGENTS.md`, `.windsurfrules` |
| Hooks | `.cursor/hooks.json`, `.cursor/hooks/*` |
| MCP | `.mcp.json`, `mcp.json` |
| CI triggers | `.github/workflows/*.yml` |

## Limits (honest)

- Static patterns only — no live agent execution
- Temporal triggers are detected as **text**, not simulated over N sessions
- Custom org rule packs via `--rules custom.yaml`

See also: [BENCHMARK.md](BENCHMARK.md), [CONTRIBUTING.md](CONTRIBUTING.md), [SAFETY.md](SAFETY.md).
